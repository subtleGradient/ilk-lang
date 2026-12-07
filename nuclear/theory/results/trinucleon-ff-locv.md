# ³H/³He form factors: M04 LOCV passes the screen

Both isotopes pass the [preregistered screen](trinucleon-ff-locv-prereg.md). Replacing M03's
wavefunctions with M04's LOCV states reduces median absolute relative error from **23.91% to
12.06% for ³H** and **25.62% to 5.34% for ³He**. The gain over a Gaussian with the same slope is
only **0.07 and 0.19 percentage points**, respectively, and the Argonne density calculation
still wins on all-row median error (2.87% and 4.51%). This earns independent replication and
unchanged-operator transfer to ⁴He under the frozen rule. It does not earn practical promotion.
The Collard rows were exposed by the [first test](trinucleon-ff.md); this is a source retest.

## State and center-of-mass checks

The [model export](trinucleon-ff-locv-model.json) contains the prepared packet configurations,
Hill–Wheeler matrices and coefficients, and the angular/parity projection weights. Complex values
are serialized as parallel `real` and `imag` arrays. M04's unmodified \(J^\pi=1/2^+\) solve at
`03af72a` reproduces both energies in Nuclear Geometry V3.4 (L1199) to the printed precision.

| Check | ³H | ³He |
|---|---:|---:|
| Ground-state energy (MeV) | −8.286828 | −7.418541 |
| Intrinsic point-proton \(\langle r_p^2\rangle\) from M04 (fm²) | 2.439080 | 2.551025 |
| Charge slope radius with the frozen M01 factors (fm) | 1.696070 | 1.778788 |
| Charge slope radius on the previous M03 states (fm) | 1.8773 | 2.0584 |
| \(\lvert F(0)-1\rvert\) | \(2.22\times10^{-16}\) | \(2.22\times10^{-16}\) |
| Absolute relative difference: slope vs. independent charge radius squared | \(3.58\times10^{-11}\) | \(4.75\times10^{-11}\) |
| Maximum intrinsic kernel change under a common translation | \(4.44\times10^{-16}\) | \(4.44\times10^{-16}\) |
| Maximum raw lab kernel change under the same translation | 0.02968 | 0.02968 |

The three modes carry different finite primitive CM variances (0.341, 0.493, 0.406 fm² per axis
for both isotopes, rounded). The mixed-width mode has a primitive CM–intrinsic covariance up to
0.0210 / 0.0203 fm². The test integrates the CM coordinate out of the full GCM density with
mass-weighted \(r_i-R_{\rm cm}\), preserving the state and its intrinsic reduced density. It
uses neither a CM momentum projection nor a Tassie–Barker multiplier. The separately assembled
overlap and the \(q=0\) species kernels match M04's overlap times the respective particle counts
to \(2.23\times10^{-16}\) or better.

## Frozen score

| Isotope | Model median relative error | Gaussian | Dipole | Argonne | Model mean absolute error | Model resolved median relative error | C1/C2/C3 |
|---|---:|---:|---:|---:|---:|---:|---|
| ³H | 12.062% | 12.130% | 32.125% | 2.873% | 0.01855 | 15.965% | Pass/Pass/Pass |
| ³He | 5.343% | 5.529% | 58.366% | 4.508% | 0.01279 | 9.497% | Pass/Pass/Pass |

The screen pass does not imply agreement within measurement uncertainty. At \(q^2=4\) fm⁻²
Collard et al., HEPL-336 (October 1964), Table II gives **0.175(4) / 0.1326(15)**, against
**0.14706 / 0.12001** from the model (−6.98σ / −8.40σ). The [score JSON](trinucleon-ff-locv-score.json)
contains all pulls, including the five resolved rows per isotope.

The frozen diagnostics give different directions for the two isotopes. Applying M03's
contraction operator on the new state gives median errors of **4.27% / 8.73%** for proton-only
and **3.14% / 8.43%** for proton-plus-neutron, improving ³H and worsening ³He. Folding the LOCV
point densities with Kelly instead of the frozen M01 factors gives **12.40% / 4.41%**.
Argonne densities with the M01 factors give **2.33% / 1.82%**. None of these diagnostics enters
the decision.

## Reproduction

The [protocol](trinucleon-ff-locv-prereg.md) was committed in `0fc79a9`; the pre-output array
axis fix was committed in `a7b0064`. The model export was committed in `0156457` before invoking
the scorer. The successful commands used the preregistered paths and flags on **tosh**, lane
`ff-locv`. Export: **1.21 s wall, 166.5 MiB peak RSS**. Score: **0.393 s wall, 74,292 KiB peak
RSS**. `runpy.run_path(..., run_name="__main__")` invoked the unmodified scorer with the listed
arguments, timed with `time.perf_counter()` and `resource.getrusage()` because tosh lacks
`/usr/bin/time`.

## For Binyamin

At `03af72a`, your `run_ax_z3` states replay −8.287 / −7.419 MeV. With the unchanged one-body
charge operator, their Collard medians improve from 23.9% / 25.6% to 12.1% / 5.3%. Both pass the
screen narrowly against their own same-slope Gaussians; Argonne remains better overall. The
exact intrinsic kernel holds under a common 3D translation within \(4.44\times10^{-16}\), and
its zero-\(q\) slope matches the M04 intrinsic point-proton radius plus our original free
nucleon moments. We integrated over the CM coordinate without applying a Tassie–Barker factor.
