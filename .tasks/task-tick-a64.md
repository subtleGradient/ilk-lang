---
id: task-tick-a64
level: low
status: in-progress
blocked_by: ["task-tick-laws"]
---

# `tick` in AArch64 machine code

Write the cells and the event loop as listings only (`ilk fmt`), build a static ELF from them, and pass `conform`. Check on tosh under qemu and lightly on
gold through `tools/gold-slot`; no load tests on gold. Cells get `ilk check`, a bounded run and blind mutants, as every cell does.

Done when `conform` passes on gold and under qemu, the cells are `bounded`, and the binary's size and RSS are recorded.

## Evidence (2026-12-11, lane/tick-a64, Claude Opus 5.5; started 17:01, this entry 17:48)

**Honest status: not done.** Reached: the server exists as listings only, builds to a static ELF with no assembler,
linker or libc, passes conform under qemu, and its three cells are `bounded`. Missing: (1) the blind mutants for the
three cells (the domains are frozen; the orchestrator writes or commissions them, not this lane); (2) conform on
renegade is 10/11: `many` misses `Timely` (below), which moves to [task-tick-renegade](task-tick-renegade.md) with a
note there; (3) gold was not run: the orchestrator named renegade and qemu instead of the task's gold.

- **What exists** (README, "The AArch64 server"): cells [parse, render, slots](../proto/tick.ilk/impl/aarch64/) and the
  program [demo/tick.linux.ilk.a64.htm](../proto/tick.ilk/demo/tick.linux.ilk.a64.htm), which embeds the cells' words
  (`ilk elf` refuses it if they differ from the cells' own listings). One loop, level-triggered epoll, 8 ports, slots
  indexed by fd, one render per tick into a fixed arena, `sendto` per client.
- **The ELF tool**: `ilk elf PROGRAM OUT` ([ilk/mc/elf.py](../ilk/mc/elf.py); `--check`, `--sync`). The convention is in
  its docstring: the program is one listing, cells are embedded and checked word for word, one zero-filled segment from
  an `<ilk-region name="bss">` line, ET_EXEC at 0x400000, PT_GNU_STACK. Output is a pure function of the listing.
- **Size and memory**: `bin/linux-aarch64/tick` is **2608 bytes** (sha256 `0fed58a2...645f`), 594 words. RSS on renegade
  (VmRSS): **12 kB** just started, 20 kB with one client; under load 32 kB at 1000 clients, 644 kB at 40 000,
  804 kB at 50 000, 1036 kB at 65 000 (the slots' pages: 16 bytes per fd). Kernel socket memory is not in it.
- **Tool changes (trusted base: none; tooling only)**: `ilk/ilk.py`: a *machine-code package* (no `impl/c99/`, every
  cell a listing) aligns without the base tier; `@uses OTHER.ilk` with no columns lends only OTHER's tier folders' `_`
  files (tick takes common.ilk's `_abi.inc` this way, instead of a copy); the `elf` command. `python3 ilk/test_ilk.py`:
  145 tests OK. No change to a check's code, so no evidence was voided.
- **ilk check** (cake, darwin-arm64, `tools/ilk-remote cake -- ilk check proto/tick.ilk`): all three `sampled`
  (parse 62 cases, render 63, slots 19; exact, tol 0). spec.ilk's `\law` is the reference's functions (hooks.py).
- **bounded** (cake, `laws/<col>_bounded.py`, then `record_bounded.py`): **parse 28 531 703** inputs (every state x
  byte, every state x byte pair, every short string over the parser's alphabet, the request line then CR/LF/x strings
  cut at every point, the R-3..R+3 edge in 4096-byte reads), **render 33 761 847** (every c below 2^17, every t below 2^24
  and 2^24 seconds from Dec 2026, and the powers of 2 and 10 around both), **slots 4 281 749** (every table of up to 8
  slots, every 32-bit word as a mode, the 65 600-slot table). Each case with its arrays flush against an unmapped page
  above and below, callee-saved registers and the stack watched. All PASS; ledger records `bounded`.
  `MUTANTS` is empty in each script on purpose: blind mutants are asked for.
- **conform under qemu** (tosh, `env RUN=qemu-aarch64-static NETNS=1 proto/tick.ilk/ref/conform_tick.sh`, a private
  network namespace): **11/11 checks + cap 2/2** ([results](../proto/tick.ilk/ref/results/tick-tosh-x86_64-qemu-aarch64-static/)):
  page, split (293 connections), 404, undecided (closed at 4.2 s), limit, binary (200 random, no echo), drop, many (2000
  clients, spread 24.6 ms), storm (4000), slow (dropped after 93.8 s, the reader beside it never waited over 1.0 s),
  alive; and a cap-100 build (the one line changed, built by `ilk elf`) holds 100.
- **conform on renegade** (native, conform on renegade itself): **10/11 + cap 2/2**
  ([results](../proto/tick.ilk/ref/results/tick-renegade-aarch64/)). `many` FAILS `Timely` (tested law): one tick's chunks
  2000 clients apart arrived 169.9 ms apart (bound 80 ms); from tosh over the link (`--remote`) 93.7 ms
  ([conform-many-from-tosh.json](../proto/tick.ilk/ref/results/tick-renegade-aarch64/conform-many-from-tosh.json)).
- **First renegade measurement, UNTUNED** (`ramp-remote.sh`, generator on tosh cpu 3, same link, rate 2000/s, 10 s
  window, governor `ondemand`, no root tuning; tosh load 10 to 16 from other lanes, so latencies are indicative).
  Node v26.13.0 re-run with the final protocol, same day, same generator. Files: `baseline/out/tick-a64-untuned*-N.json`,
  `node-arm64-p2-N.json`.

  | server | highest N intact | highest N held (p99 <= 100 ms) | RSS at highest intact | server CPU (one core) | late p50 / p99 / max (ms) | next step |
  |---|---|---|---|---|---|---|
  | tick, AArch64 listings, untuned | **40 000** | 2 000 (24 / 93 / 97) | **644 kB** | 71% | 361 / 717 / 736 | 50 000: every client streaming, none short, but 1 connect timed out in both runs (p99 917 ms, CPU 89%); 60 000: the fan-out passes 1 s and 51 994 clients miss an update |
  | Node 26.13 (final protocol) | 7 000 | none (500: p99 123) | 213 MB | 55% | 256 / 525 / 573 | 10 000: 99 clients short; 11 000: 2101 short |

  tick per step (N: p50/p99/max ms, RSS, CPU): 1k 26/49/51 32 kB 4.8%; 2k 24/93/97 48 kB 5.6%; 5k 63/215/224 96 kB 13%;
  10k 114/296/306 176 kB 22%; 20k 180/362/371 332 kB 37%; 30k 275/544/559 492 kB 55%; 40k 361/717/736 644 kB 71%;
  50k 466/919/950 804 kB 89% (1 connect timeout); 60k 1097/1934/2030 956 kB 96% (short); 65k 1159 connects failed.
  Node per step: 500 31/123/131 74 MB 10%; 1k 54/208/215 93 MB 16%; 2k 79/299/315 123 MB 21%; 5k 165/387/417 192 MB 34%
  (1 connect timeout); 7k 256/525/573 213 MB 55%; 10k 315/679/712 248 MB 67% (99 short); 11k 349/704/756 261 MB 73% (2101 short).
  The single connect timeouts (tick 50k, Node 5k) are SYNs never answered; the baseline Evidence saw the same with
  every server at this ramp rate, so they are not read as a server fault, and not as a pass either.
  Lateness is about 18 us per client at 40 000 (Node about 70 us at 7 000). What breaks first is the same as Node's:
  the fan-out of one tick passing one second. The speed work starts here ([task-tick-renegade](task-tick-renegade.md)).
- **Encodings the Lean model lacks** (README table): cells: `adr`, `ldrb`/`strb` register offset, `udiv`, `msub`;
  the loop: `svc`, `bl`, `adr`, `ldr` x immediate; setup only: `str`/`ldr` immediate, `cbnz`, `tbnz`, `orr`
  immediate, `movk`, `sub` register. `slots` is fully admitted.
- **Laws that turned out wrong or impractical**: (a) `Timely`'s `latePer = 15 us` is an x86 number: the A53 needs about
  18 us per client at load and 47 at 2000 clients; (b) `AllocLaw` binds to nothing: slots indexed by fd need no alloc
  search (K-fd makes a fresh fd's slot free), so the slots cell is the count only; (c) the loop law has no K-nofile:
  memory safety of fd-indexed slots needs "accept4 returns a fd below RLIMIT_NOFILE", and the defensive close of a
  larger fd would be a "close with no reason"; (d) the proof will need K-regs (a system call changes only x0);
  (e) the contract's `epoll_wait` is `epoll_pwait` with a null mask on arm64 (no `epoll_wait` syscall); (f) the timer's
  phase is in no law, so generator lateness needs the server to arm the timer on whole seconds (task-tick-protocol-sync).
- **Cost**: 17:01 to 17:48, about 47 minutes wall clock. Generated tokens were not measured (the harness gives no count);
  estimate about 90k.
