---
id: task-ilk-mc-source-prove
level: low
status: done
blocked_by: []
---

# Prove a listing-only cell

`ilk/a64cell.py extract` builds the Lean words file from a `.s` cell's line table, and it refuses a listing-only
cell (no source lines). Take such a cell's words from its listing (`mclist.words_of`), checked equal to the built
words as the gate already does. Then `ilk prove` can run on a cell that has no `.s`. Split from
[task-ilk-mc-source](task-ilk-mc-source.md).

Done when a listing-only copy of `bias` (the `ilk/test_mcgate.py` fixture) gets the same Lean words file as the `.s`
build, apart from its source lines.

## Evidence (2026-12-11)

Status: **done** (the done-criterion below is met and tested; label of the proof run: `proved (draft law)`, not
recorded, because the fixture has no ledger).

- **One path for the words.** `a64cell.extract` takes the words from step 2 (the ELF symbol in ilk's own build) for a
  `.s` cell and a listing-only cell alike. For both, when a committed listing exists, its words (`mclist.read_file`)
  must equal the built words or the tool stops before writing (the gate's rule; a new cell goes `ilk list --accept`
  first). A listing-only cell skips steps 3-4 (`as` alone, DWARF): each word's file and line are the listing line that
  spells it (`mclist.Listing.lines`, new: the 1-based file line of each word). The `lines` comment says which source it
  came from. Nothing names mayaz or needs a `.s`: the package, column and tier come from the arguments, the listing
  from `mcgate.listing_path`. `--out DIR` writes the two files elsewhere (a copied package named like a real one).
- **Same Lean words file, apart from source lines** (`ListingOnly.test_lean_words_file`, gold, 11/11 tests OK): the
  listing-only fixture and `bias.s` give equal `words`, `sha256`, `symbol` and objdump file; the generated text differs
  only in the header's `source`, `files`, the `lines` comment and `lines` (listing lines 10, 11, ... instead of bias.s
  lines 6, 7, ...); every line points at a word line of the listing. The `.s` cell's text is unchanged by this edit
  (the test compares it with the committed file), so bias's proof record stands (`ilk status`: `proved (draft law)`).
- **`ilk prove` on a listing-only cell, cake:** `tools/ilk-remote cake -- bash -c 'ilk-python ilk/test_mcgate.py
  --make proto/build/fx && ilk-python ilk/ilk.py prove proto/build/fx/mayaz.ilk --col bias'`: listing gate passed
  (Mach-O build), `lean-ok bias/aarch64 9.50s laws: worked_example, law_aarch64`, `earns: proved (draft law)`. The
  fixture is named mayaz, so it reads the committed `MayazBiasAarch64.lean`; `labels.listing_drift` tied those words
  to the fixture's listing.
- **Found, not fixed:** the committed `MayazBiasAarch64.lean` header says `ilk cell hash at generation:
  cbb1be5b7e237b78`; today's hash is `3925bd42d11ed4cd` (hash rule 2), so `a64cell --check` on unmodified master
  already says DIFFERENT for that file. Only that comment line differs. Regenerating it changes the proof's `text`
  part and voids bias's record, so it is left for the next lane that re-proves bias (abi-gaps is changing it now). The
  test ignores that one header line.
- **Not covered:** `a64cell` runs only on Linux/ELF AArch64 (gold); a Mach-O reader for cake is not written. The
  listing path `labels.listing_drift` uses is `PKG/impl/<tier>/`, so a cell imported with `@uses` is not handled there.

From a new listing to a proof (dllm:gather):

    ilk list proto/dllm.ilk --col gather              # (a .s cell only) review; then --accept. A listing-only cell skips this
    GOLD_SLOT_ETA="~1 min" tools/gold-slot python3 ilk/a64cell.py proto/dllm.ilk gather aarch64
    git add ilk/lean/IlkLean/A64/Cell/DllmGatherAarch64.lean ilk/lean/test/DllmGatherAarch64.objdump.txt
    tools/ilk-remote cake -- ilk-python ilk/ilk.py prove proto/dllm.ilk --col gather
