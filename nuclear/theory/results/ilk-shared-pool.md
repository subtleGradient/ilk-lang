# The vector `exp` and a persistent thread pool in `common.ilk`

Task: [shared pool](../../.tasks/task-nuclear-ilk-shared-pool.md). Follows the [M04 kernel](m04-fast-kernel.md) and
[M05 kernel](m05-fast-kernel.md) results. Packages: [m05core](../../proto/m05core.ilk/README.md),
[m04core](../../proto/m04core.ilk/README.md), `proto/common.ilk`. Scripts and raw output:
[`ilk-shared-pool-work/`](ilk-shared-pool-work). **Engineering only: no physics result changes.** "Before" is
`3f4041b`.

## Summary

- `exp` (column `vexp`) and the thread pool (`impl/c99/_par.h`, checked by the new column `parfor`) are in
  `common.ilk`. Both packages take them with `@uses`. m04core no longer needs m05core.
- Every `common:{vexp,parfor}`, `m05core:*` and `m04core:*` record passes on cake and tosh. Old and new kernels give
  the same bits.
- **Keeping the threads, by itself, made neither run faster on cake.** M05 (N = 48, nine cores) and a full M04
  `main()` take the same time before and after.
- A full M04 `main()` takes 19% less time on cake and 17% less on tosh because **m04core's thread cap was also lowered**. On
  cake the old pool gains as much from that cap. On tosh the persistent pool adds about 4 points.

## Fidelity

| what | cake | tosh (c99 and AVX2) |
|---|---|---|
| m05core golden projections, old vs new, 1 and all threads | 40, none differ | 80, none differ |
| m04core golden-call arrays, same | 382, none differ | 764, none differ |
| `vexp`, old vs new | 4.1 million inputs, none differ | 8.2 million, none differ |
| full M04 `main()`, 165 matrices, spectra, B(E2), printout, final code, 1 and all threads | identical | identical |
| M05 N = 48, nine cores, accumulators, 1 and all threads | identical | not run |

`ilk check` against the upstream Python gives the same worst differences as before (M05 4.7e-12 on cake; M04
1.3e-11). [`pooltest.c`](ilk-shared-pool-work/pooltest.c) passes on both hosts: repeated calls, `fork` with live
workers, concurrent and nested callers, 200 load/unload cycles (thread counts only on Linux). It also ran clean
under ThreadSanitizer on gold (a run of a few seconds). `ilk/test_ilk.py`: 23 of 23 on tosh.

## Speed

Wall seconds. Cake is an M4 with 10 CPUs. Another worker's search used about 2 CPUs of it throughout.

| run, cake | before | persistent pool, old cap | persistent pool, new cap (committed) |
|---|---|---|---|
| M05 N = 48, nine cores, all CPUs | 8.3 | 8.3 | (m05core has no cap) |
| M05 N = 48, nine cores, 1 thread | 42.0 | 41.8 | |
| full M04 `main()`, all CPUs | 33.2 | 33.1 | 26.9 |
| full M04 `main()`, 1 thread | 105.5 | 105.5 | 105.3 |

- M04 rows: three repetitions agree within 0.2 s ([tables](ilk-shared-pool-work/speed-cake/tables.md)).
- M05 rows are the third repetition. Earlier ones were bimodal (12.6 or 8.3 s; 60.9 or 42 s) in both codes, also on
  one thread, where the pool plays no part. All repetitions are in the tables.
- The new-cap column is one run of the committed code ([log](ilk-shared-pool-work/final-cake/log.txt)). Peak RSS:
  M04 156 MiB or less, M05 169 MiB or less.
- A first timing under load 5–20 was too noisy to compare and is kept in
  [`speed-cake-loaded/`](ilk-shared-pool-work/speed-cake-loaded/tables.md).
- The earlier receipts (M04 40 s, M05 9.4 s) were taken under other load. Do not read the change from them.

