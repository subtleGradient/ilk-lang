<!-- openai/gpt-6.2-astra#high · revise · ses_db2e64564ffeqV54MhKIOp0Bu8 · 70 s -->

### Objection ledger

- **B1 — conceded.** The reported three-exponent counterexample is enough to withdraw the weak-screening test as evidence of generality. I did not reproduce its error table. A later, stronger test must reject that frozen negative control, use draws outside the author's control, and claim only performance on the specified family.
- **1 — fixed.** Put a data-dependent Jacobi probe in ILK; verify whole-solver counts separately.
- **2 — conceded.** `\bud` on that probe times the *metered* cell. It is diagnostic, not the canonical time.
- **3 — conceded.** Call the exponential lattice model-informed: it contains hydrogenic exponents. That is legitimate, but not evidence of a generic basis.
- **4 — fixed.** Require a narrow final eigenvalue bracket, not just a lucky midpoint.
- **5 — conceded.** Extend the resolution search and flag boundary winners. No measured minimum is claimed.
- **6 — fixed.** The hydrogen calibration replay closes the gas task after its listed blockers clear. Neither spectroscopy nor a blinded challenge blocks it.

### Schedule `gas/1`

Charge **executed logical scalar numerical operations**, not instructions, solver iterations or elapsed cycles. In owned kernels increment checked integer counters on the executed path; adding actual trips × audited body counts is equivalent for uniform loops. Include retries, rejected steps, stopping tests and computed padding, but not meter bookkeeping.

| Operation | Gas at binary64 |
|---|---:|
| Add, subtract, multiply, numerical compare | 1 each |
| FMA | 2 (one multiply, one add) |
| Divide, square root | 4 each |
| `exp`, `log`, `sin`, `cos`, general real `pow` | 32 each; retain function name |
| Abs, negate, ordinary cast, branch, control/index arithmetic | 0 |
| Loads, stores, allocation, I/O, synchronization | 0 |
| Iteration, callback, kernel entry | 0; record trips |

Store counts by phase, kernel, operation and **working precision**. Binary32 multiplier ½; binary64 1. Expand owned double-double into actual binary64 operations. For arbitrary precision, separately model recognized primitives at \(\max(1,p/53)^2\) using actual working bits including guards. Unknown precision gives unknown cost. These are accounting conventions, not speed ratios. Record input/table bytes and zero-priced work by purpose. Integer or cast tricks implementing numerical primitives and unlisted special functions are unsupported, not free.

The listed elementary functions are indivisible. LAPACK, SciPy integration and `mpmath` receive no blanket tariff: exact accounting requires an audited version, algorithm and enough executed-path information to reconstruct counts. Otherwise report library/version/options, counted callbacks, and a separate named size/iteration estimate or `unknown` for the remainder. Never count callbacks twice. Any estimate or unknown excludes the total from exact rankings.

### Comparison and parity

Score one cold request as **setup + solve**. Setup includes constant derivation, grids, quadrature, matrix and table construction. Loading allowed inputs costs time and bytes. Charge reproducible construction of case-specific cached/fitted artifacts, including fits against answers; absent provenance, label `lookup/unranked`. Manifest allowed constants, files and code; keep references inaccessible to the solver. Only an explicit batch workload amortizes setup.

Freeze workload, units, allowed reuse, reference, per-output gates, schedule and configuration search before scoring. Report **lowest observed total among submitted configurations passing every gate**, plus all trials, failures, boundary flags and separate search expense. This is a supersedable upper bound, not a method-wide optimum. Different theories require the same external accuracy gate.

Portable NumPy-scalar and C99 paths use ordered binary64 operations, round-to-nearest, no contraction, fast math or flush-to-zero. Require bit-equal integer counter vectors, decision traces and grid brackets across hosts; ordinarily compare numerical outputs to tolerance. Verify metered and unmetered builds make identical decisions and return identical results on each host. SIMD/GPU packing alone changes no price. Extra lanes, different iteration paths or algorithms require their own receipts: `not comparable for parity`, with first difference/reason; still eligible as distinct methods if fully counted and accepted. Overflow or unexplained divergence invalidates portable certification.

### First replay: point hydrogen

Use infinite-mass nonrelativistic \(s\)-states in Hartree before introducing Dirac or reduced-mass models under new case IDs. Require relative error ≤\(t\) for **each** of \(E_{1s},E_{2s},E_{2s}-E_{1s}\), separately at \(t=10^{-4},10^{-6}\).

