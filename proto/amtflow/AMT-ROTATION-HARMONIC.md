# Can a stationary material carry a localized harmonic rotation?

## Freeze AT84

Drop both circular polarization and zero pointwise axis
reaction from [AT83](AMT-ROTATION-CURVED.md). Keep the full
[AT65](AMT-ROTATION-RECOIL.md) unforced equations with cold
stationary mechanics, transverse d, stationary g and a single
nonzero frequency. Derive the actual restriction on axis work.
Allow elliptical and linear polarization, spatially varying
phase, level-set topology and amplitude zeros. Test smooth
decay at infinity and classify the remaining escape. Analytic only.

## Result · the obstruction persists with stationary field momentum

There is no nontrivial smooth decaying solution of this class
on all space. The material equation does **not** require the
axis response to vanish. It requires its oscillating part to
vanish. That weaker condition forces circular polarization on
regular levels of the slowing factor, and the resulting surface
geometry is incompatible with a compact regular level.

### 1. What the material actually measures

Use the [AT65 action](AMT-ROTATION-RECOIL.md) in an inertial
bath with material at cold rest, `n=1,B=I`, in the regular
positive g patch. Require `g→1` at spatial infinity. Write

    r=Re[Z(x) exp(iωt)],     ω≠0,

with a general complex spatial vector Z. Real and imaginary
parts are spatial quadratures, not new fields. Assume transverse
d so `p=0`, `w=0` (temporal potential), and g independent of
time. Then `E=r_t`, `d=E/g`, `b=curl r`. The two divergences
and the d equation require

    div(Z/g)=div(g Z)=0,    Z·∇g=0,    div Z=0,
    curl(g curl Z)=(ω²/g−g)Z.

The field depends on the material labels only through u. At
rest a spatial label-gradient variation at fixed temporal
gradient leaves u fixed; a temporal variation supplies the
velocity variation via the inverse label gradient. That inverse
is constant in time for stationary labels. The cold mechanical
spatial equation has zero residual, so the [label equation](AMT-DIRECTION-LOCAL.md#1-state-and-off-constraint-system)
reduces exactly to

    ∂t[(1/g−g) E×b]=0

by the axis derivative in AT65. This permits a persistent
nonzero response. On `g<1` its second harmonic must vanish:
`Z×curl Z=0`. All complex products in the following equations
are bilinear without conjugation.

### 2. Ellipticity of polarization is not an escape on a regular level

Where Z is nonzero and g less than one, write `curl Z=λ Z`
with λ complex smooth locally, using any nonvanishing component.
The field equation becomes

    ∇(gλ)×Z = (ω²/g−g−gλ²)Z.

If `Z·Z≠0` at a point, it stays nonzero on a neighbourhood.
Dotting with Z forces `(gλ)²=ω²−g²` there. Hence
`∇(gλ)×Z=0`, and differentiating the scalar equality yields
`g ∇g=−gλ ∇(gλ)`. In particular ∇g is parallel to Z and
also perpendicular to it. Thus ∇g vanishes there, including
at λ zero. On an open region with ∇g nonzero and `g<1`,
necessarily `Z·Z=0` throughout. Wherever the amplitude is
nonzero this says the real and imaginary parts A,B have equal
length R and are orthogonal. No polarization constraint on
plateaus of g was imposed.

### 3. Geometry on a regular level, including zeros

Suppose a nontrivial field exists. The radial constitutive
identity `1−g=a(|d|²+|r|²+|b|²)` makes g nonconstant.
There is an open set `g<1, ∇g≠0`. Z cannot vanish on all
of that set, since its curl would vanish there too. Around
a point with Z nonzero the values of g contain an interval.
By Sard choose a globally regular value in that interval
attained with Z nonzero. Its corresponding connected level
component Σ is compact without boundary since `g→1` at
infinity. Both A and B are tangent to Σ.

Where R is positive set `e₁=A/R`, `e₂=B/R`, `N=e₁×e₂`.
Write `λ=k+i h`. The equations

    curl A=k A−h B,       curl B=h A+k B

first show that the dual one-forms of A and B restricted to
Σ are closed. Moreover in a neighbourhood on Σ each is, up
to sign, the surface Hodge dual of the other by equal lengths
and orthogonality. Hence both are co-closed. These differential
equalities extend to all of Σ: they hold trivially on the
interior of the common zero set and by continuity on its
boundary. Thus the restricted forms are harmonic. A nonzero
harmonic one-form on a connected oriented surface has isolated
zeros: in isothermal coordinates its closed and co-closed
equations are the Cauchy–Riemann equations for its two components
with one sign reversed. The form here is nonzero somewhere
by choice of Σ. In particular the nonzero set is dense.

On that set evaluate the exterior derivatives of the ambient
dual forms on `(N,e_j)` as in [AT83 §2](AMT-ROTATION-CURVED.md#2-two-independent-curvature-conditions).
For rows i=1,2 the matrix is

    ⟨∇_N e_i,e_j⟩ + ⟨e_i,∇_{e_j}N⟩
       = (−h−∂_N log R) I + [ 0  −k
                                k   0 ].

Indeed `N×e₁=e₂`, `N×e₂=−e₁`. The frame derivative on
the left is skew. Taking the symmetric part forces the second
fundamental form to be scalar. Its trace-free part remains
zero if N is reversed, and vanishes everywhere by continuity
in the regular level normal. This step allows the previously
excluded nonzero k and does not require R constant on Σ.

A connected totally umbilic Euclidean surface is planar or
spherical: writing its normal derivative as `κ dX` for the
position X and commuting two coordinate derivatives gives
constant κ; then either the normal or `N−κ X` is constant.
Compactness excludes the plane and makes the component a
whole sphere. But the sphere carries no nonzero harmonic
one-form: a closed one-form is exact and a harmonic potential
is constant. This contradicts the choice of Σ.

### 4. Scope

Only the field equations and the stationary label reaction
were used. The argument requires no single Clebsch pair,
nonnegative entropy excess, no-node assumption or particular
symmetry of space. The decay at infinity is an explicit
hypothesis, not inferred from finite energy alone. The whole
bath and phase convention transform under a joint boost.
Nonlinear variation of g over a period, longitudinal potential,
material motion, or several frequencies remove steps of the
proof. An infinite plane has no compact regular level and
indeed supports the [AT82 oscillation](AMT-ROTATION-SLAB.md).
Analytic deduction after `9d64788`.
