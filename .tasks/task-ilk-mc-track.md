---
id: task-ilk-mc-track
level: low
status: done
blocked_by: ["task-ilk-mc-roundtrip"]
---

# Commit listings and refuse builds that drift from them

Commit listings for every non-AMX aarch64 cell, starting with `bias`. Make
`ilk check`, `ilk build` and `ilk prove` compare the built words with the
committed listing, and on a mismatch refuse with the listing diff. Provide an
explicit command that accepts a new listing (it regenerates the listing from
the build, and the change shows up in the git diff for review). Add a git
`diff` driver or attributes if that makes listing diffs clearer.

Done when an edit to `bias.s` that changes one instruction shows up as a
one-line listing diff, an edit that keeps the words identical (a comment, a
renamed label) changes nothing, and `ilk build` refuses an unaccepted drift.

## Evidence (2026-12-09)

Work ran on 2026-12-09 and 2026-12-10, on lane `lane/ilk-mc-track`. Design as built:
[the listing design, section 12](../proto/notes/ilk-mc-listing-design.md).

- **Listings committed** for all eight non-AMX aarch64 cells: mayaz `bias` (unchanged), `geglu`, `ln`, `rope`;
  common `softmax`, `colscale`, `expneg`, `gelu`. They were written by `ilk list PKG --accept` on gold (ELF) and hold
  671 words. A second `--accept` changed nothing.
- **Gate:** [`ilk/mcgate.py`](../ilk/mcgate.py). `check` and `build` gate right after compiling. `prove` gates before
  Lean (`prove.listing_gate`). Plain `ilk list PKG` is the gate by hand; `--accept` is the explicit accept.
- **One instruction, one line.** On cake (Mach-O), with `lsl x6, x5, #3` changed to `#4` in `bias.s`,
  `ilk check proto/mayaz.ilk --col bias` exits 1 with:
  `-ubfm g f 61 60` / `+ubfm g f 60 59` (one `-`/`+` pair in a 5-line hunk). The same diff appears on gold (ELF), in
  `Gate.test_one_instruction_is_one_line`.
- **No change for word-identical edits.** A comment edit plus renaming local label `5:` to `9:` (and its `5b`) gives no
  drift (`Gate.test_comment_and_label_rename_change_nothing`, gold and cake). The cell hash is unchanged too
  (`ListingOnly.test_comment_keeps_hash`).
- **`ilk build` refuses.** It now compiles first and lists the drift among its refusals. On cake with the same edit:
  "refusing to publish: 1 cell(s) whose built words are not the committed listing's (diff above)…". The test
  `Gate.test_build_refuses` runs the real `cmd_build` (CPU only, every column bound) and checks the diff and that
  no `bin/` was written. `Gate.test_prove_refuses` checks prove's gate. These pass on gold and cake;
  `ilk/test_mcgate.py` is 10/10 on both. On tosh (x86-64) 5 are skipped, because the AArch64 tier is not built there.
- **ELF vs Mach-O: identical, for every cell.** On cake, all 8 cells' Mach-O words equal the ELF-made listings
  word for word. After them come only `nop` fill words up to the next 64-byte cell: bias 1, ln 6, expneg 10,
  softmax 11, colscale 12, gelu 13, rope 13, geglu 15. `ilk list` (compare) prints "8 listing(s) hold exactly the
  built words" on gold and on cake, for mayaz, and "4 …" for common. So no `.macos.` listing is needed. Mach-O is
  compared on words only, because it has no `$x`/`$d` marks.
- **Hash rule 2 (a trusted-identity change).** A listed assembly cell's cell hash covers its listing's words and
  kinds, plus `_abi.inc`, instead of its source text (in [`ilk/ilk.py`](../ilk/ilk.py) `cell_hash`). Every listed cell's
  earlier records went stale. Rechecked on cake (`ilk check --col` for the 8 cells): mayaz bias, geglu, ln, rope
  and common softmax, colscale, expneg, gelu on `darwin-arm64` pass at their new hashes, merged into
  `proto/ledger.json`. **Lost:** the darwin `bounded` record of `mayaz:bias/aarch64` (513M cases) is under the old
  hash `ade5b4c46ffb9b9e`, so bias/aarch64 is now `sampled` there until `bounded` is re-run (or re-recorded after
  confirming the artifact covers the same words). The `linux-aarch64` records of listed cells were not rechecked:
  gold only, and gold is not for heavy work.
- **Bug found and fixed:** run from the nix store (cake), ilk computed the prologue's viewer path from the tool, and
  every listing was refused. It is now relative to the listing's own checkout (`mclist.viewer_root`).
- **Git:** `.gitattributes` gives listings `diff=ilk-mc`. With the `xfuncname` in the design (section 12), a hunk
  header names the nearest label (checked: `@@ -48,3 +48,3 @@ L3:`). Without it, git gives the plain diff.
- **`<ilk-gen>`:** `mclist` skips the wrapper lines, and `hello.ilk.a64.htm` reads (9 words). The `demo/` listing
  still stops at `svc`, which is in the prototype's table only, as the hello note says.
- **Tests elsewhere:** `ilk/mc/test_mclist.py` OK (tosh). `ilk/test_ilk.py`: on cake the branch fails only
  `Sharing.test_override_and_identity`, which base `c2cf595` fails too, along with load-dependent `test_ratify.FullRun`
  failures. On tosh (load ~22) it reported 10 failures, which I did not break down. See the queued task on
  test_ilk failures under load.
