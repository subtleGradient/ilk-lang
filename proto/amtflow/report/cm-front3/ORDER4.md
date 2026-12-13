# Fourth-order centered skew control

[PP §13.1](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1847-L1874)
keeps compression in the symmetric sector. In defect-free weak load,
raised divergence couples mixed skew rates to spatial derivatives and
lower cyclic closure supplies spatial pair rates. Combining these for
divergence-free slip gives the transverse wave at c.
[Raising](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701)
flips only mixed entries. With lower triples e=(01,02,03), b=(23,31,12)
and time ct, we therefore use e′=−curl b, b′=curl e. Reversing both
signs preserves speed but reverses travel; see the [tensor index](../../sources/wiki/tensor.md)
and [orientation distinction](../../sources/TENSOR-INDUCTION.md).

## Frozen before execution

[Control](../../shatter/amt_skew_order4.py), periodic unit cube. Only six
float64 tensor entries per node advance. Manufactured data, no physical
launch. For integer m=(1,2,1),(2,−1,−2), use unit e perpendicular to m,
b=−m̂×e, both times cos(2πm·x). Compare after one box transit ct=1
to that wave with phase reduced by 2π|m|. No projection or filtering.
On 16³,32³,64³ require successive log₂ error ratios ≥3.7 for D4 and
≥1.8 for [D2](../../shatter/amt_transverse.py), and smaller D4 errors
at every size, for both relative six-entry L2 and absolute wrapped
phase of the positive-m coefficient along the initial polarization.

Isolate space: apply the sampled generator G directly. On one Fourier
pair G³=−ω²G, ω=|q|/h, q=sin θ for D2 or sin θ (4−cos θ)/3 for D4,
θ=2πm/N. Thus the exact unit-time increment is
sin(ω)G/ω + 2 sin²(ω/2) G²/ω², including zero increment on longitudinal
parts. Check D2 against the [existing time-exact FFT](../../shatter/amt_skew_exact.py)
to relative L2 ≤1e−11. The mode formula is a test oracle only.

Separate split checks for both orders on 12³: DC and all seven alternating
corners unchanged exactly; both triples of discrete gradients stationary
within relative L2 1e−12 after 32 steps at Δct/h=0.5. One Nyquist axis
with a varying second axis must move (>0.01 relative L2 in one step).
At 99% of each all-grid stability limit, seeded broadband data must
stay below 8 times initial norm over 128 steps and reverse within
relative L2 1e−11; reject both signs at 101%. For the symmetric
half-b/full-e/half-b split the transverse block has determinant one
and trace 2−(ωΔct)². Require |Δct|/h < 2/(√3 max|qᵢ|);
the D4 maximum occurs at cos θ=1−√6/2. Its extra positive factor
changes dispersion and stability, not the centered null set.

## Why the checks distinguish space from time

For centered differences δᵣ=(fᵢ₊ᵣ−fᵢ₋ᵣ)/(2rh), D4=(4δ₁−δ₂)/3
cancels the h² term. Its symbol is θ−θ⁵/30+O(θ⁷), versus
θ−θ³/6+O(θ⁵) for D2. An oblique mode can change both effective
direction and frequency. Keeping the entire six-entry error catches
direction errors that a phase measurement alone can miss.

For a curl eigenvalue λ, write s=λΔct. The split preserves
(1−s²/4)|e|²+|b|² in that eigenchannel, so the norm gain at 99%
of the limit is at most 1/√(1−0.99²) ≈ 7.09 in exact arithmetic.
Its phase per step is 2 asin(s/2), not s. At fixed Courant ratio the
split can therefore contribute second-order error even with D4.

## Cake receipt — overall FAIL, D4 passed

Frozen at `3a2cc8f`. Rows give relative L2 / absolute phase (rad).

| m | stencil | 16³ | 32³ | 64³ | orders 16→32 | orders 32→64 |
|---|---|---|---|---|---|---|
| 1,2,1 | D2 | 1.08308 / 1.14418 | .293170 / .293977 | .074050 / .074000 | 1.885 / 1.961 | 1.985 / 1.990 |
| 1,2,1 | D4 | .124833 / .124707 | .008252 / .008238 | .000523 / .000522 | 3.919 / 3.920 | 3.980 / 3.980 |
| 2,−1,−2 | D2 | 1.51413 / 1.71767 | .436864 / .440411 | .110738 / .110794 | **1.793** / 1.964 | 1.980 / 1.991 |
| 2,−1,−2 | D4 | .198644 / .198972 | .013143 / .013143 | .000833 / .000833 | 3.918 / 3.920 | 3.980 / 3.980 |

Only D2 coarse L2 missed (1.79323217 < 1.8). At 1.718 radians even
a pure phase error gives a chord 2 sin(1.718/2) ≈ 1.515, not 1.718;
the coarse L2 ratio need not match the phase ratio. D2 FFT disagreement
≤3.13e−14. D4 reduced phase error by about 142× and 133× respectively
at 64³, with a lower split stability limit.

| stencil | limiting Δct/h | mixed motion | gradient drift | peak gain | reversal |
|---|---|---|---|---|---|
| D2 | 1.154701 | .20745 | 3.69e−16 | 1.16635 | 3.43e−15 |
| D4 | .841482 | .21682 | 5.52e−16 | 1.10571 | 3.20e−15 |

Both preserved all eight corners exactly and rejected both outside steps.
Initial macOS data-limit requests failed before loading the test. Used
`cm-order4` on cake, nice 15, one BLAS/OMP/Accelerate thread, CPU limit
90 s and 1 GiB RSS watchdog sampled every 0.2 s. First execution stopped
at the D2 miss; changed only failure collection to finish all checks.
Repeat in that lane with the same guards; expected exit 1:

```sh
nice -n 15 env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 \
  ilk-python proto/amtflow/shatter/amt_skew_order4.py
```
