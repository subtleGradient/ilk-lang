---
id: task-ilk-mc-source
level: low
status: done
blocked_by: ["task-ilk-mc-roundtrip"]
---

# Build a cell straight from its listing

Let a listing *be* a cell's implementation: `impl/<tier>/<col>.ilk.a64.htm`
with no `.s` or `.c` beside it. `ilk` assembles the listing into words and
links them like any other cell. The simplest route is probably a generated
`.s` of `.inst` words between the `CELL`/`ENDCELL` macros, since branches
and `adr` stay inside the cell. If it has another `.s` or `.c` source too,
the existing drift gate applies. The cell hash covers the listing's words
(and the build identity), exactly as for a `.s` cell. Pick the convention,
write it into the ilk.py docstring and [the listing
design](../proto/notes/ilk-mc-listing-design.md), and make `ilk align`
accept a listing-only cell.

Done when a listing-only copy of `bias` (its `.s` moved aside in a test
fixture) builds and passes `ilk check --col bias` on cake with the same
words and the same ledger cell hash as the `.s` build, and a listing using
an encoding outside the table is refused with file:line.

## Evidence (2026-12-09)

Work ran on 2026-12-09 and 2026-12-10, together with [task-ilk-mc-track](task-ilk-mc-track.md).

- **Convention** (in the ilk.py docstring and [the listing design, section 12](../proto/notes/ilk-mc-listing-design.md)).
  `impl/<tier>/<col>.ilk.<isa>.htm` with no `<col>.s`/`.c` is the cell (`Impl.listing`). `discover` reads it at once,
  and `write_build` generates `gen/listing/<col>.<tier>.s`: `.include "_abi.inc"`, `CELL`, one `.inst` per code word,
  one `.long` per data word, `ENDCELL`. So the symbol, the alignment and the `$x`/`$d` marks match a `.s` cell's.
  `ilk align` accepts it. `ilk list --accept` skips it; the gate still applies.
- **Same hash.** Both a `.s` cell with a listing and a listing-only cell hash the listing's words and kinds plus
  `_abi.inc` (hash rule 2; the cost is in the track task's Evidence). Fixture: `python3 ilk/test_mcgate.py --make
  DIR` copies mayaz and common, removes `bias.s` and re-renders the listings' path-dependent prologues.
  On cake, `ilk check proto/build/fx/mayaz.ilk --col bias` (listing-only) gives `mayaz:bias/aarch64@darwin-arm64`
  **pass, hash `ee1a314d7a73f1d1`**. `ilk check proto/mayaz.ilk --col bias` (the `.s`) gives **pass,
  `ee1a314d7a73f1d1`**. Label: `sampled` (6 cases).
- **Same words.** `ListingOnly.test_builds_the_same_words` builds both packages and compares bias's words and kinds.
  ELF on gold: equal. Mach-O on cake: equal, plus one `nop` of fill. The gate passes for both.
- **Refused with file:line.** A listing line `svc 0` (no table entry) makes `ilk align` report
  `…/bias.ilk.a64.htm:<line>: no admitted encoding spells \`svc\`` (`ListingOnly.test_outside_table_refused_with_file_line`).
- **Not done:** a listing-only cell has no source line table, so `a64cell.extract` (the Lean words file) refuses it.
  `prove` for such a cell needs the extractor to take its words from the listing instead. That is left to whoever
  proves a listing-only cell first: [task-ilk-mc-source-prove](task-ilk-mc-source-prove.md).
