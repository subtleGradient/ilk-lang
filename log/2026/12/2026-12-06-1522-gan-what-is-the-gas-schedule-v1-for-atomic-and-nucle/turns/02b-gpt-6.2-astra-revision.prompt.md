You are side B (gpt-6.2-astra); the other side is fable.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
### Objection ledger

- **B1 — conceded on lookup; rebutted on analytic knowledge.** Public hydrogen alone cannot distinguish computation from memorization. A basis derived from \(Z/n\) is legitimate *model-informed* work, not evidence of a general eigensolver. Separate calibration from a blinded generalization test; give fitted artifacts an explicit debit.
- **B2 — conceded.** The reported 20-bohr, 16-bisection counterexample invalidates a method-wide minimum, not the 64-bohr receipt. Search box, spacing, and iteration count independently. Publish supersedable upper bounds at two tolerances.
- **B3 — conceded and fixed.** `run_cell` supports exact small `i32` outputs. Use a metered Sturm test column **and** a whole-case receipt; provide a fetch and comparison command.
- **Minor 1–6 — fixed.** Separate numerical and empirical gates; require bit-identical portable brackets; remove host-libm exponent generation; guard zero rotations; distinguish padded tiers; require two numerical competitors before claiming the meter discriminates; expose zero-price work. I have not independently reproduced the attack’s timings, fitted-basis costs or convergence results.

### Decision: `gas/1`

Gas prices **executed logical scalar numerical operations** in an identified algorithm. In owned code, increment checked counters on the executed path, or add actual trips × audited body vector for a uniform loop. Include rejected steps, convergence tests and retries. Iteration count alone is not a price.

| Primitive | Binary64 gas |
|---|---:|
| Add, subtract, multiply | 1 |
| Fused or unfused multiply-add | 2: one multiply and one add |
| Divide, square root | 4 |
| `exp`, `log`, `sin`, `cos`, general real `pow` | 32 each; retain name |
| Numerical comparison, min/max selection | 1 |
| Abs, negate, conversion, control/index arithmetic, branch | 0 |
| Memory traffic, allocation, I/O, synchronization | 0 |
| Iteration, callback, kernel entry | 0; report counts |

Count evaluated lanes, including computed padding. Store phase × kernel × operation × **working precision**, plus logical conversions, integer work by purpose, iterations and input bytes. Don’t count the accountant. Integer/bit manipulation implementing numerical arithmetic, conversion-based arithmetic and unlisted special functions are **unsupported**, not zero-cost substitutes.

Binary32 costs ½; binary64 costs 1 times the table. Expand owned double-double into actual binary64 primitives. For opaque arbitrary precision, record actual working bits including guards; price recognized arithmetic at \(\max(1,p/53)^2\) times binary64 in a **modelled** track. Unknown guard precision means unknown cost. These are conventions, not speed ratios.

Whitelisted elementary calls are indivisible primitives. For LAPACK, SciPy controllers or `mpmath`, exact-track credit requires audited version, algorithm, dimensions and sufficient path information to reconstruct executed counts. Otherwise separate counted callbacks from internal work, recording version, options and either a named size/iteration formula with estimated subtotal, or `unknown`. Never double-charge callbacks. Any estimated or unknown work precludes an exact-total ranking. Keep raw vectors for repricing.

### What qualifies for comparison

One cold request pays **setup + solve**. Setup derives constants, grids, nodes, tables and matrices; solve returns the requested units. Reading allowed data costs bytes/time but zero arithmetic. Debit reproducible construction of problem-specific cached or fitted artifacts, including fitting against answers; otherwise label `lookup/unranked`. Only a declared batch amortizes setup. Search expense is disclosed separately, not erased or charged on every subsequent solve.

Freeze workload, units, allowed inputs, reuse, tolerance, reference and checker hashes separately from submission/configuration hashes. For each tolerance report the **least gas observed among submitted passing configurations**, all trials and failures, not “the cost of the method.” New preregistered configurations can supersede that upper bound. Compare theories only against the *same external gate*.

