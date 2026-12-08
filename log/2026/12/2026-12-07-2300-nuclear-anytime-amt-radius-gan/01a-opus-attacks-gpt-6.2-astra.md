<!-- claude-agent/opus#high · attack · ses_dac276b22ffeS47Y7aR6naKeCL · 146 s -->

I checked the proposal against M05 at `03af72a`, the [M05 fast-kernel benchmark](nuclear/theory/results/m05-fast-kernel.md), the [M05 audit](nuclear/theory/results/m05-final-audit.md) and the files already in `nuclear/anytime/`. Shell access was denied partway through, so I ran nothing. Every number below comes from a file in the repository, cited by path. I did not open `dev.csv`, `final-dev.json`, or anything labelled forecast or lockbox. I read no experimental radius values.

## What the plan gets right

- **The radius formula matches the source.** It matches M05 L920 (`gp_e * b_raw * (|m_ik|² + 1.5b²)`) and L925 (the `/na` term and the CM correction `1.5b²/(4na)`).
- **The dressing matches.** λ uses `0.5(cfg[11]+cfg[12])` and `ETA_CAV_PKT`, as in L1210–1212. `R2_EP, RE2_N` are 0.8195² and −0.11699 (L65).
- **Screening and GCM are handled correctly.** The weight screen uses a maximum over the whole grid (L731–732). The seven-decimal representative keys match L738–740. In the GCM path the radius is `c0ᵀRc0` and λ comes from the original winner (L1208–1212).
- **The case labels exist.** `CORES` and `case()` are in `proto/m05core.ilk/m05core.py:167` and `:206`.
- **The M04 dressing is right.** `solve_hw_spectrum` (M04 L627–631) does use an I_Λ-derived σ̄ and `(n_n/n_p)·RE2_N`.
- **Two design choices are good.** Returning "configuration required" when no configuration is given is the right API. So is keeping fidelity tests separate from physical-accuracy tests.

## BLOCKING objections

**B1. Steps 1–2 and the GPU preview already exist. The plan neither cites nor reuses them, and it would produce a second handoff to the same author.**

- `nuclear/anytime/amt_radius.py`, `amt_check.py`, `amt_receipt.json` and `amt_radius.md` are untracked. They implement exactly this radius-only projection.
- `amt_radius.md` is already written to Binyamin ("Binyamin: for a specified tournament geometry, the Hamiltonian can be skipped entirely…"). It includes a one-line command, the pinned SHA, a statement of scope and a held-out split.
- **Receipt (tosh), radius-only projection against the unmodified upstream function:**
  - All nine winners, plus scale factors 0.96–1.04 for ²⁰Ne and ⁴⁰Ca, agree to about 1e-15 fm. Example: ⁵²Fe gives 3.6475770107829852 against 3.6475770107829857.
  - Cost is 3–18 ms per configuration against 0.05–13.6 s for the reference.
- HEAD `4e49449` already commits `tosh_amt.py`, the GTX 1080 direct-packet preview.
  - That preview is 0.054–0.150 fm below the projected radius (RMSE 0.116 fm).
  - CUDA setup took 137 ms.

The plan says its proposer "did not execute a solver". Its cheapest first step was done and receipted before this debate began. Spending tonight re-deriving it wastes the budget. Worse, Binyamin would get two competing `radius_only` artefacts with different conventions. The existing script sums all surviving rotations; the plan groups representatives and gates on their counts.

*Fix:*
- Adopt `amt_radius.py` as the base.
- Diff it against the plan's representative-grouping variant.
- Commit the untracked files.
- Spend tonight on B2.

**B2. The anytime axis refines the smallest error and leaves the largest one untouched. The 0.001 fm "stable" flag advertises precision that the state choice does not support.**

There are three sources of radius error, all from the repo's own model numbers, none from labels:

- **Quadrature (projection grid).** Compare the receipt's finalist-grid radii with the N=48 radii (benchmark, "Converged, printed winners, cake"):

  | core | shift (fm) |
  |---|---|
  | ¹⁶O | 0.000 |
  | ²⁰Ne | 0.010 |
  | ²⁴Mg | 0.006 |
  | ²⁸Si | 0.013 |
  | ³²S | 0.007 |
  | ³⁶Ar | 0.012 |
  | ⁴⁰Ca | 0.014 |
  | ⁵²Fe | 0.014 |
  | ⁵⁶Ni | 0.005 |

  The upstream printout rounds to 0.001 fm, so its last two printed digits are quadrature noise.
