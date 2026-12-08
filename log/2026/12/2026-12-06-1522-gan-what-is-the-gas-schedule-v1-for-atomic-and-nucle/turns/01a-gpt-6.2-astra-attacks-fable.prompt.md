You are side B (gpt-6.2-astra); the other side is fable.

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
# Gas schedule v1 for atomic and nuclear calculations — proposal (side A)

**Could not check:** shell was denied, so I ran no `python3` and no `ilk`. Grammar claims come from reading `ilk/ilk.py` and `ilk/bud.py`. Counter magnitudes come from a counted prototype I ran in IEEE-double JavaScript, not from repository code.

**Where I depart from the prior:** the oracle counts executed operations instead of mirroring trip-count formulas; double-double is counted, not multiplied; gas belongs to a method, not a tier; no modelled LAPACK in ranked receipts; and the first workload is Schrödinger, with Dirac second.

## 1. Schedule v1

**Boundary.** Gas is counted per scalar float64 operation of the algorithm as written in source. It is a property of (method, configuration, workload), not of a binary; compiler CSE or contraction does not change it. It is counted two independent ways:

- **Oracle:** a pure-Python scalar reference run on a counting number class that increments a counter on each overloaded operation.
- **C99 metered build:** one trip counter per basic block, multiplied by a static per-block cost table.

The prior's "Python computes the same counts from loop trip counts" is the same model written twice and would agree while both are wrong. Here a wrong block table disagrees with executed arithmetic.

**Price list** (file `proto/gas/schedule-v1.toml`, new; receipts store the vectors, total = dot product):

| counter | operation | price |
|---|---|---|
| `fadd` | + − | 1 |
| `fmul` | × (as written, including ×0.5) | 1 |
| `ffma` | explicit `fma()` | 2 |
| `fdiv`, `fsqrt` | ÷, √ | 4 |
| `fcmp` | compare, min, max | 1 |
| `felem` | libm exp, log, sin, cos, atan | 32 |
| `fpow` | pow, atan2 | 64 |
| `fspec` | library gamma, erf, Bessel | 128, `modelled` |
| `tload` | read from a registered table | 1 |
| `iop` | integer op doing data work (RNG state, bignum limb, fixed point) | 1 |
| `iter` | solver iterations (path record) | 0 |

- **`ffma` = 2**, not 1, so contraction is gas-neutral.
- **Omitted, and said so:** other loads and stores, index arithmetic, branches, calls, allocation, I/O, cache, vector width, parallel communication, energy, and negate/abs/copy.

**Precision.**
- The unit is one float64 operation.
- Double-double written by us is counted at its primitive float64 operations, with no multiplier. The ×16 convention would hide whether honest double-double costs 10× or 25×.
- float32 is ×0.5 by convention; no v1 workload uses it, and it is flagged untested.
- p-bit library arithmetic, with w = ⌈p/53⌉: add w, mul w², div and sqrt 4w², elem 32w². It is `modelled` and reference-only in v1.
- Precision is part of the comparison key.

**Headings.**
- `setup`: grids, matrix elements, nodes, runtime constant derivation.
- `solve`: everything after setup.
- `precompute`: the metered cost of generating any shipped table, unamortised.
- Loading and parsing are uncharged.
- Ranking uses the sum of the three.

## 2. Library calls and `not comparable`

- **libm elementary functions:** flat class price. This is the only modelled charge allowed in a ranked receipt.
- **Callback libraries** (`quad`, `solve_ivp`): our integrand is counted exactly through a metered callback. The library's own overhead is a declared constant per evaluation, labelled `modelled`.
- **Opaque solvers** (LAPACK, vendor BLAS, mpmath): no gas ranking in v1. The receipt carries a formula estimate marked `modelled-formula` plus wall time. LAPACK does not report QL iteration counts, so the prior's "formula in reported iteration count" cannot be filled in honestly.
- **To be ranked, a method uses our counted kernels.** Bisection, Cholesky and Jacobi are each under 100 lines.
- **Calibration deliverable:** compare the textbook formula for our own Jacobi against its counted vector. That ratio is the measured error bar of `modelled`.
- **Recording:** receipt fields `gas.comparable=false` and `gas.reason` ∈ {`path-divergent`, `different-algorithm`, `vendor-library`, `modelled>10%`, `lookup`, `precision-mismatch`, `unmetered`}. In `spec.ilk`, a `\cap` line "labeled: gas not comparable (tier): reason", following the existing "labeled approximation (tier)" convention.

## 3. Determinism law

