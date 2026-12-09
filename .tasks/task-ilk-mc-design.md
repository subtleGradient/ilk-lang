---
id: task-ilk-mc-design
level: low
status: done
blocked_by: []
---

# Design the machine-code listing format

Read [task-ilk-mc](task-ilk-mc.md) (the user's intent) and
[the multi-file design](../proto/notes/ilk-multifile-design.md). Write
[`proto/notes/ilk-mc-listing-design.md`](../proto/notes/ilk-mc-listing-design.md) and a hand-made sample listing of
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

## Evidence (2026-12-09)

- **Note:** [the listing design](../proto/notes/ilk-mc-listing-design.md). Its §1 table holds every decision with a
  one-line reason. The open-questions list became decisions, per AGENTS.md "decide it yourself". The only step left
  for the user is pushing the viewer's CDN release tag.
- **Extension:** `<col>.ilk.<isa>.htm`, beside the cell. The sample is
  [bias.ilk.a64.htm](../proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm). C99 cells get one listing per ISA, and a
  `<col>.<os>.ilk.<isa>.htm` only where a toolchain makes different words. `ilk/ilk.py` now treats `.htm` as a doc
  (`DOC_EXT`). Without that, the listing fails `align` with "no column bias.ilk.a64". `align` passes on
  `proto/mayaz.ilk` and `proto/common.ilk`.
- **Sample:** 79 words. Words → listing → words is the identity, and parsing takes 2 ms in plain Python. Its notes
  and the multi-file note's four footprint annotations (`pad`, `copy`, `row`, `col`) bind to the intended words. It
  renders as static HTML in headless Chromium on tosh with the network unreachable: the missing local script fell
  back to the CDN, which also failed, and the text stayed readable.
- **Words:** each of the 8 cells assembled alone (`gcc -c -O2 -Wa,-I<tier dirs>`) is byte-identical to its copy in
  the published `libmayaz.so`/`libdllm.so`. None has relocations. `$x`/`$d` mapping symbols mark 599 code words and
  72 data words.
- **Prototype:** [ilk-mc-listing/](../proto/notes/ilk-mc-listing/README.md) has a 64-encoding table whose entries
  are checked disjoint, with every bit covered. Its decoder agrees with `objdump` (mnemonic family and registers) on
  all 599 code words. All 8 cells round-trip, and so do 3 × 20,000 random words; the random run found two spelling
  bugs, both fixed.
- **Tokens:** measured on tosh (o200k_base, cl100k_base, Qwen3, DeepSeek-V3), and reproduced after the last change.
  On o200k, for the 8 cells:

  | rendering | o200k tokens | change |
  |---|--:|--:|
  | `objdump -d` | 18130 | — |
  | assembler syntax with labels | 10050 | −45% |
  | encoding names, `x6` registers | 7234 | −60% |
  | emoji opcodes | 7204 | −60% |
  | **chosen: one-letter registers** | 5725 | −68% |
  | chosen, as the whole `.htm` file | 7465 | −59% |
  | one element per line | 11632 | −36% |

  Inserting one instruction changes 69 lines (bias) and 109 lines (expneg) of `objdump -d` output, and 1 line of
  the listing. Emoji and Unicode opcodes save nothing: −9% to +7% depending on the tokenizer.
- **Multi-file note amended:** in §2, §3, §4, §5 and §6, annotations now live in the listing and bind to the next
  word, and source `//@` comments import into the listing through DWARF.
- **Not verified:** Firefox and Safari rendering (the viewer task covers them), and Mach-O words on cake. The claim
  that they are the same rests on one source with no relocations, not on a run. No Lean decoder exists yet to
  diff-test against (lawdd-a64 is unmerged).

