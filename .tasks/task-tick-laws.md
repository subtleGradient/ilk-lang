---
id: task-tick-laws
level: low
status: done
blocked_by: []
---

# Write `tick`'s laws first, an executable reference, and a black-box conformance test

Law-driven: the laws come before any machine code. Write them in `proto/tick.ilk/laws/` (Lean, the [subset](../ilk/lean/SUBSET.md)) with a readable
summary, covering at least:

- **Protocol:** exactly which requests are served and what bytes each gets (`GET /` → the page head, then chunks forever; anything else → a fixed 404
  or a close). Byte-exact, including chunked transfer encoding. Total: defined for every byte sequence, split any way across reads.
- **Stream:** each update is one `<script>` chunk carrying the time and the client count; updates every T; the count equals the number of clients
  being served at that tick.
- **Safety:** no byte read from any client ever appears in any output; every read and write stays in the fixed arena; at most N clients; the
  process never exits and never blocks on one client; a client that can't keep up is dropped, never waited for.
- **Resources:** fixed memory, fixed file descriptors per client, no allocation after start.

Also design the split that makes proof practical: pure cells (parse, render, slot table: no system calls) and a small event loop that only moves
bytes and calls the kernel. Write the system-call contract the loop's proof will assume (`epoll`, `accept4`, `read`, `write`, `close`,
`timerfd`/`clock_gettime`), as Lean definitions with each assumption named.

Then an executable reference server in Python implementing the laws, and `conform`: a black-box test that drives any server over TCP (split and
malformed requests, many clients, slow readers, reconnect storms) and checks the laws it can observe. The reference must pass it.

Done when the laws type-check under `ilk prove`, the reference passes `conform` on tosh, and the summary says which laws are proved, which tested,
and which assumed.

## Evidence (2026-12-11, lane/tick-laws, Claude Opus 5.5; started 15:59, done 17:01)

All of it is summarised in [the tick README](../proto/tick.ilk/README.md): the laws, the decisions with their reasons,
the system-call contract, the designs, and the wire format.

- **Laws type-check, closed laws proved.** `tools/ilk-remote tosh -- ilk prove proto/tick.ilk`: 4/4 lean-ok (loop 11 s,
  parse 1 s, render 3 s, slots 1 s). Axioms: `propext`, `Quot.sound` or none. Proved about the definitions:
  `split_any_way`, `verdict_range`, `render_length`, `render_chunk`, and 28 worked examples by kernel evaluation. Each
  proof earns `nothing` for a cell, correctly, since no cell exists yet. Every law is `draft` (UNRATIFIED; `ilk ratify`
  not run; its agent gates need other families).
- **The reference passes conform on tosh**: 11/11 checks plus cap 2/2 (`proto/tick.ilk/ref/conform_ref.sh`, 147 s;
  [results](../proto/tick.ilk/ref/results/conform.json)). The hostile inputs: requests split at every byte and sent
  byte by byte (293 connections); 13 crafted and 200 random binary requests, up to R + 50 bytes; oversized requests at
  R and R + 1; 2000 clients at once over 8 ports (one tick's chunks within 27.8 ms of each other); 4000 connections
  opening and closing every way (an observer's gaps at most 1.002 s, no leaked slot); a client that never reads
  (dropped after 93.9 s, the reader beside it never waited more than 1.0 s); and a cap of 100.
- **conform catches broken servers.** `ref/mutants.py` runs 9 one-change mutants of the reference: echo, count + 1,
  serving HTTP/1.0, no age-out, parsing the first read only, leaking a hung-up slot, keeping a slow client, a blocking
  send, and no cap. Round 1 caught 8/9 ([results](../proto/tick.ilk/ref/results/mutants-round1.json)). The leak got
  past, because conform looked only at the observer's last count; it now checks every count. Round 2 (tosh, 16:51-16:59):
  **9/9 caught** ([results](../proto/tick.ilk/ref/results/mutants.json)).
- **Lean against the reference** (`ref/xcheck.py`, tosh, [results](../proto/tick.ilk/ref/results/xcheck.json)): `head`,
  `notFoundResponse` and `render` on 5 samples are byte-identical; `classify` agrees on 421 requests, including the
  16 KiB `Limit` cases. The reference's own 87-step trace (two listeners, a served client, a 404, an aged-out request,
  a hang-up, a pipelined drop, a request split across a tick) satisfies `kernelOk` and `follows N exact`. Three
  one-step mutations of that trace are rejected.
- **A browser renders it**: headless Chromium 158 on tosh (`ref/browser_check.mjs`, [result](../proto/tick.ilk/ref/results/browser.json)).
  The time changed between two reads 3 s apart; the count showed 1; `readyState` stayed `loading`; one `<script>`
  element remained.
- **Trusted base, reported:** two new library modules of definitions, with no axioms:
  [IlkLean.Linux](../ilk/lean/IlkLean/Linux.lean) (the base contract: `Call`, `Ret`, `Trace`, `kernelOk`, K-block ...
  K-fd) and [IlkLean.Linux.Uring](../ilk/lean/IlkLean/Linux/Uring.lean) (U-enter ... U-kernel; no law uses it yet).
  [SUBSET.md](../ilk/lean/SUBSET.md)'s trusted-base list now names them. Neither has an admission entry: they are
  definitions, like `A64/Abi.lean`. The missing check is a review of the contract's wording by another model family.
- **Admission A-0012**: tactic `decide` (`decide +kernel`, for the worked examples). The token `native` is now
  forbidden, so `decide +native` cannot slip in. The proofs of `mayaz:bias`, `hello` and `dllm:gather` were re-run on
  tosh after the library and subset changes (all lean-ok; bias and gather still `proved (draft law)`), and
  `python3 ilk/test_ilk.py` passes (145).
- **Orchestrator notes folded in:** the loop law takes the design as parameters (`LoopLaw cap shown lsts`: one loop
  `N exact`, or `k` `SO_REUSEPORT` loops `N/k (among k)`), and render-once is a law. The contract is split into base
  and io_uring. The server listens on 8 ports (8080-8087), because one client address reaches only about 17,000
  connections to one port. Timing is the tested law `Timely`, a lateness bound that grows with the clients per loop.
  N = 65536 fits tens of thousands of clients in 4 GB.
- **Not done here** (they belong to later tasks): `LoopLaw` and the cells' `Functional` laws proved for machine code
  (task-tick-prove-cells, -prove-loop); `Wire` and `AtMostN` proved from `LoopLaw`; `DecidedBy classify` in general
  (tested only); the io_uring loop monitor; ratification.
- **Cost:** about 61 minutes wall clock. Generated tokens were not measured (the harness gives no count); the estimate is
  about 80k.
