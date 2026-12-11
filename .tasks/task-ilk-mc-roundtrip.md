---
id: task-ilk-mc-roundtrip
level: low
status: done
blocked_by: ["task-ilk-mc-design", "task-lawdd-a64-semantics"]
---

# Lister and assembler: words ↔ listing, exactly

Implement both directions as [the listing design](../proto/notes/ilk-mc-listing-design.md)
specifies: `ilk list PKG [--col C] [--tier T]` writes listings from the
built object, and the reverse turns a listing back into words.

Done when the round trip is the identity on every non-AMX aarch64 cell and
on at least 1M random 32-bit words (unsupported words included). The
encoder agrees with the Lean decoder on every admitted encoding. Listing
and re-assembling a cell takes under 50 ms. Hand edits that break the
subset are rejected with file:line.

## Evidence (2026-12-09)

Status `done`: every done-criterion above is met on the evidence below. Two parts of the design that this task's
bullets do not require are split out as [task-ilk-mc-import](task-ilk-mc-import.md).

**Built** (all stdlib, Python 3.11+):
- [`ilk/mc/mclist.py`](../ilk/mc/mclist.py): the lister and the reader. The file-format convention is its docstring.
  `render_listing` / `read_listing` (text), `write_cell` / `read_file` / `words_of` (files; `words_of` is
  listing → words as a function), `carry` (notes and annotations follow their words through a regenerated listing),
  `ListingError` (`str()` is `file:line: message`). It is the table's interpreter: no per-instruction code.
- `ilk list PKG [--col C] [--tier T]` writes `<col>.ilk.a64.htm` beside each assembly cell of a tier that has an ISA
  table (today `aarch64`; the AMX tier is a feature tier and has none), from the library `ilk` builds
  (`a64cell.built_words`: the same ELF reader as `a64cell.py`, now also reading the `$x`/`$d` mapping symbols; one
  build for all cells). It keeps the notes and annotations already in a listing and refuses one the subset rejects.
