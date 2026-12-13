# Does a compact second load break the cone after slow creep?

## Freeze AT52

Use [AT51](AMT-REFERENCE-PREPARE.md) from cold rest to prepare
approximately relaxed but stretched material. Prescribe a second
compact timelike drive, planar on a central plateau. Seek a genuinely
negative constrained light margin at a central event with all other
amplitudes small. Require control of the taper and induced fields,
no initial gauge seed, no reliance on a periodic boundary, and
an explicit order of limits for nonuniform distortion bounds.
Separate the auxiliary prescribed-motion calculation from the
first failure of the physical equations. Analytic only.

## Result · a compact cold-start counterexample for every nonzero coupling

The mixed commutator coupling admits no uniform baseline-causal
neighbourhood described solely by small velocity, density deviation,
relaxing distortion and field. A compatible reference shape with a
large stretch is accessible from rest and can expose the bad pole
under a second small load. This is a **forced-law falsifier**. The
construction does not assume an evolution of the free system beyond
its first unsupported event.

### 1. Target and the two limits

Take fixed finite `κ≠0`, either mass and `α=1/137`. Write δ for a
small positive number, `N=1+δ`, `q=1−δ²`, `w=mN+N²`. Choose
`t>1` by

    κ² δ⁴ (t−1/t)² = 2(w−α N²)(1/q−q).

