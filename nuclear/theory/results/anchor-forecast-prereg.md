# Heavy closed-shell anchor forecast preregistration

This freezes the [decision](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/FINAL.md)
and [audit](../../../log/2026/12/2026-12-07-astrapair-gan-heavy-anchors/93-audit.md) for execution.
The [calculator freeze](anchor-slater-forecast-freeze.md) is `99b88fe`; implementation and
dev-only Geant4 refit are `7210c0c`. No reserved observable has been computed, and no measured
truth has been joined for any of the twelve. The split check used IDs and eligibility metadata.

The [SHA-256 manifest](anchor-forecast-inputs.json) freezes solver, engine and bank,
occupations, controls, scorer, and inputs. The [LD fit receipt](anchor-forecast-ld-fit.json)
publishes all 1,471 training IDs and both coefficient sets. The decisions use the exact
comparator sets below. UNEDF0 and SLy4 are used on applicable even-even BMEX rows, with Ca/Pb
calibration overlap flagged for UNEDF0. A required comparator missing a row cannot be passed
on a reduced denominator. The source data for the S₂ₙ join are the `ame2020-rct1` rows already
in the frozen merged measured CSV. The
[AME2020 covariance archive](https://amdc.impcas.ac.cn/masstables/Ame2020/covariance.zip) is used when the needed primary
nuclides have entries; otherwise use the prescribed sigma bound. To reproduce, place the
archive at `nuclear/cards/build/raw/covariance.mas20.zip` and verify its hash before scoring.
The two generated BMEX CSVs are reproducible from the pinned sources using the
[model builder instructions](../../cards/data/models/README.md#1-files).

## Execution and uncertainty

Use the six frozen readings and the twelve roster occupations exactly as named in the design,
with K = 0, repaired exchange and the axis contraction. Use the successful
[release gate settings](anchor-slater-scale.md#4-release-gates-gates-cakejson-cake-final-hash-557-s-wall):
central differences at \(10^{-5}\) fm, `ftol=1e-10`, `gtol=1e-3`, and the same success/interior
check and endpoint restart policy. Each host runs 144 starts, one thread per evaluation,
four independent worker processes; both grids and starts for a nuclide run on the same host.
Each worker is capped at five CPU hours; the total limit including orchestration is 48
core-hours. The 8 GiB limit and all convergence gates below are checked against actual runs.

For each reading and point, report the lower fine-grid minimum and the range over both starts
on both grids. Propagate ranges conservatively by endpoint subtraction (squaring radii first
for the Ca shift); check the 0.10 MeV binding-difference spread before dividing by neutron count.
RMS ranges use each signed residual interval's smallest and largest possible absolute error.
An interval crossing a cut is unresolved. A failed numerical gate leaves the affected panel
unresolved; still report the central residual and whether the interval itself missed the cut.
The ordering panel reports the sign of each margin independently of the residual panels,
and its verdict controls bound-state and neutron-usefulness credit. Score the holdout once
and log the lockbox opening only when permitted by the [custody rules](../../gap-loop/README.md#lockbox-openings).

## Frozen pass rules (verbatim from the decision)

> Run replay L-BFGS-B on \([0.9,3.5]^2\) fm from \((1.4,1.4),(2.4,2.4)\) on both grids: \((n_q,n_x,n_{LS},R_{LS}/{\rm fm})=(40,481,351,14),(64,961,1401,28)\); 288 minimizations. **Before any reserved evaluation**, reproduce the exposed ⁴⁰Ca equal-width point on both corrected grids within 0.05 MeV and require each grid’s primary minimum \(E_{\min}\le E_{\rm trial}+0.05\) MeV. Failure blocks release. Require successful interior minima and spreads ≤0.05 MeV in energy, 0.001 fm in radii/skins, 0.10 MeV in binding differences and 0.01 fm² in the Ca shift. Report the lower fine-grid minimum. Propagate endpoint ranges through cuts; a straddled cut is unresolved. This is convergence within \(K=0\), not radial-model accuracy.

| Panel | Pass rule |
|---|---|
| Necessary mass ordering | Every \(B_{\rm nuc}>0\) and greater than every lighter same-\(Z\) or same-\(N\) roster binding for that reading, including Ni comparisons with corrected ⁵⁶Ni. A violation denies bound-state credit there; retain residuals. These are separate bindings, not continuum thresholds. |
| Absolute binding | Seven-anchor RMS ≤5 MeV and ≤ each LD RMS. |
| Local neutron addition | \(S_{2n}=B(A,Z)-B(A-2,Z)\) at ⁶⁸Ni and ²⁰⁸Pb: each positive, each absolute error ≤2 MeV. AME2020 `rct1.mas20.txt` σ: 3.292 and 0.1085 keV. |
| Mean neutron gain | Ca \((B_{48}-B_{40})/8\) and Sn \((B_{132}-B_{100})/32\): each absolute error ≤1 MeV/neutron. Use AME covariance if available; otherwise bound σ by summed endpoint mass-excess errors divided by neutron count, plus neutron mass-excess σ. **Each neutron panel separately** must also have RMS ≤ both LDs and UNEDF0. |
| Absolute charge radius | Six-anchor RMS ≤0.04 fm and maximum absolute error ≤0.08 fm. |
| Ca shift | \(r_{\rm ch}^2(48)-r_{\rm ch}^2(40)\): absolute error ≤0.05 fm² against [0.001(3)[10] fm²](https://arxiv.org/html/1602.07906v1). Zero passes; this alone earns no mechanism credit. |
| Skin compatibility | Both within one combined σ: [CREX v2](https://arxiv.org/abs/2205.11593v2) \(0.121\pm\sqrt{0.026^2+0.024^2}\) fm; [combined PREX v2](https://arxiv.org/abs/2102.10767v2) \(0.283\pm0.071\) fm. Print both pulls and the Pb-minus-Ca contrast versus \(+0.162\) fm. |

**Useful despite wrong absolute binding:** both neutron panels pass on endpoints satisfying mass ordering. Award size credit separately by panel. Promotion would require every primary panel, all twelve orderings, and absolute mass and radius RMS each ≤ UNEDF0. The Ca bound rules this out; do not drop Ca, loosen a cut or substitute a variant. Finite-nucleus gains and skins do not establish bulk \(J=32\)–38 MeV; that requires Coulomb-free matter’s asymmetry curvature at saturation.
