# Template: SSOT Schema, Atomic Writer, Validators & View Sync

Copy-ready architecture blueprints for a zero-drift local-first personal CRM. Adapt entity names (`items`, `contacts`, `tasks`, `drafts`) to your domain.

## 1. Clean Repository Layout (Code vs. Private Data Split)

```text
my-personal-crm/
├── .gitignore                     # Excludes data/private/, backups/, CORE_MEMORY.md, .env*
├── .pre-commit-config.yaml        # Gitleaks secret scan hook
├── .gitleaks.toml                 # Narrow allowlist for data/example/ only
├── start-dashboard.bat            # 1-click launcher: validate -> sync -> serve 127.0.0.1 -> open browser
├── data/
│   ├── example/
│   │   └── store.example.json     # COMMITTED: 100% synthetic demo & test data
│   └── private/                   # GITIGNORED: never tracked
│       ├── store.json             # Canonical single source of truth
│       ├── legacy-v1/             # Read-only pre-rebuild files (optional)
│       └── backups/               # Pre-migration & quarantine snapshots
├── src/
│   ├── schema/
│   │   └── store.schema.ts        # Versioned Zod schemas + sequential migrations
│   ├── core/                      # 100% PURE (no fs, no DOM, no new Date())
│   │   ├── dates.ts               # YYYY-MM-DD epoch-day calendar math
│   │   ├── validators.ts          # Word/char/em-dash/placeholder guards + cycle check
│   │   ├── alerts.ts              # Blockers, dependency propagation, 7-day urgency
│   │   ├── finance.ts             # Integer-cent net-cost breakdowns
│   │   └── render-memory.ts       # Pure Store -> CORE_MEMORY.md generator
│   ├── io/
│   │   └── atomic-store.ts        # Write queue, temp+fsync+retry rename, backup/quarantine
│   ├── server/
│   │   └── app.ts                 # Local API bound strictly to 127.0.0.1
│   └── ui/                        # Calm 2-layer dashboard importing src/core/
├── scripts/
│   ├── sync-views.ts              # CLI sync + --check drift detection
│   └── check-pii.mjs              # Pre-commit PII & private-path guard
└── tests/
    └── core.test.ts               # Fast in-memory tests using data/example/
```

## 2. Versioned Zod Schema & Sequential Migration (`src/schema/store.schema.ts`)

```ts
import { z } from "zod";

const IsoDate = z.string().regex(/^\d{4}-\d{2}-\d{2}$/, "Expected YYYY-MM-DD");

const BlockerSchema = z.object({
  kind: z.enum(["bounced_email", "missing_doc", "portal_locked", "awaiting_reply"]),
  summary: z.string().min(1),
  detectedAt: IsoDate,
});

const TaskSchema = z.object({
  id: z.string().min(1),
  parentId: z.string().min(1),
  title: z.string().min(1),
  dueDate: IsoDate.nullable(),
  status: z.enum(["todo", "in_progress", "done", "archived"]),
  dependsOn: z.array(z.string()).default([]),
  blocker: BlockerSchema.optional(),
});

// Keep historical schemas immutable once shipped
export const StoreV1Schema = z.object({
  schemaVersion: z.literal(1),
  tasks: z.array(TaskSchema.omit({ dependsOn: true })),
});

export const StoreV2Schema = z.object({
  schemaVersion: z.literal(2),
  tasks: z.array(TaskSchema),
});

export const AnyStoreSchema = z.discriminatedUnion("schemaVersion", [
  StoreV1Schema,
  StoreV2Schema,
]);

export type Store = z.infer<typeof StoreV2Schema>;
export const CURRENT_SCHEMA_VERSION = 2 as const;

const migrations: Record<number, (data: any) => unknown> = {
  1: (v1: z.infer<typeof StoreV1Schema>) => ({
    schemaVersion: 2,
    tasks: v1.tasks.map((t) => ({ ...t, dependsOn: [] })),
  }),
};

export function migrateToLatest(raw: unknown): { store: Store; migratedFrom?: number } {
  const parsed = AnyStoreSchema.safeParse(raw);
  if (!parsed.success) {
    throw new Error(`CORRUPT_STORE: ${parsed.error.issues[0]?.message ?? "Invalid JSON"}`);
  }
  let current: any = parsed.data;
  const startVersion = current.schemaVersion;
  while (current.schemaVersion < CURRENT_SCHEMA_VERSION) {
    current = AnyStoreSchema.parse(migrations[current.schemaVersion](current));
  }
  return {
    store: StoreV2Schema.parse(current),
    migratedFrom: startVersion < CURRENT_SCHEMA_VERSION ? startVersion : undefined,
  };
}
```

## 3. Windows-Safe Atomic Save Helper (`src/io/atomic-store.ts`)

```ts
import fs from "node:fs/promises";
import path from "node:path";
import { Store, StoreV2Schema } from "../schema/store.schema.js";

const RETRY_CODES = new Set(["EPERM", "EBUSY", "EACCES"]);
let writeChain = Promise.resolve();

async function renameWithRetry(src: string, dest: string, maxAttempts = 6): Promise<void> {
  for (let attempt = 1; attempt <= maxAttempts; attempt++) {
    try {
      await fs.rename(src, dest);
      return;
    } catch (err: any) {
      if (!RETRY_CODES.has(err?.code) || attempt === maxAttempts) throw err;
      await new Promise((r) => setTimeout(r, 25 * Math.pow(2, attempt - 1)));
    }
  }
}

export function saveStoreAtomic(targetPath: string, nextState: Store, afterSave?: (s: Store) => Promise<void>) {
  const valid = StoreV2Schema.parse(nextState); // Validate in memory BEFORE disk I/O
  writeChain = writeChain.then(async () => {
    const dir = path.dirname(targetPath);
    await fs.mkdir(dir, { recursive: true });
    const tmpPath = path.join(dir, `${path.basename(targetPath)}.${process.pid}.${Date.now()}.tmp`);
    const fh = await fs.open(tmpPath, "w");
    try {
      await fh.writeFile(JSON.stringify(valid, null, 2) + "\n", "utf8");
      await fh.sync(); // Flush to physical storage before rename
    } finally {
      await fh.close();
    }
    try {
      await renameWithRetry(tmpPath, targetPath);
    } catch (err) {
      await fs.unlink(tmpPath).catch(() => {});
      throw err;
    }
    if (afterSave) await afterSave(valid); // Keep derived views in lockstep
  });
  return writeChain;
}
```

## 4. Pure Derived `CORE_MEMORY.md` Generator (`src/core/render-memory.ts`)

```ts
import { Store } from "../schema/store.schema.js";
import { getActiveBlockers, getTopActions } from "./alerts.js";

export function renderMemoryMarkdown(store: Store, todayIso: string): string {
  const blockers = getActiveBlockers(store);
  const topActions = getTopActions(store, todayIso, 5);

  const lines: string[] = [
    "<!-- AUTO-GENERATED FROM canonical store — DO NOT EDIT MANUALLY. -->",
    `# Personal CRM Live Memory (As of ${todayIso})`,
    "",
    "## Critical Blockers",
    ...(blockers.length
      ? blockers.map((b) => `- **[${b.blocker!.kind}]** ${b.title}: ${b.blocker!.summary}`)
      : ["- None active."]),
    "",
    "## Top Priority Actions (Next 7 Days & Overdue)",
    ...(topActions.length
      ? topActions.map((a) => `- [${a.urgency}] ${a.title} (Due: ${a.effectiveDueDate ?? "TBD"})`)
      : ["- All urgent actions clear."]),
    "",
  ];
  return lines.join("\n");
}
```
