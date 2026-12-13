# Does deposited entropy leave a static localized field?

## Freeze AT99

Use [AT98](AMT-ROTATION-DEPOSIT.md) after forcing, with weak
stationary smooth rest data, nonnegative integrable deposit
and finite energy. Test exact screened equilibria, mechanical
balance and compatibility of labels, then test integrated
number and entropy accounts for a compact disturbance from
uniform rest. Separate a constructed equilibrium from accessible
whole-state capture and local relaxation with an escaping halo.
No simulation.

## Result · a continuum of static records, each missing material globally

The [entropy coupling](AMT-ROTATION-DEPOSIT.md) permits smooth
screened static fields for arbitrarily weak prescribed radial
deposits. Every nontrivial localized rest equilibrium in the
class below has a **net deficit of labels** relative to uniform
rest. A compact mechanical launch cannot settle into just this
state with convergence of the integrated label account. It
could still leave a local record with compensating material
far away. This is a reverse test of OURS.

### 1. Static equations and work

Use the far bath slice, `u=(1,0,0,0)`, stationary smooth
physical fields, no external force and positive temperature.
The entropy equation gives Q zero, hence `B=I`. Require
`2/3<g≤1`, square-integrable field entries, and `n→1`.
The spatial equation `curl(g curl r)=−g r` tested against
r with expanding squared cutoffs forces r and b zero, since
the boundary product of r and b costs at most their L²
norms times inverse radius. Put `E=−∇w` and write

    S=(|∇w|²+w²)/g²,     g=1−aS,      d=−∇w/g,
    div(∇w/g)=w/g+k h,    h=n−s≥0.

Here h is a proper deposited density, not a field amplitude.
On the regular branch the stationary value of the field
Lagrangian from [AT65](AMT-ROTATION-RECOIL.md) is

    L=(|∇w|²+w²)/(2g)−a S²/4.

The field part of the spatial Hilbert stress divided by N is
`Σ=L I−∇w⊗∇w/g`, by varying the spatial metric at fixed
one-form and labels. Its divergence is
`[w/g−div(∇w/g)]∇w=−k h ∇w`, using stationarity in g.
The interaction adds no explicit stress. Thus the complete
spatial equation is

    ∇(n²/2)=N k h ∇w.

In particular arbitrary nonradial deposits need not be static:
`∇h×∇w=0` is necessary. Time flux vanishes, and the proper
shape and entropy rates vanish. The static elliptic equation
is an equilibrium condition, not instantaneous field evolution.

### 2. A constructed smooth family at full occupancy

Choose `h=ε H` for any smooth nonzero nonnegative radial
compact H and sufficiently small positive ε. Solve the scalar
equation near zero in spatial Sobolev `H⁴→H²`. The algebraic
branch for g is smooth by the implicit function theorem at
zero, and the Sobolev product rule makes the map smooth.
The derivative in w is `Δ−1`, an isomorphism by Fourier
transform. Thus there is a unique small solution, radial
by invariance, smooth by uniform ellipticity and bootstrap
(the flux derivative in ∇w is a small perturbation of I).
In H⁴,

    w=−ε k [exp(−|x|)/(4π|x|)] * H + O(ε³).

Oddness in ε follows from uniqueness. Testing the scalar
equation with the positive part of `k w` gives `k w≤0`;
the strong maximum principle gives strict negativity at
finite points for nonzero k and H. The field is nonzero
and has finite energy. With radial coordinate R, take

    n²(R)=1−2N k ∫_R^∞ h(ρ) w′(ρ) dρ,     s=n−h,    ζ=n/s.

Use the positive branch. The pressure perturbation is smooth
at the center, compact and `O(ε²)`; s stays positive. The
label map taking radius R to
`[3∫₀ᴿ s(ρ)ρ² dρ]^(1/3)` along each ray has Jacobian s,
is smooth through zero and covers all space. For inverse
deformation F mapping labels to physical space take natural
metric `γ=s^(2/3) FᵀF`, of determinant one, so the
[AT36 shape](AMT-ENTROPY-CURRENT.md#2-proposed-finite-shape-extension-in-physical-components)
is I. This is compatible static data, not a proof of the
history of γ. The far label map need not equal the identity
outside a compact set. The fields can be made arbitrarily
weak within AT98's strict two-load range. No cavity, swirl
or discrete size is selected.

### 3. A sign test independent of spherical symmetry

Require now `h,n−1∈L¹`, n bounded and the stated finite field
energy. The trace of Σ satisfies

    tr Σ = (|∇w|²+3w²)/(2g)−3a S²/4
         ≥ S(5g−3)/4.

This is strictly positive wherever the field is nonzero on
the convex branch. Test the divergence-free excess stress
`(n²−1)I/2+NΣ` against x times an expanding spatial cutoff.
The annulus error tends to zero by absolute integrability.
The integrated trace gives the exact account

    ∫(s−1) = −∫h − (1/2)∫(n−1)² − (N/3)∫tr Σ.

Thus even the entropy density has a negative net excess
`∫(n−1)` for a nonzero field, despite ζ being at least one.
The deposited amount is carried on fewer labels. For these
rest equilibria the deficit exceeds the deposited amount.

In a smooth causal evolution from uniform rest with compact
forcing and no injected labels, finite propagation and
`div(s u)=0` give `∫(s u⁰−1)=0` on every finite lab slice.
Also `∫(n u⁰−1)=∫h u⁰≥0` by production and label conservation.
Neither account can converge globally in L¹ to the nonzero
equilibrium alone. If a core converges locally, the exterior
must carry the opposite integrated label excess in the
successive large-time then large-radius limit. This does not
bound its energy away from zero. The currents are compared
on one bath slice, transported with its normal under boosts;
proper densities alone would give the wrong moving account.
Analytic deduction after `4c6c6ef`.
