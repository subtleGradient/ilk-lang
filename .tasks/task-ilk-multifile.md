---
id: task-ilk-multifile
level: medium
status: pending
blocked_by: ["task-ilk-multifile-design", "task-ilk-multifile-migration"]
---

# Replace `spec.ilk` with one file per kind, named by extension

The user (2026-12-09) wants to move away from `spec.ilk`'s single-file,
eight-character-marker syntax toward several files, each with its own
specific extension. Lean files in the ILK subset use `.ilk.lean`. This
supersedes the single-file [HTML contract](task-ilk-html-spec.md) direction;
those tasks are marked stale.

Done when every package under `proto/` uses the new layout, `ilk` reads only
it, and the existing semantics (sharing via `@uses`, signature-less
refinements, cell hashing, ledger keys) survive.
