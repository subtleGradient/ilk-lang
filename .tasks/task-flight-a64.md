---
id: task-flight-a64
level: low
status: pending
blocked_by: ["task-flight-laws"]
---

# The Flight encoder in AArch64 machine code, as fast as it can go

Listings only, as `tick` was. Cells with `ilk check`, bounded runs and blind mutants; `conform` byte-exact; speed against React's encoder (Node) on renegade
and cake, measured in bytes and values per second and memory, on realistic trees and on adversarial ones (deep, wide, long strings full of
escapes, many numbers). Use NEON where it pays (escape scanning, copying), and say what each choice costs the proof.

Done when `conform` passes, the cells are `bounded`, and the speed table is in Evidence.

## Evidence (2026-12-11, lane/flight-a64, Claude Opus 5.5; started 22:17, this entry 23:22)

**Status: not done.** Reached: the encoder exists as four listing-only cells and passes conform against React byte for
byte (qemu on tosh and natively on renegade); the speed table on renegade is below. Missing: `ilk check` and the
bounded runs (cake was offline the whole session: tailnet "last seen" about 22:00, ssh timed out; noted in
[needs-attention](blocked-by-user/needs-attention-2026-12-11.md)), so no cell is `bounded`; the bounded harnesses (C,
with an independent law) are not written; blind mutants wait for frozen domains; no cake column in the speed table.
Everything is in [proto/flight.ilk/README.md](../proto/flight.ilk/README.md), "The AArch64 encoder".

- **Branch base**: `lane/flight-a64` was master plus the `lane/flight-laws` merge (a3787de), since master did not yet have
  it when the lane began. No file under `ilk/` changed on this branch (`git diff $(git merge-base HEAD master) HEAD -- ilk/`
  is empty), so no check version moved.
- **Cells** (impl/aarch64/, `ilk fmt` canonical): number (323 code + 2554 data words), quote (100 + 516), textrow (94),
  encode (795 + 3074, of which 278 code words are its own; the other three embedded word for word, entered with
  `adr x30` + `b`). **encode is 15 476 bytes**, 64% of it the number cell's g table. The test program
  `bin/linux-aarch64/flight` (`ilk elf`) is 30 700 bytes, sha256 7f0c378d5625203e...; its RSS high-water mark over the
  whole benchmark was 2.8 MB.
- **conform** (React 19.3.0-canary-b5cdbc46, Node 26.13, production): under qemu on tosh, machine code == React on
  **1 000 163 / 1 000 163** values (seed a64-final, 583 s); natively on renegade **100 163 / 100 163** (217 s); React's
  client decodes every one. `results/a64/conform-qemu-1m.json`, `results/a64/renegade/conform-renegade-100k.json`. An
  earlier build also passed 1 000 163 / 1 000 163 under qemu (the commit log).
- **Cells against the reference** (ref/cells.py; valid strings and arbitrary bytes): under qemu number 312 394, quote
  900 784, textrow 450 392, encode 300 163 plus 75 000 corrupted arenas refused without a crash; natively on renegade
  112 394 / 300 784 / 150 392 / 100 163 (+25 000). All equal. `results/a64/cells-qemu.json`, `renegade/cells-renegade.json`.
- **Laws untouched and still true**: `ilk prove proto/flight.ilk` 3/3 lean-ok on tosh; xcheck: Lean's `encode`,
  `wellFormedArena` and `numberText` equal the reference on 4 163 arenas and 30 111 numbers; repr digits agree
  (`results/a64/xcheck.json`). The reference's string rules were made total over any bytes (identical on WTF-8), so
  spec.ilk's random-byte `\ev` has a defined answer.
- **Number method**: Schubfach with JavaScript's one-digit shortening, integers below 2^53 directly; ref/schubfach.py
  equals the exact reference on 210 344 numbers. Why it over exact search, Grisu with fallback and Ryū: README table.
- **Speed on renegade** (Cortex-A53, untuned, `ondemand`): listing 90.5 MB/s vs React 12.2 (**7.4x**); comment thread
  218 vs 23.7 (9.2x); one element's props 1 002 942 vs 1 903 encodes/s (527x); deep 24.6x; 100 000 small ints 4.1x;
  50 000 random doubles 3.2x; escape-dense 2.2x; text rows 2.7x; unicode 11.7x. From JS objects, building the arena
  (JS writeArena) costs more than the cell: listing about 1.2x end to end. `results/a64/renegade/bench-renegade.json`.
