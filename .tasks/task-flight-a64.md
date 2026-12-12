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

## Blind AArch64 mutant evidence (2026-12-12, lane/flight-mutants)

**No joint survivor.** The two mutants missed by the frozen bounded domains are different from the two missed by
React comparison. All four `blind/*/mutants.txt` files at `a454a8d` match the seals above (`.md` before import).
The translations from `1cedda5` live in `blind/<cell>/edits.py` so replay does not change the hashed
`laws/<cell>_bounded.py` files that earned the original base labels. The AArch64 listings, spec, C harnesses, headers and all four `DOMAIN` strings
match `c89b184`. Rebuilding the base and all 32 programs on tosh reproduced the
[33 renegade ELF hashes](../proto/flight.ilk/ref/results/a64/renegade/mutants.sha256).
Applying the brief edits by line number independently on tosh gave the same 32 word streams as the translated
edits, including `hs`/`cs`, `lo`/`cc`, deletions and textrow M8's label renumbering.

| Cell | Ordinary check samples caught | Frozen bounded caught | React conform caught |
|---|---:|---:|---:|
| number | 1 (M5) | 8 | 8 |
| quote | 7 (all except M2) | 8 | 8 |
| textrow | 3 (M4, M6, M7) | 8 | 8 |
| encode | 0 | 6 (except M5, M6) | 6 (except M1, M3) |
| **Total** | **11/32** | **30/32** | **30/32** |

**Ordinary check samples.** [Native replay on renegade](../proto/flight.ilk/ref/results/a64/renegade/replay-mutants.json)
uses `bounded.rand` (check's `\ev rand` seeds, laws, judge and empty cases), not a full CLI or ledger run.
The four controls matched on 31/56/14/6 cases respectively. Seven mutants produced explicit mismatches;
quote M1/M3/M7/M8 caused shape errors comparing unequal output lengths, counted as caught by the nonzero-exit
rule. The 21 survivors reflect sparse inputs: e.g. the number set has `1e9` rather than `1e8`, quiet NaNs but
no signaling NaN; random bytes rarely hit specific surrogate or unit boundaries; all six encode samples test
refusal. No law, trusted checker or evidence label changed. Benchmark work is separate.

**Bounded evidence.** The completed
[quote](../proto/flight.ilk/ref/results/a64/renegade/quote-bounded-mutants.json),
[textrow](../proto/flight.ilk/ref/results/a64/renegade/textrow-bounded-mutants.json) and
[encode](../proto/flight.ilk/ref/results/a64/renegade/encode-bounded-mutants.json)
runs are preserved separately so the four `laws/` artifacts still match the ledger. The original number job
caught M1 and M2, then the runner failed decoding M3's malformed output as UTF-8. The runner now escapes
undecodable bytes. [Replay](../proto/flight.ilk/ref/replay_mutants.py) invokes the unchanged number harness's
`one()` on eight members of A/B/D (−0, a signaling NaN and six powers of ten). These are counterexamples inside
the frozen domain, not a repeat of the 7,870,192-case base sweep.

**Conform evidence.** [Recovered run](../proto/flight.ilk/ref/results/a64/renegade/conform-mutants.json),
renegade, `a64-mutants`, 163 hand cases + 100,000 generated per ELF. Base: zero byte differences.
[Runner](../proto/flight.ilk/ref/conform_mutants.py) compares op 4 with React server.node production bytes;
no client decode in this experiment. Separate `cells.py` comparisons against Python detected 29/32
(missed encode M1/M3/M6; quote counts cap at ten). These are not the ordinary check.
React `19.3.0-canary-b5cdbc46-20261210`; the remote generator, Python reference, Node encoder, arena code and
lockfile matched this tree. Original runner SHA-256 `c233af0003cb2109b987fc83ab59814ad8bfc47c02825bc35595428c3b0b0d07`;
corpus pickle `83d429649ef4d4193e4929b120d214d584b27802c5299fca682afcc1e03be9d4`. The committed runner regenerates
the oracle and enumerates the translated names rather than reusing cached files or discovering binaries by suffix.
Smoke replay of that revision on renegade: all 33 ELFs completed 164 comparisons each, base exact.

### Why the two tests disagree

- **encode M1, M3** both survived conform. Program op 4 supplies `0x2c000000 - 8` bytes, so it misses rejection
  at exact capacity. The bounded run got −2 instead of 7 at capacity 99. Conform feeds valid trees; with 65 nested
  arrays the bounded run saw a callee-saved register change. A byte comparison cannot establish ABI preservation.
- **encode M5** survived bounded. The threshold shapes omit a run of three-byte BMP characters just below
  1024 units. Conform case 40, 1023 euros, wrongly became `1:Tbfd,` plus a text payload rather than inline JSON
  (198 differences). The standalone textrow M5 was caught on 3000 bytes; that cell's tests do not exercise a
  mutation only in encode's embedded copy.
- **encode M6** survived bounded. The eight-digit split sees a significand of exactly 100000000 for more than
  the integer itself. Conform found four differences, first `1e-316` at index 27177. Direct op 4 replay on
  renegade confirmed `303ad42e8d652d3331370a` instead of `303a31652d3331360a` and, for `1e8`,
  `303ad48d3030303030300a` instead of `303a3130303030303030300a`. These are post-unseal diagnostics.
