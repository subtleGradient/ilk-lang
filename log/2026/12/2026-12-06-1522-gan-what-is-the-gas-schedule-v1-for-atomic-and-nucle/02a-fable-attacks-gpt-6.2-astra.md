<!-- claude-agent/fable#high · attack · ses_db2ebb047ffe1y6EWPx5lzROy6 · 355 s -->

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
