# Lap 2 decision: stop the bounded stress continuation

**Our zero-parameter change failed transfer.** On holdout, it nearly
doubled the binding RMS (245.88 → 487.56 MeV), worsened the two-proton
separation RMS (15.01 → 24.83 MeV), and worsened the one available
scale-independent charge-shape comparison. It failed all three required
directional tests; it earns no promotion. No second physics fix was applied.

| Holdout RMS on identical rows | n | frozen quartic | bounded v1 | historical secant | lowest conventional RMS |
|---|---:|---:|---:|---:|---:|
| Binding (MeV) | 2 | 245.878 | 487.563 | 93.172 | 0.133 WS4+RBF |
| Charge radius (fm) | 2 | 0.4829 | 0.7138 | 0.0971 | 0.00032 WS*-rch |
| **Fresh:** \(S_{2p}\) (MeV) | 2 | 15.014 | 24.828 | 7.315 | 0.053 BSkG3 |
| **Fresh:** \(R_4/R_2\) (dimensionless) | 1 | 0.000247 | 0.001083 | 0.000372 | 0.012953 BSkG3 |

The relative shape of **²⁸Si** is the exception to the conventional advantage:
all three Slater readings beat BSkG3 on that one ratio. The original quartic
is closest, however, and the Fourier–Bessel fit has no published uncertainty
in the digitized table. The bounded model's charge **radius** for the same
nucleus is 2.728 fm vs 3.1224(24) fm. Shape agreement here does not establish
either the size or an improvement from the stress law.

The two separation contrasts were not used by the heavy-anchor score.
³⁰S−²⁸Si is a holdout contrast through **its daughter**, although the ³⁰S
mass is dev; ⁹⁶Zr−⁹⁴Sr is holdout through its parent. Bounded v1 gives
15.223 and 55.342 MeV vs AME2020 `rct1` 7.14440(21) and 21.1711(17) MeV.
The ⁹⁶Zr mass gap is +688.63 MeV and dominates the two-card binding RMS;
²⁸Si also overbinds (+34.95 MeV). All numerical gates passed.

| Dev secondary scores, opened with holdout | n | quartic | bounded v1 | secant | best conventional |
|---|---:|---:|---:|---:|---:|
| \(S_{2p}\) (MeV) | 2 | 9.229 | 17.253 | 4.524 | 0.098 DZ28+RBF |
| \(R_4/R_2\) | 3 | 0.008174 | 0.008119 | 0.008243 | 0.005743 BSkG3 |

These panels are small. The fits in the [conventional tables](../cards/data/models/README.md)
include known nuclei, so they measure descriptive accuracy here. The
[fixed-width dev probe](lap2-dev.md) distinguishes a property of this
continuation from an optimizer failure: saturating the four-body tangent
increases net attraction at unchanged widths. This rejects this particular
continuation. It does not select a new exponent, establish why the underlying
many-body operator fails, or turn the historical secant into a new prediction.

## Custody and reproduction

1. [Dev gaps and ranking](lap2-ledger.md) `7587a5b`;
   [equation, roster, controls and gate](lap2-prereg.md) `43b5ccb`;
   [versioned calculator](../theory/machines/lap2_stress_v1.py) `914c97d`.
2. [⁴²Si charge-radius forecast: 2.72823 fm](lap2-forecast.md), `9a84de5`
   (22:29:45 UTC); [dev gaps after](lap2-dev.md), `073e760`.
3. Both holdout [cake](../theory/results/lap2-holdout-cake.json) and
   [tosh](../theory/results/lap2-holdout-tosh.json) predictions committed
   at `4bc0896` before the [one score receipt](../theory/results/lap2-holdout-score.json),
   22:34:19 UTC on 2026-12-07. None of the old heavy-anchor endpoints was
   joined. The lockbox membership digest remained `60332998bfeaf87b`;
   no lockbox observable was opened.
4. Receipt includes the source, uncertainty or absence thereof, all
   model-to-reference residuals, eligible fit coefficients and alternative
   fit ranges. Density source: [de Vries et al., ADNDT 36 (1987) 495](https://doi.org/10.1016/0092-640X(87)90013-1),
   Fourier–Bessel table in [phasr 0.5.3](https://pypi.org/project/phasr/0.5.3/),
   wheel SHA-256 `d94ac8ef70d7bcdb48bde10669f38d89f5a87647edc2a326b2a49ec0d0b65f8b`.
   No ⁹⁶Zr Fourier–Bessel entry was available in this source.
5. Holdout calculation: `lap2_stress_v1.py holdout HOST OUTPUT`, via
   `tools/ilk-remote HOST --lane lap2-HOST --detach -- ilk-python -B ...`.
   Cake: 49.50 s / 163.77 MiB peak worker; tosh: 81.06 s / 131.57 MiB.
   Including dev and forecast, 81 minimizations, all successful and
   interior. Both lanes fetched and cleaned. [Scorer](../theory/machines/lap2_score.py)
   invocation: `python3 -B nuclear/theory/machines/lap2_score.py holdout WHEEL`;
   it requires an absent output path. Inspect the committed score for this lap.
