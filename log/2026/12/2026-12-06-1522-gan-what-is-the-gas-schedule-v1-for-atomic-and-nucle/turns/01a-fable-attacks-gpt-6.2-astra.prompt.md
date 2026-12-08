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
**Adopt `gas/1` as a price on executed numerical work, not on instructions, seconds, or solver names.** Start with a hydrogen transition under a nonrelativistic model. Dirac radial discretization adds a second problem—certifying the physical eigenstates—before we know whether the meter works. The schedule should apply unchanged to a later nuclear case; its usefulness there is untested.

### Meter and prices

Count logical scalar operations by phase, kernel, operation and **working** precision. For owned code, increment checked integer counters on the executed path. A fixed straight-line loop may increment once by its actual trip count times its audited body vector; charge early exits, retries and rejected steps as executed. A NumPy oracle independently reconstructs the vector. Neither tensor shape alone nor an iteration count is a receipt.

| Class | Binary64 gas per scalar operation |
|---|---:|
| Add, subtract, multiply | 1 |
| Multiply-add, fused or not | 2 (one multiply and one add) |
| Divide, square root | 4 |
| `exp`, `log`, `sin`, `cos`, general real `pow` | 32; retain function name |
| Numerical compare, including min/max selection | 1 |
| Sign change, abs, conversion, branch, address/index/control arithmetic | 0 |
| Memory movement, allocation, I/O, synchronization | 0 |
| Iteration, callback, kernel invocation | 0; retain counts for audit |

These are conventions. Charge vector lanes doing numerical work, including computed padding, not issued instructions or inactive lanes. Price binary32 at ½, binary64 at 1. For owned double-double routines count their constituent binary64 operations, **not** a second ×16 surcharge. For declared multiprecision arithmetic store operation and actual working bits including guards; use \(\max(1,p/53)^2\) as an explicitly **modelled** multiplier, not measured limb work. Keep exact rational totals. Archive raw counts so repricing needs no replay unless the new schedule needs a previously unrecorded class. Integer arithmetic implementing the numerical method, unlisted special functions, or material work shifted to unpriced conversions/bit tricks are **unsupported**, not free.

**Libraries:** a whitelisted elementary function is the priced primitive, irrespective of libm. For a larger routine accept exact counts only for an audited version/path with observable dimensions and loop counts sufficient to reconstruct them. Otherwise log library, version, routine, flags, sizes, callbacks/iterations if exposed. A documented formula yields a separate *estimated* subtotal with formula ID; absent such evidence the subtotal is *unknown*. Thus quadrature callbacks can be counted without pretending the SciPy controller is free; LAPACK eigenvalues and `mpmath` special functions do not acquire exact prices from their names. Any unknown or estimated numerical work excludes the total from the exact leaderboard.

### Comparison contract

- Default workload is **one cold request**: `setup + solve`. Setup includes deriving constants, constructing grids, quadrature nodes, bases and tables; solve includes the work to return the observable in its requested units. Record bytes loaded and setup wall time even when loading carries zero gas. Only a separately preregistered batch may amortize setup over its actual queries.
- Freeze a case hash covering inputs, units, allowed external constants/data, observable, accuracy test, reuse policy and search grid. Publish all attempted configurations and failures. Gas-to-tolerance is the **minimum accepted total on that grid**, not a proof of a global optimum. Keep tuning cost separate. Compare theories against the same empirical gate; agreement with *different theories’ own oracles* does not establish equal physical accuracy.
- Require provenance and reproducible build debit for every problem-specific table, fitted coefficient set or cached intermediate. Reading a previous result is `lookup`, not a solve; unknown construction cost means no rank. Keep reference answers inaccessible to solvers; audit source and challenge implementations with changed quantum numbers/parameters after freezing them. A general analytic formula is admissible; an answer literal disguised as a constant is not.
- Same-work replay requires identical algorithm/configuration, phase vectors by precision, iteration counts and decision-path digest across portable C99 and Python. Require numerical outputs within case tolerance, not bit-identical eigenvalues. Disable contraction/fast-math in the baseline and fix reduction order. SIMD/GPU may claim parity only after replay; log first differing decision or operation and the backend. A fully counted different algorithm/path gets **its own** method-cost receipt, never the portable parity badge; unexplained host-dependent paths get no host-independent score.

