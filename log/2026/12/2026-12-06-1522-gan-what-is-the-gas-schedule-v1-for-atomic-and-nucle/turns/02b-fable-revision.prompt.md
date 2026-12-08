You are side A (fable); the other side is gpt-6.2-astra.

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
**Checks this turn.** Shell is still denied, so no `python3` and no `ilk` ran. I read `ilk/ilk.py`, `ilk/bud.py` and `tools/ilk-remote`, and re-ran a counted prototype of the finite-difference cell in IEEE-double JavaScript. The numbers in §7 come from that prototype, not from repository code.

## Ledger

| # | Objection | Result |
|---|---|---|
| 1 | Held-out seed depends on the contestant | **Conceded.** `cell_hash` hashes build identity and implementation files (`ilk.py:1223–1238`). Fixed by freeze-then-reveal with saved input bytes (§4). |
| 2 | Value law cannot confer gas | **Conceded.** Inheritance is removed. Two separate flags, `counted` and `same_path`, plus a path digest (§3). |
| 3a | Limb sum loses exactness; `Eb` is not compared bitwise | **Conceded.** The checker compares in float64 (`ilk.py:2027–2034`). Laws now compare raw i32 words elementwise (§6). |
| 3b | `rand 24` gives 12 distinct tuples | **Conceded.** The cycle period is lcm(4,3,2,3,2,3) = 12 whatever the shuffle. Fixed with full-product lines, which `ilk.py:1975` runs exhaustively when the domain size is at most N. |
| 4a | No replayable 20× result | **Conceded.** The basis method and every ranking claim leave W0. |
| 4b | Scale law defeats fractional-Z anti-lookup | **Conceded and confirmed.** In my prototype, Z=2 at R=15 equals 4× Z=1 at R=30 exactly. Fixed by a provenance register, and ranking moves to a workload that is not scale-covariant. |
| 4c | Reduced mass missing from the kernel | **Fixed.** `Mn`, `Md` are inputs and the scaling is a counted `post` step. |
| 4d | Two passing rungs cannot be mandatory | **Conceded.** Convergence becomes a separate diagnostic. |
| 4e | Schrödinger is not the pilot | **Agreed.** W0 is meter calibration only. |
| 5 | Library and precision ambiguity | **Conceded.** `modelled>10%` and the Jacobi "error bar" are dropped, and precision leaves the mandatory key (§2, §4). |
| 6 | Remote command, timing, the 30× reading | **Conceded** (`tools/ilk-remote:90–108`, `bud.py:119`). Fixed in §5 and §8. |

**Status:** schedule v1 is a draft. W0 authorises a two-host calibration, not a ranking.

## 1. Schedule v1 (draft)

**Boundary.** Gas is counted per scalar floating-point operation of the algorithm as written in source. It is counted twice, independently:

- **Oracle:** a pure-Python scalar reference run on a counting number class.
- **C99 metered build:** one trip counter per basic block, multiplied by a static per-block cost table.

**Price list** (new file `proto/gas/schedule-v1.toml`; receipts store the vectors, total = dot product):

| counter | operation | price |
|---|---|---|
| `fadd` | + − | 1 |
| `fmul` | × as written | 1 |
| `ffma` | explicit `fma()` | 2 |
| `fdiv`, `fsqrt` | ÷, √ | 4 |
| `fcmp` | compare, min, max | 1 |
| `felem` | exp, log, sin, cos, atan | 32 |
| `fpow` | pow, atan2 | 64 |
| `tload` | read from a registered table | 1 |
| `iop` | integer op doing data work | 1 |
| `iter` | solver iterations (path record) | 0 |

- **Flat-priced primitives are conventions.** They are counted per call and are not labelled `modelled`.
- **Omitted, and said so:** other loads and stores, index arithmetic, branches, calls, allocation, I/O, cache, vector width, int-to-float conversion, negate, abs, copy, and the meter's own digest arithmetic.

**Precision.**
- Counters are partitioned by precision (`f64.*`, `f32.*`).
- Double-double written by us is counted at its primitive f64 operations.
- `f32` is priced ×0.5 by convention; it is untested, with band [0.5, 1].
- Arbitrary-precision library arithmetic is opaque work (§2).

**Headings.** Each has its own vector, and ranking uses the sum.
- `setup`: grids, matrix elements, runtime constants.
- `solve`: the iteration.
- `post`: scaling and unit steps.
- `precompute`: generating any shipped table, unamortised.
- Loading and parsing are uncharged.