- `ilk words LISTING [--kinds]` is the reverse as a CLI (also `python3 ilk/mc/mclist.py words|check`).
- [`ilk/mc/a64.toml`](../ilk/mc/a64.toml) (the viewer lane's file, merged first): new keys `arm`, `lean`, `where`, all
  documented in its header; `mkjs.py` and `ilk-mc.js` carry `where` (the viewer warns on a field outside it).
- Checks: [`ilk/mc/armcheck.py`](../ilk/mc/armcheck.py) (table vs Arm's XML), [`ilk/mc/leancheck.py`](../ilk/mc/leancheck.py)
  with [`ilk/lean/test/TableWords.lean`](../ilk/lean/test/TableWords.lean) (table vs Lean's decoder), tests in
  [`ilk/mc/test_mclist.py`](../ilk/mc/test_mclist.py) (40 tests) and `test_mc.py` now driven by `mclist` instead of the prototype.
  The `ilk.py` docstring lists `list` and `words`.

**Round trip (identity).**
- The eight non-AMX aarch64 cells (671 words, 72 data): words and code/data marks are identical after
  words → listing → words. The words came from a live `ilk list proto/mayaz.ilk` on gold and equal the fixture
  `proto/notes/ilk-mc-listing/cells.json`; the committed `bias.ilk.a64.htm` came back byte-for-byte (`unchanged`,
  with its 3 invariants, 7 notes and region), and a second `ilk list` changed nothing.
- 1,000,000 random 32-bit words on tosh (`ILK_MC_RANDOM=1000000 python3 ilk/mc/test_mclist.py`): identity, 29.9 s. A
  third are uniformly random, nearly half are drawn from inside the table's patterns, a tenth are one bit off a
  pattern, the rest are branch/`adr` words aimed at labels inside their cell; 10% are marked data. 288,274 came out as
  raw `.i`, 113,451 label lines. Plus every pattern's edge words (free bits all 0, all 1, each alone).

**Timings** (gold, Python 3.14, warm table): list + re-assemble 0.5 to 3.3 ms per cell (softmax, 165 words, is the
slowest: 3.3 ms). Cold process, import + table load + list + re-assemble of softmax: 16 ms (test asserts < 50 ms).
`python3 ilk/ilk.py words` on one listing is about 45 ms end to end (mostly interpreter and ilk.py import).
`ilk list proto/mayaz.ilk` (one niced gcc build, all 8 cells): 4.5 s on gold.

**Table vs Lean decoder (every shared encoding): agrees.** `leancheck.py`: all 34 Lean encodings join to a table entry
by Arm id. Static: 12 have an equal mask and value; the other 22 differ only by the restriction `a64_encodings.py`
records (extend/shift kind, `Q`, `size`, an `imm5` pattern, and for `ld1+`/`st1+` the immediate form `Rm = 31`).
Fields: `ilk/mc/leancheck.py --lean 300` on tosh sent 42,861 words (per entry, the table's patterns and Lean's masks:
free bits 0, all 1, random; each Lean fixed bit flipped; 20,000 random) through Lean's own `decode`: 15,539
decoded to all 33 constructors and every argument equalled the table's field (or its `[hi:lo]` slice, or a
constant). A planted wrong mapping fails it (checked). `unsupported` happened only where Lean's row did not match or
its `build` rejects a reserved form.

**Differences found, reconciled toward Arm's ids** (`armcheck.py` on tosh against `ISA_A64_xml_A_profile-2026-09`,
tarball sha256 `44cfb89c…`: 64 of 64 entries pass; the XML is downloaded, not committed):
1. `movz.w`, `movn.w`, `movk.w` ignored hw bit 1 (Arm's `MOVZ_32_movewide` fixes `hw = 0x`). Fixed in the table; the
   field `h` is now one bit, rendering unchanged.
2. `ld1`, `st1`, `ld1.p`, `st1.p` accepted any opcode, so `LD4` etc. would have read as `ld1`. Arm has one id per
   register count (`…R1_1v` to `R4_4v`, and an `R` and an `I` form after post-index). The new `where = "o=7,10,6,2"` key
   expresses this without per-instruction code; the entries stay one each.
3. Names: the prototype's op and entry names had no relation to Arm's ids. Each entry now carries `arm`. Where an
   id has aliases (`UBFM_64M_bitfield` also `LSL_`, `UBFIZ_`, `UBFX_`; `ORR_asimdsame_only` and `MOV_`;
   `CSINV` and `CINV`; `INS…IR_r` and `MOV_`; `MOVZ_64` and `MOV_`), the encoding's own id is used, never the alias's.
4. Field splits: Lean splits `imm5` of `INS` into the element index `imm5[4:3]`, the table keeps Arm's whole `imm5`
   (`lean = "insS: i[4:3] n d"` states the relation); Lean's `MOVZ_32`/`MOVZ_64` share one constructor with an `sf`
   flag, the table has two entries (`=0`/`=1`); `ld1+`'s Lean form `ld1Post4s` has no `Rm`, `size` or `Q`
   because Lean fixes them.
5. Not a difference but worth knowing: the table lists words that Arm's decode pseudocode calls UNDEFINED (reserved
   bitmask immediate, `imm3 > 4` in `add.e`, reserved arrangements, `shl` with `immh = 0`) as that encoding, since
   its diagram admits them; Lean answers `unsupported` for the first two. Round trips are exact either way.
Names that stay as the design fixed them (`add.i`, `ldp.dp`, …) are the listing's spelling, not Arm's mnemonic.

**Refusals.** `Refusals` in `test_mclist.py` (24 cases) edits the sample and checks the error is `file:line` of the
edit: unknown op, non-canonical trailing zero, `x6` spelling, field out of range, missing field, undefined,
unreferenced and duplicate labels, blank line, trailing space, indentation, other element, extra attribute,
unescaped `&`/`<`, other entities, bad region access, note/label order, fixed prologue, bad `.w`/`.f`/`.i`, `ld1`
with an opcode outside its ids, CRLF, missing end. `ilk words` prints `file:line: not the canonical form: …` and exits 1.

**Not done, and why** (all split into [task-ilk-mc-import](task-ilk-mc-import.md)):
- importing `//@` source comments into a listing (the design's DWARF binding): no source has one yet and the grammar
  is not written, so `ilk list` only carries what is already in a listing;
- listings for C cells of the `aarch64` tier (dllm's `qknorm.c` etc.): only assembly cells are listed.
- Not in this task by design: committing the other seven listings and the build gate (task-ilk-mc-track), the viewer
  tag, the LSP. I generated all eight to test and committed none but the existing `bias` sample.
- Hosts: `ilk list` needs an AArch64 Linux host (it reads the ELF; run on gold, niced and short: gcc on a handful of
  files). The Mach-O (cake) side has no mapping symbols and is the track task's. The reader/lister, tests and the 1M
  run need no native build and ran on tosh.

**Observed, not explained:** one run of `python3 ilk/test_ilk.py` on tosh (a busy host, load ~11) reported
`FAILED (failures=10)`; the next three runs, and gold, passed (`OK`, 71 tests). I did not capture the first log.
