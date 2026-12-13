# Independent audit of AT215: can the shifted field carry the load?

## Freeze

Target: [AT215](AMT-NULL-DERIVATIVE.md), working blob
`b0e33591791bb49b4e6f964963c3c0add8007985`, seen before this
freeze. Analytic cross-check of the completed OURS action on the smooth
regular timelike branch of [AT179](AMT-NULL-EXCEPTIONAL.md). Under
[relativistic admission](../../.tasks/task-shatter-relativity.md) this
is a mathematical falsifier only.

Check the adjoint variation and inverse-metric stress at fixed unshifted
potential, independent data and Gauss sign on a compact rate bump.
Eliminate the radial acceleration and test the exact denominator, edge
matching and both-zero start. Independently recover the first nonzero
invariant with a controlled remainder, and compare a measurable transverse
mode with both proposed cones in the same clock frame. Reject the relevant
step for an extra free mode, residual on-shell work, constraint violation,
singular launch, null readout or absent cone separation. Constant H and
zero shifted field are controls. No solver or physical admission.

## Verdict · passes on the stated branch

The frozen blob is [AT215](AMT-NULL-DERIVATIVE.md) at `77acb30`.
The readout can turn on without independent radiation. Its proposed
load excludes actual light signals. One notation correction: before
elimination the acceleration is `B(r,s,h,h′,s′)`, not `B(r,s,h,h′)`.
The explicit equation there does retain the missing argument.

### Variation, work and data

Put `p=dφ`, `a=δφ`, `k=δg⁻¹`. For compact variations the extra
one-form in `δÃ−δA` is

    H da − H′p [2 p^μ ∂μa + k(p,p)].

First integrate the parent action by parts, including the volume
measure, so its potential coefficient is `G^ν=−∇μ P̃^μν` by
antisymmetry. Pairing G with this one-form adds

    −∇ν(H G^ν − 2H′ G(p) p^ν)     to the scalar equation,
    +2H′ G(p) p_μ p_ν              to T_μν = −2 δS/(√|g| δg^μν).

This includes metric derivatives implicit in `dY`: integrating first
transfers them to G. The A equation is G zero, so both additions vanish
on shell. In particular at F̃ zero the entire stress is
`2P′ p⊗p + P g` with [AT179 pressure](AMT-NULL-EXCEPTIONAL.md);
there is no additional energy flux or torque to assign to F.
Constant H gives an exact potential gradient and `∇νG^ν≡0`.

The linearized change is triangular with identity diagonal and inverse
given by negating its off-diagonal differential operator. On smooth
solutions the parent scalar momentum, compatible spatial p and two
divergence-free fields D̃,b̃ suffice locally: invert the regular velocity
block, then differentiate using the parent evolution. This fixes even
`Y_t`. Neither local map expands support of differences. This argument
does not assert equal Sobolev norms or allow extra scalar initial jets.

### Two distinct launch tests

With spatial p zero and F zero, `F̃₀ᵢ=−s ∂ᵢH`. Thus Ẽ is the
gradient of the compact primitive with derivative `2s²H′(s²)`.
For b̃ zero, [AT174](AMT-NULL-OVERLAP.md) gives
`I=W`, `J=0`, `A+C=(1−W)⁻²` in shifted variables. Integrating Gauss
against the primitive gives `∫ |Ẽ|²/(1−W)²=0`. Hence H must be
constant on the attained rate-squared interval; a nonzero slope at
one excludes a nontrivial bump. With F̃ zero instead, uniqueness keeps
it zero and `F=−H′dY∧p` vanishes on any affine clock patch.

For the shell write `D=3−2Y`. Using `h_t=s′` in the divergence
equation with `2P′=D^(−1/2)` and expanding `Y_t h−Y_r s=0` gives

    (3+2h²) B − 4sh s′ = (D−2h²)h′ + 2D h/r,
    −sh B + (s²+h²)s′ = sh h′.

Eliminating B gives

    s′ = sh [(3+D)h′ + 2D h/r] / (3s² + D h²).

The determinant is positive for timelike p and D positive. On a fixed
shell bounded away from zero, the right side and its fixed-order partial
derivatives in r,s are `O(ε²)` near s one. Integration from the outer
edge therefore stays in that neighborhood for small ε; differentiating
the ODE gives the same bounds for spatial derivatives of `s−1`.
Constant continuation at both edges is smooth, including at the center.
The inner constant need not equal one. Both fields vanish initially,
and the shifted constraints hold identically.

### Non-null signal test

Radial symmetry keeps `dY∧p` proportional to `dt∧dr`, so b is actually
zero throughout the smooth radial history. Exactly,
`E_r=H′(h Y_t−s Y_r)` and `R=E_r⁴/4`. The first clock variation u
obeys `3u_tt=Δu` with data `(ψ,0)`. At a point with `a=∂rΔψ≠0`,

    |∂r u_t − ta/3| ≤ t³ sup_[0,t] |∂r u_tttt| / 6,
    |E_r + 2ε H′(1) ∂r u_t| ≤ ε² sup_|λ|≤|ε| |∂λ² E_r(λ)| / 2.

The first bound uses `u_ttt(0)=0`. The second supremum is finite on a
common short interval: differentiate the smooth strictly hyperbolic
clock equation twice in the data parameter, retaining enough spatial
regularity for pointwise second clock derivatives. The shell data are
smooth in that parameter by the regular ODE. Choose t then |ε| positive
so each error is at most half its leading term. For `H′(1)≠0` this
gives `R≥(|ε H′(1) ta|/6)⁴/4`, consistent with the reported coefficient
`4 H′(1)⁴ |∇u_t|⁴` of ε⁴.

At F̃ zero the quadratic wave action is exactly Maxwell: the correction
starts at fourth order and no mixed clock term survives in the Hessian.
Take `δφ=0` and either transverse polarization, so `δF=δF̃` and both
Gauss laws hold. Compact divergence-free probe data can be made by
taking curls of compact vector potentials. Their Maxwell fronts have
speed one in the clock tetrad, exceeding `√(1−R(F))` wherever the
bound above holds. With F̃ the bound is saturated. Joint boosts carry
the probe, clock and cone together; the invariant R cannot lose this
discrepancy. This rejects the unshifted load for this completion only.
