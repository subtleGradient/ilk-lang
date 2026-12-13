# Independent check of AT182 radiation

## Analytic freeze

Test [AT182](AMT-NULL-RADIATION.md) working blob
`9c8e590c59e4a43d8930668be80397b20e66cc40` against the oriented
[AT181 equations](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction).
Reject on a source, Gauss, retarded derivative or flux sign error,
missing normalization, possible cancellation for the stated data,
uncontrolled source tail, or need for uniform nonlinear scattering.
Require signed controls, strict finite detector separation, explicit
orders and pointwise remainder control. Check reciprocal work separately
from any subtraction of clock currents. Exact identities and estimates
only; this OURS comparison under the [relativity gate](../../.tasks/task-shatter-relativity.md)
is neither a physical run nor admission.

## Verdict · passes for a finite outgoing field measurement

The measured signal is quadratic in launch amplitude and its outward
field flux quartic. The work statement is about exchange with the
prepared clocks, not a conserved sum of three raw relative energies.

### Reconstruct the source and signs

Use coefficients of powers of δ, not bare derivatives. The
[matched pressure](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
gives temporal and spatial linear coefficients 3 and 1. The first
clock variations are therefore `(0,u,u_x)` by translation invariance.
The wedge of three background-plus-perturbation gradients starts with
`δ² dt∧du∧du_x`: any second variation paired with two background
slots vanishes. Thus `J²_sp` (order two) is `−K` by `εⁱ⁰ʲᵏ`,
and charge vanishes at this order. In fact
`K=curl(u ∇u_x)`, so both divergence constraints propagate from zero.

The [overlap action](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction)
corrects Maxwell efforts only at cubic order in F. There is no linear
drive. At second order the curl equations imply

    □E₂=κ ∂t K,    □b₂=κ curl K,    □=∂t²−Δ.

Both displacements and velocities vanish initially. This independent
wave reduction fixes the relative sign without choosing a potential.

### Retardation and a nonzero component

For `|τ|≤T` both retarded sections cut the forward source only inside
`|y|≤(L+cT)/(1−c)` by the triangle inequality. For r more than twice
this radius, `r/|rn−y|=1+O_T(1/r)` and the time argument differs from
`τ+n·y` by `O_T(1/r)`. Zero extension gives Lipschitz wave sources
there since K starts quadratically in time. The 3D retarded kernel
`1/(4π|rn−y|)` thus gives `rE₂=a+O_T(1/r)` with `a=κ A′/(4π)`.
Integrate the **total** spatial curl on the limiting section: its
integral vanishes, leaving `∫(curl K)|section=−n×A′`. Total divergence
likewise gives `n·a=0`. Hence `rb₂=−n×a+O_T(1/r)` and the scaled
outward flux tends to `|a|²`, not its negative.

For n along z, integrate `K_y=∂x(u_z u_x)−∂z(u_x²)` on each
transverse plane at fixed t. Substitution `z=t−τ` turns the minus
spatial derivative into a plus τ derivative, with no moving lower
time boundary. Thus `a_y=κ B″/(4π)`. A small positive t with
`u_x≠0` gives a positive integral B on the section through that
event by continuity. B vanishes to the left of `−L`; applying the
mean value theorem twice gives a point with `B″>0`. Smoothness here
uses spatial derivatives at fixed t on a locally bounded t interval.
Swapping profiles negates K; changing δ's sign does not. Equal
profiles or κ zero give exact zero field by uniqueness.

### Detector and nonlinear error

Choose that τ, then r large enough for positive time, strict
`(1−c)r>L+cτ`, and scaled sign and flux errors below half their
nonzero limits. Continuity gives a bounded open patch retaining strict
margins. Only now shrink δ. On this fixed time slab, the near-rest
symmetric hyperbolic estimate for the perturbation norm X has
`X′≤C(X+X²)` for sufficiently high Sobolev index, with `X(0)=O(|δ|)`.
This keeps the state interior. Three parameter differentiations cost
at most three spatial derivatives by linearized energy estimates
(take e.g. initial `H⁸`, leaving `H⁵`); embedding and Taylor then
give uniform field errors `O_patch(|δ|³)`. No bound uniform in r
is needed.

The cyclic clock sources require F and at least one perturbed gradient,
so start at order three or later. Axis dependence enters through
`R ∂axis W/(1−W)²`, sixth order in F. Through order two only acoustic
self-interactions remain; a source at `|y|≤L+cs` reaches at most
`L+cs+c(t−s)` at t. Thus clock gradient changes on the patch are
at most cubic, not proved absent. This comparison uses bath events
and their joint transforms, not a detector drifting through fixed data.

### What paid for the wave?

Dot the second-order equations with their fields:

    ∂t [(|E₂|²+|b₂|²)/2] + div(−E₂×b₂) = κ E₂·K.

The patch proves positive field energy at the detector time. Compact
support at finite time and zero launch field therefore imply **positive
integrated order-four work** over all space up to that time, without
requiring a pointwise sign in the source. This agrees with
`−κ E·J_sp` and the opposite clock power from the AT181 contraction
identity. The field Legendre correction starts at `O(F⁴)` in magnitude;
axis work is higher order too. The cubic field remainder gives the
stated fifth-order errors in energy and flux.

In contrast, subtracting the three unit bath tangents introduces
`−κ Σ S_i`, with `Σ S_i d⁴x=F∧d(χ−φ)∧d(σ−φ)`, potentially already
quartic in the source. It is exact as a form by closure of F, not
identically zero. A conserved subtraction needs the corresponding
current improvement. The local gauge measurement avoids this issue;
it does not measure total bath flux or prove escape to infinity.
