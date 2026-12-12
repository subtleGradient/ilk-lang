---
id: task-flight-wasm-listings
level: low
status: done
blocked_by: []
---

# Machine-code listings for WebAssembly

A third ISA for listings: `.ilk.wasm.htm`, spelled in the standard text format (WAT) as the official tools print it, round-tripping exactly to the
binary module, with `ilk fmt`, teaching errors and the viewer, as for AArch64. WebAssembly is structured (no free jumps), so say what a "word" is
and how labels and blocks map. Check against `wasm-tools` or WABT, and run a hello module in Node and in a headless browser on tosh.

Find out what exists for proving WebAssembly (WasmCert in Isabelle and Coq, the spec's own reference interpreter, anything in Lean) and recommend how a
Lean model for the instructions we use should be built and checked, in the way the AArch64 one was checked against hardware.

Done when the round trip holds on every module the tools produce for the hello program and on a million random valid instruction sequences, and the
recommendation is written.

## Evidence

**2026-12-11. Status: done.** Every done-criterion is met. The limits below are what was not reached. Lane `lane/flight-wasm-listings`, started
2026-12-11 21:40 (−05:00), finished 22:31. Generated tokens are not recorded: the worker had no counter. Heavy runs went to tosh; gold ran
only edits, git and the stdlib unit tests (about a second each).

**What exists**

- [`ilk/mc/wasm.py`](../ilk/mc/wasm.py): the WebAssembly half of the listings. It decodes and canonically encodes modules, renders the text,
  and reads WAT leniently with teaching errors. Its docstring is the convention. [`ilk/mc/wasm.toml`](../ilk/mc/wasm.toml) is the table: 201 rows
  (MVP, sign extension, saturating truncation, bulk memory, reference types and the table instructions), plus the names from before 2019 that it names
  and refuses. [`mclist.py`](../ilk/mc/mclist.py) takes the ISA from the extension (`isa_of`). `ilk fmt`, `ilk fmt --from MODULE.wasm`,
  `ilk words [--kinds] [-o OUT.wasm]` and `mclist.py check` work on `.ilk.wasm.htm`. Arm's code paths are unchanged.
- The viewer [`ilk-mc.js`](../ilk/mc/ilk-mc.js) reads WebAssembly listings from the same generated table copy ([`mkjs.py`](../ilk/mc/mkjs.py) now
  copies `wasm.toml` too). It colours by class, links `$L` branches to their blocks, and shows each instruction's bytes on hover and in the gutter.
- [`proto/hello.ilk/demo/hello.wasi.ilk.wasm.htm`](../proto/hello.ilk/demo/hello.wasi.ilk.wasm.htm), written by hand in lenient WAT and turned canonical by
  `ilk fmt`, and [`bin/wasm32-wasi/hello.wasm`](../proto/hello.ilk/bin/wasm32-wasi/hello.wasm) (168 bytes), written by `ilk words -o`.
- [`tools/wasm-toolchain`](../tools/wasm-toolchain) installs pinned releases user-locally on tosh under `~/.local/opt/ilk-wasm`, each sha256-checked:
  wasm-tools 1.264.0 (`cd8f0476…fd4a1`), WABT 1.0.42 (`84895407…ab131`), Binaryen 134 (`1d36402f…f6dd`), wasi-sdk 35.0 / clang 23.1.6 (`92848e3c…d72`),
  SpiderMonkey `js` 162.0 (`54b20bfc…df66`). Node 26.13.0, Chromium 158.0.8127.107 and WebKitGTK 2.54.3's `jsc` are tosh's own.
- Tests: [`test_wasm.py`](../ilk/mc/test_wasm.py) (unit tests and the random round trip; `WASM_SEQS`, `WASM_JOBS`), `test_mc.py WasmViewer`
  (JS against Python), and [`wasmcheck.py`](../ilk/mc/wasmcheck.py) (tools and engines, on tosh).
- Notes: [the listing design, §15](../proto/notes/ilk-mc-listing-design.md#15-webassembly-task-flight-wasm-listings-2026-12-11) (decisions and
  reasons), [AUTHORING-wasm.md](../ilk/mc/AUTHORING-wasm.md) (one page for authors), [the proof research and plan](../proto/notes/ilk-wasm-proof.md),
  and the run logs in [proto/notes/ilk-mc-wasm/](../proto/notes/ilk-mc-wasm/).

**Format decisions** (reasons in §15): a listing is a whole module, in WAT as `wasm-tools print` prints it, without its comments, with `$L<n>` for
branch targets, decimal floats, and HTML-safe `\hh` strings split one piece per line. A "word" becomes a unit: a line that owns bytes. Non-canonical
bytes in a unit (padded LEB128s, split local runs, data in memory 0 written out) stay exact as `(@bytes "…")` at the line's end. Non-canonical
framing is refused. An unneeded data count section is `(@datacount)`. A body the table can't finish ends in `(@raw "…")`.

**Results** (tosh, 2026-12-11)

- **Every module the tools make for the hello program round-trips exactly: 25 of 25** (from the listing itself, wasm-tools, WABT, Binaryen at every level, clang at every
  level with `-g`, `--strip-all`, `--emit-relocs`, `-flto` and `-nostdlib`; 168 to 242,616 bytes; all valid). The object file from `clang -c` is refused
  for its padded section sizes, as designed. [Log](../proto/notes/ilk-mc-wasm/wasmcheck-2026-12-11.log).
- **A million random instruction sequences round-trip: 1,000,000 sequences, 6,065,146 instructions, 0 failures**, in 6 min 14 s on 4 workers
  ([log](../proto/notes/ilk-mc-wasm/million-2026-12-11.log)). Sequences draw every row with random immediates, nested blocks, branches to every
  depth and past it, and about 5% non-canonical encodings. "Valid" means every instruction decodes and the blocks nest. The sequences are not type-checked.
- **Tool agreement: 0 disagreements.** That covers all 201 rows and 5,000 random modules, both ways against wasm-tools (text to bytes, and bytes to
  `print` with its comments dropped), and text to bytes against WABT. Set aside, with the reason printed: WABT ignores custom section places
  (2,437 of 5,201 module comparisons skip WABT). WABT's own encoding choices (241 modules) are counted as agreeing once shown to be only that. And
  wasm-tools' `print` can't place a custom section after the data count section (71 modules not compared in print). Getting there fixed
  five real disagreements in the listing (data in memory 0, `table.init` and `table.copy` with table 0, an empty function on one line, `call_indirect` without params, the
  place after the data count section) and one in the checker (`;;` inside a string).
- **The hello runs** and prints its greeting in Node 26 (V8, `node:wasi`), headless Chromium 158, SpiderMonkey 162 and JavaScriptCore.
- **The viewer**: its bytes agree with `wasm.py` on 14,918 lines (`test_mc.py`). In headless Chromium on tosh it enhanced the hello (25 rows, no error
  rows, bytes in the gutter), and a branch example linked `br_if $L1` to its block.
- `ilk checks` printed the same on master and on this tree, before and after the `ilk.py` edits (usage text and two dispatch lines), so no check version moved.
  No AArch64 listing changed.

**Not done, or limited**

- Gate, hash and build for WebAssembly cells are proposed (§15.2) but not wired: no package has a WebAssembly tier yet. That is task-flight-wasm.
- Names: the `name` section stays an opaque custom section, so `ilk fmt` turns an author's `$names` into indices and keeps no name.
  `<ilk-gen>` is refused in WebAssembly listings. No lint yet.
- Teaching errors were tried by hand on 16 common slips. No weak-model run was made, as the syntax lab did for Arm.
- **Pre-existing on master, not this lane's**: `proto/tick.ilk/bench/out/tick-final.linux.ilk.a64.htm` has a prologue path from another worktree,
  so `test_mclist.py` (canonical listings) and `test_mc.py` (JS viewer) fail on master and here. That listing belongs to the tick lane, so it was left alone.

**Proof recommendation** ([note](../proto/notes/ilk-wasm-proof.md)): a small hand-written Lean model `IlkLean/Wasm/` (decode, state, a small-step `step` with
labels) for about 110 integer, memory and control rows. Check it like A64, with engines in place of hardware. Step 1 is decoder parity with `wasm.py`.
Step 2 runs the spec's own core tests through the model (`wasm-tools json-from-wast`). Step 3 runs an edge set plus 100,000 random states per instruction,
compared across V8, SpiderMonkey, JavaScriptCore and Wasmtime with NaNs matched as sets. Step 4 is mutants. Then the SpecTec-generated Lean
(active, unmerged: `lean-backend-pr`) becomes the ratification anchor once upstream. Cost: 5–6½ agent-days to `cross-checked`, and 2–3 more for
floats. WasmCert-Rocq's extracted interpreter is an optional fifth oracle.
