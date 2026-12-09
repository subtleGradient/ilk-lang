---
id: task-ilk-multifile-design
level: low
status: done
blocked_by: []
---

# Design the multi-file package layout

Write [`proto/notes/ilk-multifile-design.md`](../proto/notes/ilk-multifile-design.md), a proposal of about one to two
pages, starting from [ilk/ilk.py's docstring](../ilk/ilk.py), the
[sharing design](../proto/notes/ilk-sharing-design.md) and the stale
[HTML spec task](task-ilk-html-spec.md) (its reading and viewer goals are
inputs). Decide:

- Which file holds each of today's tiers: signature, `\in`, `\law` (NumPy
  reference), `\ev`, `\bud`, `\cap`, `@uses`/refinements, ratification and
  package headers. Also decide whether files are per package or per column,
  and the extension for each kind (for example `*.sig.ilk`, `*.ev.ilk`,
  `*.ilk.lean`). Prefer existing, editor-friendly syntaxes (TOML, Markdown,
  Lean) over new ones.
- Where formal laws and proofs live, following Bend's convention: a
  human-owned laws file and AI-owned proof files. Proofs are about a tier's
  bytes, so consider placing them beside the cell, for example
  `impl/aarch64/bias.ilk.lean` next to `bias.s`. Say how `ilk align` treats
  them.
- The comment-annotation syntax for C and assembly cells (user,
  2026-12-09): standardised comments such as `//@ inv ...` or
  `/*@ ... @*/`, in the spirit of JSDoc types in JS, that add metadata
  without changing the language or adding a compile step. Define the
  grammar (as small as `bias` needs), what may appear there (invariants,
  regions, cut points; never laws), how each annotation binds to an
  instruction address (labels, or the DWARF line table from `-g`), and
  whether annotations count toward the cell hash.
- How a cell's hash and the ledger key are computed from the new files, so
  that unrelated edits don't invalidate evidence.
- The migration path: a converter, a period where both layouts work (or
  none), and how imported (`@uses`) columns resolve.

Optimise for the first proven cell (`mayaz:bias/aarch64`), but don't make
the layout specific to it. Done when the note exists and the first formal
law and proof files have a decided home that
[task-lawdd-bias-law](task-lawdd-bias-law.md) can use, even if the rest of
the migration waits.

## Evidence (2026-12-09)

- Wrote [the design note](../proto/notes/ilk-multifile-design.md) (UNRATIFIED). Inputs read: the `ilk.py` docstring
  and `parse`/`cell_hash`/`unit_hash`/`closure`; the sharing design; the stale HTML tasks; the lawdd task tree; Bend's
  LAWS/PROOF README; every `proto/*.ilk/spec.ilk`; `impl/aarch64/bias.s` and `_abi.inc`.
- Layout: `package.ilk.toml` (header, `[uses]`, `[sig]`), plus per-package `intent|law|ev|bud|cap.ilk.md`, with
  `## <col>` sections and one fence per section that holds the old tier text byte for byte. Cell hashes are therefore
  unchanged by conversion. Unit hashes get a one-time re-key (`unit 3`).
- Decided homes: the formal law goes in `proto/mayaz.ilk/laws/bias.ilk.lean` (human) and the proof in
  `proto/mayaz.ilk/impl/aarch64/bias.ilk.lean` (AI). `ilk prove` assembles them, because `.ilk.lean` files have no
  imports. Proof ledger key: `<pkg>:<col>/<tier>@words-<16hex>`.
- Annotations: runs of `//@` lines or `/*@ … @*/` blocks. They have only two keywords, `inv NAME: TERM` (a cut point)
  and `region NAME: lo .. hi r|w|rw`. They bind through the DWARF line table of a `-g` reassembly, which is checked to
  have the same `.text` words. They are stripped from the cell hash and included in the proof identity.
- Writing the `bias.s` example showed that the cell's do-while loops write outside the frame and into row 0 when
  `Lq = 0`, so `Lq ≥ 4` is an implicit precondition. `\cap` also still says `pre (t8103)`. Both are flagged in the
  note for [task-lawdd-bias-law](task-lawdd-bias-law.md).
- The note's migration step 0 needs a change outside it: the `spec.ilk` reader must skip `laws/` and
  `impl/*/*.ilk.lean`. Today `align` would reject `bias.ilk.lean`.
- `tools/markdown-links` ran on the note and changed nothing. Every relative link resolves. No code changed, so no
  `align` or `check` was run.
