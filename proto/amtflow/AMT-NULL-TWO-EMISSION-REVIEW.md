# Independent audit of two-clock emission

## Freeze · AT230

Review [AT230](AMT-NULL-TWO-EMISSION.md) (working blob
`cc0c8d4f8c51ab8a4bcdd6a42cfa4a07afa3875f`) against the
[AT229 action and work](AMT-NULL-TWO-CONE.md) at `eaeabd2`.
Analytic only, in the joint rest chart of the initial exterior.

* Recover the first independent field from zero gauge data, keeping
  both Gauss constraints and the clock reaction. Check signs against
  the lower-entry convention and distinguish powers from derivatives.
* Test retardation, the release boundary and transverse projection.
  Compute the aperture limit including its Jacobian, endpoint weights
  and error. Reject a sign that needs an uncontrolled exchange of limits.
* Check whether a signed field and positive **relative** work survive
  at a fixed finite detector outside primary sound. Count secondary
  sound and nonlinear errors. Use spherical data as a cancellation test.

Scope: a local observable of this covariant candidate only. No solver
admission or asymptotic energy claim.

## Result · passes for a finite detector

The cubic coefficient and both signs check out. The positive aperture
moment need not have positive curvature at the time used to compute it.
The following bounds separate those two events.

### Gauge and clock orders

Use `[k]` for the coefficient of `δᵏ`, i.e. the kth derivative divided
by `k!`. With [the lower entries](AMT-NULL-PUMP.md#L63),
`E_G=E_F−h(φ_t ∇χ−χ_t ∇φ)`. The gauge equation is homogeneous Maxwell
through degree two because `N_F` starts in degree three; the zero
initial field and wedge give `G[1]=G[2]=0`. The clock rows at degree
one are free, with time and space weights 3 and 1. Hence `E_F[1]=h∇u`,
`b_F[1]=0` for the stated χ wave. Varying `|E_F|⁴/4` gives
`P=h³|∇u|²∇u` at degree three. Neither the denominator correction
(degree six in N) nor a magnetic derivative contributes there.

At degree three the divergence-free pair is `D=E_G[3]+P, b=b_G[3]`.
From `D_t=−curl b`, `b_t=curl(D−P)` one gets

    □D=curl curl P,    □b=−curl P_t,    □=∂tt−Δ.

Subtracting `□P` yields the stated electric source. Since `u=t f+O(t³)`
at release, zero extension of P produces no surface term through two
derivatives. Both wave equations have zero data.

On shell, replace M by `−N_F` in the **divergences** of the two wedge
currents: the discarded gauge current contracts closed gradients.
Thus at degree three the additional currents are respectively
`−h N_F[3] dt` and `+h N_F[3] dt` (second index contracted).
They can source secondary sound, but only inside `|y|≤L+ct`:
the cubic effort uses only the first sound wave. The lower pure-clock
products have the same support, and retarded acoustic propagation
preserves it. This excludes a degree-three mechanical signal at the
detector, not secondary sound everywhere.

### Retardation and a quantitative sign witness

At either retarded argument, `0≤t≤τ+|y|` on contributing points.
Thus `(1−c)|y|≤L+c|τ|`. On this fixed ball the finite retarded time
differs from `τ+n·y` by `O(1/r)` and `r/|rn−y|=1+O(1/r)`. The extended
sources are Lipschitz there. In their plane integrals the chain rule
replaces a fixed-time gradient by `−n∂τ` after integration. Applying
this twice to `curl curl P` gives `n×(n×A″)`; once to `−curl P_t`
gives `n×A″`. Outside sound `D=E_G[3]`. In particular the leading
magnetic field is **minus** n cross the electric field.

Set `B=A_x(ẑ,τ)/h³` and take `τ=8`. On the forward part of this plane
`t≤10/(1−c)` by the axial support bound. Put `ε=1/L₀`. In the sphere
average the linear shift `εct ω_T` cancels on each latitude, also
after one derivative in `t,z,X`. Smooth compact rates bound the
remaining terms by `O(ε²)` on a fixed scaled support. With U the
exact scaled wave, the area factor `ε⁻²` and x derivative `ε∂X₁`
give exactly

    B/L₀ = ∫ [U_z²+ε² |∇_X U|²] U_X₁ d²X dz

on `t=8+z≥0`, taking derivatives before restriction. Replacing U by
V and dropping the transverse square costs `O(ε²)` in this integral.

If both endpoints were in `[−2,2]`, then `τ≤2+2/c<8`.
Consequently the two axial derivatives never overlap. Transverse
integration kills the self cubes and `A₂² ∂X₁ A₁` by parity for the
latter. For the surviving `A₁² ∂X₁ A₂` term, an upper endpoint in
F₁ misses F₂, while a lower endpoint in F₁ includes all of F₂.
Changing variable to that lower endpoint `w=(1−c)z−8c` gives

    B(8)/L₀ = (∫ A₁² d²X)(∫ F₁² dw)(∫ F₂ dw)
              / [(2c)³(1−c)] + O(L₀⁻²).

Fix a sufficiently large finite aperture. Since `τ=t−z≥(1−c)t−2`
on support, `B(−3)=B′(−3)=0`. Hence
`∫₋₃⁸ (8−s) B″(s) ds=B(8)>0`; somewhere `B″≥2B(8)/121`.
This uses no differentiated aperture error. Spherical data instead
force A parallel to n by rotations around n.

### Work and order of choices

At that curvature event put `a=−Π_T A″/(4π)`. Then `a_x` has sign
`−sign(h³)` and `−n·(E_G[3]×b)=|a|²/r²+O(r⁻³)`. Choose r now,
large enough for strict signs and `(1−c)r>L+cτ`. Continuity gives
a patch. Only then shrink `|δ|`: on this fixed time interval the
[symmetric chart](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
keeps small smooth data near rest. The cubic Taylor solution has
residual and initial mismatch `O(δ⁴)` in any fixed sufficiently high
Sobolev norm for smooth data. The symmetric difference estimate and
embedding give that error pointwise, with detector-dependent constant.
Both clock deviations and K are therefore `O(δ⁴)` here.

In the original variables the relative flux is
`Σ(rate−1) j_sp − E_F×H`. The spatial currents vanish at rest and
are at worst cubic here. In the relative energy, subtracting the
rest currents against the rate deviations cancels the linear part
of L. The surviving gauge terms are `D·E_F−I(G)` to leading order,
with `F−G=O(δ⁴)` and `N=O(δ¹²)`. Thus both Maxwell work formulas have
error `O(|δ|⁷)`. Reversing δ reverses the detected electric sign but
preserves positive outward flux. No estimate here is uniform as the
detector recedes or the aperture grows.
