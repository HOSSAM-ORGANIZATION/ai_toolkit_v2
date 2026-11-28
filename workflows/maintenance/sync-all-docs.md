# Maintenance: Sync All Living Documentation

> **Aliases:** `sync-docs`, `sync-all-docs`, `recover-docs`  
> **Purpose:** One-shot catch-up synchronization for all living documentation in the project when a phase, Maestro QA run, or session update was skipped or drifted out of sync.

---

## 1. When to Run

Use this workflow whenever:
- You finished one or more phases (or a Maestro QA run) and forgot to update `README.md`, `lib/features/<feature>/README.md`, or `ai_docs/memory.md`.
- Multiple files drifted out of sync and you want to bring the entire project's documentation back to a clean state.
- Before handing off a codebase or wrapping up a milestone (with or without a PR).

---

## 2. Automated CLI Execution (Zero-Token Sync)

Run the one-shot synchronizer from the project root:

```bash
# Via Toolkit CLI
toolkit sync-docs

# Or via Makefile
make sync-docs
```

*(Direct script execution: `python3 ai_toolkit/bin/sync/sync_all_docs.py --target .`)*

### What `sync-docs` Automatically Fixes
1. **Missing Feature READMEs:** Scans `lib/features/*/` and generates any missing `lib/features/<feature>/README.md` from [`templates/specs/feature-readme.template.md`](../../templates/specs/feature-readme.template.md) without overwriting existing ones.
2. **Plan Rotation:** Rotates any completed `[x] DONE` / `status: completed` phases in `ai_specs/features/*/plan.md` into `history.md` (keeping `plan.md` < 8KB).
3. **Living Memory & Root README:** Runs [`project_pulse.py`](../../bin/sync/project_pulse.py) to synchronize `ai_docs/memory.md` and the **Features Catalog & Status** table in root `README.md`.
4. **Index Audit:** Checks `ai_specs/INDEX.md` and `ai_docs/conventions.md` and reports any unindexed feature folders or missing docs.

---

## 3. AI Agent Enrichment Checklist (Optional Follow-Up)

If an AI agent is running this recovery workflow, after executing `toolkit sync-docs`:
1. **Enrich New Feature READMEs:** For any newly created `lib/features/<feature>/README.md`, fill in actual screen names, states matrix, and dependencies.
2. **Update `ai_docs/memory.md`:** Append any recent gotchas, layout fixes, or architectural decisions that were not yet recorded.
3. **Update `ai_docs/conventions.md`:** Verify any newly added shared widgets or design token wrappers are listed.
4. **Update `ai_specs/INDEX.md`:** Add links for any unindexed features reported by `sync-docs`.