**The cap.** m04core gave a call one thread per 1e5 units of work, because starting a thread was not worth less. Full
M04 `main()`, all CPUs, two runs each ([cake](ilk-shared-pool-work/cap-cake/cap.txt),
[tosh](ilk-shared-pool-work/cap-tosh/cap.txt)):

| cap | cake, threads started per call | cake, persistent | tosh, per call | tosh, persistent |
|---|---|---|---|---|
| 100000 (before) | 33.1–33.2 | 33.1 | 68.5–69.6 | 68.7 |
| 20000 | 29.2 | 29.2–29.3 | | |
| 5000 | 27.8 | 27.6 | | |
| 2000 (committed) | 26.8–27.0 | 26.7–26.8 | 59.8–60.2 | 56.9–57.8 |
| 500 | 26.7–26.8 | 26.3 | | |

CPU time rises about 6% with the new cap. 500 was not adopted: 0.4 s on cake, untested on tosh.

**One call** ([`overhead.c`](ilk-shared-pool-work/overhead.c), cake, best batch, microseconds):

| threads | work per item | one thread | threads started per call | persistent |
|---|---|---|---|---|
| 2 | 10000 loop turns | 17 | 24 | 13 |
| 4 | 10000 | 34 | 48 | 27 |
| 10 | 10000 | 86 | 71 | 56 |
| 10 | 100000 | 865 | 229 | 208 |

The pool saves 10 to 50 µs a call. M04 makes about 13,000 kernel calls, so that is under a second even at best.

## What changed for users

- **Drop-in folders.** `m05core.ilk` now needs `common.ilk` beside it (it was self-contained). `m04core.ilk` needs
  `common.ilk` instead of `m05core.ilk`. The Python API is unchanged. A missing folder raises an error naming it.
  - Not updated here: [`dropin.sh`](m04-fast-kernel-work/dropin.sh) still copies m05core and will fail until its copy
    line names `common.ilk`; the digest line in [the calculator gates](../decision-records/calculator-planning-gates.md)
    still says "copy m04core.ilk and m05core.ilk".
- **Compiled-binary identity.** The m05core library and binding hashes changed. A search that pinned them
  (`alpha_shape_gen_fast.py`) will ask to be requalified after it next syncs.
- **`fork`.** A process that has called a kernel now keeps idle threads. A forked child starts its own pool. Python
  3.12+ warns about forking a threaded process.

## `ilk` and other packages

- **`ilk.py` fix.** A consumer of `common.ilk` inherited its GPU tiers even with no GPU kernel imported, and the
  empty Metal library did not compile. A device tier with no cell of the package's columns is now unused.
- **mayaz and dllm.** A shared package's `spec.ilk` is part of a consumer's unit hash, so adding columns changes
  theirs: their end-to-end driver evidence needs a rerun before the next `ilk build`. On gold it was already stale
  before this change. Their cell hashes do not cover the new files. `ilk align` passes on common, mayaz, dllm,
  m05core, m04core, hatom and hlike.

## Reproduce

From the repository root. The scripts compare against `before/`, which is not committed:

```sh
W=nuclear/theory/results/ilk-shared-pool-work
mkdir -p $W/before && git archive 3f4041b proto/m04core.ilk proto/m05core.ilk | tar x --strip-components=1 -C $W/before
tools/ilk-remote HOST --lane NAME --detach -- bash $W/hosts.sh $W/HOST      # pool test, bit comparison, ilk check
tools/ilk-remote cake --lane NAME --detach -- bash $W/timing.sh $W/speed-cake 3   # run at 07f6c56
tools/ilk-remote HOST --lane NAME --detach -- bash $W/cap.sh $W/cap-HOST 2
tools/ilk-remote HOST --lane NAME --detach -- bash $W/final.sh $W/final-HOST
```

`timing.sh` and `speed.sh` produced the before / old-cap columns on the code of `07f6c56`, where the cap was
still 100000.
