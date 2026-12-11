---
id: task-tick-a64
level: low
status: done
blocked_by: ["task-tick-laws"]
---

# `tick` in AArch64 machine code

Write the cells and the event loop as listings only (`ilk fmt`), build a static ELF from them, and pass `conform`. Check on tosh under qemu and lightly on
gold through `tools/gold-slot`; no load tests on gold. Cells get `ilk check`, a bounded run and blind mutants, as every cell does.

Done when `conform` passes on gold and under qemu, the cells are `bounded`, and the binary's size and RSS are recorded.

## Sealed mutants (orchestrator, 2026-12-11)

Eight per cell, by Claude Opus 5.5, each written in an empty folder outside the repository from the cell listing and its Lean law alone, after
the domains were frozen in `a2e9dee`. sha256:

```
a0ea590a770dee7dc72fd5c41aaba38d38e7b0584961a6b2fba6ff27520cab9a  parse/mutants.md
966ed7e5a739ebe7962eb75ecd3212320d8d0d330620e329385ef906afe1ca05  render/mutants.md
d8d488ada965e45aa6eb589d3f5778b4ac80fe49248beda0a7afdd5cafda63d9  slots/mutants.md
```

## Evidence (2026-12-11, lane/tick-a64, Claude Opus 5.5; started 17:01, this entry 17:48)

**Status at 17:48: not done** (superseded by the mutant round below, which closes the task). Reached: the server exists as listings only, builds to a static ELF with no assembler,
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
  145 tests OK. ~~No change to a check's code, so no evidence was voided.~~ **Wrong** (corrected 2026-12-11, see
  "Check versions" at the end): that sentence was reasoned, not measured. The edits added two fields to the `Program`
  dataclass, which every check reaches, so all six versions changed; a trial merge would have voided every record.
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

## Evidence: the 24 blind mutants (2026-12-11, 17:50 to 18:25)

**Status: done**, with two deviations the orchestrator set or accepted: conform ran under qemu (11/11 + cap) and on
renegade instead of gold, and renegade's one failing check (`many`, `Timely`) is split into
[task-tick-renegade](task-tick-renegade.md) (note there). Cells `bounded`; size 2608 bytes; RSS recorded above.

- **Provenance.** The orchestrator committed `proto/tick.ilk/blind/<cell>/{BRIEF,mutants}.txt` (beef1e6). The sha256 of
  each `mutants.txt` equals the value sealed on master (684488b, this file) under the name `mutants.md`: parse
  `a0ea590a…cab9a`, render `966ed7e5…3e1ca05`, slots `d8d488ad…f63d9`.
- **Translation** (07cc9f3, committed before any ran): each author's before/after as whole-line edits in
  `laws/<cell>_bounded.py`; the BRIEF listings are our cells line for line (notes as `//`), and every cited "before"
  is at its cited line. Anchors were widened only where a line repeats (parse M7: the `mov x8, #2` after `L13`, which is
  brief line 89; render R7: the first `.float 0.23871006`, the one the author's diff shows). Each mutant reads back
  canonically with the author's "after" text verbatim and changes exactly the word(s) named; GNU `as` on gold makes the
  same word for every non-branch "after". Two needed a faithful spelling, not a change: **S4** `ldrb w13, [x0, x10, lsl #2]`
  does not exist in Arm (GNU as: "invalid shift amount"), so it is the author's own stated fallback (`ldrb w13, [x0, x10]`,
  x10 stepped by 16); **S6** `strh w11, [x1, xzr]` is a real instruction our table lacks, so it is the word GNU as makes,
  `.inst 0x783f682b`. None was repaired, replaced or dropped. R7 is a real change (`0x3e747069` "ipt>" to `0x3e74706c`
  "lpt>", as its author predicted).
