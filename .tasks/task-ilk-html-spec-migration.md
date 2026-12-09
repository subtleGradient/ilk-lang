---
id: task-ilk-html-spec-migration
level: low
status: stale
blocked_by: ["task-ilk-html-spec-schema", "task-ilk-html-spec-viewer"]
---

> Stale (2026-12-09): superseded by [the multi-file layout](task-ilk-multifile.md); the user chose several files with their own extensions over one HTML contract.

# Migrate ILK packages and command entry points to HTML specs

Convert the contracts in `proto/common.ilk/`, `proto/mayaz.ilk/`, and
`proto/dllm.ilk/`. Keep one authoritative spec per package. Update active
docs, generated source references, and tooling that discovers, hashes, or
emits specs, including the migration utility and packaged CLI as applicable.

Before replacing the text files, compare the parsed contracts and resolved
imports, including laws, evidence, budgets, and capability limits. Check
build inputs and ledger identity separately: if hashes change, record what
must be rechecked. Regenerate evidence with the checker where available;
never treat stale evidence as passing for a new identity.

Done when the ILK tests and `align` pass for all three packages, a focused
`check` runs through the HTML input on an available tier, and the converted
pages open via `file://` both offline in the checkout and online from a
standalone `.ilk` folder. Use a published viewer tag for the CDN fallback
in the migrated specs. Report evidence and tier coverage and any
remaining rechecks.
