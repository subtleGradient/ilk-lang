# Can a nonaxisymmetric packet determine its own rotational velocity locally?

## Freeze AT12

Test a known-center toroidal spherical harmonic sector of the
[AT10 free equations](AMT-ORTHOGONAL-RADIATION.md), allowing all
orders m at fixed angular degree. Predict exact local reconstruction
of r from the wedge and no independent scale rate for this restricted
class. Require compact nonaxisymmetric examples, origin regularity,
propagation, both perpendicularity readings and a separate test of
orthogonal Clebsch gradients. Test whether a finite set of degrees
changes recovery. Do not confuse a prescribed spectral class with
spontaneous selection.

## Result · no independent scale rate for a known finite angular band

In this sector even the signed rotational velocity is a local
differential expression in the wedge. This is a restriction on
**angular content about a supplied center**, not a generalization
of [the one-rate law](AMT-SCALE-RATE.md) to arbitrary polarization.
It can work without an axis. It need not satisfy the extra
orthogonal-gradient condition of the radius formula.

### 1. Recovery, including the center

Use the [AT10 convention](AMT-ORTHOGONAL-RADIATION.md) in an
inertial bath. Let x denote the spatial displacement from a fixed
center in this frame, `L=x×grad`, `K=−Σ L_i²=−Δ_S²` where
`Δ_S²` denotes the Laplacian on the **unit two-sphere**, not its
square. Take

    r=Lψ,    e=ṙ,    b=curl r,

with ψ a smooth scalar wave supported in a known finite set J of
positive angular degrees, with no restriction on m. Constants in
angle do not contribute. Rotation generators commute with the
ordinary wave operator and `div Lψ=0`. Hence this is the free
matched curl pair with light-speed propagation. A boost moves the
bath, the center worldline and its spatial projection together.

The scalar triple product with the curl gives

    x·b=Σ L_i r_i=−Kψ.

For one degree j this gives `r=−L(x·b)/[j(j+1)]`. For a finite
band choose the interpolation polynomial P of degree below `|J|`
with `P(j(j+1))=1/[j(j+1)]` on J. Then

    r=−L P(K)(x·b),    α³D=|e|²+|r|²,
    α³D_t=−2 e·curl b+2 r·e.

These are on-read formulas in the zero-other-load control. They
do not require angular integration, signs, division by local
amplitude or any inverse radius. The operators have polynomial
Cartesian coefficients so the identity extends through the
center by smoothness. They only use spatial derivatives up to
order `2|J|−1` of b. For compatible data reconstructing this
way cannot enlarge support. It does not prove a stable inversion
under arbitrary off-band measurement errors. No fixed polynomial
interpolates the reciprocal on all positive degrees: otherwise
`zP(z)−1` would have infinitely many roots and value −1 at zero.
This last argument only excludes that polynomial recipe.

### 2. A nonaxisymmetric regular-patch control

Use `Y(n)=n₁²−n₂²` on the sphere, with n the unit radial vector,
and `ψ=F(t,|x|)Y(n)` obtained by a free scalar wave from zero
initial value and smooth compact initial rate supported in an
annulus in this degree. Rotational invariance preserves the
factorization. The quadratic form has three distinct eigenvalues,
so no continuous rotation axis fixes it. The field is smooth
through the center by the Cartesian wave solution. With `ρ=|x|`
and `X=n×grad_S Y`,

    r=F X,   e=F_t X,
    b=−6 F Y n/ρ − (F_ρ+F/ρ) grad_S Y.

Thus `r·b=e·b=0` and in general `r·e≠0`. Locally where X
does not vanish, choose an angular β constant along the integral
curves of `grad_S Y` with nonzero transverse derivative. Its
spatial gradient is parallel to X; a multiplier l then gives
`r=l grad β` smoothly, including sign changes of F. The physical
vectors are global, but a single regular global pair is not
claimed. As in AT10 the integrated load stays bounded by free
energy and the 3D wave shell estimate. This is a nonaxisymmetric
example of the local recovery formula with P constant `1/6`.

For a **general** finite band the inversion is a vector identity,
not automatic admission of a Clebsch lift. Different angular
profiles with distinct radial factors can violate `r·b=0`.
One must test that constraint and the slip condition separately.

### 3. Cost of gradient orthogonality

On an open regular patch of the example with `F≠0`, imposing
`grad l·grad β=0` additionally would force `Δβ=0` by `div r=0`.
Since r is tangential, β is independent of radius, hence harmonic
on the sphere locally. Its local harmonic conjugate has gradient
parallel to `grad_S Y`, so is a function `f(Y)` with nonzero
derivative. Harmonicity requires `Δ_S²Y/|grad_S Y|²` to depend
only on Y. But

    Δ_S²Y=−6Y,      |grad_S Y|²=4(n₁²+n₂²−Y²).

On a patch with all three coordinates and Y nonzero the sum of
the first two squares varies at fixed difference. This excludes
the extra condition there. This distinction parallels the
[planar counterexample](AMT-NONAXIAL-RATE.md), which has no
finite-band premise and defeats even first rates. Neither
result selects a center or spectrum dynamically. No reaction
of scale on the skew wave is derived. Analytic deduction after
`02a597b`.
