# Amendments to the amtflow preregistration

[PREREG.md](PREREG.md) is frozen and is never edited. A correction is appended here before the runs it affects, as one dated entry: id, date and time, the text before, the text after, the reason, and whether any result had been seen. Every run records the amendment ids in force (`amendments` in `run.json`).

All three entries below were written on 2026-12-10 while [GOVERNING.md](GOVERNING.md) was being drafted, before the solver had any AMT term and before any campaign run. No result had been seen.

## A-001 (2026-12-10): level M2 has two declared readings

- **Before** (PREREG §2): one level M2, "his compliance throttle ν_eff = α_s ν … with OURS reading of Ma and M_s".
- **After:** M2 is run as M2a (all solenoidal velocity counts as material shear, α_s² = 1 − |u|²/v_s²) and M2b (shear load only where there is vorticity; GOVERNING §2). Where PREREG names M2 as a primary stratum, M2b is meant. M2a is secondary.
- **Reason:** his two texts define the load differently (CM l.199 along a streamline, PP l.155 through the Clebsch rotational part), and the choice moves the cavitated region from the core (M2b) to everything inside 2.46 fm (M2a).

## A-002 (2026-12-10): amplitude A2 is also run at M0 for readings R2 and R3

- **Before** (PREREG §2): "At M0 the two are the same flow in scaled units, so A2 is run only at M1 and above."
- **After:** that holds for R1 only. For R2 and R3, A2 is run at every level, M0 included.
- **Reason:** under R2 the ratio of the axial stream (v_s) to the swirl is 0.049 with A1 and about 1 with A2, so the two are different flows even in scaled units.

## A-003 (2026-12-10): what the swaps `X_tw` and `X_oval` compare; citation errata

- **Before** (PREREG §7.3): `X_tw` and `X_oval` listed as exchanges between `n` and `p`.
- **After:** the default `n` and `p` have one circular Gaussian core with no internal twist (his leading order). `X_tw` and `X_oval` are run on the 7-filament bundle core (GOVERNING §4), each kind with its own value and with the other's, and are compared bundle against bundle. The thresholds and the attribution rule are unchanged.
- **Reason:** a single axisymmetric core cannot carry a twist or an ellipticity.
- **Errata, sources only:** the closure values of η̄ are at NG l.657 (PREREG says l.660); the lobe cosines are at CM l.975–992 (PREREG says l.981–992); the landmark and curve tables are at NG l.296–312 and l.358–375.

## A-004 (2026-12-10, about 20:20 EST): the bundle core's ring has 12 strands, so that `X_tw` can exchange his twists

- **Before** (A-003, with GOVERNING §4): the bundle core has 7 filaments, one central and six at σ/√2, each Γ/7. The half-integer linking closes because the six are two-fold symmetric.
- **After:** one central filament of Γ/7 and twelve at σ/√2, each Γ/14. The ring's circulation, its radius and the mean profile are unchanged. It applies to every bundle core: R2, `bundle`, `X_tw` and `X_oval`. Comparisons stay bundle against bundle, at 12 strands on both sides. The thresholds and the attribution rule are unchanged.
- **Reason, geometric:** the twist is Tw = Lk − Wr, the writhe is fixed by the centre line, and Lk must be a multiple of 1/m for a ring that closes m-fold.
  - Asked: Tw = −0.0995 for his neutron and +0.1447 for his proton. `X_tw` exchanges them, so it needs Lk = −3.9005 + 0.1447 = −3.7558 on the neutron's curve and −3.6447 − 0.0995 = −3.7442 on the proton's.
  - Half-integer closure rounds these to −4.0 and −3.5, which are the knots' own values. `X_tw` is then the same initial condition as `bundle`, bit for bit, whatever the flow does.
  - Six strands closing at 1/6 reach Tw = +0.067 and −0.022, less than half of what is asked.
  - Twelve strands closing at 1/12 reach +0.1505 and −0.1053, within 0.006 turns. Twelve is the smallest multiple of six that does.
