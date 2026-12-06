# H-A6-replay-v1 native worker

From this directory, build the timing and metering executables separately:

```sh
cc -std=c99 -O2 -ffp-contract=off -fno-fast-math hpilot.c -lm -o hpilot
cc -std=c99 -O2 -ffp-contract=off -fno-fast-math -DMETER hpilot.c -lm -o hpilot-meter
```

Use GCC or Clang on a POSIX host with `CLOCK_MONOTONIC`, binary64 `double`,
no excess intermediate precision and round-to-nearest. One thread. CLI for
either executable:

```text
./hpilot C K M [--warm]
./hpilot F K M [--warm]
./hpilot U K   [--warm]
```

Pass the printed input decimals from [`../contract.md`](../contract.md) as arguments. K is in Hz,
M is dimensionless. The executable reads no files. C evaluates `(0.75*K)*q`;
U evaluates `0.75*K`; F computes `(2*K)*q` times its extrapolated radial gap.

**Timing.** Default: one complete evaluation in a fresh process. `--warm`:
one untimed full primer followed by five separately timed full evaluations.
Every call starts with a new answer and rebuilds its own grids and brackets.
Calls go through a volatile function pointer, and every result is serialized
after the timed region. `samples[].wall_ns` uses `CLOCK_MONOTONIC` around
the complete method, including method setup and internal checks. Measure
process start to answer externally for cold delivery. Only the unmetered
executable provides delivery timings.

**Output.** One JSON object per invocation. Top-level `method`, `status`,
`hz`, `counts`, and (F only) `grids` and `extrap` describe the first timed
sample. `samples` repeats those fields for **every** timed sample, and `primer`
records the untimed answer in warm mode. All model-valued floats are exact
C `%a` strings (e.g. `float.fromhex` in Python); undefined values are `null`.
Integers, including wall ns and counts, are JSON numbers.

- `grids` is in contract order. Each entry gives `L`, `den` (step `1/den`),
  `points` (interior sites), `initial_lo_count` at −1, `initial_hi_count` at
  −1/16, `pivot_hits` summed over the grid's sweeps, and `ranks` in order 1, 2.
- Each rank has `lo`, `hi`, `elo_count`, `ehi_count`, `halvings`, and `mid`.
  The two initial endpoint counts are computed once per grid; a bisection
  carries forward the actual counts for its retained endpoints. `extrap` holds
  the two Richardson levels in rank order, in reduced Hartrees.
- `status:"ok"` means the worker completed. A failed bracket or nonfinite
  result gives a descriptive status, `hz:null`, partial evidence and a nonzero
  exit. Invalid CLI syntax or unsupported rounding returns 2 on stderr.
  Mesh/box convergence, analytic fidelity, parity and delivery limits belong
  to the external checker.

**Meter.** `counts` is `null` for timing builds. `-DMETER` instead gives a
per-evaluation vector for each of `counts.setup` and `counts.solve`:

| Keys | Executed source primitives | Gas each |
|---|---|---:|
| `fadd`, `fsub`, `fmul`, `fcmp` | binary64 add, subtract, multiply, compare | 1 |
| `fdiv` | binary64 divide | 4 |
| `iadd`, `isub`, `imul`, `icmp` | integer data add, subtract, multiply, compare | 1 |

Sum each vector at those prices; totals cover one complete evaluation, never
the sum of warm repetitions. Other primitive classes are unused. Setup
includes input domain guards, reduced-mass factor, grid dimensions and matrix
construction. Solve includes both initial sweeps, all midpoint sweeps and
bracket decisions, stored rank-count checks, extrapolation and frequency
conversion as applicable. Each pivot incurs a finite comparison (`fabs(x) <=
DBL_MAX`), a tiny-magnitude comparison, a post-replacement sign comparison
and a negative-count addition; an actual replacement also increments the hit
count. Grid construction and the final frequency have explicit finite checks
too. Bisection midpoints and extrapolates operate on bounded finite brackets.
No analytic energies, precomputed diagonals or opaque numerical kernels are
used. No operations are inferred from timings.

Per [`../../../working-decisions.md`](../../../working-decisions.md), sign changes, absolute values, conversions,
loop/index/receipt bookkeeping, control, ordinary memory, I/O and meter
overhead are uncharged. `strtod`/`%a` implement input/output only; clock and
round-mode queries are harness work. Record compiler/version, flags and host
externally alongside each receipt.
