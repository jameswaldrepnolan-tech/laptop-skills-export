# Repo Cortex — Verified Learnings

## Verified Learnings

### 2026-11-29 — `[VERIFIED]` Match globs with Path.match and fnmatch for nested paths
- **Pattern / Failure Mode**: Standard `fnmatch("src/auth/a/b.ts", "src/auth/**")` works, but `*.ts` or `**/auth/**` can behave inconsistently if leading `./` isn't normalized.
- **Rule / Correction**: Normalize all repo-relative paths (`lstrip("./")`, POSIX slashes) before matching against globs in `cortex_cli.py recall` and `drift`.
- **Evidence**: Verified in unit tests across root and nested directory globs.

## Active Hypotheses

*(None yet.)*
