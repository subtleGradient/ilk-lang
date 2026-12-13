# Does the split response cover a circular release beyond its first rates?

## Freeze AT127

For [AT126](AMT-OPTICAL-RESIDUAL-SPLIT.md) test smooth compact
axisymmetric azimuthal releases in three dimensions away from
the axis. Seek exact nonlinear short-time coverage, including
nodes and arbitrarily steep smooth profiles. Check the sign of
the variable-coefficient retarded kernel after symmetry reduction,
bound the remainder and handle zero exterior and the axis.
Separate existence for individual data from uniform survival.
Analytic only.

## Result · exact coverage for a nonzero interval, including nodes

The split control survives the [AT124 circular test](AMT-OPTICAL-RESIDUAL-SIGN.md)
on an actual smooth time interval for each datum. The proof
uses the interior of the light cone in **two** spatial
variables. It does not assume that the three-dimensional
variable-speed wave equation has positive tails.

### 1. Preserve the polarization

Keep the [AT126 control](AMT-OPTICAL-RESIDUAL-SPLIT.md#3-an-explicit-reciprocal-control-ours)
with `0<κ≤1/(4a)`. Initially r,d are arbitrary smooth compact
azimuthal vectors independent of angle in cylindrical components,
supported off the axis. Take `b=curl r`, `φ=a|r|²`,
`π=2aκ r·d`. Require strict `M>12aY` and `φ<1/3`.
These conditions allow the sharp profiles of AT124 for
sufficiently small entries. There is no common bound on
higher derivatives. For each datum smooth local existence
and continuity preserve the strict margins on some interval.

Since `curl(M b)` is azimuthal for axisymmetric meridional b
and `curl(A d)` meridional for azimuthal d, the solution
preserves these classes. Equivalently use uniqueness under
rotations and reflection in a meridional plane combined
with sign reversal of the skew fields, with b axial under
reflection. Thus `div r=0` identically for `r_t=A d`.
The primitive is an angular lift `r♭=ρ r_θ dθ` away from
the axis with orthogonal spatial gradients. In this sector
its azimuthal component can alternatively be read from
the circulation of b over the filled disk divided by `2πρ`.
No elliptic update is used.

The initial exterior is exactly cold. Before using the
desired sign, take a finite auxiliary upper speed from
the regular compact state range by symmetric hyperbolicity.
By finite propagation shorten the interval so all possibly
nonzero fields remain in a compact annular cylinder inside
`ρ>0`, with a larger such cylinder containing their short
backward cones. This also follows for r by its local rate.
No boundary condition on an artificial annular wall is needed.

### 2. Move the indefinite terms to the operator

Put `W=φ−a|r|²`, initially zero with zero time derivative.
Substitute `∇φ=∇W+a∇|r|²`, `A=1−W−a|r|²−4aY` into
the exact AT126 equation. In cylindrical coordinates set
`v=(r·∇)r=−|r|² e_ρ/ρ`. With ordinary Euclidean vector
derivatives (including variation of the angular unit vector),

    (L+2a v·∇−2a|d|²)W = S,
    L=∂t(A⁻¹∂t)−ρ⁻¹∂ρ(ρ M ∂ρ)−∂z(M ∂z),
    S=(1/(2κ)−2a+2a²|r|²+8a²Y)|d|²+(B+P+U)/κ
      +2aM|∇r|²−2a² v·∇|r|².

Here `|v|≤|r||∇r|` and `|∇|r|²|≤2|r||∇r|`. The
last line is bounded below by `2a(M−2a|r|²)|∇r|²`.
At release `M−2a|r|²=1−3φ>0`, so after shortening the
interval by continuity S is nonnegative everywhere. This
uses neither a sign of W nor a lower bound on any nonzero
source. Regard the smooth coefficients along the actual
solution as given for this linear identity.

### 3. Local positivity in two spatial dimensions

Here are details of the short-time kernel argument. Multiply
the equation by positive A. The principal part is that of
the wave operator for the auxiliary metric
`dt²−(A M)⁻¹(dρ²+dz²)`; differences are smooth first and
zeroth order terms. This metric describes a scalar operator
in the proof, not an additional material metric.

For a pole y use a causally convex normal neighbourhood,
and let Γ be signed squared geodesic interval, positive
inside the timelike cone. Use metric volume for the source.
The local retarded parametrix for the resulting operator Q is

    (2π)⁻¹ Σ_{j=0}^6 u_j(x,y) Γ_+^(j−1/2)

on the future side only. To specify the remainder, write
`Q=□+V·∂+c`, `h=□Γ+V·∂Γ`. The product rule and
`|dΓ|²=4Γ` give the transport equations, `p=j−1/2`,

    p [2∇Γ·∇+h+4(p−1)] u_j = −Q u_{j−1},

with zero right side for j zero and `u₀(y,y)=1`.
Indeed in normal coordinates `∇Γ·∇=2x·∂` centered at y
and `h(y)=6`. The leading equation integrates to a positive
exponential along each ray. Dividing subsequent equations
by that leading factor leaves radial operators `x·∂+j`,
inverted by integration along the ray with weight `s^(j−1)`
on `[0,1]`. Thus all coefficients are smooth jointly in a
small common neighbourhood. The distributional leading
normalization follows from the flat retarded kernel
`1/(2π√(t²−|x|²))` inside the future cone: its spatial
integral is t. Off the vertex the power differentiation
identities hold by distributional continuation from positive
exponents; at the vertex higher terms have zero initial
flux by scaling. Only the leading term contributes a delta.

The uncancelled error is `(Q u₆) Γ_+^(11/2)/(2π)` on the
future side. It is at least C² across the cone and vertex,
uniformly for poles in a compact smaller patch. Subtract
the solution driven by this error with zero past data.
It is supported in the causal future and uniformly bounded
by a constant C: local wave energy estimates through two
spatial derivatives bound the spatial H² norm of the
correction by a fixed multiple of the time integral of
the H² source norm, followed by two-dimensional Sobolev
embedding. One may cut off the error outside a larger patch
before solving, since only short causal diamonds are used.
This avoids assuming convergence of an infinite series.

Shrink the diamonds so `u₀≥1/2` and

    Σ_{j=1}^6 sup|u_j| Γ^j + 2π C √Γ < 1/2

inside each future cone. This is possible as Γ tends
uniformly to zero with the time span on the compact set.
The exact retarded kernel is then nonnegative, with the
integrable leading singularity on the cone and zero outside.
A finite cover gives one positive time for the entire
annular region. This is a local sign theorem, not a
maximum principle for arbitrary elapsed times.

### 4. Scope

Integrating against `A S≥0` gives `W≥0` everywhere on the
shortened interval. Consequently `φ≥a|r|²` and all fronts
obey `√(AM)≤q≤1` as an upper bound in the supplied bath.
The slice, support and bath are transported together under
joint boosts. The result includes zero initial rotation and
nonzero azimuthal slip, but not creation from a completely
cold state. The lift here has slip **parallel** to rotation
where both are nonzero, perpendicular to vorticity. The
excess W has no identified PP carrier. No uniform lifetime,
late-time survival, nonaxisymmetric stability, or admission
of a physical continuum follows. Analytic deduction after
`304b932`.
