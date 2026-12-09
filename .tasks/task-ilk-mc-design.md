---
id: task-ilk-mc-design
level: low
status: pending
blocked_by: []
---

# Design the machine-code listing format

Read [task-ilk-mc](task-ilk-mc.md) (the user's intent) and
[the multi-file design](../proto/notes/ilk-multifile-design.md). Write
`proto/notes/ilk-mc-listing-design.md` and a hand-made sample listing of
`ilk_bias__aarch64` (from `objdump -d` of the object `ilk` builds) in the
proposed format.

Decide:
- **File name and extension.** The last extension is the format (`.html` or
  `.htm`, so browsers open it) and the one before names the subset. It must
  not be confused with `.ilk.lean`. Give a recommendation and one or two
  alternatives. Also decide where listings live (beside the cell in
  `impl/<tier>/`?) and how a C99 cell compiled for several ISAs names its
  listings.
- **The HTML subset.** List the allowed elements and attributes and the
  custom elements (for example a cell, an instruction, a label, data, a
  note, an annotation). Decide what the CLI parses and what it ignores or
  rejects, how escaping works, the one module script the viewer loads (local
  relative path first, then a CDN pinned to a release tag; reuse the goals
  of the stale [HTML viewer task](task-ilk-html-spec-viewer.md)), and that
  the file stays readable as static HTML offline.
- **The glyph language.** Map each encoding's fields to a compact rendering
  that is injective (one word, one rendering). Measure the token counts of at
  least three candidate renderings of all eight non-AMX aarch64 cells with
  real tokenizers, for example tiktoken `o200k_base` and any other
  open tokenizer you can run locally. Don't send repo content to external
  APIs. Compare against plain `objdump` text, choose by the numbers plus
  diff readability, and report the table.
- **Stable diffs.** One instruction per line. Branch targets as
  position-independent local labels, so inserting an instruction changes
  one line, not every address. In-cell constant tables (`adr` targets) and
  alignment padding as data lines. The word's offset and raw hex as
  optional, hideable attributes, or left out if they are derivable.
- **Comments and annotations.** Notes, and the proof annotations (`inv`,
  `region`) from the multi-file design. Recommend whether annotations live
  in the listing, which survives regenerating the source, in the `.s`/`.c`
  comments, or both, with the listing winning. Then amend the multi-file
  note's annotation section to match.
- **Gate and identity.** The built words must equal the listing's words,
  and a drift is shown as a listing diff. Decide whether listing comments
  are left out of the cell hash, and whether cells may later be linked
  straight from listings with no compiler.
- **Who implements encode/decode, and how they stay one-to-one.** The Lean
  AArch64 decoder (lane `lawdd-a64`, under `ilk/lean/IlkLean/A64/`) is the
  trusted one. Options include a Python mirror differentially tested against
  it, a compiled Lean executable, or a shared encoding table. Weigh this
  against "nearly instant" and the [Lean subset](../ilk/lean/SUBSET.md).

Done when the note, the sample `bias` listing (which must open in a browser
as static HTML) and the token table are committed, and the multi-file note
is amended.
