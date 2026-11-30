# Workflow: Diagnose, Humanize & Audit Any Text

Use this workflow when analyzing why a draft triggers AI detectors or human suspicion, or when performing a deep evidence-backed humanization pass.

## Steps

1. **Run Deterministic Baseline Audit**:
   ```bash
   python3 ~/.gemini/skills/human-writer/scripts/humanize_audit.py <draft_file> \
     --mode <essay|academic|general> \
     --profile ~/.gemini/skills/human-writer/profiles/user-voice-metrics.json
   ```
2. **Load Only Relevant Reference Module(s)** from `INDEX.md`:
   - Automated detector / false-positive question → `references/automated-detectors-and-metrics.md`
   - Editorial / professor / linguistic tells → `references/human-and-editorial-detection.md`
   - College / scholarship essay → `references/admissions-and-scholarship-detection.md`
   - Voice mismatch / register shift → `references/stylometry-and-voice-matching.md`
3. **Execute Top-Down Rewrite** (`references/humanization-mechanics-and-anti-patterns.md`):
   - Substance & verified micro-details → Structure & arc → Syntax & burstiness → Voice & lexicon.
   - **Never** invent personal facts; ask concise verification questions if needed.
   - **Never** use zero-width characters, homoglyphs, deliberate typos, or synonym-spinning.
4. **Re-Run Deterministic Audit & Verify**:
   - Confirm score ≥ 85 (`PASS`), 0 `CRITICAL`/`HIGH` flags, burstiness CV ≥ 0.35 (for narrative/general) or aligned to voice profile, and 0 Tier-1 AI words.
