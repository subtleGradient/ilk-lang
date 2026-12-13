# AT74 independent review: the quartic obstruction survives a cancellation

**Freeze.** Review [AT74](AMT-ROTATION-MOMENT.md), draft blob
`661163ede5580cb1553e4e54ee185d16ddaf343b`, against its frozen
assumptions at `ca18942` and the [AT73 conventions](AMT-ROTATION-CONSTRAINT.md).
Check the mean, accessibility of independent phases from zero rotation,
quartic kernel and constrained characteristic speeds analytically.

**Verdict.** The draft double-counts an E contribution in the
derivative-free vector. The corrected ratios are `D=B, E=2B, A=−3B`.
The mixed triad still kills B. Only `C|b|⁴/4` passes the moment test,
and it cannot produce the required quadratic slowdown.

## Mean and phases

For a compact solenoidal v, integrate `div(x_i v)=v_i`. For a compact
gradient, subtract the exterior constant from its potential before
integrating. Thus the spatial mean of `∂t H_r−d−grad φ` vanishes.
Substitution of the r equation gives exactly the draft's integrand.
The positive load and a common causal support bound on the small-amplitude
interval justify the time derivative and amplitude limit. Equivalently,
integrate in time first: the cubic coefficient is the change in `∫P_r`
plus the time integral of `∫P_d`, evaluated entirely on the first
variation. Linear tangency gives `Δφ₁=0`, hence zero compact gradient.
The first variation therefore has `r_tt=(Δ−1)r`, with `r_t(0)=d(0)`.

Polarize each time jet at release. At fixed nonzero wave numbers the
cutoff curl construction has leading term `χ h exp(i k·x)` and every
error has at least one inverse power of the cutoff radius, even after
any fixed number of spatial derivatives. On a closed triad the leading
volume factor is exactly `L³∫χ³`. This order of limits requires neither
a common lifespan across cutoffs nor analytic compact data.

For any permutation of a closed triad,
`ω₁+ω₂ ≥ √(4+|k₃|²) > ω₃` by adding `(1,k₁)` and `(1,k₂)`.
Thus distinct lengths suffice to separate all eight signed sums.
The first eight zero jets already give an invertible Vandermonde
system for their coefficients. With linear rates substituted, the
two columns `(1,±1/(iω))` on each leg span its phase plane. Tensoring
these bases and varying the transverse polarizations proves the
independent-leg test. Take the zero-wave-number limit **after** this
step: a small leg perpendicular to the desired constant vector works,
with a generic perturbation of the second leg and closure of the third.
The all-small test needs only a common transverse plane.

## Coefficient check

Inversion flips d,r; time reversal flips d; field reversal flips all
three. These generate separate flips, so the nine listed fourth-order
dot-product invariants exhaust the scalar possibilities. At zero
spatial order `P_r=B|r|²r+D|d|²r+E(d·r)d`. In particular,

    ∂t[E(d·r)d] = E[(|d|²−|r|²)d − (d·r)r],
    P_d from E  = E(d·r)r.

The last terms cancel. The full zero-order vector is

    (A+D+E)|d|²d + (B+D−E)|r|²d + 2(B−D)(d·r)r.

Set r zero, then take nonzero d perpendicular and parallel to r in
the common plane. This gives the corrected ratios above. As a check,
for collinear fields the coefficient of `|r|²d` must be `3B−D−E`
by ordinary scalar differentiation.

For the draft's constant U and opposite unit modes V,W, the Laplacian
on V contributes `−V`; the curls contribute `iLV,−iLW`. With `V=W`
unit, the remaining mixed vector divided by two is

    (I−D)U − E(U·V)V + J(U·LV)LV.

Its three diagonal entries force `I=D, E=J=0`, hence also
`A=B=D=I=0`. With constant d and two equal magnetic amplitudes m
from opposite modes the residual divided by two is
`F|m|²d+G(d·m)m`. Perpendicular then parallel d force `F=G=0`.
C is invisible to both partial derivatives in the moment. Indeed
with just C added, `div d_t=−div r` and `div r_t=div d` for zero
multiplier, so both constraints propagate from zero.

## Terminal cone

Cut off the potential `D₀×x/2` outside a ball and take its curl to
realize the patch. At zero r,b separate flips remove all mixed Hessian
blocks. The surviving quartic has zero Hessian there. Write A and B
here for the transverse compressions of `H_dd,H_bb`, and `M=H_rr`.
All three are identity plus `O(|D₀|⁴)`. At wave number κ along l,
`δr_T=iLδb/κ` and `δr_l=−(l·Mδr_T)/(l·Ml)`. Thus `Mδr` is lower
order and the multiplier drops out of curl. Squared principal speeds
are eigenvalues of `−L B L A`, similar to the positive symmetric
`A^(1/2) Lᵀ B L A^(1/2)`. Both speed magnitudes are `1+O(|D₀|⁴)`.
Even zero initial magnetic perturbation excites the two signs by
superposition with equal electric amplitudes.

For fixed positive α the excess over the tested q is at least
`|D₀|²/α³−K|D₀|⁴` for some finite K near rest, positive for small
nonzero slip. Using `H_d=D₀+O(|D₀|⁵)` preserves the leading gap.
This is a necessary-condition failure in the specified bath and
canonical family, not a general existence or physical admission result.
