---
id: task-ilk-html-spec-lsp
level: low
status: stale
blocked_by: ["task-ilk-html-spec-schema"]
---

> Stale (2026-12-09): superseded by [the multi-file layout](task-ilk-multifile.md); the user chose several files with their own extensions over one HTML contract.

# Add an ILK language server for contract navigation

Reuse the CLI's HTML parser and package resolution so editor navigation
agrees with `ilk align`. Preserve source ranges and resolve against the
editor's unsaved buffer. Scope the first pass to:

- Jump from an imported column or refinement to its defining column.
- List and open every implementation of a column across its local and
  shared tiers, using the CLI's tier discovery.
- Show column metadata in hover: signature, owning package, evidence,
  budget, and capability limits where present.

Done when a documented editor setup can start the server on the repo, jump
from a shared-column reference to its definition, open implementations in
multiple tiers, and show metadata that updates after an unsaved edit. Cover
these flows with LSP request tests.
