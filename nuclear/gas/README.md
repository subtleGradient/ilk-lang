# W0 meter replay (UNRATIFIED)

`replay.sh HOST` runs **on** the named host; the argument labels the receipt.
From the repository root, run each host independently:

```sh
tools/ilk-remote --no-merge --fetch nuclear/gas/results/tosh.json tosh -- nuclear/gas/replay.sh tosh
tools/ilk-remote --no-merge --fetch nuclear/gas/results/cake.json cake -- nuclear/gas/replay.sh cake
```

The script checks a temporary copy of `proto/hatom.ilk`, loads the resulting
C99 library, links the native timer to that same library, and writes
`results/HOST.json` only after all checks succeed. The repository ledger is
not used. Compare the deterministic part of two successful replays with Bash:

```bash
rows() { jq -S '{schedule, prices, fixtures: [.fixtures[] | del(.timing)]}' "$1"; }
diff -u <(rows nuclear/gas/results/tosh.json) <(rows nuclear/gas/results/cake.json)
```

**Counts.** `g` counts operations in executed source blocks. Prices are
`[1,1,4,1,1]` for binary64 add/sub, multiply, divide, FP compare and integer
data work. Integer data work includes adding the negative-pivot bit and comparing
a count to 1, including both endpoints. Absolute value, sign changes, casts,
assignments, indexing, branches, memory, allocation, word packing and metering
itself have no charge. No vendor eigensolver or precomputed energy is used.
Only these public fixtures, precision and operation classes are covered.

**Replay checks.** For each fixture, all three native entries (plain, metered,
diagnostic) must return the same three signed i32 words as `hooks.py`. Diagnostic
and metered counters must match the analytic class vector. Setup costs `6N+16`;
a sweep costs `9N-5`. The native trace is compared byte-for-byte before keeping
its SHA-256. Each pivot emits `2*guarded + negative_after_guard`. The first
two sweeps are followed by `4+(L<1), 4+(H>=1)`; each midpoint sweep is followed
by `4+(C(x)<1)`. A failure has no midpoint sweeps. The two small fixtures check
NO_LEVEL, the two-point eigenvalue and the first pivot at `x=-0.25`. For the
four `R=30` grids the cheapest rung within `1e-6` of `-0.5` (relative) is
**retrospective numerical calibration only**, with no measurement comparison.

**Timing.** Each fixture has 20 fresh native launches in each mode. The parent
measures spawn to receipt of the first answer line; the child times its first
call with the monotonic clock. Warm measurements use a separate native process
per mode, discard one call, and retain 20. Every timed answer is consumed and
checked. `whole` calls `ilk_h_fd__c99`; `split` calls its unmetered setup and
solve routines on one stack workspace. Split samples are independent of the
whole samples. All samples, their minimum and median are in ns. No storage-cold
claim, batching, affinity pinning, power/frequency control or overhead
subtraction; timer overhead matters particularly at `N=2`.