### First replay

Freeze infinite-mass, point-Coulomb hydrogen \(1s\to2s\), gap in Hartree, with relative error ≤`1e-4` on **each level and the gap** against \(-1/(2n^2)\). This prevents cancellation from buying acceptance. Reduced mass is a second case hash.

1. Evaluate the general level formula at both requested \(n\)'s and subtract: order ten scalar operations.
2. Solve the \(s\)-wave radial Schrödinger tridiagonal on \([0,64]\) bohr, zero endpoints, second-order centered differences, \(N=255,511,1023,2047,4095,8191\) interior points. Find eigenvalues one and two by 32 Sturm bisections each on `[-1,0]`; freeze a near-zero pivot safeguard and count its tests. At \(N=4095\), expect **262,080 pivot visits**, about that many divides, order \(10^6\) gas, plus setup. These are predictions, not timings or passing results.
3. Independent basis challenger: Ritz functions \(r e^{-a_i r}\), \(a_i\) logarithmically spaced from 0.13 to 3.7 for sizes 4, 6, 8, 10. With \(s=a_i+a_j\), overlap is \(2/s^3\), Hamiltonian \(a_i a_j/s^3-1/s^2\). Charge matrix construction, Cholesky reduction and owned cyclic Jacobi rotations; preregister a 30-sweep limit and residual check. Expect \(O(m^2)\) entry pairs and \(O(m^3)\) arithmetic per full sweep; reject failed conditioning/convergence. Start with methods 1–2, not a guessed price for `eigh`.

### ILK stops at implementation fidelity

Example block inside a sentence in proposed `proto/hatom.ilk/spec.ilk`:

```text
-- col radial_grid : out f32 r[N] · int N
\in     interior radii in bohr for the 64-bohr radial box
\law    r[:N] = (np.arange(N, dtype=np.float64) + 1) * (64.0 / (N + 1))
\ev     rand 6: N ∈ {255, 511, 1023, 2047, 4095, 8191} · tol abs 0, rel 0
\bud    N=255 · N=4095
\cap    leaf · writes r · no syscalls, no globals · pre: N+1 a power of two from 256 through 8192
```

These dyadic coordinates are exact in f32; widen for the binary64 solver. `SIG_PARAM` in `ilk/ilk.py` has no f64 array ABI. `run_cell` checks `abs + rel*|want|`: a symmetric value interval, not a native arbitrary interval, acceptable set or distribution test. Random **inputs** aren't distributional acceptance. `dllm.ilk` near-ties use custom golden logic. Keep gas as an exact integer **sidecar** of a metered build, not floating column outputs. No ILK change.

A separate case checker owns frozen references, uncertainty, tolerance, provenance, exclusions and labels. For the later physical comparison, [Parthey et al., v1, 2011-07-15](https://arxiv.org/abs/1107.3101) report the hydrogen hyperfine centroid **2,466,061,413,187,035(10) Hz**. Freeze the constants and conversion before comparison; a numerical pass does not certify spectroscopy or account for omitted recoil, relativistic and QED effects.

**Cheapest check:** implement `impl/c99/radial_grid.c`; run `python3 ilk/ilk.py align proto/hatom.ilk`, then NumPy-environment `check` and `bud`. Replay the two-method case serially via `tools/ilk-remote` on cake and tosh; report missing hosts, never automatically use gold. Time the **unmetered** equivalent: one fresh process start-to-answer with setup split, then one warm-up and 20 reset solves, synchronized through result availability; report median/min, host, OS, backend, flags, precision, threads (one by default), cache policy. Batch tiny solves with disclosed batch size. `\bud` times warm cells, not this protocol.

Reject v1 if a hidden table wins, identical portable paths disagree in counters, or removing instrumentation changes decisions. Revise prices or report vectors without a winner if rankings reverse under modest repricing; extend coverage if opaque work prevents comparing the pilot methods. No replay or timing is claimed here.

VERDICT: PROPOSAL