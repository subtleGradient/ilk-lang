# Can a nonlinear primitive wave conserve the derivative work?

## Freeze AT166

Use the light sector of [AT163](AMT-REACTION-DOUBLET.md)
as an OURS comparison. Test smooth first-order quasilinear
primitive systems with a positive conserved local work
controlling both the primitive and measured slip. Compare
simple-wave steepening with a loaded cone bounded by the
instantaneous PP charge at cold rest. Allow exceptional
families, nonlinear derivative corrections and repeated
polarizations. Check planar versus finite-energy scope
and the precise hypotheses on induction. Analytic only.

## Result · two distinct failures of a quasilinear primitive repair

In the class below a simple wave carrying rotation cannot
slow from light while retaining positive derivative work.
Even without that work requirement, a zero crossing of
the primitive exposes a mismatch between an undiminished
principal speed and a nonzero slip load. Both tests are
local in amplitude and occur before any shock.

### 1. Scope

Take a homogeneous first-order system in a fixed inertial
bath with an admissible planar simple wave

    U=U(s),    U(0)=cold,    s_t+λ(s)s_x=0,    |λ(0)|=1.

Here x is distance along a fixed unit n. For instance
integrate a smooth right eigenvector of the constrained
planar principal matrix through cold rest. The curve must
respect the constraints and allow arbitrary small smooth
profiles, including both signs. Repeated polarizations
are allowed if such a smooth eigenvector section exists;
a singular splitting at rest does not automatically have
this property. No source transverse to the curve is allowed.

Write r(s) for a smooth transverse primitive in the bath
with `r(0)=0`, `r′(0)≠0`. Require `b=curl r` and ordinary
`b_t=curl e`. On localized planar profiles with zero
exterior fields this fixes

    e_perp=r_t=−λ(s)r′(s) s_x

by integrating the spatial derivative once. No longitudinal
component can remove that transverse norm. Use the
[PP speed charge](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
in the specified rest bath, `a(1−q)≥|r|²+|e_perp|²`,
`a=α³`, and require the signal to fit the symmetric
metric cone. This is a proposed test of keeping that
charge beyond linear order, not a source derivation of
a dual primitive. In particular a laboratory curl in a
turning frame need not obey this identification.

### 2. A conservation test without taking gradients to infinity

Assume a smooth translation-invariant local work current
in a finite jet of U, conserved on these histories. Use
the evolution to eliminate time derivatives. After
subtracting the cold value, write its integrated planar
density on a slice as a functional of s. For a compact
profile `s(x)=S(x/L)` the terms of spatial derivative
weight two in the density are

    B(s) s_x² + C(s) s_xx.

Here a derivative of order j has weight j; the coefficient
functions can depend arbitrarily on the undifferentiated
state. Integration by parts gives `G(s)=B(s)−C′(s)` as
the coefficient of `s_x²`. Require `G(0)>0`, as for
the sum of the primitive and measured Maxwell energies in
[AT163](AMT-REACTION-DOUBLET.md). A lower bound by a
slip square alone in the presence of a large zeroth-order
energy need not imply this Taylor coefficient; it is a
separate test of retaining the quadratic derivative work.

The integrated time derivative of this term is exactly

    d/dt ∫ G(s) s_x² dx = −∫ G(s) λ′(s) s_x³ dx.

Indeed `(∂t+λ∂x)s_x=−λ′ s_x²` and one transport
integration returns one factor of `λ′ s_x³`. This is
the entire coefficient of `L⁻²` in the initial time
derivative of the work. Weight zero is separately
conserved by scalar transport; weight one is an endpoint
term. For clarity, in the scaled variables `y=x/L`,
`τ=t/L` the equation for S is independent of L.
The integrated time derivative equals the τ derivative
of the integral in y of the density evaluated at jets
`L^(−j) ∂y^j S`. For each fixed smooth compact S the
Taylor remainder after weight two and its τ derivative
are bounded by `C_S L⁻³` for sufficiently large L by
smoothness on a compact jet range. Thus exact conservation
forces the cubic integral to vanish for every S.

This implies `G λ′=0` pointwise. For example vary the
profile freely: the Euler derivative of `F(S) S_y³`
is `−2F′ S_y³−6F S_y S_yy`. Independent small jets
at any interior value force F zero. Hence λ is constant
near cold rest. This includes exceptional families with
no steepening; such families cannot slow along this
curve. At a small nonzero constant plateau the primitive
has nonzero norm, `q<1`, and the speed is still exactly
one, outside the loaded cone.

### 3. A second, independent zero-crossing test

Even if the derivative work is discarded, take a release
with `s=0`, `s_x=p≠0` at a point. The primitive system's
characteristic there still has absolute speed one. The
slip alone requires

    1−q ≥ |r′(0)|² p²/a > 0.

Choose p small to stay in the smooth domain. This is an
exact margin in the stated rest prescription. Thus even
a genuinely nonlinear speed depending only on U cannot
fit the derivative-dependent metric at this node. More
generally any strict rest-cone narrowing excludes a
baseline null tangent under every finite joint boost;
for an alternative moving-frame prescription one must
first establish a strictly positive rest charge there.

These are tests of local laws per unit transverse area,
not finite-energy plane particles. For source-free curl
constraints the same planar jets can be realized inside
a finite ball by cutting off vector potentials outside
it and taking their curls. A local conservation identity
valid there restricts to the planar identity with zero
transverse divergence, so integration in x is justified
for that identity. General constraints require their own
extension argument. Purely global charges restricted to
finite three-dimensional data are not covered by this
reduction alone.

The remaining possibilities include derivative-dependent
principal coefficients, independently evolving slip,
loss of the simple-wave family, or a change of the
instantaneous charge or signal cone. No physical evolution
is admitted. Analytic deduction after `eb48e99`.
