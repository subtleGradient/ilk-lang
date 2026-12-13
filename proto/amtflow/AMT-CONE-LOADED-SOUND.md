# Can an exact lightlike edge coexist with causal loaded sound?

## Freeze AT281

Test the [AT280](AMT-CONE-SOLENOIDAL.md) loaded
principal equations in the moving material frame.
Include the full spatial wedge and arbitrary
transverse reactions in three spatial dimensions.
Seek necessary directional response and a compatible
nonlinear planar control, distinguishing a removed
mode from a causal sound mode. Compare both baseline
and reciprocal cones and the cold degeneracy.
Analytic falsifier only.

## Result · the loaded longitudinal mode outruns both cones

Even with arbitrary spatial rotation there is a
direction in which the flat current plus projected
solenoidal slip force the longitudinal principal
speed `1/q` in the material rest frame whenever
that channel is present. The baseline speed is
one, and the [reciprocal symmetric metric](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
gives speed q. At every `0<q<1` both tests fail.
An exact finite-amplitude traveling profile below
shows that this is not solely an artifact of a
linearization or a choice of coordinates. The
[AT280 edge](AMT-CONE-SOLENOIDAL.md) remains an
exact history of the tested equations, not evidence
of a causal evolution law.

### 1. A protected longitudinal pair in the principal equations

Use [AT279 conventions](AMT-CONE-PARCEL.md#1-contract-before-imposing-the-slip-condition)
in an inertial tetrad coinciding with u at a loaded
event. Work at principal order in the first-order
current variables; for a constant state these are
the exact linearized equations. Let `d=e+p>0`,
`E=δe`, `w=δu_sp`, `F_i=δJ_skew^{0i}` and
`G_ij=δJ_skew^{ij}`. Orthogonality implies

    δΩ^{0i}=w_j Ω^{ji},    F_i=α(δV_i+Ω^{ij}w_j).

The spatial G includes the boost of background slip;
only antisymmetry is needed. For real spatial covector
k and temporal frequency ν the projected divergence
requires `k·δV=0`: coefficient variations multiply
only background derivatives. Thus `k·F=α k_i Ω^{ij} w_j`.
The two conservation rows, the second contracted
with k, are

    −ν E+d k·w−k·F=0,
    −ν(d k·w+k·F)+q⁻² |k|² E=0.

Indeed `δp=E/q²`, the spatial symmetric velocity
stress has no first variation at rest, and
`k_i k_j G_ij=0`. Keeping both signs yields

    (q⁻² |k|²−ν²) E = 2ν k·F.

Every three-dimensional spatial antisymmetric
matrix has a kernel direction k, parallel to its
axial vector if nonzero. Along it the right side
vanishes **regardless** of the transverse evolution,
including changes of the wedge. At Ω zero this
holds in every direction. For `E≠0` it forces
`ν=±|k|/q`; if E is zero then `k·w=0` too.
Thus a compatible strongly hyperbolic completion
with a complete basis of causal physical modes must
remove both independent longitudinal entries from
that directional symbol, or change these principal
equations. Constraining away that response is not
the propagation of slower sound. This statement
assumes the projected slip constraint at principal
order on the physical amplitudes. A different
constraint, a connection supplying derivatives at
that order or a singular change of field order
requires its own test.

The covector norm at either sound root is
`|k|²(1−q⁻²)<0` in the baseline inverse metric
and `|k|²(q−q⁻³)<0` in the reciprocal inverse
metric. In particular the plane front is spacelike
for both. These signs survive joint boosts. The
speed gaps are exactly `(1−q)/q` and `(1−q²)/q`.
At cold rest d vanishes: one cannot divide by it
there or infer a regular cold sound mode by taking
the limiting value of the speed.

### 2. A finite wave without a geometric-optics approximation

On a uniform loaded background at rest choose
`0<q₀<1`, and let Q be any smooth profile in a
compact subinterval of `(0,1)` equal to q₀ outside
a finite interval. Set

    ξ=x−t/q₀,     q=Q(ξ),     θ=atanh q₀−atanh q,
    u=(cosh θ,sinh θ,0,0),     N=(sinh θ,cosh θ,0,0).

Allow constant signed V along N and constant
spatial wedge `Ω=ω dy∧dz`, including zero for
either. Then `u∧N` is constant and so is the
whole skew. Projected slip divergence vanishes
as in AT280. The symmetric conservation equations
are exactly

    u(e)+d N(θ)=0,          d u(θ)+N(p)=0.

These are the contractions parallel and orthogonal
to u; transverse pressures have no transverse
gradient. Here `u(ξ)=−N(ξ)/q` by the rapidity
addition identity, and `dθ/de=1/(1−q²)=1/(qd)`.
Substitution kills both equations pointwise for
every Q, with no residual or shock required.
The speed depends on the exterior load, not
the profile amplitude. In particular an initially
compact longitudinal change on the plane crosses
the leading baseline light front: if the support
ends at x zero, any sufficiently near leading
nonconstant value with `−(1/q₀−1)t<ξ<0` lies
at `x>t`. There the entire initial baseline
backward ball was unperturbed. The reciprocal
cone lies inside that baseline cone. The example
has infinite transverse extent and is a local
domain test, not finite total work on vacuum.

### 3. Check reachability in the tested spatial split

With zero wedge, take the background speed entry
zero and `|L|²=1−q−|V|²/α` strictly positive by
choosing V small. The rest sheets integrate since
the motion is longitudinal, and their baseline
metric in longitudinal arclength ℓ and y,z is
Euclidean. Integrating this signed square root
along ℓ supplies a projected gradient. In
particular V can be identically zero so no
harmonic slip freedom is essential.

For nonzero ω the same check works locally on
a transverse patch: choose Clebsch functions
`λ=ω y`, `β=z`, hence `R=ω y dz`, `V·R=0`
and `dλ∧dβ=Ω`. Choose the patch and magnitudes
so `H=1−q−(|V|²+ω²y²)/α>0`. Solve on each
sheet `h_y=√(H−h_ℓ²)` with `h(ℓ,0)=0`,
independent of z. The initial radicand is
strictly positive and the characteristic ODE
has a smooth locally invertible flow from that
line, with smooth dependence on the sheet label.
Then `L=D h` has the required squared norm.
This is a local lift, not a global decaying
Clebsch representation. The superlight control
already works with all transverse entries zero.

The velocity sum is not identified with the
material drift. Independent potential-rate laws
or a full connection could prevent this particular
history. Any proposed repair still allowing ordinary
longitudinal perturbations must explain which term
changes the directional balance in §1. Analytic
deduction after `89e8b3d`.
