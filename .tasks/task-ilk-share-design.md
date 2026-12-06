---
id: task-ilk-share-design
level: low
status: in-progress
blocked_by: ["task-ilk-share-inventory"]
---

# Decide how .ilk packages share columns and tier code

Choose a mechanism and write it down in [`proto/notes/ilk-sharing-design.md`](../proto/notes/ilk-sharing-design.md).
Then propose the `ilk.py` docstring text for it. Compare at least:

- **a shared package** (for example a `base.ilk` beside the others) whose
  columns a consumer imports by name in `spec.ilk`. The import could be an
  `@uses` header or a column-level reference. The consumer can tighten the
  imported column's `\bud`, `\ev`, or `\cap`, but cannot loosen it.
- **vendoring with a pin**: the consumer keeps a copy, and `align` fails
  when the copy's hash drifts from the source.
- **parametrized columns**: sizes such as `ln`'s 256 become signature
  arguments, so one column serves both packages without import machinery.

These can be combined. The design must answer:

- **Evidence identity.** Does a shared cell's PASS carry over to every
  consumer, or does each consumer re-check it under its own `\ev`? How do
  the hashes and `ledger.json` records name the package that earned a
  result?
- **Tier fallback across packages.** A consumer tier without a file falls
  back to the shared package's tier, then to c99. What happens when the
  consumer has a CPU or device tier the shared package lacks?
- **Device runtimes.** Can one `_runtime` per backend serve every package,
  with each package keeping its own kernels and handle?
- **Symbol names.** How do two packages load in one process without
  `ilk_<col>` collisions?
- **Package-owned hooks.** The law helpers, the weights resolver, the
  golden harness, the model handle's open and close, and the library and
  runner names. Where does each live, and how does `ilk.py` find it with
  no registry, keeping ILK's rule that names and extensions are the
  configuration?
- **Repository layout.** Build on `task-ilk-repo-layout-and-nix`: the tool
  is already in `ilk/` and packaged by `flake.nix`. Decide where shared
  packages and each package's `ref/`, `golden/`, and bindings live, so that
  one package's files never resolve for another.

The `spec.ilk` format is the intent holder's contract. Put the proposal on
that day's needs-attention checklist for this task and wait for a yes
before `task-ilk-package-hooks` starts.

Done when the design note is committed and the user has approved it, with
any changes they asked for applied.

## Progress (2026-12-06)

The design is in [`proto/notes/ilk-sharing-design.md`](../proto/notes/ilk-sharing-design.md): a shared package `proto/common.ilk`, `@uses` imports with
tighten-only blocks, parametrized columns, no vendoring, `NAME.ilk/hooks.py`, package-qualified ledger keys,
and `-Bsymbolic`. The ilk.py docstring text it proposes is at the end of the note.

Proceeding provisionally overnight at the user's instruction (2026-12-06); awaiting ratification. The approval
item is on [`blocked-by-user/needs-attention-2026-12-06.md`](blocked-by-user/needs-attention-2026-12-06.md). This stays `in-progress` until the user says yes. The
`task-needs-attention-2026-12-06` blocker is not added to `blocked_by`, so the provisional work downstream is not
hidden.