Public Coulomb results are calibration only. Require a source/input manifest, no solver access to references, and classification as analytic, model-informed basis, generic discretization or lookup. For a **general solver** claim, freeze code/configuration before revealing eight distinct seeded screening parameters \(\mu=k/2^{20}\), \(0.005\le\mu\le0.03\), for \(V=-e^{-\mu r}/r\) in atomic units. Same configuration must pass both levels and gap on **every** draw; score sum of eight independent cold requests. Commit seed hash first, publish seed afterward; superseding challengers need fresh common draws for head-to-head claims. Use independent high-precision radial shooting references cross-checked with box/precision refinement and a second discretization to within tolerance/10; unresolved reference means no score. This tests generalization, not intent: no finite challenge proves absence of lookup.

### First replay

Infinite-mass nonrelativistic point hydrogen, \(1s,2s,E_{2s}-E_{1s}\), Hartree. Require each relative error ≤\(10^{-4}\), separately \(10^{-6}\). Analytic reference \(-1/(2n^2)\) gives gap \(3/8\); the closed-form implementation costs order ten operations and is a harness control, not independent confirmation.

- **Grid:** Dirichlet endpoints, centered radial differences; search \(R=\{20,32,64\}\), \(h=2^{-j}\), \(j=4,\ldots,10\), \(N=R/h-1\), and 16, 24, 32 bisections per level on `[-1,0]`. Return bracket midpoint. In Sturm recurrence replace \(|p|<2^{-450}\) by \(-2^{-450}\) before sign count/division. At \(R=64,h=1/64,32\) steps there are exactly 262,080 pivot visits and 262,016 recurrence divides: order \(10^6\) solve gas, **not** a measured minimum.
- **Ritz:** use \(r e^{-a_i r}\), \(a_i=2^{-3}q^i\), generate by repeated multiplication, \(q=2,\sqrt2,\sqrt{\sqrt2}\), sizes 4, 6, 8, 10, 12. Charge generation. With \(s=a_i+a_j\), \(S=2/s^3,\ H=a_i a_j/s^3-1/s^2\). Cholesky-reduce, symmetrize, use lexicographic cyclic Jacobi, skip exactly zero off-diagonals. Stop after a sweep at \(\|\mathrm{off}(A)\|_F\le t\|A\|_F/100\) for target \(t\); reject nonpositive pivots, nonfinite values, 30-sweep exhaustion without convergence, or generalized residuals exceeding \(t/100\) relative to \(\|Hv\|+|E|\|Sv\|\). Expect \(m(m+1)/2\) entry pairs and \(O(m^3)\) operations per sweep. No assumed pass. Both numerical methods must pass before publishing a ratio.

