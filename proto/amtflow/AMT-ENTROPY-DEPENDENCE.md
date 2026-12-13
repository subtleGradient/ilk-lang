# Is the loaded support bound valid along moving, varying solutions?

## Freeze AT38

For [AT37](AMT-ENTROPY-SYMBOL.md) derive a local energy estimate
for differences of two smooth solutions in the stated open domain.
Test a displacement primitive and a remainder in the six shape
and entropy variations. Require a positive enlarged energy, treatment
of the varying projected derivative commutators, all timelike
observer slices and an actual backward-cone result. No assumption
of global existence or physical admission.

## Result · a causal difference current without freezing the material motion

Two smooth solutions of [the entropy comparison](AMT-ENTROPY-CURRENT.md)
agree at a point if their initial data agree on its past baseline
light ball and the local forcing rule is the same throughout that
cone. This holds on any inertial time slice within the regular
domain below. The proof introduces a displacement for the **difference**
only. It is not a new physical field or an extra recording requirement.

### 1. Exact subtraction in a varying rest basis

Use two smooth solutions on a closed finite truncated past η cone,
in a compact subset of [AT37's domain](AMT-ENTROPY-SYMBOL.md#1-full-rest-symbol).
Assume no drive or a common smooth algebraic force law with the
required zero comoving power. Work in fixed smooth coordinates on
state space, for instance spatial four-velocity components in a
lab frame, log entropy density and log unimodular shape in the
rotation-free boosted lab triad. These coordinates do not require
principal axes. Let the first solution supply the tetrad `D=u·∂`,
`e_i=E_i·∂` with unit spatial legs E_i. Use u future timelike.

Write the equations as `A^μ(U) ∂μ U=F(U,x)` here with U the
mechanical state, not the PP matrix. Subtract with coefficients
at solution one. The only other differentiated term is a coefficient
difference times the **known** gradient of solution two, bounded by
a constant times the state difference. Map the coordinate difference
by the rest tangent change of basis at solution one into `(v,X)`,
the infinitesimal rest velocity and six entropy/shape components.
This is a pointwise invertible linear map even for a finite
difference. Derivatives hitting this map, the tetrad or a choice
of basis for traceless variations are bounded lower-order terms.
Equivalently take the derivative of the state coordinates in the
instantaneously comoving inertial frame, holding that frame fixed
when computing the tangent map. Thus by the covariant equations
and AT37 the **exact difference** obeys

    D X=K(∇ₛ v)+O₀,        M D v=−divₛ R(X)+O₀.

Here `(∇ₛ v)ᵢⱼ=e_j v_i`, `(divₛ A)_i=e_j A_ij` summed, and
K, R, M are AT37's varying maps. `O₀` denotes terms bounded by
a fixed constant times the undifferentiated difference variables,
not discarded errors. Constants may depend on both smooth solutions.
This is not an estimate independent of their gradients.

### 2. Undo just the differentiated part of the strain

Solve `D ξ_i=v_i` for scalar components in this tetrad, with
ξ zero on the initial slice. The backward characteristics of D
stay inside the past η cone. Set

    L=∇ₛ ξ,       Y=X−K(L).

The commutator `[D,e_j]ξ` is a bounded combination of `Dξ=v`
and L. In particular

    D L=∇ₛ v+O₀,     D Y=O₀,
    M D v=divₛ[C(L)−R(Y)]+O₀,

where `C=−R K` and now `|O₀|≤C_* (|v|+|L|+|Y|)`. In the last
equation replace C by [AT37's symmetric E](AMT-ENTROPY-SYMBOL.md#4-finite-support-without-a-common-first-order-symmetrizer).
Indeed `(C−E)ᵢⱼₖₗ` is antisymmetric in j,l because its contraction
with every `n_j n_l` vanishes. Thus the remaining second derivatives
of ξ reduce to `(C−E)ᵢⱼₖₗ[e_j,e_l]ξ_k/2`, bounded by the same
undifferentiated variables. Derivatives of coefficients multiply
only L. This use of the actual primitive is essential: a freely
assigned L would not obey this identity, and the spatial commutator
may have a time component in a rotating frame.

### 3. The cross term needed for support

With `Z=L−E⁻¹ R(Y)`, `P=E Z`, take the quadratic density

    W=(v·M v+Z:E Z+|Y|²)/2.

All norms are local rest norms, using any smooth positive metric
on the six-dimensional tangent space. Uniform positivity of M
and E makes W equivalent to `|v|²+|L|²+|Y|²` on the tested
range. Since `D Y=O₀`, also `D Z=∇ₛ v+O₀`. The two differentiated
terms in `D W` are exactly `v·divₛ P+P:∇ₛ v`. Hence

    J^μ=W u^μ−Σ_j (v_i P_ij) E_j^μ,       |∂μ J^μ|≤C_* W,

with i summed as well. Derivatives of the moving basis and of the
energy coefficients are bounded times W. Omitting the `−E⁻¹R(Y)`
shift would leave derivatives of Y outside this bound.

For every unit rest direction l,

    |v·P l| ≤ √[(v·Q_l v)(Z:E Z)] ≤ c_* W

by the AT37 rank-one identity with a uniform `c_*<1` on the compact
range. Thus J is future timelike wherever W is positive, independent
of the chosen inertial observer. In any fixed observer frame its
time component is comparable to W; a boost of speed β contributes
at least `Γ_β(1−|β|c_*)W` locally. The lateral outward flux on
a ball shrinking at light speed is nonnegative.

On the initial ball, zero state difference gives `v=X=0`.
The tangential derivatives of the initial ξ vanish and `Dξ=v=0`
fixes the remaining derivative by transversality, even on a slice
tilted relative to u. Therefore `L=Y=0` there. Integrating the
divergence inequality on the shrinking balls and applying Gronwall
gives zero W in the interior and equality at the tip by continuity.
The same argument controls slices with nonzero difference by the
initial energy: when ξ is zero on the slice, its normal derivative
is fixed by v, so no independent derivative data are required.

This proves smooth uniqueness and finite η dependence conditional
on existence within the domain. It does not establish forward
invariance, global regularity, a weak continuation, a PP optical
bound, or the missing scale/skew feedback. The current J controls
differences and is not the physical stress-energy current T.
Analytic deduction after `b57403b`.