- **Comparable mode fixes iteration counts as integer parameters** (B bisection steps, S sweeps). Gas is then a pure function of integers and cannot vary by host.
- **L1 path and L2 counters:** the Python oracle and the C99 metered build must be exactly equal on every evidence case on every host. Tolerance 0.
- **L3 values:** C99 outputs are expected bit-equal across cake, tosh and gold when only + − × ÷ √ reach the output. `CFLAGS` already has `-ffp-contract=off` with no `-march` (`ilk.py:940`). A libm call on the path downgrades L3 to the `\ev` tolerance.
- **Metered and unmetered builds must agree bit for bit.** If they do not, the meter changed the work.
- **Vector and GPU tiers are not metered.** A tier that runs the same algorithm inherits the canonical vector by passing the value law. Padding lanes and speculative work are tier overhead, not gas.
- **A tier with a different algorithm is a new method.** It needs its own oracle, or it is `not comparable`.
- **Adaptive stopping is allowed.** Each tier then reports its path; a mismatch is recorded `path-divergent` with both vectors, and the portable tier's vector is canonical.

## 4. Comparison rule

The key is (case id and revision, workload-family hash, tolerance rung, precision, schedule version).

- **Gas to tolerance.** Each method preregisters a configuration ladder. The reported rung is the cheapest rung k where rungs k and k+1 both meet τ on the worst case of the family. Requiring k+1 rules out a lucky error crossing.
- **Error is numerical**, measured against the model's exact answer, not against experiment.
- **Selection and reporting use different points.** The rung is chosen on tuning points and reported on held-out points seeded from sha256(cell hash ‖ schedule version). There is no retune after a miss. The number of rungs tried is disclosed.
- **Ranking claims need a ratio of at least 2 that survives the price band** (div and sqrt ∈ [2, 16], elem ∈ [16, 64]). Otherwise the result is "indistinguishable under v1".

Anti-lookup:

1. The family includes non-physical continuous points (fractional Z, mass ratios). A table of answers cannot cover them; a closed form legitimately does.
2. Any static floating-point array over 16 entries is registered. A generated table is charged under `precompute`. An external table needs provenance in the case's permitted inputs.
3. A table whose content depends on the observable makes the receipt `lookup`: eligible for **reproduced**, never ranked.

**Residual hole:** a basis containing the exact eigenfunction (Slater ζ = Z/n) passes all three. Only widening the family (helium) exposes it. v1 records it as `informed-basis`.

## 5. Wall time

`\bud` is not enough. From `ilk/bud.py`:

- It does 3 warm-ups and stores only the median of 15 in-process ctypes calls.
- It has no cold run and no spread.
- It records no compiler or thread count.
- Its key is `…@<os>-<arch>`, so cake and gold are both `darwin-arm64` and overwrite each other on merge.

Keep `\bud` as a regression tripwire. The protocol proper is a native driver (`demo/time_<workload>.c`, unmetered build):

- **Cold:** 5 fresh processes, exec to answer, each time listed.
- **Warm:** 3 discarded, then 30 timed samples, each batched to at least 100 µs. Report min, median, p90.
- **Recorded:** host alias and CPU model, OS, compiler and flags, tier, precision, threads (1 unless declared), pinned or not, power source.
- Gas and time are separate blocks in the receipt, and neither is derived from the other.

## 6. ILK mapping

Example column block, new package `proto/atom.ilk`, with helpers from `hooks.py` (`law_helpers`, `law_sources`):

```
== hydrogen
\in     One electron in a point Coulomb field, three ways to one level.

-- col h_fd : out i32 Eb[2] · int Zq · int k · int l · int N · int Rq · int B
\in     the k-th level of angular momentum l for charge Zq/1000: second-order finite differences on N uniform
        points to Rq/1000 Bohr, then B Sturm bisection steps. Eb is the float64 energy (Hartree) as two int32
        halves, low first, because ILK 0.2 has no f64 array.
\law    Eb.astype(np.int32).view(np.float64) = h_fd(Zq, k, l, N, Rq, B)
\ev     rand 24: Zq ∈ {500, 1000, 1731, 2000}; k ∈ {1, 2, 3}; l ∈ {0, 1}; N ∈ {64, 1000, 4096}; Rq ∈ {20000, 60000}; B ∈ {8, 40, 60} · tol abs 0, rel 1e-13
\bud    Zq=1000 k=1 l=0 N=16000 Rq=30000 B=50
\cap    leaf · writes Eb · no syscalls, no globals · pre: N ≥ 2, B ≥ 1, little-endian
        labeled: model error is not in this law; the law is the discrete algorithm, not the Coulomb spectrum

-- col h_fd_gas : out i32 Eb[2] · out i32 g[4, 12] · int Zq · int k · int l · int N · int Rq · int B
\in     the same cell, metered: g rows are setup low and high, solve low and high, in 30-bit limbs
\law    Eb.astype(np.int32).view(np.float64) = h_fd(Zq, k, l, N, Rq, B)
        g[0::2] + 1073741824 * g[1::2] = h_fd_count(Zq, k, l, N, Rq, B)
\ev     rand 24: Zq ∈ {500, 1000, 1731, 2000}; k ∈ {1, 2, 3}; l ∈ {0, 1}; N ∈ {64, 1000, 4096}; Rq ∈ {20000, 60000}; B ∈ {8, 40, 60} · tol abs 0, rel 0
\cap    c99 only · writes Eb g · no syscalls, no globals · labeled: gas schedule v1, counters only, never timed
```