- **Control:** evaluate \(-1/(2n^2)\) twice and subtract; gap \(3/8\), order ten primitives. Calibration, not independent physics.
- **Grid:** centered radial differences with Dirichlet endpoints, \(R=20,32,64\), \(h=2^{-j},\,j=4,\ldots,11\), \(N=R/h-1\). Bisect each discrete eigenvalue on `[-1,0]` by Sturm count; replace pivots of magnitude below \(2^{-450}\) by \(-2^{-450}\) before sign count/division. Return midpoint only after width ≤\(t|\mathrm{midpoint}|/10\); reject invalid brackets or stagnation. As a counter fixture, 32 steps per level at \(R=64,h=1/64\) give 262,080 pivot visits and 262,016 recurrence divides, order \(10^6\) gas.
- **Model-informed Ritz:** \(r e^{-a_i r}\), \(a_0=1/8\), successive multiplication by \(2,\sqrt2,\sqrt{\sqrt2}\); \(m=4,6,8,10,12,14\). For \(s=a_i+a_j\), assemble \(S=2/s^3,\ H=a_i a_j/s^3-1/s^2\). Cholesky-reduce, symmetrize, perform lexicographic cyclic Jacobi rotations skipping zero off-diagonals. Stop at off-diagonal Frobenius norm ≤\(t\|A\|_F/100\); reject bad pivots, nonfinite values, 30-sweep exhaustion or residuals above \(t(\|Hv\|+|E|\|Sv\|)/100\). Charge assembly, sweeps and residuals: \(m(m+1)/2\) entry pairs, order \(m^3\) work per sweep. The attack suggests \(10^4\)–\(10^5\) gas for passing configurations, not canonical measurements.

### ILK stops at implementation fidelity

Proposed `proto/hatom.ilk/spec.ilk`, inside a sentence:

```text
-- col ritz_probe : out i32 ops[8] · int m · int qi · int tk
\in     report Jacobi work on the generated Coulomb Ritz fixture
\law    ops[:8] = jacobi_counts(m,qi,tk)
\ev     rand 12: m ∈ {4,8}; qi ∈ {0,1,2}; tk ∈ {4,6} · tol abs 0, rel 0
\bud    m=4 qi=0 tk=4 · m=8 qi=1 tk=6
\cap    writes ops · no globals · pre: fixture sizes and selectors as in evidence
```

`hooks.py:law_helpers(np)` supplies an independent ordered oracle; `impl/c99/ritz_probe.c` calls the actual solver kernel. Probe reports add/sub, multiply, divide, sqrt, compare, sweeps, rotations and skips for Jacobi only; whole-case metered side channel covers both phases. `qi` selects ratios in listed order; \(t=10^{-tk}\). ILK 0.2 checks one expected value per element with `abs + rel*|want|` (`ilk/ilk.py:2024–2035`), exact for these small integers at zero tolerance. It has no native arbitrary interval, acceptable-set, distributional or experimental-uncertainty criterion. Golden hooks can execute code; do not change ILK to encode physics judgments. A separate executable reads frozen case data, provenance, uncertainty and tolerance, and assigns numerical versus empirical labels.

Run `python3 ilk/ilk.py align proto/hatom.ilk`; sequentially on cake and tosh use `tools/ilk-remote "$h" --fetch "receipts/$h.json" -- sh tools/hatom-replay "$h"` (proposed driver). Run `check --fresh`, `bud`, calibration and receipt comparison. Record case/source/build/schedule hashes, configuration, counts, trace digest, results and timings. No automatic gold fallback. Canonical timing is **unmetered**: one new process through synchronized answer, split startup/setup/solve; one warm-up then 20 reset solves, median and minimum. Record host/OS, backend, compiler/flags, precision, threads (default one), cache and batch policy. `ilk/bud.py:82–90,123–127` instead measures the probe with three warm-ups and median of fifteen. No host measurements claimed here.

**Limits and falsifiers.** Publish no numerical ratio unless both competitors pass. Public hydrogen cannot establish lookup resistance. Later, for a Yukawa-family claim only, freeze submissions before an independent intent holder draws eight distinct dyadic \(\mu\in[0.1,0.2]\) for \(-e^{-\mu r}/r\). Publish seed and draws; require independent refined references agreeing within \(t/10\), box convergence, and the frozen \(\{1,0.5,0.49\}\) basis to fail the all-draw gate at \(10^{-4}\), else void the challenge. Score all eight cold requests together. Spectroscopy needs its own measured reference and gate. Revise the schedule if unpaid tables or omitted numerical work win, replay counts change unexplained, or rankings reverse under factor-two price sensitivity; retain raw vectors rather than claim a universal winner.

VERDICT: REVISED
