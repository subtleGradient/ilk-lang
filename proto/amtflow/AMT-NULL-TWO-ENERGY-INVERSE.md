# Is one extra scalar channel enough for a tensor rate record?

## Freeze AT241

Use the actual total rest-apparatus energy density,
before shift-charge subtraction, as the one scalar
beside F. Given their first time derivatives test
whole-slice reconstruction of both clock gradients,
including invisible common sound, without an axis
observation. Check the role of Gauss, low frequencies
and the distinction from quadratic relative work.
Seek a necessity control with the rate removed.
Use [AT239](AMT-NULL-TWO-INVERSE.md) hypotheses and
the original emitting action only. Analytic comparison.

## Result · one extra scalar and its rate suffice on a weak whole slice

In the original [AT229 comparison](AMT-NULL-TWO-CONE.md)
let `ρ=T^{00}` in the specified exterior bath, with
its constant rest value removed but **no charge**
subtracted. Then F and ρ with their first rates
determine both clock gradients under the [AT239](AMT-NULL-TWO-INVERSE.md)
weak derivative and exterior conditions. This is
seven measured entries before constraints, not an
identification with PP's seven entries. No separate
axis, potentials or optical load need be supplied.

### 1. Common and differential Hessians

Let `Z=(p,r,F)` and use the same ∂,δ and symmetric
Hessian differences P,Q as AT239. On the bath the
energy differential is

    dρ=3 (dp₀+dr₀).

Indeed each matched pressure contributes energy
`m a²−P` at temporal rate a, `m=(3−2a²)^(−1/2)`
at zero spatial gradient. Its rate derivative there
is `m a+2m³a³=3` at a one. Spatial derivatives of
the energy function with respect to gradient slots
vanish there by rotations; Maxwell stress of G and
the nonlinear overlap have no first variation at rest.
The common energy is therefore a **linear** sensor
for a mode invisible in F.

Use the rows of AT239 with `∂ρ` replacing `∂u`.
The complete frozen list, up to nonzero signs and
measured derivatives of F, is

    3(P_μ0+Q_μ0),
    3P₀₀−tr P_sp,    3Q₀₀−tr Q_sp,
    h tr(Q_sp−P_sp), h(Q₀i−P₀i).

One may equivalently measure the temporal energy
row by `−div T^{i0}` with the understood spatial
contraction. The two scalar rows give the trace
sum from the temporal energy row. Gauss supplies
the trace difference. The two temporal Hessian
slots follow from the separate scalar rows. Spatial
energy derivatives and Ampère give the mixed sums
and differences. Finally the two spatial Hessians
follow from their traces by the bounded multiplier
`n⊗n` on each nonzero frequency. Thus in L²

    ‖∂δ(p,r)‖₂ + ‖δ(p,r)‖₆
       ≤ C_h (‖∂δρ‖₂+‖∂δF‖₂).

Precisely, use the AT239 absorption criterion with
the coefficient matrices for these rows including
the smooth energy gradient. All row errors are
bounded by `C d (1+C_S) ‖∂δZ‖₂` as there. This
argument compares compatible histories; it does
not prescribe an unconstrained set of recorded rates.

### 2. A low-frequency norm for actual finite work

Assume additionally both Z perturbations are L².
Writing `Y=(ρ,F)` for just the observations, the
stronger low-frequency conclusion is

    ‖δZ‖₂ ≤ C_h (‖δY‖₂+‖δY_t‖_Ḣ⁻¹).

Here `Ḣ⁻¹` uses the spatial Fourier weight `1/|k|`
in the norm, not any regularized zero mode. To see
this, apply the same frozen inversion in this norm
to all Hessian rows. The trace multiplier has norm
one also here. The norm of the **spatial** derivatives
of δZ taken together is exactly its L² norm.
For time derivatives there is an extra step before
estimating the nonlinear remainders.

On a small chart the time Hessian is invertible,
so all actual time derivatives satisfy
`Z_t=Σ B_j(Z) ∂j Z` by the local equations and
compatibility. For any smooth coefficient A with
`A(rest)=0` the difference of `A(Z)∂Z` can thus
be estimated as differences of `C_j(Z)∂j Z` with
`C_j(rest)=0`, including the product with B_j for
the temporal terms. For each such term write

    ∂j[C_j(Z₁) δZ] − (∂j C_j(Z₁)) δZ
          + [C_j(Z₁)−C_j(Z₂)] ∂j Z₂.

The first term costs at most `sup ‖C_j′‖ d ‖δZ‖₂`
in the negative norm. Each other term costs at most
`C_S sup ‖C_j′‖ d ‖δZ‖₂` by dual Sobolev and
`L³ · L² ⊂ L^(6/5)`. This also proves finiteness
of the needed negative norms by separating constant
coefficients. Apply this only to the **remainder**
after subtracting the bath rows; the leading time
derivatives are still the unknown Hessian entries
or measured rates. Choose d so the frozen inverse
norm times the sum of these error bounds per unit
`‖δZ‖₂` is below 1/2. Absorbing proves the estimate.
It does not imply uniform stability in raw L² rates.

### 3. Two exact missing-information controls

Give both clocks the same initial smooth compact
potential `±ε f(x/L)` and rate one, with F zero.
Use a nonconstant f and the same sign for both
clocks in each experiment. The common-clock branch
is exact and F vanishes with every rate. The energy
on this slice is even in the gradient, hence identical
for the two signs. But the energy flux per clock is
`−m ∇φ` at unit rate and its divergence changes
sign. It cannot vanish identically: testing with
the compact potential would give zero integral of
`m|∇φ|²` with m positive. Thus ρ alone alongside
even the full F history misses a distinction that
its rate detects. For gradients of fixed small
amplitude use potentials `±ε L f(x/L)` instead.
The L² state difference scales as `ε L^(3/2)`,
the raw L² rate difference as `O(ε L^(1/2))`,
while the L³ derivative bound stays small. Taking
L large rules out a support-independent raw L²
Lipschitz inverse. All these controls are actual
smooth data at release, not assumptions of global
regularity.

Replacing ρ by the tangent-subtracted work e loses
even more. On flat common slices with rates s near
one, e is a smooth function with a strict quadratic
minimum at one, since its temporal Hessian per clock
is three there. Locally `e=(s−1)² b(s)` with smooth
positive b. Opposite small smooth compact values
of `(s−1)√b(s)` give identical e, and `e_t=0`
for both by zero relative flux on the slice. Both
have F and its rate zero. Hence this alternative
seven-entry rate record fails even injectivity.

The first control also precludes local recovery from
ρ and its rate on a constant-gradient plateau of
opposite slopes, where the flux divergences vanish.
All statements refer to the bath contraction of the
stress and the jointly transformed measurement slice.
They are conditional encoding results, not a law
making an extra clock out of PP's scale, and do not
require storing measured and reconstructed quantities
together. Analytic deduction after `f828df9`.