This parses against what I read: `SIG_PARAM` (`ilk.py:240`), `lhs = rhs` laws whose left side must start with an array name (`ilk.py:2030`), and `rand N` evidence with one `tol` per line.

**What ILK 0.2 cannot express today:**

- **f64 arrays or float scalars.** Arrays are `f32|i32|f16` and scalars are `int` only, hence the limb encoding. Adding `f64` is three table entries, but one sits in the hashed checker region (`ilk.py:2006`), so every existing PASS in every package would go stale. Defer it and bundle it with the next unavoidable checker edit.
- **Intervals and sets.** Only by encoding: an affine left side, or a helper that returns distance to the set.
- **Distributions or any cross-case statistic.** Worst case over a family, convergence order: each case is judged alone.
- **Cross-column or cross-tier laws.** Equality holds only transitively through the oracle.
- **Per-output tolerances** within one evidence line.
- **Unpredictable seeds.** They are fixed at `1000+i`.
- **Measurement uncertainty, units, provenance, labels.**

**Left to the acceptance checker** (`proto/atom/casecheck.py`, reading a frozen case TOML): reference value ± u and its source, the preregistered tolerance, the label, the held-out family, the rung search, pricing of vectors, the wall-time block, and host identity. I agree with the prior that a `golden` hook must not carry physics: a CODATA update would stale binaries, and "PASS" would conflate fidelity with truth.

## 7. First workload

**W0 is Schrödinger–Coulomb with a point nucleus and reduced-mass scaling, not Dirac.** Under one model:

- (a) closed form,
- (b) `h_fd` as above,
- (c) even-tempered s-Gaussian basis with our Cholesky and fixed-sweep Jacobi.

**Why not Dirac first.** Matrix Dirac needs kinetic balance against spurious states, and the naive float64 closed form has a cancellation floor (naive and stable 1S forms differ by 2.5e-12 relative in my check). Those are physics-pilot problems. Dirac is W1, where that floor becomes the first real test of the precision rule: a stable float64 form against counted double-double.

**Counted results for 1S, Z = 1** (solve gas under v1):

| method | configuration | relative error | counters | gas |
|---|---|---|---|---|
| (a) closed form | — | — | — | about 10 (estimate) |
| (b) finite difference | N = 1000, B = 50 | 2.2e-4 | | 3.5e5 |
| (b) | N = 16000, B = 50 | 8.8e-7 | fadd 1.6e6, fdiv 8.0e5, fcmp 8.0e5 | 5.6e6 |
| (b) | N = 64000, B = 50 | 5.5e-8 | | 2.2e7 |
| (c) Gaussian basis | n = 12 | 5.7e-6 | | 1.2e5 |
| (c) | n = 16 | 7.7e-7 | fmul 1.6e5, fadd 8.6e4 | 2.8e5 |
| (c) | n = 20 | 9.9e-8 | | 5.3e5 |

- Setup is at most 4% of the total in every row.
- At 1e-6 the basis wins by 20×, and by 13–47× across the price band, so the ranking is robust.
- **I hand-picked the Gaussian exponents while looking at the error.** That is exactly the tuning the held-out rule must stop, so these numbers are estimates.
- Every counter stays far below 2³¹; the limbs are headroom.

**Revise the schedule if** any pilot ranking flips inside the price band, an inner loop is dominated by `felem` or `fspec`, or an integer-heavy method (Monte Carlo) appears.

## 8. Falsifiers

1. **Non-deterministic:** the C99 gas vector differs between cake and tosh at the same integers, or the oracle and C99 cannot be made equal within a day.
2. **Meter perturbs:** metered and unmetered outputs differ bitwise.
3. **Gameable:** a red-team kernel (a table for Z ∈ {1, 2}, or exponents tuned on held-out points) gets a ranked receipt.
4. **Uninformative:** on one host and tier, time per unit gas varies by more than 30× across the six or more (method, rung) points. The omitted costs then dominate, and v2 needs a memory term.
5. **Too expensive:** W0 metering takes more than three days.

## Assumptions, first step, success check

- **Assumptions:** both compilers honour `-ffp-contract=off`; the hosts are little-endian; `task-nuclear-define-solved` keeps numerical error separate from physical agreement.
- **Cheapest first step (half a day, on tosh):** the counting class, the `h_fd` oracle and the unmetered C99 cell. Run `tools/ilk-remote tosh -- python3 ilk/ilk.py check proto/atom.ilk --col h_fd`, then the same on cake, and diff the `Eb` bits. A bit difference without libm kills L3 before anything else is built.
- **Success:** `h_fd_gas` passes at tolerance 0 on cake and tosh with identical vectors, and one receipt per method shows independent gas and timing blocks.

VERDICT: PROPOSAL