- **Scale selection.** The audit (L143–145) found the following:
  - Seven of nine printed winners sit on an edge of a three-point scale grid.
  - For six of those seven, the E_LOCV4 minimum lies outside the grid.
  - Minimising the scale shrinks the radii by 0.04–0.27 fm. ²⁰Ne goes from 3.021 to 2.822 at N=48.
- **Architecture.** For ²⁸Si the winning architecture itself changes.

So the hierarchy is quadrature ≈ 0.01 fm, scale 0.04–0.27 fm, plus a discrete architecture flip. An anytime solver that refines only the first, and flags "stable to 0.001 fm", will be read as a converged answer when it isn't.

The plan's line between "his" and "ours" also fails here. It says "a denser grid changes numerical resolution", and that a changed scale prior is ours. But his tournament chooses scale and architecture by minimising E_LOCV4 on the finalist or qualifier grid (L1159–1186). A converged grid can therefore change *which state his own rule selects*. If it does, a converged-grid radius at the printed configuration is neither his output nor his rule's output.

*Fix:* treat this as the actual contribution tonight, and make it a falsifiable test.
- Use the existing C kernel (cake: all nine at N=48 in about 10 s).
- Rerun his own three-point scale grid and his own architecture list at N = 6, 16, 32 and 48.
- Report whether the argmin changes.
- Report dr/ds at each winner, then a three-row error budget (quadrature, scale, architecture) per core.
- If the argmin is stable, the plan's line holds. If not, the handoff must say that his rule and his grid together determine his radius.
- Any "stable" flag must carry the scale and architecture conditions it holds under.

## MINOR objections

1. **The comparison baseline inflates the speed claim.**
   - The 9.44 s / 37.1 s figures are full projections, Hamiltonian included.
   - A radius-only kernel has to be compared with radius-only NumPy, which the receipt measures at 3–18 ms per configuration on the finalist grid.
   - With only nine distinct fixtures, a GPU has no consumer: `tosh_amt.md` measured 137 ms just for CUDA setup.
   - The GTX 1080's FP64 rate is about 1/32 of its FP32 rate (from memory of published specs; I did not re-check).
   - A batched GPU kernel only pays in a scale scan, and a scale scan needs the Hamiltonian anyway. Drop step 3, or move it behind B2.
2. **`20Ne@6` is not his finalist grid.** `golden_cases` uses `euler_grid_o3(n,n,n)`. Ne, Mg, Si and Ar use (6,5,6) upstream (L1131, `has_c3`). The two-row reproduction table must use (6,5,6), or it will not match his printout.
3. **The plan uses a reserved case.** The existing protocol reserves ²⁰Ne and ⁴⁰Ca as held-out transfer cases (`amt_receipt.json`, "held_out"). Using ²⁰Ne as a development fixture burns that split. Use ²⁴Mg or ²⁸Si as the second (6,5,6) fixture.
4. **The M04 path is not Hamiltonian-free.**
   - `solve_hw_spectrum` needs `h_base_mat` and `vls_mat` to obtain `c_st`. A "supplied full-K basis" alone is not enough; the mixing vector must be supplied too.
   - Also keep the `max(0.1, …)` clamp in L631. It is part of his operator, and dropping it changes the output.
5. **The exposure fence is incomplete.**
   - The audit table puts literal radius columns beside model radii (audit L131).
   - Anyone who chooses "printed vs variational" after reading it is not blind, so that choice must be frozen by rule, not by inspection.
   - `nuclear/anytime/` also holds the empirical project (`dev.csv`, `data.py`, `final-dev.json`). The handoff script should import nothing from that directory except the M05 path, and `--self-test` should assert this.
6. **The ranker imitates artefacts.** Training on "solver-generated choices" learns three-point-grid edge picks. The target should be the argmin of his objective over a declared generator, and that generator is ours. The plan also ignores the repo's existing `alpha-shape-gen-*` search-rule work. I did not read its results, so I cannot say whether it supersedes this step.
7. **The denoising step has nothing to correct.** Coarse-to-fine corrections are at most 0.014 fm and cost only milliseconds to remove by running one finer grid. The plan's own "compare against one more grid at equal latency" test will almost certainly drop it. Say so up front rather than budget it.

## A cheaper plan that does as well

1. Commit `amt_radius.*`. Add a `--grid N` ladder and the representative-grouping parity check.
2. Run the B2 argmin-stability and error-budget table with the existing `proto/m05core.ilk` kernel on cake. That takes minutes.
3. Send one issue containing:
   - the radius-only command;
   - the (6,5,6)/(6,6,6) reproduction rows;
   - the three-row error budget;
   - one question: is the three-point scale grid intended as the state prescription, or is minimisation intended?

That handoff is falsifiable and shorter, and it is his to dispute.

VERDICT: BLOCKING