## 2. Library calls and `not comparable`

- **Opaque work** is anything whose executed arithmetic we do not count: LAPACK, vendor BLAS, mpmath, `scipy.integrate` internals, `gamma`, `erf`.
- A receipt with opaque work has **no ranked total in v1**. It may carry a formula figure under `gas.estimate`, never summed with counted gas.
- A metered callback's integrand counts are reported as an exact lower bound.
- To be ranked, a method is built from our counted kernels.

Receipt flags:

- `gas.counted` ∈ {`executed-verified`, `cited-reference`, `estimate-only`, `none`}. `executed-verified` means this build's counters equal the oracle's.
- `gas.same_path` ∈ {`true`, `false`, `n/a`}: path digest equal to the reference's.
- `gas.rankable` is true only when counted is `executed-verified`, there is no opaque work, and no constant is `fitted` (§4).
- `gas.reason` ∈ {`path-divergent`, `different-algorithm`, `vendor-library`, `opaque`, `fitted-constant`, `unmetered`}.

A different, fully counted method is eligible for cost comparison; it just has `same_path = n/a`. Vector and GPU tiers are `cited-reference` (`unmetered`) until they carry their own counters. In `spec.ilk` this is a `\cap` line following the existing "labeled approximation (tier)" convention.

## 3. Determinism law

- **L1 counters.** The Python oracle and the C99 metered build agree elementwise on every counter, under every heading, on every evidence fixture, on cake and tosh. Tolerance 0.
- **L2 path.** Each metered cell emits a digest of its data-dependent decisions. For `h_fd` that is FNV-1a over the B Sturm counts, plus the number of non-finite pivots. It must equal the oracle's.
- **Fixed mode.** Kernels are written so that counters do not depend on data: every compare executes and there are no skipped rotations. Where that is impossible, the digest covers the branch and counters are compared as executed.
- **L3 values.** With only + − × ÷ √ on the path, `Eb` words equal the oracle's exactly on each host, and so across hosts. `CFLAGS` already has `-ffp-contract=off` and no `-march` (`ilk.py:940`). A libm call downgrades L3 to a stated tolerance.
- **L4 meter.** Metered and unmetered builds give identical `Eb` words.
- **Adaptive stopping.** Each build reports its own vector and digest; a mismatch is `path-divergent` with both recorded.
- **Evidence of cross-host equality** is per-host receipts holding hex words, fetched with `--fetch` and diffed. A checker PASS summary is not that evidence.

## 4. Comparison rule

**Key:** (case id and revision, frozen input-bytes hash, tolerance τ, schedule version). Precision is recorded, not keyed. A precision-constrained contest is a separately declared case.

**Freeze, then reveal.**
1. One commit freezes the case, the input generator, the aggregation rule (worst case over the family), τ, each method's source and its configuration ladder.
2. Then one seed is supplied from outside the methods: by the intent holder, or a public beacon round named in the freeze commit.
3. The generated input bytes and their sha256 are committed. Replays read the bytes.
4. There is no redraw. Implementation hashes go on the receipt, never into the selector.

**Reported figure:** least total gas among the frozen configurations that meet τ. Error here is numerical, measured against the model's exact or reference answer. "Next rung also passes" is a separate `converged` flag ∈ {true, false, n/a}. The number of rungs is disclosed.

**Ranking claim:** needs both sides rankable, and a ratio of at least 2 across the price band (div and sqrt ∈ [2, 16], elem ∈ [16, 64]). Otherwise the result is "indistinguishable under v1".

**Anti-lookup.** Every float literal, static array and structural choice (exponents, grid maps, sweep counts) is listed in a provenance register:

| class | meaning | effect |
|---|---|---|
| `conventional` | mathematical constant | none |
| `derived` | derivation cited, e.g. E ∝ μZ² | legitimate |
| `input` | permitted by the case | none |
| `fitted` | chosen while looking at the target or the exact answer | label **fitted**, unranked, no predictive credit |

- A script extracts the literal list mechanically. The classification is by review.
- Generated tables are charged under `precompute`.
- **Stated limit:** in a scale-covariant model, no held-out family can distinguish one fitted scalar from a computation. That is why W0 makes no ranking or prediction claim.

## 5. Wall time

`\bud` stays a regression tripwire only:

- It stores one median: 3 warm-ups and 15 calls for ordinary cells, a different protocol for golden drivers (`bud.py:82–90, 119`).
- It has no spread and no process-cold run.
- Its `os-arch` key lets cake and gold collide.

The protocol proper is a native unmetered driver, `demo/time_<workload>.c`:

- **Process-cold:** 5 fresh processes, exec to answer, each listed. This is named process-cold, not storage-cold.
- **Warm:** setup and solve timed separately. 3 discarded, then 30 samples, each batched to at least 100 µs, with the result consumed. Report min, median, p90.
- **Async backends** are synchronised before the clock stops.
- **Recorded:** host alias, CPU model, OS, compiler and flags, tier, precision, threads (1 unless declared), power source.

Gas and time are separate receipt blocks, and neither is derived from the other.

## 6. ILK mapping

New package `proto/atom.ilk`; helpers come from `hooks.py` (`law_helpers`, `law_sources`).

```
== hydrogen
\in     One electron in a point Coulomb field: a counted cell and its meter.

-- col h_fd : out i32 Eb[2] · int Zq · int Mn · int Md · int k · int l · int N · int Rq · int B
\in     k-th level of angular momentum l, charge Zq/1000, mass ratio Mn/Md: second-order differences on N
        uniform points to Rq/1000, B Sturm bisection steps from [-Z², 0], then E·(Mn/Md). Eb is the float64
        bit pattern as two words, low then high, split by shifts (ILK 0.2 has no f64 array).
\law    Eb = h_fd_words(Zq, Mn, Md, k, l, N, Rq, B)
\ev     rand 32: Zq ∈ {1000, 1731}; Mn = 1; Md = 1; k ∈ {1, 2}; l ∈ {0, 1}; N ∈ {64, 1000}; Rq = 30000; B ∈ {1, 40} · tol abs 0, rel 0
        rand 4: Zq = 1000; Mn ∈ {1, 1836152}; Md = Mn + (Mn > 1); k = 1; l = 0; N ∈ {2, 16000}; Rq = 30000; B = 50 · tol abs 0, rel 0
\bud    Zq=1000 Mn=1 Md=1 k=1 l=0 N=16000 Rq=30000 B=50
\cap    leaf · writes Eb · no syscalls, no globals · pre: N ≥ 2, B ≥ 1, 1 ≤ k ≤ N
        labeled: the law is the discrete algorithm, not the Coulomb spectrum

-- col h_fd_gas : out i32 Eb[2] · out i32 g[3, 10] · out i32 path[2] · int Zq · int Mn · int Md · int k · int l · int N · int Rq · int B
\in     the same cell, metered. g rows: setup, solve, post; columns in price-list order. path: digest, non-finite pivots.
\law    Eb = h_fd_words(Zq, Mn, Md, k, l, N, Rq, B)
        g = h_fd_count(Zq, Mn, Md, k, l, N, Rq, B)
        path = h_fd_path(Zq, Mn, Md, k, l, N, Rq, B)
\ev     (the two lines above)
\cap    leaf · writes Eb g path · no syscalls, no globals · pre: every counter < 2³¹ (the cell writes -2³¹ past it,
        so the law fails) · labeled: gas schedule v1 draft, never timed
```

Each evidence domain's size equals its N, so every tuple runs. This is checked against `SIG_PARAM` (`ilk.py:240`), the `int` scalar rule (`:255`), the multi-law loop (`:2024`) and derived `=` items (`:1958`). It is not yet run through `align`.

**What ILK 0.2 cannot express:**
- f64 arrays or float scalars; hence the word encoding.
- Intervals, sets of answers, distributions, or any cross-case statistic.
- Cross-column or cross-host laws.
- Per-output tolerances within one evidence line.
- Unpredictable seeds.
- Uncertainty, units, provenance, labels.

No grammar change is proposed.

**Left to `proto/atom/casecheck.py`** (reading a frozen case TOML):
- reference value ± u and its source;
- τ and the label;
- frozen input bytes and aggregation;
- the provenance register;
- pricing of vectors;
- the timing block;
- host receipts with hex words.

## 7. First workload

**W0 is meter calibration:** Schrödinger–Coulomb with (a) closed form and (b) `h_fd`. There is no basis method and no ranking.

Counted for 1S, Z=1, R=30, B=50:

