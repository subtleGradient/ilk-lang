# AT38 independent review · moving difference current

## Freeze · 2026-12-13

Audit [AT38](AMT-ENTROPY-DEPENDENCE.md), draft blob
`a4e58dc00544f1d5def71fd7b5203df033b045f5`, against
[AT36](AMT-ENTROPY-CURRENT.md) at `d47c34a` and
[AT37](AMT-ENTROPY-SYMBOL.md) at `b57403b`. Local analytic check
only, with no physical admission under the [relativity gate](../../.tasks/task-shatter-relativity.md).

Require exact finite subtraction in common coordinates, including the
moving tangent map and algebraic sources. Reject derivative loss, an
assumed integrable rest space or a cancellation requiring freely
specified gradients to commute. Reconstruct the shifted energy and
test the unshifted control. Check the flux sign, coercivity and initial
trace on arbitrary inertial slices, including nonzero differences.
Require an integrated estimate through the past η cone.

## Verdict · pass for two smooth solutions

The estimate closes on the nine mechanical differences with no initial
derivative cost. Its constants depend on both backgrounds. This is
conditional uniqueness and dependence inside the baseline light cone,
not existence, domain preservation or a physical energy law.

### Finite subtraction

Use the same chart and equation components for both states before
changing frames. For `w=U₁−U₂` the exact identity is

    A₁^μ ∂μ w = F₁−F₂ − (A₁^μ−A₂^μ) ∂μ U₂.

The common smooth algebraic sources (including heating, relaxation
and projected force) and coefficient differences are Lipschitz on
the compact range. Nearby pairs use local derivative bounds; separated
pairs use bounded values divided by a positive separation. No segment
between the states has to satisfy the acoustic inequalities.

Let `H₁` be the differential of the change to rest variables with
the observer fixed at the first state's instantaneous velocity.
It includes any rotation of shape coordinates induced by changing
velocity. In these variables `H₁w=(v,X)` and

    H₁ ∂μ w = ∂μ(v,X) − (∂μ H₁)w.

The second term is bounded by a constant times `|w|`. The first
uses precisely the AT37 principal part: projected shape transport
and entropy give K, and the mixed stress variation is Mv. Writing
the spatial stress derivative as `divₛ R(X)` adds only coefficient
derivatives times X. This argument needs neither a small difference
nor the false identity that a finite difference of shapes is tangent.

### Commutators without rest slices

Treat each primitive component as a scalar. With `Dξ=v`,
`Lᵢⱼ=e_j ξ_i` and `Y=X−K(L)`, put `Gᵢⱼ=[D,e_j]ξ_i`. Then

    D L = ∇ₛ v + G,
    D Y = O(|w|) − (D K)L − K(G).

For any two tetrad legs their bracket has bounded coefficients along
all four legs. Hence both G and `[e_j,e_l]ξ_i` cost at most a constant
times `|v|+|L|`, even with vorticity. To check the other cancellation,
polarize AT37's quadratic form for E. With `d=tr L` one gets

    (C−E)(L) = α n² (B Lᵀ − d B).

In component i its spatial divergence, apart from coefficient
derivatives times L, is exactly `α n² B_il [e_j,e_l]ξ_j` (sum j,l).
This checks the sign and factor independently of the rank-one test.
For an arbitrary matrix field L the two derivatives need not cancel.

### Current and initial trace

Set `P=E(L)−R(Y)` and `Z=E⁻¹P`. The change `(L,Y)↔(Z,Y)` and
its inverse are uniformly bounded by AT37 positivity and compactness.
Write `2W=v·Mv+Z:P+|Y|²`. Then `D Z=∇ₛ v+O(√W)` and

    D W = v_i e_j P_ij + P_ij e_j v_i + O(W)
        = e_j(v_i P_ij) + O(W).

In contrast, using L instead of Z in W with this same flux leaves
`R(Y):∇ₛ v`, uncontrolled by W. With the shift, divergences of the
tetrad legs multiply quadratic terms only. Thus for `J=Wu−(v_i P_ij)E_j`
one has `|div J|≤C W`. In each unit rest direction l, E Cauchy–Schwarz
on `v⊗l` and Z gives `|v·P l|²≤(v·Q_l v)(Z:P)`. The strict compact
gap `Q_l≤c²M`, `c<1`, gives rest flux magnitude at most cW. In any
fixed inertial coordinates `J⁰≥(u⁰−c|u_space|)W` and the analogous
upper bound has a plus sign. Both comparisons are uniform on the cone.

On `t=t₀`, zero primitive data imply `∂t ξ_i=v_i/u⁰`, hence
`Lᵢⱼ=E_j⁰ v_i/u⁰`. In fact `Σ_j(E_j⁰)²=(u⁰)²−1`, so `|L|≤|v|`
even for tilted data. Initially `W≤C|w|²`; throughout, `|w|²≤C W`
by `X=Y+K(L)` and invertibility of the tangent map.

For balls `B_t` of radius `t_tip−t` about the tip's spatial position,
let `I(t)=∫_{B_t} J⁰ dx`. With outward unit normal r,

    I′(t) = ∫_{B_t} div J dx − ∫_{∂B_t} (J⁰ + r·J_space) dS ≤ C I(t),
    ∫_{B_t} |w|² dx ≤ C₁ exp(C(t−t₀)) ∫_{B_{t₀}} |w|² dx.

The boundary sign uses future causality; the extra `J⁰` comes from
the shrinking radius. Zero initial difference therefore gives equality
on every pre-tip ball and by continuity at the tip. A vanishing volume
at the tip alone would give no pointwise estimate.
