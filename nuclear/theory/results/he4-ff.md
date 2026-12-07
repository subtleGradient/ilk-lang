# ⁴He charge form factor: STOP at the diffraction test

The unchanged LOCV one-body operator passes **C1** (9.92% all-row median absolute relative
error) and **C2** (0.00594 mean absolute error). It fails **C3** (50.14% resolved high-\(q\)
median), **C4** (the first zero is at 22.65 fm⁻², outside 9.5–11.0), and **C5** (the second
maximum is at 24.92 fm⁻² and about 5,100 times too small). This is **STOP**, with no practical
promotion under the [preregistered rule](he4-ff-prereg.md). At the measured second-maximum
proxy, \(Q^2=16\) fm⁻², the model gives **0.000282** against **0.009810 ± 0.000788** from the
[Frosch replot](he4-ff-data.md): 97.1% low, or −12.09 plotted-error-bar units.

## Frozen score

| Predictor | Median abs. relative error | Mean abs. error | Resolved median abs. relative error | First zero \(Q^2\) (fm⁻²) | Second maximum \(Q^2\) (fm⁻²) | Second-maximum \(\lvert F\rvert\) |
|---|---:|---:|---:|---:|---:|---:|
| **M04 × M01-free** | **9.92%** | **0.00594** | **50.14%** | **22.65** | **24.92** | **\(1.918\times10^{-6}\)** |
| Gaussian, same slope | 22.29% | 0.00595 | 52.96% | None | None | — |
| Dipole, same slope | 341.19% | 0.07381 | 468.12% | None | None | — |
| Argonne AV18+UX VMC × Kelly | 61.21% | 0.01873 | 75.45% | 13.28 | 18.28 | 0.003694 |
| M04 × Kelly (diagnostic) | 40.21% | 0.00686 | 57.33% | None on grid | None on grid | — |
| Argonne × M01-free (diagnostic) | 67.81% | 0.01665 | 79.37% | 13.28 | 16.05 | 0.001254 |

The model's overall median beats the same-slope controls and the impulse-only Argonne
fold, but the Gaussian is almost tied on mean absolute error. The median includes many
first-lobe rows. At \(Q^2=11\) fm⁻² the primary is within 0.10 error-bar units as it decays
through the measured magnitude; on every row from 12 to 20 fm⁻² it falls below the data by
4.74 to 12.09 error-bar units. The [score JSON](he4-ff-score.json) has all 20 magnitudes,
signed predictions and pulls per predictor, including the 16 resolved rows. The bars were
digitized from published vector replots and checked against an independent scan; the original
Frosch numerical table was unavailable.

## What sets the shape

Both intrinsic point factors of M04's occupied \(0s\) orbitals are positive Gaussians. Removing
the center of mass changes their widths but introduces no density node. The full model zero
at 22.65 fm⁻² is where the weighted M01 proton and neutron charge terms cancel, with both
point factors still positive. It disappears when the same density is folded with Kelly.
Argonne's density instead gives a zero at 13.28 fm⁻² under either fold, closer to the measured
dip, and its Kelly-folded second maximum is still 62.3% low. The comparator is a VMC density
with one-body charge, not a complete Argonne electromagnetic calculation. The result tests
the specific pinned state and frozen one-body extension; it does not test a separately
correlated wavefunction or exchange charge.

## State and numerical checks

- M04 `03af72a` gives **−28.243249470 MeV**, matching the reported −28.243249 MeV at its
  printed precision. Its own radius is 1.690170 fm; the frozen operator's slope gives
  **1.690010 fm**. The independent point-proton radius squared is 2.301569 fm², and its sum
  with the unchanged M01 moments matches the slope radius squared to \(3.42\times10^{-11}\)
  relative.
- \(F(0)=c^\dagger S c=1\). The separate overlap, two \(q=0\) point kernels and common
  translation test matched to stored precision; the lab-kernel translation changed a point
  sum by up to 1.143. The primitive CM variance is 0.255613 fm² per axis, with maximum
  CM–intrinsic covariance \(1.76\times10^{-4}\) fm² from the unequal masses.
- The [model export](he4-ff-model.json) records the prepared state, coefficients, M04 matrices,
  checks, and signed model and point curves on the frozen grid.

## Reproduction

The data transcription (`bb8b82e`), preregistration (`e32c12e`), and model export (`e64f48a`)
were committed in that order before scoring. The [preregistered commands](he4-ff-prereg.md#frozen-artifacts-and-run-order)
ran on **cake**, lane `he4-ff`. Export took **0.738 s wall, 203.9 MiB peak RSS** and score took
**0.040 s wall, 26.8 MiB peak RSS**, as recorded by the drivers. The lane was cleaned.

## For Binyamin

Your M04 ⁴He block at `03af72a` reproduces −28.243249 MeV. With our unchanged A = 3
intrinsic one-body extension its radius is 1.6900 fm, but the ⁴He diffraction test fails:
no zero near 10 fm⁻² and 0.000282 versus 0.009810 at the measured second lobe at 16 fm⁻².
The exported single co-width \(0s^4\) packet has Gaussian point form factors; its much
later charge zero (22.65 fm⁻²) comes from the free proton–neutron Sachs cancellation.
