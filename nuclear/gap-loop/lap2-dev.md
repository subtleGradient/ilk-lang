# Lap 2: development score after the frozen change

**The bounded continuation makes the dev gaps larger.** On the new roster
it overbinds all six measured dev cards and undershoots all four available
charge radii. No model or setting changed after this comparison.

| RMS, same dev rows | n | quartic before | bounded v1 after | secant control | best conventional |
|---|---:|---:|---:|---:|---:|
| Total binding (MeV) | 6 | 135.525 | 276.496 | 50.897 | 0.148 DZ28+RBF |
| Charge rms radius (fm) | 4 | 0.3946 | 0.6090 | 0.0896 | 0.0095 WS*-rch |

All three readings meet the numerical gates on these cards and the
[forecast](lap2-forecast.md). The [dev score](../theory/results/lap2-dev-score.json)
includes the evaluated values, sources, uncertainties and all conventional
residuals. The sixth binding card, ⁹⁴Sr, contributes the largest bounded
error (+654.46 MeV); the other five also overbind (+43.03 to +114.17 MeV).

**Why a cap can increase attraction.** As a dev diagnostic, keep the
quartic-minimizing widths fixed and replace only the even-channel energy
bank. The [probe](../theory/machines/lap2_dev_probe.py) replays those
minima to 10⁻⁵ MeV. Its [channel energies](../theory/results/lap2-dev-probe.json)
show that in ³⁴Si the secant raises E by 40.99 MeV, while bounded v1 lowers
it by 48.60 MeV (35.76 MeV of added pn attraction). In ⁹⁴Sr the corresponding
shifts are +376.62 and −277.53 MeV (202.15 MeV of added pn attraction).
The pair loads there are 0.72–0.79: well above the four-body reference
(≈0.142), still inside the polynomial's tabulated interval. Saturating
individual Gaussian coefficients does not impose a repulsive many-pair
energy. The effect is present before any reoptimization.

**Custody.** Only the dev target and ordinary radii were joined. The new
\(S_{2p}\) and charge-shape scores for both splits await the single lap-end
join. The [before ledger](lap2-ledger.md), [equation and gates](lap2-prereg.md)
and [timestamped forecast](lap2-forecast.md) stand unchanged.

**Run receipts:** [cake](../theory/results/lap2-dev-cake.json), 105.65 s /
164.72 MiB peak worker; [tosh](../theory/results/lap2-dev-tosh.json),
326.87 s / 130.76 MiB. Three workers per host, one math thread per worker,
63 minimizations including the forecast. The six fixed-state probe
evaluations took 4.95 s on cake; repeat under `/usr/bin/time -l`: 5.23 s
and 156.92 MiB max RSS.
