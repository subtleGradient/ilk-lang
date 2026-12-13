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