- **Kept only measured gains**: integer path, multiply-high divisions, NEON digit scan (wide ints 18.4 to 30.5 MB/s);
  escape table, small-int pass, dispatch order (30.5 to 42.3; escapes 101 to 122); NEON scan in quote, A/B: listing
  +26%, comment thread 2.1x, unicode 5.8x, escape-dense **-15%** (kept: every realistic shape gains;
  `results/a64/renegade/ab-neon-quote.txt`).
- **What the Lean model lacks** (ref/model_gaps.py, `results/a64/model-gaps.json`): 53 encoding groups over the four
  cells, 379 of encode's 795 code words; five are not in the A64 table either (`.inst`): UMULH (Schubfach and every
  multiply-high division), CLZ and RBIT (mask indices), SHRN and FMOV d->x (NEON masks to a general register).
- **Prepared for cake**: spec.ilk (four columns, laws from the reference via hooks.py; `ilk align` passes) with the
  return value in laws (`-> long`, `ret`), and a zero word after every text so whole words compare. The textrow law
  is written `s[:1] * 0 + ret` because a law's left side must name an array.
- **Cost**: 22:17 to 23:22, about 65 minutes wall clock. Generated tokens were not measured (no count from the
  harness); estimate about 150k.

## Evidence: check and bounded without cake (2026-12-11, 23:23 to about 00:10)

**Status: not done; one step left.** The cells are `sampled` and `bounded`; conform and the speed table were already
in. Left: the blind mutants (domains frozen at this entry's commit; asked of the orchestrator, not written by this lane),
and the cake column of the speed table (cake still offline; noted in needs-attention).

- `ilk check proto/flight.ilk` on gold through tools/gold-slot: number 31, quote 56, textrow 14, encode 6 cases, all
  exact: `sampled` on linux-aarch64. (The \ev lines are few by design; the bounded runs carry the weight.)
- `bounded`, recorded with `ilk bounded` (ledger, linux-aarch64), each from a static harness built on gold and run on
  renegade by [bounded_remote.py](../proto/flight.ilk/ref/bounded_remote.py): number **7 870 192** (718 s), quote
  **714 197** (each with and without `$`, 22 s), textrow **54 316** (2 s), encode **1 257 015** (151 380 well-formed and
  compared byte for byte; the rest bad, corrupted or short of room, checked for answer and footprint; 38 s). All PASS.
  Port checks: each harness's C law equals spec.ilk's \law under ilk's checker. Results: `proto/flight.ilk/laws/*_bounded.result.json`.
- Recording platform: gold and renegade are both `linux-aarch64` for ilk (os_arch), so `ilk bounded` recorded on gold
  next to gold's `ilk check` record; the JSON says the cases ran on renegade (Cortex-A53, Debian glibc 2.41). No
  `ilk check` on renegade was needed.
- New test code: `laws/_flight_law.h` (the laws in C; digits from printf, independent of the cells and of the Python
  reference), `_flight_bounded.h` (a thunk that keeps x0, which a64_call.h's trampoline does not), four
  `<cell>_bounded.{c,py}`. Nothing under `ilk/` changed.

## Sealed mutants (orchestrator, 2026-12-12)

Eight per cell, by Claude Opus 5.5, each written in an empty folder outside the repository from the cell listing, its `spec.ilk` entry and Lean laws
alone, after the domains were frozen in `c89b184`. `number`'s brief left out the power-of-ten table after its first rows. sha256:

```
07b778effd9b00aab2f0ba1a00200cc9137208910e001c54ad40e10d8141d110  encode/mutants.md
75a00477711bca3f3d9993015cdedbfdef570a7deab29f63a5826b1661245115  number/mutants.md
7f056a8f562e4c34340a43f21a87a22b6ff1752aeda25f2eeff3b36d050e3628  quote/mutants.md
c9515fc2697e832ee5719b9c2ad5616f93499227f0837a297798ea832c07c891  textrow/mutants.md
```
