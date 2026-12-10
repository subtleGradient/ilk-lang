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