Reduced mass and Dirac physics get distinct case identities. The empirical checker separately compares the hyperfine centroid in Hz to [Parthey et al., v1, 15 July 2011](https://arxiv.org/abs/1107.3101v1), **2,466,061,413,187,035(10) Hz**, with frozen conversion constants, uncertainty and preregistered empirical tolerance. A numerical pass is not a spectroscopy pass.

### ILK boundary and replay

Proposed `proto/hatom.ilk/spec.ilk` test column inside a sentence:

```text
-- col sturm_probe : out i32 cnt[1] · out i32 ops[6] · int N · int k
\in     count radial eigenvalues at shift -k/256 in the 64-bohr box; expose recurrence work
\law    cnt[:1] = probe(N,k)[0]
        ops[:6] = probe(N,k)[1]
\ev     rand 12: N ∈ {255,1023,4095}; k ∈ {16,32,64,128} · tol abs 0, rel 0
\bud    N=255 k=32 · N=4095 k=128
\cap    writes cnt ops · no globals · pre: positive N and 0 < k < 256
```

`impl/c99/sturm_probe.c` constructs the fixture and calls the **same** recurrence used in solve; `ops` covers recurrence only (add/sub, mul, div, compare, guarded pivots, visits). Full receipts also charge fixture-equivalent setup once. `hooks.py:law_helpers(np)` supplies independent binary64 `probe`. `ilk/ilk.py:1917–2035` supports the domains and exact i32 comparison; no f64 array ABI is needed. Ordinary `\ev` checks `abs + rel·|want|` around one expected value. No native arbitrary interval, acceptable set, statistical distribution, experimental uncertainty or physics label; custom golden hooks can run code, but the separate case checker owns those decisions. `\cap` documents scope; `\bud` times warm cells, not cold physics requests.

Proposed commands **after implementation**, not executed:

```sh
python3 ilk/ilk.py align proto/hatom.ilk
mkdir -p receipts
for h in cake tosh; do
  tools/ilk-remote "$h" --fetch "receipts/$h.json" -- sh tools/hatom-replay "$h"
done
python3 tools/hatom-compare.py receipts/{cake,tosh}.json
```

`hatom-replay` runs `ilk check proto/hatom.ilk --fresh`, `ilk bud proto/hatom.ilk`, then the case driver with NumPy (cake: `nix develop -c`; tosh: shared venv). JSON includes source/build/case/schedule IDs, configuration, vectors, derived constants and brackets in hex, decision digest, acceptance and timing. Compare exact vectors, paths and portable grid brackets across Python/C99 and hosts under round-to-nearest binary64, fixed order, no contraction/fast-math. Verify timed and metered decisions match. Record first divergence; padding, different sweeps or algorithms get distinct receipts, not parity. Unexplained divergence gets no portable score. Missing host is missing evidence; never dispatch automatically to gold.

Time unmetered: one fresh process through answer, split startup/setup/solve; one warm-up then 20 reset solves, synchronize through result availability, report median/min beside gas, host/OS, backend, compiler/flags, precision, threads (default one), cache and batching policy.

Reject exact scoring on overflow, parity failure, unpaid fitted data or instrumentation-dependent decisions. If either numerical method stays opaque, blinded lookup wins, or halving/doubling a price class reverses the winner, publish vectors and the limitation rather than a universal ranking. No host replay or nuclear validation is claimed.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**One objection blocks: the blinded challenge, at the plan's own screening range, is passed by the hydrogen-memorised basis it was built to catch.** The rest of the plan is sound and I found nothing else that blocks.

Shell was denied this session, so I ran no `ilk align` or `check` and nothing on cake or tosh. The numbers below come from binary64 runs in the JS sandbox with my own op accounting, not the plan's canonical counters.

## What the plan gets right

- **Concessions.** B1–B3 are real fixes, not rewording.
- **The ILK block fits the grammar.**
  - `SIG_PARAM` accepts `out i32 cnt[1]` (`ilk/ilk.py:240`).
  - The 12-point domain runs exhaustively (`:1975`), and `tol abs 0, rel 0` is an exact compare (`:2033`).
  - The `\bud` line parses (`ilk/bud.py:24–37`).
- **Build and transport.**
  - ILK already builds with `-ffp-contract=off` (`ilk/ilk.py:940`).
  - `--fetch` exists (`tools/ilk-remote:61,126–129`).
  - `cmd_merge` works per (package, platform), so hatom records come home even though `ilk-remote` hard-codes `proto/mayaz.ilk` (`:2506–2517`).
- **The Ritz spec works.** No Cholesky rejection or 30-sweep exhaustion on any of the 15 configurations; all converge in 3–5 sweeps. Passing configurations exist at both tolerances.
- **The two-tolerance report is informative.** The grid-to-Ritz ratio moves from about 12 at 1e-4 to about 120 at 1e-6:

| Tolerance | Cheapest passing Ritz | Cheapest passing grid |
|---|---|---|
| 1e-4 | q=√2, m=8, ≈2.4e4 gas | R=20, h=1/64, 16 bisections, ≈2.9e5 gas |
| 1e-6 | m=12 (q=√2 or ⁴√2), ≈9.2e4 gas | R=32, h=2⁻¹⁰, 24 bisections, ≈1.1e7 gas |

## BLOCKING

### B1. At μ ∈ [0.005, 0.03] the Yukawa challenge cannot tell a memorised hydrogen basis from a solver

I ran the three-function basis from my last attack, `a = {1, 0.5, 0.49}`, on the plan's potential with exact Yukawa matrix elements `−1/(s+μ)²`. The reference was a Richardson-extrapolated finite-difference solve, which reproduces hydrogen to 5e-13.

| μ | 2s relative error | Gap relative error | Passes 1e-4? |
|---|---:|---:|---|
| 0.005 | 4.0e-5 | 1.3e-5 | yes |
| 0.0075 | 3.7e-5 | 1.2e-5 | yes |
| 0.01 | 3.3e-5 | 1.0e-5 | yes |
| 0.015 | 2.2e-5 | 6.6e-6 | yes |
| 0.02 | 1.1e-5 | 3.1e-6 | yes |
| 0.025 | 3.6e-6 | 9.8e-7 | yes |
| 0.03 | 6.6e-6 | 1.7e-6 | yes |

The 1s error is at most 1.7e-8 throughout. I checked seven values across the range, endpoints included, not all 26,000 draws; the error varies smoothly.

So the memorised basis passes every draw at 1e-4, at about 400 gas each. That is far below both honest methods.

The cause is the range. To first order the screening adds a constant +μ to the potential, so the wavefunctions barely move. The plan's own trigger ("blinded lookup wins") fires on its own design, and the plan would then award this entry the "general solver" claim.

The same basis fails once screening is strong enough to change the states:

| μ | Memorised basis, 2s error | Plan's q=√2, m=8 lattice, 2s error | Plan's grid (R=64, h=1/64), worst error |
|---|---:|---:|---:|
| 0.05 | 3.0e-4 | 4.1e-6 | 7.7e-5 |
| 0.1 | 9.7e-3 | 4.8e-7 | 8.0e-5 |
| 0.15 | 7.5e-2 | 4.8e-9 | 8.4e-5 |
| 0.2 | 4.3e-1 | 7.3e-10 | 9.0e-5 |

For these wider values my reference used coarser grids (h from 1/16 to 1/64), good to about 1e-8. That is not the independent high-precision reference the plan requires.

Two further weaknesses of the challenge as written:

- **The blinding is nominal.** "Commit seed hash first, publish seed afterward" does not say who holds the seed. In this repository the solver author and the seed committer are the same party, or agents under it.
- **Passing draws does not show generality.** A short perturbation series in μ also passes. The three-term series I checked gives 1s to 1.1e-6 and 2s to 2.1e-4 at μ = 0.03, so one more term clears 1e-4 at about 20 gas.

**Fix:**
- Move the range to roughly 0.1 ≤ μ ≤ 0.2. The grid passes thinly at 0.2 (9.0e-5), so check box size there.
- Add an executable validity check: a frozen negative control, the hydrogen-memorised basis, must fail the draws or the challenge is void.
- Derive the seed from something fixed after the freeze that the author does not choose, or have the intent holder draw it.
- Name the claim "passes the Yukawa-μ family", not "general solver".

## MINOR

1. **The ILK column certifies gas only where gas cannot vary.** In `sturm_probe`, `ops` depends on N alone, apart from the guard count. The only data-dependent gas in the workload is the Jacobi sweep and zero-skip count, and that sits outside the ledger in `hatom-compare.py`. A `ritz_probe` column fits ILK 0.2 with integer inputs only (`int m · int qi · int tk`, matrices generated inside), the same way the Sturm one does.

2. **`\bud` on the probe times the metered cell.** `bud.py:124–127` calls `ilk_<col>__<tier>` directly, which contradicts the plan's "time unmetered". Its protocol is also 3 warm-ups and a median of 15 with no minimum (`bud.py:82–90`), not the plan's 1 + 20 with median and min. Say which timing is canonical, or drop `\bud` from metered columns.

3. **The Ritz lattice still carries the answer.** Starting at 2⁻³ with q = 2 or √2 puts a = 1 and a = ½ on the lattice. Every configuration that reaches a = 1 has 1s error at rounding level (≤3e-15), including both √2 winners. The plan's classes exist; say that this configuration is "model-informed", or offset the start.

4. **The cheapest 1e-4 grid pass is a quantisation coincidence.** The answers −½ and −⅛ are dyadic points of the `[-1,0]` bisection. With 16 bisections the returned 2s midpoint is off by exactly 2⁻¹⁷ (6.10e-5 relative) at every step size I tried, from h=1/64 to h=1/1024. At R=32, h=2⁻¹⁰ the gap error is exactly 0, by cancellation. Use a non-dyadic bracket or a width rule tied to the tolerance.

5. **The 1e-6 grid result sits on the search boundary.** Only h = 2⁻¹⁰, the last grid point, passes. h = 2⁻⁹ fails the gap at 1.11e-6, and R=20 fails 2s at 1.0e-4. The Ritz q=√2, m=12 pass is also thin: 2s at 8.2e-7.

6. **The plan does not say what v1 delivers.** The task is `level: low` with a modest done-when. The plan adds a commit–reveal challenge, an independent reference with a second discretisation, and the Parthey checker. State that the hydrogen calibration replay on cake and tosh closes this task, and that the challenge and the empirical gate are later stages.

VERDICT: BLOCKING