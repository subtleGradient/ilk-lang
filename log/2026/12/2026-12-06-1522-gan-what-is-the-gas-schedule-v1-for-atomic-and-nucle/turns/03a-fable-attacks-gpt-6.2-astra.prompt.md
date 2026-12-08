You are side A (fable); the other side is gpt-6.2-astra.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear/log/2026/12/2026-12-06-1522-gan-what-is-the-gas-schedule-v1-for-atomic-and-nucle.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What is the gas schedule (v1) for atomic and nuclear calculations, and where does ILK stop?

Task: `.tasks/task-nuclear-ilk-gas.md` (read it). Related: `.tasks/task-nuclear-pilot-atom.md`,
`.tasks/task-nuclear-worker-pool.md`, `ilk/ilk.py` (the docstring documents the ILK 0.2 format), existing packages
`proto/common.ilk/spec.ilk`, `proto/mayaz.ilk/spec.ilk`, `proto/dllm.ilk/spec.ilk`.

## Decision needed

A versioned, hardware-neutral "gas" schedule that lets two methods (or two theories) for the same observable be
compared by cost as well as accuracy, independent of the host; and the division of labour between ILK
(`\law`, `\ev`, `\cap`, `\bud`) and a separate executable acceptance check for physics cases.

1. **Metering boundary.** At what abstract operation boundary is gas counted: scalar floating-point operations
   (instrumented arithmetic), kernel calls with analytic cost formulas (loop trip counts × per-iteration cost),
   solver iterations, or something else? How are library calls (LAPACK eigen-solvers, `scipy.integrate`,
   `mpmath`) charged when their internals are not ours?
2. **Price list.** The charge per operation class (add/sub/mul, div, sqrt, transcendental, compare/branch, memory
   traffic, integer work) and what is deliberately omitted. How precision affects charges (float32, float64,
   double-double, arbitrary precision at p bits).
3. **Setup versus solve.** Whether table construction, quadrature-node generation, data loading and constant
   derivation are charged, and under which heading.
4. **Determinism across tiers.** What "the same gas for the same work" means for the reference Python, the C99
   tier, a vector CPU tier and a GPU tier; when a tier's gas is declared *not comparable* (e.g. a different
   iteration path due to rounding, a different algorithm, a vendor library) and how that is recorded.
5. **Comparison rule.** Gas may be compared only on the same workload, accepted accuracy and schedule version.
   How is "same accepted accuracy" enforced (gas-to-tolerance: the cheapest configuration of a method that meets
   the preregistered tolerance)? How do we stop a method from buying a low gas figure with a pre-tabulated
   answer (a lookup that costs one load)?
6. **Wall time.** The timing protocol reported next to gas: cold setup, warm repeats (how many, which statistic),
   host, backend, precision, thread count. `\bud` in ILK already times workloads; is it enough?
7. **ILK fit.** Which parts of a physics case belong in `spec.ilk` (`\law` is a NumPy float64 rule over random or
   golden inputs with a tolerance in `\ev`): can it express value tolerances, intervals, a set of acceptable
   outputs, a distribution? What stays in a separate executable acceptance check (reference measurement,
   uncertainty, preregistered tolerance, label)? Should gas be a column output, a side channel of a metered
   build, or computed by the oracle from the workload description? No change to ILK itself unless the pilots
   justify it.
8. **The first workload.** The smallest replayable workload that exercises the schedule end to end. My candidate:
   hydrogen-like energy levels three ways under one model (Dirac–Coulomb point nucleus, then with reduced-mass
   scaling): (a) closed form, (b) radial finite-difference or shooting solver on a grid, (c) a basis-set
   (matrix) method; gas for (b) and (c) at the cheapest setting that reaches a stated relative accuracy.

## My prior (the orchestrator's; attack it)

- Gas is **counted, not modelled**, wherever the code is ours: a metered build of each kernel increments a small
  vector of counters `{fadd, fmul, fdiv, fsqrt, ftrans, fcmp, iter}` at the source level (C macros and a matching
  Python oracle that computes the same counts from loop trip counts). Total gas is the dot product with the
  price list; receipts store the *vector* and the schedule version, so a later schedule can re-price old runs
  without re-running. The metered build is separate from the timed build.