Thus `δ t` stays bounded as δ decreases, with constants depending
on κ. The target is a central rest event with entropy density N,
`B=I`, zero gauge field and diagonal A with first two entries
`t,1/t` (or a relative `O(δ)` change). It has the strictly negative
unit-speed determinant of [the loaded test](AMT-ENTROPY-COMMUTATOR-MARGIN.md#4-control-relaxed-b-does-not-bound-a).

Use [AT51](AMT-REFERENCE-PREPARE.md) to create an affine plateau
with `A=diag(t,1/t,1)` at the end of the first drive. Fix its
final radius larger than the entire support of the second drive
plus a fixed buffer. Make the first velocity by the indicated
curl cutoff of the diagonal generator, with radial cutoff. It
is equivariant under all three coordinate half-turns. For each
fixed δ the finite map and its support may be large. First analyze
the second drive for ideal incoming data `B=I,ζ=1,K=0` on that
actual map. Then take the first duration sufficiently long at
this fixed δ. No uniform AT51 constants as δ tends to zero
are required.

### 2. A planar rate with two independently controlled endpoints

Use bath time `0≤s≤1` during the second drive (proper density
will be denoted by ρ here). Take a smooth compact spatial cutoff
equal to one on a ball about the origin, radial and supported
within the affine plateau. Prescribe the gradient velocity of
the cutoff times

    g(s) x₁²/2,       g(s)=a f₁(s)+b f₂(s).

Choose two nonnegative smooth time bumps of unit integral, the
first strictly earlier than the second, both interior to the
interval. This is a *velocity* control; the supporting force is
calculated from the current. The motion is timelike for small a,b.
All half-turns persist. In the unique prescribed-motion solution
the central electric and magnetic vectors vanish exactly at every
time: neither has a common nonzero fixed vector under the rotations.
They need not vanish anywhere else. This removes a potential
dependence on incoming radiation in computing the central ODE.

At the center the material is stationary and its projected gradient
is `diag(g,0,0)`. For the ideal initial data write
`B=diag(exp(2l),exp(−l),exp(−l))`. The full conjugate shape
force is the zero-field one there, so

    ρ=exp(−∫₀ˢ g),     n=ρζ,
    l′=2g/3−(exp(2l)−exp(−l))/(3τ),
    ρ Θ ζ′=Q.

These are exact proper rates. The derivative of the endpoint
`(n−1,l)` at a=b zero has columns

    (−1, (2/3)∫₀¹ exp[−(1−s)/τ] f_i(s) ds).

Production is quadratic and the two weighted integrals differ
strictly. Hence by the implicit function theorem there are
`a,b=O(δ)` giving exactly `(δ,0)`. They are independent of t
since K vanishes at the center. The first two entries of the
final A are `t exp(4∫g/3)` and `exp(−2∫g/3)/t`, respectively.
Their difference is `(t−1/t)(1+O(δ))` for the chosen t. Thus
the negative determinant survives for every sufficiently small
fixed δ. A single monotone compression would generally have left
nonzero l, which is why the second time profile matters.

### 3. The taper does not require an imposed zero field

The central symmetry calculation requires a solution of the
prescribed-motion problem. Here are uniform estimates on the
second interval for the ideal incoming data. First work with
the constant incoming A extended across space, then restore
the actual map outside the buffer. In this calculation the
transported shape `A_* = δ A` and its spatial derivatives through
any fixed order are bounded independently of δ. Its kinematic
equation is linear in A; the prescribed velocity and its spatial
and time derivatives are `O(δ)`. Write

    log B=δ C_*,     n−1=δ H_*,     Y=δ² Y_*,

where Y is [AT51's transported field effort](AMT-REFERENCE-PREPARE.md#2-remove-the-apparent-loss-of-a-derivative).
Use `k≥4` spatial Sobolev derivatives. On bounded rescaled ranges,

    J/δ²=κ H_*² ax[A_*,(exp(δ C_*)−I)/δ],
    L−I=O(δ²),      S−I=O(δ),       X=O(δ²)

with S the field matrix and X lab fluxes, not stress. The quotient
is smooth at zero by its entire series. In shape variations
`J_B=O(δ)`, `J_n=O(δ)`; paired with the field these contribute
only `O(δ³)` to the shape force and temperature. Estimate the
derivatives by differentiating J before rescaling, not by assuming
the large unscaled A is bounded uniformly. The inverse lab field
map and the proper clock are smooth on these ranges.

More explicitly, substituting the scaled variables in the
transported effort system, `D₀ j/δ²` is a smooth function of
the scaled state and the prescribed motion after substituting
the shape and entropy ODEs. In `D₀ H_*` the expansion is divided
by δ and production contributes `O(δ)`; in `D₀ C_*` the
strain rate is divided by δ and the relaxation has linear part
`−C_*/τ`. The triad and Γ introduce no singular coefficient.
Thus the equations extend as a smooth symmetric hyperbolic
system in these scaled variables to δ zero. At zero the
transport velocity vanishes, `A_*` is constant, density and
shape solve linear forced ODEs, and the field solves the
constant vacuum curls with a smooth prescribed forcing from
those ODEs. The limiting solution is smooth through the whole
unit interval. Here `δt` extends smoothly from the positive
side by the defining quadratic and `a/δ,b/δ` by the endpoint
construction. Local symmetric hyperbolic existence and continuous
dependence on successive subintervals of that fixed smooth solution
give the stated bounded rescaled ranges for small δ. Constant
backgrounds are subtracted when taking whole-space Sobolev norms.

Outside the second drive's support the incoming ideal data with
arbitrary static A, `B=I,n=1,K=0` solve the equations exactly.
For constant incoming A the rescaled symmetric problem has
uniformly bounded characteristic speeds (at most two for small
δ by continuity from unit speed), so a buffer larger than two
in bath length units suffices. Glue in the actual incoming A
where the constant-background solution remains trivial. A need
not be constant or small in this outside region. The prescribed
solution thus constructed uses the compatible first map everywhere.
Equivalently the auxiliary constant extension only proved local
estimates and is not part of the preparation.

### 4. Actual cold start, pole and stopping rule

Now fix δ. The complete ideal incoming state is smooth with
compact deviations and finite distortion. AT51 approaches it
in arbitrarily high fixed Sobolev order as the preparation slows;
A agrees exactly at the handoff. By continuous dependence of
the prescribed system about this finite solution the actual second
drive exists on the unit interval, with deviations from the ideal
one arbitrarily small for sufficiently slow preparation. The
compact force is the divergence of the actual symmetric current
with its proper heating and polarization, not the ideal taper
force. No second initialization or gauge reset occurs. Work is
the integrated energy change, with zero comoving power. As in
[the helical audit](AMT-REFERENCE-HELIX-REVIEW.md), prescribe only
the spatial force profile; its time component is the contraction
with the actual three-velocity, also under perturbations. Finite
spatial support follows for each finite duration.

At the ideal terminal center the shear and transverse potential
pair normal to axis one has unit-speed determinant

    (w−α N²)(1/q−q) [1−2(1+O(δ))²] < 0.

The off-diagonal term comes from the variation of the commutator
even though J itself is zero. The electric displacement of this
mode is transverse, the shape variation comes from a common label
gradient and the kinetic form is positive. For the actual data
the strict negative direction persists by continuity at fixed δ:
Gauss elimination is regular there, and the positive leading
kinetic form makes the physical pencil positive at sufficiently
large speed. Thus an outside-light root exists. For κ zero this
mechanism vanishes. The test compares a material-rest pole to
η, with both transformed under any joint boost.

The forced identities certify that a cold-start attempt at these
two loads must fail a gate **at or before** this event. If another
mode, loss of regularity of the free equations, or a domain exit
intervenes earlier, stop there. The prescribed-motion system uses
no mechanical characteristic inversion past a failed pole. No
physical continuation or spontaneous preparation is inferred.
An additional restriction on cumulative distortion or the admissible
forces would have to be specified and defended; an instantaneous
small-field test alone is insufficient. Analytic deduction after
`60a6f42`.