- **What had been seen when the change was made:** it was made at about 19:20 EST, while checking on the CPU that every planned run id builds. That check printed the same Lk for `n:bundle` and `n:X_tw`. By then one campaign run had been looked at, to 3 τ0: `n`, seed 1, primary stratum, with the single Gaussian core (besides smoke runs of at most 2 τ0, also single-core). No run with a bundle core existed at any strand count, so no flow outcome of `X_tw` could have been seen. This entry was written afterwards, when all five seed-1 runs had been seen (none with a bundle core).
- **Check at t = 0** (`bench/bundle_closure.py`, `receipts/bundle-closure.json`, float64, no flow computed):

  | Ring | Knot | Tw own → swapped | Vorticity changed by (relative L2) | Helicity changed by |
  |---|---|---|---|---|
  | 6, half-integer closure | n, p | no change | 0 exactly | 0 |
  | 12 | n | −0.0995 → +0.1505 | 0.92 % | +0.125 Γ² |
  | 12 | p | +0.1447 → −0.1053 | 0.92 % | −0.121 Γ² |

- **Limits, stated before any bundle run.** The swapped initial conditions do differ, far above round-off. But the difference in vorticity misses the 1 % we had set for this check just before running it, so its receipt says `passed: false`; the bar was not moved. Going from 6 to 12 strands at the same twist changes the vorticity by as much (0.84 % and 0.93 %). `X_tw` is therefore a small perturbation in this representation, and a null result for it would say little about a thicker or more strongly wound ribbon.

## A-005 (2026-12-10, about 20:45 EST): the negative control p_med against n, read with its scaled-box twin

**Written after seeing smoke results.** Smoke runs of the primary stratum (core lines at 0.25 τ0, `smoke_only`, never used in a verdict) showed the negative control failing from t = 0. In D_sh, n–p_med was 0.005–0.063, against an n–n′ chaos split of at most 3e-5 and an n–p distance of 0.56–0.89. The solver worker traced it to scaling: `p_med` is `n` scaled by 0.14 % (s = 0.706838 against 0.705865 fm, with Γ and ν from M_p). A `p_med` run whose box is scaled by the same factor matches `n` to about 1e-4. Because this entry follows those results, every cell it changes is labelled EXPLORATORY when the two readings disagree.

- **Before** (PREREG §6, §7.3): a stratum is valid only if `p_med` against `n` stays under the floor (chaos, numerical, mirror). If it exceeds the floor, the stratum is invalid until explained.
- **After:** the PREREG rule stays exactly as written and is reported. Beside it, an A-005 reading is computed:
  1. **Negative control.** Where p_med–n exceeds the full floor, the stratum counts as explained only if the scaled-box `p_med` run (box 4.0 × 0.706838/0.705865 = 4.005514 fm, run-id variant `box4.005514`), at the verdict's resolutions, matches `n` to D_sh ≤ 1e-3 up to t_untie. Otherwise the stratum stays invalid.
  2. **A fourth floor member.** The unscaled n–p_med distance, and |ln(m_p_med/m_n)| for scalars, joins the noise floor: the flow's sensitivity to a 0.14 % change of a parameter. This can only make a p–n difference harder to claim.
  3. **Topology after the first untying.** dmin, Wr, adet and ncomp after the first untying are not used as p–n effects, because a 0.14 % change moves them by order one. Lifetimes are used.
- **Reporting:** verdicts.py reports both readings side by side. A cell where they support different outcomes is EXPLORATORY.
- **Reason:** a 0.14 % change of scale should not count as a structural difference between kinds. The scaled-box run separates the scale from the shape.
- **Seen:** smoke runs only (primary stratum, N 192, seeds 0 and 1, up to about 3 τ0). No campaign run with core lines at 0.05 τ0 existed when this was written.