| N | relative error | setup | solve | post | total gas |
|---|---|---|---|---|---|
| 1000 | 2.2e-4 | 12 020 | 349 903 | 5 | 361 928 |
| 4000 | 1.4e-5 | 48 020 | 1 399 903 | 5 | 1 447 928 |
| 16000 | 8.8e-7 | 192 020 | 5 599 903 | 5 | 5 791 928 |
| 64000 | 5.5e-8 | 768 020 | 22 399 903 | 5 | 23 167 928 |

- **Formulas the C99 build must reproduce:** solve = B(7N−2)+3 and setup = 12N+20.
- **Solve vector at N=16000:** fadd 1 600 052, fdiv 799 950, fcmp 800 000, fmul 51.
- **Convergence:** error falls 16× per 4× in N, i.e. second order.
- **No non-finite pivots** occurred in these runs.
- **Closed form:** 14 gas by hand count (fmul 2, fdiv 3).

Later workloads:

- **W1, the first ranked workload** (proposed, not prototyped): the same atom with a uniform-sphere nucleus of radius Rₙ. The answer depends on a continuous dimensionless μZRₙ with no scalar shortcut. A Gaussian-basis method joins with a recipe frozen before the reveal.
- **W2:** Dirac–Coulomb, the first test of counted double-double.
- The 1S–2S pilot and any experiment comparison belong to `task-nuclear-pilot-atom`.

**Revise the schedule if** a W1 ranking flips inside the price band, an inner loop is dominated by `felem`, or an integer-heavy method appears.

## 8. Falsifiers

1. **Non-deterministic:** `g` or `path` differs between cake and tosh, or between oracle and C99, at the same integers.
2. **Not bit-portable:** `Eb` words differ across hosts with no libm on the path.
3. **Meter perturbs:** metered and unmetered `Eb` words differ.
4. **Gameable:** a red-team kernel (one fitted scalar times μZ², or a post-reveal source edit) obtains `rankable = true`.
5. **Possibly uninformative:** time per unit gas varies more than 30× across method and rung points on one host. This triggers an investigation and a written cause, not an automatic memory price.
6. **Too expensive:** W0 metering takes more than three days.

**First step (half a day):**
- Write the counting class, the three helpers and both cells.
- Run `tools/ilk-remote tosh -- ilk check proto/atom.ilk --col h_fd_gas`, then the same on cake, with `--fetch` of the receipts and no gold fallback.
- Diff the hex words.

**Success:** both hosts pass at tolerance 0 with identical `Eb`, `g` and `path`, and one receipt per method shows separate gas and timing blocks.

VERDICT: REVISED


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**BLOCKING 1 — The calibration target omits work that its own schedule prices.** At `N=16000, B=50`, the four reported floating-point counters do sum to 5,599,903 gas. But a Sturm search must turn pivot signs into an eigenvalue count, then compare that count with `k` to choose a half-interval. That is integer **data** work, not indexing or digest bookkeeping. For `count += (pivot < 0)` on every pivot, the additions alone contribute another 800,000 `iop`, bringing solve gas to 6,399,903 *before* the interval decisions. A conditional increment gives a different, data-dependent vector. The Python counting-number class will not necessarily see either operation on ordinary Python integers. Freeze the actual recurrence and its integer charging rule, test one sweep by hand, then derive the formula. Do not require C99 to reproduce `B(7N−2)+3`. That requirement could make two implementations pass by sharing the same omission.

**BLOCKING 2 — The proposed kernel can return an eigenvalue where none exists.** Its `\cap` permits `Zq=1000, Mn=Md=1, l=0, k=1, N=2, Rq=750`. For the usual stated radial stencil with two interior points, `h=0.25`; the diagonal is `(12,14)` and the off-diagonal is `−8`. The lowest discrete eigenvalue is `13−√65 ≈ 4.937742`, outside `[-1,0]`. Fifty bisections in that interval cannot find it. Both hosts and the oracle could nevertheless return identical energy words. There is also a real zero-pivot case: change `Rq` to `6000`; `h=2` and the first diagonal is `−0.25`, exactly the second midpoint in the ground-state search. A scalar Python division by zero need not behave like the JS prototype.

