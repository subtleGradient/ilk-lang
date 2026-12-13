# Can a cold exterior contain a closed field line with forbidden flux?

## Freeze AT78

Attempt a local physical lift obstruction in the [AT76](AMT-DIRECTION-EXTERIOR.md)
stationary exterior using finitely many disjoint copies of
[AT57](AMT-DIRECTION-EMISSION.md). Require realizable signed
polarizations, controlled far-field and fixed-time errors, a
persistent closed integral curve under small spatial C¹ changes
and nonzero magnetic flux through a spanning surface in the cold
ball. No velocity smallness or regular-potential assumption beyond
a smooth physical velocity and its single-pair identities. Distinguish
a field line at one time from dynamical persistence. Analytic only.

## Result · no smooth single-pair velocity even on one cold ball

The proposed equations permit a mechanical preparation giving
a closed magnetic line with **nonzero flux through its disk**.
On that ball alone no smooth rotational velocity can both have
the measured curl and be perpendicular to it. There is no need
to bound the hidden velocity, choose potentials across the axis,
or extend a gauge through either launch region. This strengthens
the [integrated helicity exclusion](AMT-DIRECTION-EXTERIOR.md)
by a different constructed disturbance. It says nothing about
how long a material structure survives.

### 1. A robust spatial test

Use dimensionless coordinates y on the ball `|y|<2`. With
`ρ²=y₁²+y₂²`, `z=y₃`, take the solenoidal polynomial

    B=(−y₂+y₁ z, y₁+y₂ z, ρ²−1−z²).

Its integral curves near the unit circle satisfy
`θ′=1`, `ρ′=ρ z`, `z′=ρ²−1−z²`. Prime denotes a curve
parameter, not physical time. The circle `ρ=1,z=0` is a
periodic orbit. In the transverse section the linear matrix
has rows `(0,1),(2,0)`, hence the return multipliers are
`exp(±2π√2)` and neither is one. The upward flux through the
flat unit disk is `2π∫₀¹(ρ²−1)ρ dρ=−π/2`.

There exists a fixed C¹ tolerance on the closed ball preserving
a nearby periodic line and a spanning disk with flux below
`−π/4`. Indeed the angular rate stays positive on a thin
tube. On a sufficiently small section around the orbit the
one-turn map exists and varies continuously in C¹ by the
ordinary differential equation and its variation equation.
The fixed point persists by invertibility of the derivative
of the return map minus identity. Write the resulting curve
as a small C¹ radial and height displacement over θ. Extend
these displacements to the disk with a smooth radial cutoff
zero near the center and one at the rim. These embedded disks
converge in C¹, giving the asserted flux continuity. Only a
finite spatial tolerance is needed; no uniform stability over
many turns is assumed.

### 2. What one cold launch can send to a distant ball

Use the [AT57](AMT-DIRECTION-EMISSION.md) compact gradient
drive whose fourth-order source J has nonzero spacetime integral
M. Its magnetic coefficient satisfies the retarded wave equation
with source `S=−curl curl J`. Observe at bath time L in a
fixed bounded x ball, with launch center `−(L−s)n` for a
fixed unit n and fixed real offset s. Then

    L b₄(L,x) = W_n(s−n·x)+O(1/L),
    W_n(u) = (1/4π) ∫ S(u+n·y,y) d³y.

The estimate holds in C¹ on the ball. In fact in the retarded
integral the distance is `|(L−s)n+x−y|` with y in a fixed
compact source ball. It equals `L−s+n·(x−y)+O(1/L)` with
the same differentiated estimate, and L divided by that distance
is `1+O(1/L)`. Smooth compact sources bound all needed Taylor
remainders. This is a coefficient limit, not a radiation-zone
substitution in the nonlinear equations.

Integrating the two spatial curls by parts on this retarded
plane replaces each spatial derivative by `−n_i ∂u`. Thus

    W_n(u)=(I−n⊗n) ∂u² ∫ J(u+n·y,y) d³y /(4π).

Choose n perpendicular to M. The projected primitive has
nonzero integral and compact support, so W_n is a nonzero
smooth compact transverse profile. Proper rotations of the
drive carry this profile to any desired normal. Rotations
about that new normal rotate the entire transverse plane.
A positive scalar multiple of the profile is obtained by
scaling the force by its fourth root; a half-turn about the
normal reverses the leading vector. Simply negating the force
would not do this.

