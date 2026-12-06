<!-- claude-agent/fable#high · revise · ses_db2eebc21ffeaZO8yufOIBEygN · 200 s -->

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
