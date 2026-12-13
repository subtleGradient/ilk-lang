# CP6 adversarial review: hot rest and the dwell clock

**Frozen analytic scope · 2026-12-12.** Reviewed [CP6](AST-CUBIC-DWELL.md)
at Git blob `be7641d9e06f462464d214e617817206fa150bd1`. Try to break
positivity with stationary heat, force derivative loss at the transport
root, or put the dwell time W back into the linear growth constant.
Assume the stated preparation and moving compactness inputs. This is a
PDE check of the proposed flat η law, with no physical admission or run.

**Verdict: the finite-H conclusion survives with a clarification to the
reduction.** The cold constant minor correction alone does not give the
claimed positive energy for arbitrary hot rest. The following repair
requires neither a small heat gradient nor a new term in the law.

## A counterexample to the auxiliary energy

In the [label reduction](AST-CHARGE-MECH-EXIT.md#L158), write P for
the spatial label gradient and w for the label rate. At w=0 near I,
`s=det P`. Thus `sχ` contributes `χ N(D)/2` to the spatial quadratic
expansion at identity, `N(D)=(tr D)²−tr(D²)`. After the **cold**
correction the form at relaxed rest is

    [α|D|² + (1+α/3)(tr D)² + χ N(D)]/2.

Take `D=diag(1,−1,0)` in a smooth hot plateau. The value is `α−χ`,
nonpositive for `χ≥α`. This tests positivity on the enlarged first-order
space; it is not a negative acoustic eigenvalue or evidence that a
particular actuator reaches that heat.

Instead subtract also `χ Hess_P(det P)` from the spatial Hessian **in
the principal coefficient**, after expanding the equations. Indeed
`χ ∂i(cof P)_{Ai}=0` for compatible gradients by Piola. Do not put χ
inside that divergence. This is a smooth constraint correction, not a
variable-coefficient null Lagrangian in the action. It changes neither
the mixed rate block nor the rank-one symbol. Keep `P_t=∇w` exactly.
The corrected form at rest is now the cold positive form; the rate
matrix is `(m+1+χ)I`. Uniform positivity nearby follows by compactness
for `0≤χ≤1+sup χ_*` and the bounded trigonometric field parameters.
The neighbourhood may depend on the actuator.

## Stationary heat and the zero-speed collision

By [R1](SC1-RELAX.md#L125), `div(sχ u⊗u)=Q u+sχ Du` with u the
material four-velocity. Project orthogonally to u and use the heat
equation. Heat then adds inertia with **no** heat gradient in momentum.
Equivalently the `cof P ∇χ` term at rest cancels the explicit thermal
force in the label equation. The heat difference equation retains
`−v·∇χ_*`; this is a fixed linear coefficient, not a prescribed
stationary heat evolution after release. Production is quadratic.
The hold gives `χ_*=χ+μΦ` at s=1, independent of W, and the balancing
force is the divergence of residual stress only. In particular no
stationary thermal force has to be tapered.

For clarity, here is a realization of the microlocal estimate that
avoids assuming positivity of a quantized positive symbol. In solved
form the material symbol at unit direction n has blocks

    [ B(n)  C(n) ]     elastic (P,w)
    [  0     λI  ]     transported (log memory, heat),   λ=v·n.

The corrected spatial and rate Hessians give a pointwise positive
block metric G symmetrizing B by the mixed-block calculation in the
label reduction. C has only rate rows. Solve `(B−λI)L=−C` columnwise
with `L_P=b⊗n, L_w=−λb`. Compatibility rows vanish identically.
After undoing rate normalization the remaining matrix at rest has
stiffness eigenvalues `α, α, 1+4α/3` up to overall sign. It stays
invertible uniformly in n near the fixed hot profile. Thus L is smooth
with bounded angular derivatives even at λ=0; never invert the full
`B−λI`. L is even in n by uniqueness in this ansatz.

For each spatially differentiated pair `(e,z)` through order r use

    h=e−T_L z,       energy = ∫ hᵀ G h + |z|² dx,

where `T_L` is an order-zero spatial paradifferential operator with
high-frequency cutoff. This triangular change has an exact bounded
inverse by addition, so the summed square root controls the full norm
in both directions. In the h equation the order-one cross symbol is
`C+B L−Lλ=0`. More explicitly, replacing left multiplication by a
C² coefficient times a derivative by its paraproduct costs order
zero on L² (a coefficient block at scale `2^j` costs `O(2^(−2j))`
in sup norm, while the remaining input frequencies through `O(2^j)`
cost at most `O(2^j)` times the L² norm).
First-order/zero-order paraproduct composition has order-zero error
by the first symbolic calculus estimate with Lipschitz x symbols
and finitely many bounded angular derivatives. Low frequencies cost
only L². `T_{∂t L}` is bounded on L². Restore the ordinary B and
transport derivatives and integrate by parts with G and I. This
requires only first derivatives of G and the flux coefficients.
The ordinary differentiated commutators are exactly those in CP6 §3.
No top derivative of z was estimated as a source.

## Uniformity audit

* The corrected G, B, C and L at reference are field independent:
  the [interaction](AST-CUBIC.md) vanishes through two density
  derivatives there. In each symbol subtract its value at the same
  resting profile before differentiating field dependence. The
  difference factors as X times smooth functions of X, χ_* and the
  field sines and cosines. This applies also after angular derivatives.
  The fixed profile contributes bounded, possibly large constants.
* Put `ε=exp(−βW)`, `x=‖X‖_{Hʳ}`. On `K^p(x+ε)≪1`, the solved
  equations give `‖∂t X‖_{H^{r−1}}≤C_*(x+ε)` since explicit field
  gradients cost `O(K^p x²)` and the taper costs `O(ε)`. Thus the
  symbol differences in spatial C² and their time derivatives in
  sup norm are `≤C_* K^p(x+ε)` by Sobolev embedding and the product
  rule, increasing p once to cover all finite derivative counts.
  No bound on a bare `∂t field` independent of W is needed. In the
  differentiated commutator the fixed `Hʳ` coefficient deviation
  from far rest multiplies `‖∇X‖∞`, hence costs only `C_* x`.
* The slow scalar estimate uses the unit endpoint norm, not the
  Strichartz constant iterated W times. The interpolation additive
  constant can diverge as b decreases: choose b and the tube before
  the actuator. The coefficient of `N_r(left)` after absorption is
  `1+O(b+σ)` with the O constant independent of b. A fractional
  last interval costs one bounded factor. All estimates are global
  spatial norms; the growing support of radiation adds no volume
  multiplier to the fixed heat or force norms.
* Fix H and bootstrap constants first. Then `K^p(x+ε)` costs at most
  `C_H exp(−(β−pa)W)`, and the integrated scalar source at most
  `C_H exp(−(3β−pa)W)`. The material Gronwall factor is bounded by
  `exp(C_*(1+H))` after absorption, independent of W. The low-order
  scalar comparison can use the freely held wave's uniform unit
  `L⁵L¹⁰` bound, not its high norm. For each finite W the resulting
  bounded full Sobolev norm suffices for continuation; a common
  restart lifespan as W tends to infinity is unnecessary.

This proves no uniform-in-H release. The [thermal center](AST-CUBIC-HEAT-TRACK.md)
uses recoverable material energy `O_*(x²)` and the actual transported
heat current; it does not turn predeposited heat into tracked scalar
energy. No smallness of total heat follows from increasing W.