### 3. Synthesize the local polynomial without imposing a field

For a fixed normal identify the transverse plane with ℂ so
that rotation is complex phase. Write W for the nonzero profile
just obtained. The vectors

    (W(s), W′(s), W″(s)),      s real,

span ℂ³ over ℂ. Otherwise W satisfies a nontrivial constant
coefficient scalar ordinary differential equation of order at
most two and vanishes on an open half-line, impossible by
uniqueness. Pick three offsets giving a basis. Complex linear
coefficients are physically realized by the rotation and
positive scaling above, not by complex fields.

Consequently on `x=δ y`, for small fixed positive δ, sums of
three such profiles can approximate any transverse polynomial
of degree at most two in `n·y` to `O(δ)` in C¹ on `|y|≤2`.
Match the three Taylor coefficients of `W(s−δ n·y)` exactly;
the required complex weights are `O(δ⁻²)` and the Taylor
remainders including y derivatives are `O(δ³)`. These are
finite drive ratios fixed before taking the physical amplitude
small.

The span of `a(n·y)^j`, `a⊥n`, over unit n equals the space
of solenoidal homogeneous vector polynomials of degree j for
`j=0,1,2`. To check this, in the symmetric coefficient tensor
pairing an annihilator is a homogeneous vector polynomial P(n)
parallel to n for all n. For `j≥1` each component is divisible
by its coordinate since it vanishes on the corresponding plane.
The quotients coincide by parallelism. Thus `P(n)=n h(n)`
with scalar h of degree `j−1`, exactly the range of the
transpose of divergence up to a nonzero degree factor. At
degree zero the annihilator is zero. Finite dimensionality
gives a finite decomposition of B by these profiles.

First choose δ so the Taylor error is less than a quarter
of the tolerance in §1. Repeated normals could put source
balls on top of one another. After all weights and offsets
are fixed, perturb their normals by sufficiently small proper
rotations to make every normal distinct, spending less than
another quarter by continuity on the fixed ball. Now let L
be sufficiently large and finite. All source centers have
pairwise distances growing linearly with L, so the launch
balls and the compact linear material histories are disjoint.
The total quartic coefficient is exactly the sum; each drive
still starts from cold rest with no gauge forcing. The finite
sum of the far-field errors in `L b₄(L,δ y)` costs less
than another quarter. For fixed `c_L<V<1`, also require
`L−s−2δ>R+VL` for each center and its support radius R.
This is possible regardless of how small the angular separations
are. The actual material on the observation ball will then be
exactly cold by [AT76 §1](AMT-DIRECTION-EXTERIOR.md#1-an-exact-slower-domain-for-material-variables).

### 4. Transfer and local contradiction

With these finitely many smooth compact potential forces now
fixed, multiply the entire drive by ε. They have zero integrated
spatial force and torque at every time, and power is determined
by the actual velocity. They end well before observation.
The [fixed-time coupled estimate](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
gives

    L ε⁻⁴ b_actual(L,δ y)=L b₄(L,δ y)+O_{L,δ,profiles}(|ε|)

in spatial C¹. Take nonzero ε small enough for the final
quarter of the tolerance and the weak exterior estimate. No
simultaneous long-time and weak-amplitude limit is taken.
The actual magnetic line on the ball closes and the magnitude
of its spanning flux is at least `δ² |ε|⁴ π/(4L)` in bath
units. The same conclusion holds for a sufficiently small
relative C¹ perturbation. This is a controlled reverse test,
not a claim of generic initial geometry.

Suppose on that ball a smooth physical velocity r satisfies
`curl r=γ b_actual` and `r·curl r=0`, with constant nonzero
conversion γ. The latter is necessary for a single-pair
velocity even with singular charts if the identity extends
by continuity. Its circulation around the closed magnetic
line is zero since the tangent is parallel to its curl.
By Stokes the same circulation equals γ times the nonzero
flux, a contradiction. No velocity magnitude, endpoint
condition at infinity or choice of temporal derivative enters.
This uses the physical rest slice, which coincides with the
bath slice on this ball and is transported under joint boosts.
The test distinguishes a singular *chart* from an actual
defect in the velocity or a change to the wedge law. It does
not admit the comparison through earlier source failures.
Analytic deduction after `f7d0115`.
