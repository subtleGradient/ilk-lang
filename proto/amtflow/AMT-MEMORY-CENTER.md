# Can the entire pointwise tensor history recover a returned shear?

## Freeze AT29

Strengthen [AT28](AMT-SHEAR-RETURN.md) at a material center using
exact finite relativistic motion. Compare two symmetry-related
histories with identical central tensor values including any
equivariant skew response, equal heat and energy but opposite
signed residual stress under R1. Check compact realization, clock,
drive and traction, what is actually observable after release,
and whether spatial derivatives or tensor extension evade the result.
No experiment or correspondence.

## Result · even all time derivatives can miss the direction

Two smooth return histories give exactly the same central PP tensor
record in any deterministic rotation-equivariant channel assignment
of the stated kind. Yet the proposed R1 law gives opposite nonzero
traction contrasts in the same physical frame at release. This
requires neither a choice of which velocity is longitudinal nor
an assumption that the skew sector is passive. The key restriction
is **pointwise** reading, not the size of a time window.

### 1. A timelike closed motion

In the inertial bath, `c=1`, let S be a constant symmetric trace-free
matrix. Take a smooth nonnegative bump g supported in `(0,T)`, not
identically zero. With a compact radial cutoff ζ equal to one near
zero prescribe the Eulerian velocity

    v(t,x)=g′(t) grad[ζ(x) x·Sx/2].

Its smooth flow is the autonomous flow of the spatial gradient at
parameter `g(t)` starting from the identity. Thus at T it is exactly
the identity everywhere, not just to first order. With fixed cutoff
and duration take S sufficiently small so the maximum speed is
strictly below one. The smooth flow is invertible, has bounded
support relative to rest, and is precisely `x=exp(g S)X` near
the central label throughout. The full rest strain uses
`h=F⁻¹(I−vvᵀ)F⁻ᵀ`, `F=∂x/∂X`, hence proper density is
`√(1−|v|²)/det F`. Only at the center do we use `v=0` for the
entire history. There `det F=1`, `s=1`, proper time is t, and

    C=s^(2/3)h⁻¹=exp(2g S).

The calculation is exact in S. This is a **controlled constitutive
probe** of [SC-1 + R1](SC1-RELAX.md), not a free solution. Evolve
its local memory and heat ODEs from `γ=I,χ=0`. On this fixed finite
interval small S keeps the path near cold rest by smooth dependence;
the strictly sublight [rest acoustic margins](SC1-RELAX.md#4-linear-stress-modes-and-characteristics)
persist by continuity on the compact direction sphere. A supporting
four-force density is `∂μ T^{μν}` from that state. It is spatially
compact, orthogonal to u by the proper heating balance and need not
be a gradient even though v is. Holding the return through a quiet
interval can still require support away from the center. Remove
the drive at T and compare the release traces, not an asserted
future held at rest. No work is omitted: the work integral over
space and the controlled interval equals the total energy change,
including heat, by compact support of the stress deviation.

### 2. What a pointwise tensor sees

Take `S=diag(a,−a,0)`, `a>0`. The drive and initial state are
invariant under half-turns about x and y. The central worldline is
fixed. A deterministic equivariant assignment from these histories
with no external orientation must have zero vector at the center
for any spatial vector or axial vector, since the two rotations
have no common nonzero fixed vector. This applies to the metric
frame's spatial velocity, slip and the spatial skew dual. The
only symmetric entry left in [PP's matrix](AMT-CHANNELS.md#from-fields-to-a-sample-and-back)
is the scalar q with its reciprocal spatial diagonal.

The opposite drive `−S` is a rotation by 90° around z of this
whole experiment, including the cutoff. Therefore even an arbitrary
equivariant scalar history q is the same in both. Both central
matrices are exactly `diag(−q,1/q,1/q,1/q)` at every time of
regularity. Any properly transforming scalar such as heat is equal
as well. If every load is the squared norm of an equivariant
velocity, q is identically one there. That last condition is not
needed. A joint boost maps the two records to equal tensors on
the transformed worldline, not to a new drift experiment.

### 3. What the central traction sees

In the principal basis the memory stays diagonal, with entries
`γ_i`. Put `j=tr(γ⁻¹ C)/3`. The [proper R1 equation](SC1-RELAX.md#2-state-and-algebraic-rates)
gives exactly

    γ₁(T)−γ₂(T) = (1/τ) ∫₀ᵀ exp[−∫ₜᵀ j(s) ds/τ]
                                  · 2 sinh(2a g(t)) dt > 0.

Here the common damping coefficient may itself depend on the
entire evolving state. No constant-coefficient replacement was
made. At return `F=I`, so [the tensile-positive stress](SC1-RELAX.md#L116)
is `σ′=α dev γ⁻¹`. Its contrast

    σ′₁₁−σ′₂₂=α(1/γ₁−1/γ₂)<0

reverses sign exactly under the other drive. Equivalently take
unit normal `(1,1,0)/√2` and tangent `(1,−1,0)/√2`. Their
traction contraction is half this signed contrast; the mean
pressure cancels. This is a material stress at a virtual cut,
not a boundary law for a new void. The two experiments have
equal energy density and retained heat at the center by rotation
covariance; the tested normal and tangent are kept fixed to
distinguish them. At `a=0` the signal vanishes. The first-order
coefficient agrees with [AT28](AMT-SHEAR-RETURN.md).

### 4. Rank and what should actually be stored

For arbitrary small trace-free symmetric S, diagonalize once
and use the same flow. Differentiation of R1 at zero gives

    δσ′(T)=−(2α/τ) [∫₀ᵀ exp(−(T−t)/τ)g(t)dt] δS.

The derivative is invertible on the five-dimensional space.
Thus the accessible terminal stresses contain an open set by
the inverse function theorem. If all central loads are velocity
norms, the pointwise PP record is constant throughout this
family. A smooth local state encoding all the observed stresses
without spatial information then needs at least five independent
real directions in addition to that record. Scalar heat has zero
first derivative here. A vector alone does not suffice.

This is **not** a per-cell storage order. Neighbouring tensors,
velocity gradients or a spatially reconstructed labeled history
can carry the orientation that every pointwise time sample loses.
For example, the prescribed central velocity gradient during the
drive is `g′ S`. A supplied triad remembering material distortion
would also change the state hypothesis. The test is conditional
on matching R1's response, which is our extension of the CM
linear law. An AMT completion that predicts no such stress must
instead explain its response to a signed return measurement.
Analytic deduction after `9ac9352`.