- Price list v1 (float64): add/sub/mul/fma/compare = 1, div = 4, sqrt = 4, transcendental (exp, log, pow, sin,
  cos, gamma) = 32 each; memory traffic, integer index arithmetic and branches are omitted and said to be
  omitted. Precision multiplier relative to float64: float32 × 0.5, double-double × 16, p-bit arbitrary
  precision × (p/53)², stated as a convention and not as a measured ratio.
- Library calls are charged by a declared formula in their size and reported iteration count (e.g. symmetric
  tridiagonal QL: c·n² per eigenvalue sweep), labelled `modelled`; a receipt whose gas is mostly modelled says so.
- Setup gas and solve gas are separate lines. Data loading is not charged, but any table that embeds
  problem-specific precomputation is charged at the gas it took to build, or the receipt is labelled `lookup`.
- Determinism: the C99 tier and the Python oracle must agree **exactly** on the counter vector for the same
  workload (they execute the same loop structure). A tier with a different iteration path reports its own vector
  and the reason; gas equality is a `\law`-style check, not a tolerance.
- Wall time: one cold run (process start to answer) and at least 20 warm repeats, report median and min, with
  host, compiler and flags, precision, threads = 1 unless declared.
- ILK holds the hardware-neutral numerical kernel contracts (a kernel's `\law` against the oracle with a
  numerical tolerance, `\cap`, `\bud`). The physics acceptance (reference measurement, preregistered tolerance,
  label) lives in a separate executable case checker that reads a frozen case file, because `\ev` tolerances
  describe implementation fidelity to the law, not agreement of the law with nature. Gas counters are extra
  outputs of a metered driver column, so the existing checker verifies them like any other output.

## Hard constraints

- Hosts: cake (M4, macOS, Nix), tosh (i7-7700K + GTX 1080, Linux), gold (M1 Air, last resort). Gas must be
  identical across these for the portable tier, or the difference explained.
- Portable baseline first: C99 with a NumPy float64 oracle. No dependence on hardware performance counters.
- The schedule must be cheap to implement for the pilots (days, not weeks) and versioned so it can be revised.
- It must not reward lookup tables or penalise honest high-precision work invisibly.
- Gas is never a proxy for wall time and the two are reported side by side.

## The answer must contain

1. The schedule v1: boundary, price list table, precision rule, setup/solve split, omitted costs.
2. The rule for library calls and for `not comparable`.
3. The determinism law (what must be bit-equal between tiers, what may differ).
4. The gas comparison rule including the anti-lookup rule and "gas to preregistered tolerance".
5. The wall-time protocol.
6. The ILK mapping: an example `spec.ilk` column block (signature, `\in`, `\law`, `\ev`, `\bud`, `\cap`) for one
   kernel of the first workload, written against the actual ILK 0.2 grammar in `ilk/ilk.py`, and what is left to
   the separate acceptance checker. Say plainly what ILK cannot express today.
7. The first workload, with expected counter magnitudes, and what would make us revise the schedule.
8. What would falsify this schedule (signs it is gameable, non-deterministic or uninformative).



===== CONTEXT FILE .tasks/task-nuclear-ilk-gas.md =====
---
id: task-nuclear-ilk-gas
level: low
status: pending
blocked_by: ["task-nuclear-define-solved", "task-nuclear-solution-standard"]
---

# Try ILK laws and a portable gas meter on a known case

Prototype a hardware-neutral signature and use `\law` for checkable
relationships, `\ev` for independently sourced evidence and acceptance
criteria, `\cap` for scope and preconditions, and `\bud` for timing workloads.
Check where ILK can express value tolerances, intervals, or multiple acceptable
outputs directly. Keep any richer acceptance check separate and executable
unless the pilots justify a change to ILK itself.

Define a versioned gas schedule at a common abstract operation boundary.
Specify what is metered (including solver iterations and library calls),
how precision affects charges, and whether setup and data loading are counted
separately. Capture operation counts as well as total gas; state which costs
are omitted. Compare gas only on the same workload, accepted accuracy and
schedule. Measure wall time separately with cold setup and repeated warm
trials identified. Record the host, backend, precision and thread count.

Done when a small replayable workload passes its law and shows deterministic
gas for the same work across available tiers, or records why a tier's gas is
not comparable. Demonstrate independent gas and timing reports.



===== OTHER SIDE'S PLAN =====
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