- **Runs.** `ilk check`'s own `\ev` lines (and its empty sizes) and the bounded run: `bounded.run` on cake, results in
  `laws/<cell>_bounded.result.json`. conform against the real server with the mutated cell built in (`ilk elf`, every
  other byte identical), all checks but cap, each in its own network namespace under qemu on tosh:
  `ref/conform_mutants.py --extra=--slow-limit=200`, results in `ref/results/mutants-conform/`. (A first run with
  conform's 900 s slow limit was stopped: mutants that never serve kept `slow` waiting; a correct server is dropped at
  94 s.) Wire witnesses for four conform misses: `ref/mutant_witness.py`, each probe against the real server too.
- **Slots law fix.** The first slots run reported 5 rand catches through an `IndexError` in the checker's failure
  message (my `\law` gave a 0-d value; a mismatch was real underneath). spec.ilk's slots law now gives shape (1,)
  (`(tbl[:n, :1] == 2).sum(0)`); slots was re-checked (`sampled`), re-bounded and its mutants re-run: same verdicts, clean.

| mutant | `ilk check` (\ev rand) | bounded | conform (wire) | what catches it / witness |
|---|---|---|---|---|
| parse M1 one byte past the buffer | caught | caught (fault) | caught: page, split, limit, drop, many, storm, slow | every read counts one byte more |
| parse M2 one byte past R | caught | caught | **slips** | witness on the wire: R + 1 bytes cut so bytes R and R + 1 share a read: real `404`, mutant `200 OK`. conform's send lines R up with the server's 4096-byte reads, so the 404 was decided first |
| parse M3 limit only past R | caught | caught | caught: limit | R unended bytes get no 404 |
| parse M4 n as 8 bits | caught | caught | caught: limit | split reads past 256 bytes |
| parse M5 CR at h >= 2 | **slips** | caught (st=0x300, byte 13) | **slips** | witness on the wire: `GET / HTTP/1.1\r\n\r\r\n`: real nothing (pending), mutant `200 OK`. conform has no CR CR LF case |
| parse M6 CRLF byte order | **slips** | caught (k=14, byte 10) | caught: page and 8 more | every real request gets the 404 |
| parse M7 over-limit dropped | caught | caught | caught: limit | no 404 at R |
| parse M8 k >= 16 kept | caught | caught (k=18) | **slips** | inside the cell's contract only: k >= 18 is unreachable from the start state, so harmless in this server |
| render R1 copy one word short | caught | caught | caught: page and 7 more | trailing `\n\r\n` missing |
| render R2 time digits late | caught | caught | caught: page and 7 more | |
| render R3 count one digit early | caught (c=99999) | caught (c=10000) | **slips** (2000 clients) | witness on the wire: 10 000 clients (loadgen): real largest count 10000, mutant 0 |
| render R4 32-bit divide | caught (t=9999999999) | caught | **slips** | t >= 2^32 (from 2106): inside the contract, not reachable on today's clock |
| render R5 copy-paste register | caught | caught | caught: page, many, storm, slow | counts 11111 |
| render R6 chunk size in decimal | caught | caught | caught: page and 7 more | |
| render R7 float tidied | caught | caught | caught: page and 7 more | `<scrlpt>` |
| render R8 signed divide | **slips** | caught (t=9999999999999999999) | **slips** | t >= 2^63: inside the Lean law (t : Nat, the register as unsigned) and the bounded domain, outside spec.ilk's `\cap` (t >= 0 as a signed long) and never reached by the server (K-clock). Noted for task-tick-prove-loop/-cells |
| slots S1 inclusive bound | **slips** | caught (fault past the table) | **slips** | reads one slot past n: a footprint break; in the server slot `hi` is always free and inside the arena, so harmless there |
| slots S2 one-based counter | caught | caught | caught: page, many | count 0 for one client |
| slots S3 stride twice | caught | caught (fault) | caught: page, many, storm, slow | |
| slots S4 byte load of the mode | **slips** | caught (mode 0x102 and the like) | **slips** | inside the contract (any u32 mode); the loop writes only 0, 1, 2, so harmless in this server |
| slots S5 count connected | caught | caught | **slips** | witness on the wire: one served client and one silent connection: real counts 1, mutant 2 (tickCount). conform never observes a count while a client is half-open |
| slots S6 half-word store | caught (stale high half) | caught | **slips** | the count's word in the arena has a zero high half (the timer read), so wrong only at 65 536 clients served (shows 0) |
| slots S7 doubleword store | caught (wrote outside cnt) | caught (fault) | **slips** | zeroes the 4 bytes after the count (the timer buffer's unused half): a footprint break, harmless in this server |
| slots S8 bound on wrong index | caught | caught | caught: page, many | |

  Totals: **`ilk check` 18/24** (parse 6, render 7, slots 6), **bounded 24/24**, **conform 13/24** (parse 5, render 5,
  slots 3). Every mutant has a witness inside its cell's contract (the bounded run found one for each). Of the 11
  conform misses, 4 have a wire witness confirmed here (M2, M5, S5, R3); 7 cannot show on this server's wire: they need
  states, clocks or mode values the server never produces (M8, R4, R8, S1, S4, S6 short of 65 536 clients, S7).
- **What this says.** The rand lines are thin: a rand line runs only the product of its enumerated values (19 to 63
  cases here), so the bounded domains do the work. conform should gain the four wire witnesses (a request cut across
  the limit at an unaligned read, CR CR LF at a line start, a count read while a client is half-open, and a run past
  10 000 clients): recorded for whoever next owns conform. The two footprint mutants (S1, S7) and R8 are why
  task-tick-prove-cells matters: only a proof or the bounded run sees them.
- **Cost.** Session total about 85 minutes (17:01 to 18:25). Generated tokens: not measured; estimate about 130k in all.

## Check versions (2026-12-11, 18:25 to 18:35): a false claim, found by the orchestrator's trial merge

A trial merge of this lane changed all six check versions (`rand 7389c4957e22 → ab68694a0393` and the rest), which
would have voided every record on cake and tosh. The Evidence above said "no evidence was voided".

- **How that claim was made, and why it missed.** It was reasoned, not measured. I read the docstring's rule ("an edit
  to anything else in the tool voids nothing" and `checks.INPUTS` holding `ilk.py:parse`) and took my edits to be
  parse-time code. I never ran `ilk checks` before and after, and `test_ilk.py` does not compare versions with master.
  The edits to `imports`, `discover` and `align` are in fact outside every version, but two new fields on the
  `Program` dataclass (`files_only`, `machine_code`) were not: check code names `Program`, so its text is in every
  check's code, `bounded` included. Found by hashing each definition under each version on both trees: the only
  changed one was `ilk.py:Program`.
- **The fix** (commit "ilk: machine-code packages and column-less @uses without new Program fields"): `Program` is
  master's again. A new function `machine_code(prog)` works out "no impl/c99/, every cell a listing" from the package
  itself; `discover` and `align` call it. `discover` works out "this use lends files only" from whether any column was
  imported from that package. Same behaviour, no stored state. None of these is reached by a check.
- **Verified on the merged tree** (master merged in, the seal section and this Evidence both kept): `ilk checks`
  prints exactly master's six versions; `ilk status` for common, mayaz and dllm is byte-identical to master's;
  `python3 ilk/test_ilk.py` OK (145, skipped 25), `ilk/mc/test_mclist.py` OK, `ilk/test_checks.py` OK; `ilk elf`
  rebuilds `bin/linux-aarch64/tick` byte-identical (sha256 `0fed58a2...645f`).
- **What it cost.** Only tick's own records had been made under the lane's versions, so they fell to `built`. They
  were re-run on cake under master's versions (`ilk check`, the three bounded runs with all 24 mutants, then
  `record_bounded.py`): all three `sampled` and `bounded` again, the same case counts, the same mutant verdicts
  (`ilk check` 18/24, bounded 24/24). The ledger change is tick's three records plus that run's `history` and
  `toolchains` entries.
- **The rule I follow from now on:** run `ilk checks` on the lane and on master before claiming that a tool edit
  voids nothing, and quote both.
