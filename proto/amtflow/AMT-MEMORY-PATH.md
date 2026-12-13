# How accurately does the tensor history determine transported stress?

## Freeze AT31

Extend [AT30](AMT-MEMORY-JETS.md) to arbitrary smooth timelike motion
from known rest, under its material-axis and positive-load bridge.
Test finite-time R1 reconstruction from continuous symmetric tensor
values without supplied derivatives, with uniform spatial C² velocity
bounds. Seek a sharp pairwise modulus for terminal stress, a compact
near-rest saturation test, and a causal-domain statement. Separate
history replay from a local Markov evolution. No physical runs.

## Result · sharp sixth-root stress stability on the past light cone

Under this proposed bridge, the symmetric tensor history in a
finite past η-cone fixes the R1 stress at its tip, including after
motion through unloaded regions. The inverse can be very poorly
conditioned. With the bounds below, reducing the worst-case stress
uncertainty by a factor of ten can require a millionfold reduction
of tensor error in scaling order.

### 1. Observable and hypotheses

Compare two exact smooth histories on `0≤t≤T`, `|x−x_*|≤T−t`
in an inertial bath, `c=1`, with unit initial density, initially
identity labeling, zero initial motion, heat and memory deviation.
Use [AT30's bridge](AMT-MEMORY-JETS.md): `M=sym U`, the metric
axis is the material four-velocity, `1−q≥κ|v|²` with κ positive.
Fix uniform bounds `q≥q_min>0`, `|v|≤V<1`, `|∇v|+|∇²v|≤K`.
These are hypotheses on the solutions, not alterations of the data.
Use [SC-1 + R1](SC1-RELAX.md) with fixed parameters and bounded
regular state range away from degeneracy. Let δ be the supremum
of the component differences of M on the cone. Then for the full
bath stress-energy tensor at the tip,

    |T₁^{μν}−T₂^{μν}| ≤ C δ^(1/6)     (0<δ≤1).

Constants may depend on the stated bounds, parameters and duration.
This is an inverse estimate for compatible records, not a guarantee
for arbitrary noisy arrays. The cone used here is the comparison
medium's baseline η cone, not a claim about the optical cone of an
AMT completion. A joint boost maps the cone, bath and initial slice
together. Norms refer to that specified tetrad.

### 2. Recover transport even at a zero of load

Write `g=1/q−q` and `W(v)=v/(1−|v|²)`. The [exact matrix identity](AMT-FRAME-RECOVERY.md#1-exact-inverse-and-image-test)
gives `M₀·=−gW(v)` and `q=det(η⁻¹ M)^(−1/2)`. Thus the
differences in g and in `gW` are bounded by `Cδ` on this range.
The derivative of W is symmetric with smallest eigenvalue at
least one, so `|W(v₁)−W(v₂)|≥|v₁−v₂|`. Subtract with the larger
g as prefactor, using bounded W:

    max(g₁,g₂) |v₁−v₂| ≤ Cδ,
    max(g₁,g₂) ≥ κ max(|v₁|²,|v₂|²) ≥ κ |v₁−v₂|²/4.

Consequently `sup |v₁−v₂|≤Cδ^(1/3)`. At exact zero load the
inequality fixes v to zero. Elsewhere invert W along its radial
direction. No positive lower bound on nonzero load is necessary.

### 3. Follow the correct particles, using only past data

Trace both trajectories X backward from the same tip by `Ẋ=v(t,X)`.
Each remains a distance at least `(1−V)(T−t)` inside the spatial
ball. The velocity estimate and Gronwall give
`sup|X₁−X₂|≤Cδ^(1/3)`. For the Jacobian `J=∇v` we need an
integral estimate, not a spatial derivative at the tip itself.
In fixed dimensionless units put `r=δ^(1/6)`. Before the last
`r/(1−V)` of time, directional differences of step r at X₁ give

    |J₁(t,X₁)−J₂(t,X₁)| ≤ C(δ^(1/3)/r+K r).

The shift from X₁ to X₂ costs at most `K|X₁−X₂|`. During the
remaining interval use `2K` directly. Thus the time integral of
the Jacobian discrepancy along the two paths is `O(δ^(1/6))`.
This also works if the final interval covers the entire history.

On each recovered path integrate forward from the known initial
state, using the spatial deformation gradient F, not a transported
orthonormal frame. In material coordinates the exact equations are

    Ḟ=J F,   h=F⁻¹(I−vvᵀ)F⁻ᵀ,    s=√det h,    C_body=s^(2/3)h⁻¹,
    Y=γ⁻¹ C_body,    Γ=(1−|v|²)^(−1/2),
    γ̇=(C_body−γ tr Y/3)/(Γτ),
    χ̇=μ tr[(dev Y)²]/(2Γτs).

Here dots are bath time along the path. The factors Γ convert
proper rates once. Smooth dependence and the integrated J bound
give `O(δ^(1/6))` errors in F, γ and χ by Gronwall. The label
gradient at the endpoint is `Ψ=F⁻¹[−v | I]`; substitution in
[the stress current](SC1-RELAX.md#L109) proves the claim. For
δ zero the recovered velocities agree everywhere, hence so do
their interior derivatives and the endpoint stress by continuity.

### 4. A compact family attaining the exponent

Use the [AT29 flow](AMT-MEMORY-CENTER.md) with a fixed time bump
supported strictly before T. For a small positive number λ let
`S₀=diag(1,−1,0)`, and `φ(y)` a smooth radial cutoff times
`y·S₀ y/2`, equal to this polynomial near zero. Prescribe

    v_±(t,x)=±λ² g_drive′(t) (∇φ)(x/λ).

These are exact potential velocities, compact in a ball of radius
`O(λ)` inside the past cone during the drive, with zero net flow
map at return. Their first spatial derivatives are `O(λ)` and
second derivatives uniformly bounded. They remain timelike and
near rest, including deformation and R1 memory. Take the algebraic
reader `L=v`, `q=1−|v|²`, other loads zero, material axis.
The even blocks coincide and mixed entries differ by order `λ⁶`
in sup norm, attained where the bump derivative and gradient
are nonzero. At the origin the exact central motion uses
`S=±λ S₀`, hence the nonzero linear contrast from AT29 gives
a terminal stress discrepancy of order λ. This excludes every
higher uniform exponent. As in [the center audit](AMT-MEMORY-CENTER-REVIEW.md)
the compact potential cutoff need not respect a separate `s≤1`
ceiling. Neither that ceiling nor a mean-pressure ceiling is in
this theorem. These are forced constitutive controls; no claim
of unforced access or PP feedback follows.

This reconstructs the stress from a continuous spacetime record.
It does not remove the need for causal state during evolution,
certify a discretization, or recover a velocity absent the bridge.
Analytic deduction after `8bfd5fc`.