Specify endpoints, boundary conditions, pivot/tie handling, valid mass and radius inputs, and a **bracket failure distinct from an energy**. Count the checks or explicitly assign them to the external validator. Add those two fixtures. [Reference LAPACK 3.12.1, `DLAEBZ`, `PIVMIN` and `IJOB=1`](https://raw.githubusercontent.com/Reference-LAPACK/lapack/v3.12.1/SRC/dlaebz.f) documents both safeguards: bounding tiny pivots and counting the eigenvalues inside the initial interval. This is a reference for the tests, not a request to introduce an opaque solver.

**BLOCKING 3 — “Same accepted accuracy” is missing precisely where it matters.** The comparison key contains `τ`, but §4 measures error against *the model’s* exact answer. That works between solvers of one model. Between theories, each could compute its own answer exactly while one misses the observable by orders of magnitude. Keep separate gates: (i) numerical fidelity to each stated model, (ii) acceptance against **one shared observable, independent reference, error metric and uncertainty rule** before any cross-theory ranking. Otherwise report separate costs, not comparable gas-to-accuracy. This distinction is explicit in `.tasks/task-nuclear-define-solved.md:16–21,36–44`.

Even W0 specifies no actual `τ` against the continuum answer: `tol abs 0, rel 0` checks the *discrete implementation*. Make W0 exercise selection without claiming prediction: for example, on the disclosed 1S fixture, provisionally set relative `τ=10⁻⁶` and the four listed rungs. The table **implies**, but does not verify, that `N=16000` is the least passing rung; the checker should emit that row and retain the rejected rows. Call this a retrospective calibration threshold, not preregistered evidence on those already examined results.

**BLOCKING 4 — A valid analytic shortcut survives the proposed W1 safeguard.** Continuous dependence on nuclear radius does not establish **resolvable** dependence. For the nonrelativistic 1S uniform-sphere case, the finite-size potential is nowhere more attractive than the point potential. The point 1S state is also a variational trial state for the sphere. Bounding its density inside the sphere by its central density and integrating the potential difference gives, in atomic units,
\[
0\le (E_{\rm sphere}-E_{\rm point})/|E_{\rm point}|
   \le (4/5)(\mu ZR_n)^2.
\]
At `μZRₙ=10⁻⁴` that bound is `8×10⁻⁹`. A method ignoring radius altogether can therefore pass a `10⁻⁶` total-energy test there, with no fitted constants and an entirely honest provenance register. The W1 domain and tolerance are unspecified, so this is a counterexample to the *design rationale*, not a claim about a completed run. Before freezing W1, run the point formula as a negative control. If it passes the family, acknowledge the cheaper solution or score the **finite-size shift** itself with an independently resolved reference. Do not call a legitimate approximation cheating.

**BLOCKING 5 — The advertised replay command cannot produce the success evidence.** The metered column’s literal `\ev (the two lines above)` is not a reference in ILK: `ilk/ilk.py:2318–2322` rejects unknown evidence kinds and zero cases. Expand it. Even after expansion, `ilk check ... --col h_fd_gas` skips `h_fd` (`:2268–2271`) and writes summary fields, not output words or timings (`:2323–2346`). `--fetch` copies an existing remote path; it creates no receipt (`tools/ilk-remote:118–129`). Run `align`, check **both** cells, then explicitly run a receipt driver against both symbols on the saved bytes and time the unmetered one. Fetch host-distinct paths and fail locally on missing files or mismatched words. The two-host C99 test is reasonable; there is no need for a GPU or gold. The gas task still lists two unresolved blockers, so keep this a proposed calibration, not a ratified standard.

**MINOR — State the ILK boundary more accurately.** A scalar interval `[a,b]` *can* be tested against its midpoint with absolute tolerance `(b−a)/2`, subject to representability; this follows directly from `ilk/ilk.py:2027–2035`. Arbitrary sets and distribution-level criteria are not first-class `rand` tolerance syntax. Package-specific golden hooks can execute custom checks (`:2350–2361`); keeping scientific acceptance elsewhere is a sound division of responsibility, not a limitation of Python. Also make `same_path=false` explicitly disqualifying for a **same-path portability claim**: the written `rankable` predicate does not consult it, and equal event totals need not imply the same decisions.

**What holds up:** Signed i32 words compared elementwise avoid the float64 counter-reassembly problem. Full-product fixtures really are enumerated (`ilk/ilk.py:1972–1982`). Separating opaque estimates, process-cold time, warm timing and source-level gas is defensible. The most important concession is not to pass off W0 as a spectroscopy prediction. Shell access was denied; I checked the arithmetic in JavaScript and inspected the repository and tagged LAPACK source, but did not run Python, ILK or either host.

VERDICT: BLOCKING