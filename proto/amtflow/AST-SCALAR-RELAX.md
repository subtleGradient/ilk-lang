# Does finite shear memory stabilize a scalar saddle?

## Freeze SR1

Analytic extension of [the constrained growing mode](AST-SCALAR-MODE.md).
Keep its interior, stable-bath and regularity hypotheses, require strict
rest-frame causal margins for the material including frozen shear,
and add [R1](SC1-RELAX.md) about relaxed static memory, zero heat.
Predict a real growing eigenmode for every finite positive shear time
even if frozen elasticity removes the negative direction. Check variable
coefficients, label conservation, continuous spectrum, heat at the edge
and physically excitable perturbations. Compare a permanent spring.
No simulation or nonlinear stability inference.

## SR1 result · finite relaxation cannot remove the growing mode

Use the notation of [SM1](AST-SCALAR-MODE.md#which-equilibrium-and-which-dynamics),
with `y=(ξ,ψ)` displacement and scalar increment, M the inertia form
and Q the relaxed stiffness form. This is OURS. The equilibrium is
at rest with positive density s, chemical potential μ, zero elastic
strain and positive shear modulus `G=αs²`. Allow smooth spatial
coefficients, G and proper relaxation time τ bounded above and away
from zero. Assume the nonuniform equilibrium exists, has finite scalar
gradient energy and lies on a regular branch with

    c_T²=G/(μs),       c_L²=(s²A+4G/3)/(μs) < 1,       A=e_ss>0.

These are the local relativistic frozen speeds at rest: inertia is
enthalpy, the scalar principal block still has unit speed, and the
memory relaxes along material proper time. This tests an instability
of a causal tangent, not a high-frequency acausality. No global
characteristic bound away from that tangent is inferred.

Write `Eξ=dev sym ∇ξ`, and let σ be incremental tensile shear stress.
In the lab coinciding with material rest, the [linearized R1 law](SC1-RELAX.md#L166)
and weak momentum and field equations give, for test `z=(η,θ)`,

    σ_t + σ/τ = 2G Eξ_t,
    M(y_tt,z) + Q(y,z) + ∫σ:Eη = 0.

Here M and Q denote the bilinear polarizations. In material coordinates
the first change of the isochoric metric is twice Eξ in an orthonormal
frame; variation of G multiplies zero equilibrium shear. Using the
material variation accounts for transport of nonuniform reference
memory. The thermal source `σ:σ/(2Gτ)` has no linear term. Zero heat
increment is admissible at the cold edge, with nonnegative production
at second order. The mechanical quadratic energy
`[M(y_t,y_t)+Q(y,y)]/2+∫|σ|²/(4G)` loses exactly that production.
The loss identity does not give stability since Q is indefinite.

### A positive real root

For a real rate `k>0`, eliminate σ in a trial `exp(kt)` mode. The
required zero eigenvalue is for the symmetric form

    F_k[y] = Q[y] + k² M[y] + ∫2G k/(k+1/τ) |Eξ|².

Take the infimum `d(k)` at `M[y]=1` on `H¹×H¹` in full space.
The [compact negative test](AST-SCALAR-MODE.md#a-compact-negative-direction-without-differentiating-infinite-energy)
has finite shear norm, so `d(k)<0` for small positive k. No limit
of the minimizing vectors at k zero is needed. Conversely Q is bounded
below by `−‖V₋‖∞ M/Z`, `V=C−B²/A`, so large k gives positive d.

For k in a compact positive interval the shear weight is uniformly
positive. The Fourier identity
`|Êξ|²=|p|²|ξ̂|²/2+|p·ξ̂|²/6` at wave vector p controls all displacement
gradients. Thus normalized near-minimizers are bounded in `H¹×H¹`
by the completed square in Q and a fixed trial upper bound. Since
the shear weight is uniformly Lipschitz there, testing the neighbouring
infima in both directions gives local continuity of d. Also
`d(k₂)−d(k₁)≥k₂²−k₁²` for `k₂>k₁>0`. There is one crossing of the
**bottom** at some `k_* > 0`, not necessarily just one unstable mode.

At the crossing the form is closed. Replacing V by its positive part
gives a lower bound `k_*² M`. The removed term is relatively compact
by local scalar Rellich compactness and `V₋→0` in the stable bath.
Consequently zero is below the essential spectrum and attained by a
nonzero eigenvector `Y=(X,Ψ)`. Setting `σ=2G k_* EX/(k_*+1/τ)`
times the exponential reconstructs an actual mode of the relaxation
system. The strain difference corresponds to a trace-free natural
metric perturbation. This argument does not impose an instantaneous
elastic modulus at zero frequency.

### Excitation without prescribing a memory perturbation

Set `k=k_*`, `l=1/τ`. The following pairing detects the growing
component directly:

    P = M(y_t+k y,Y) + ∫ (2G Eξ−σ):EX/(k+l).

Differentiate, use the rate equation and `F_k(y,Y)=0`; the shear
terms reduce to `∫k(2G Eξ−σ):EX/(k+l)`. Thus `P_t=kP`.
This is a continuous functional of finite-energy linear data in
`H¹×H¹` with L² velocities and stress. Take initially y and σ zero,
with compact smooth rates paired nontrivially against Y. No initial
change in labels, scalar value, memory or heat is required. Material
velocity alone suffices if X is nonzero. If X vanishes the instability
can be purely scalar; mechanical excitation is not guaranteed. Such
data perturb a **constructed equilibrium**, not the virgin bath.
Linear growth gives neither a nonlinear endpoint nor a universal
lifetime.

A permanent spring contributes its full stiffness at k zero. The
negative trial need not survive that change. Likewise no positive
growth rate uniform in arbitrarily large τ follows here. The proof
does not cover stationary circulation, extra conserved order, an
interface, or a singular constitutive edge. Analytic result after
freeze `af380cf`.
