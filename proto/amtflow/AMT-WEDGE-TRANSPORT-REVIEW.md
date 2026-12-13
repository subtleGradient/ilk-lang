# AT104 independent review · projected wedge transport

## Analytic freeze

Audit [AT104](AMT-WEDGE-TRANSPORT.md) for smooth nonzero spatial b
and specified future unit u in oriented Minkowski spacetime. Check
the contraction sign and density weight independently, prove both
directions for a single local pair, and split the invariant closure
residual into transport and transverse parts. Test rank loss, the
listed controls, jet order and constrained perturbations. Challenge
any promotion of pointwise success to neighbourhood existence or
of two-form uniqueness to velocity recovery. Exact identities and
synthetic counterexamples only; no evolution or physical admission.

## Verdict · theorem and corrected controls pass

Reviewed [AT104](AMT-WEDGE-TRANSPORT.md), blob `248e7c3`. The
full-rank test is equivalent to **two scalar checks** after solving
the three rows. Both can first detect failure at order three.
Section 3 in the reviewed blob inverts the volume Jacobian.
Section 4 also inverts the scaling of that Jacobian; the
genericity conclusion survives. Rechecked both corrections in
blob `61a3f9a`; the reciprocal formulas below refer to the
earlier draft only.

### Sign, density and local equivalence

In a positive rest tetrad take `b=B e₃`. Contraction gives
`F₁₂=B V⁰`, `F₀₁=B V²`, `F₀₂=−B V¹`, all slots with index 3
zero. This exhausts forms killing b, with only `V³` free.
The projected cross product requires `V⁰=θ(V)=1`. Conversely
the proposed pair must kill b in each differential since b is
spatial and perpendicular to both projected gradients.

Write `ω=dy¹∧dy²∧dy³`. With b last in the flow chart, moving
its contraction through two remaining transverse slots costs
no sign. Thus `F=i_v ω`, `vᵃ=J Vᵃ`, and

    dF = ds ∧ i_(∂s v) ω + (∂a vᵃ) ω.

The components vanish separately. Normalization gives `θ(v)=J`.
These conditions need no rank assumption. For sufficiency the
resulting form on the transverse three-space never vanishes.
Its kernel is a smooth line; in coordinates `p,q,r` straightening
that line it is `g dp∧dq` with `∂r g=0`. Pull back `p` and
`∫` of g in q at fixed p to obtain the pair. This uses neither
integrability of rest planes nor a prescribed ambient field.

### Independent invariant check

Cartan's formula gives `dF=i_W ε`, where

    W = [b,V] + (div b)V − (div V)b.

Adding `h b` to V cancels out of W, including the `b(h)` terms.
For the smooth solution of rows 0–2 on a full-rank patch,

    θ_j(W) = b(θ_j(V)) − θ_(j+1)(V),    j=0,1,2.

Hence the first two contractions vanish identically; the last
is `−θ₃(V)`. Passing this last row forces W parallel to b,
not zero. The remaining check is `b♭(W)=0` since b is spacelike.
In the chart `Wᵃ=∂s vᵃ/J`, `Wˢ=−∂a vᵃ/J`, confirming exactly
which part was missed. All statements transform jointly with
the metric, volume and fields. V modulo b uses at most second
jets of `(u,b)`; W adds one derivative. This count starts
after resolving the axis, not at a degenerate raw tensor.

### Controls and sharpness

Even when B depends on transverse coordinates, `b=B∂z=∂s`
implies `∂s z=B`. Wedging dz with `ω=dt∧dx∧dy` drops the
transverse terms, hence `J=B` in `ε=J ω∧ds`.
Consequently the normalized equation is actually
`vᵗ−z vˣ−z² vʸ=B/Γ`, not `1/(B Γ)`. The profiles below use
`H=B/Γ` and therefore require `B=Γ H`.

Direct check: for `F=dx∧dy` take `V=∂t/B`; then `θ(V)=Γ/B`.
The printed `B=1/Γ` instead demands `H=1−z²−z⁴`, impossible
on any open interval. Its third derivative even vanishes at
zero, so a single-event test could miss the error.

The row matrix for `(1,−z,−z²)` and its first two z derivatives
has determinant 2. Replacing z derivatives by s derivatives
and multiplying the row function by `Γ/B` are invertible
triangular operations on the three rows. The unique quadratic
matching H through order two at each event gives

    vʸ=−H_zz/2,   vˣ=−H_z+z H_zz,   vᵗ=H−z H_z+z² H_zz/2.

Thus `H=1` gives the stated passing form; `1+z³` fails transport
at zero; `1+t` passes transport but has divergence one. Two
additional checks at the origin:

* `H=1+c z²` gives the constant flux `(1,0,−c)` and a closed
  form. First input jets agree for all c, yet F varies.
* `H=1+y z²` gives `(1,0,−y)` with divergence −1. Every
  transport row passes. Second input jets agree with `H=1`,
  as they also do for `1+z³`. Thus neither obstruction can
  generally be decided from second jets at an event.

Even all jets at zero cannot certify a smooth neighbourhood:
add `exp(−1/z²)` for positive z only to `H=1`. No quadratic
matches on any interval about zero. For constant `θ=dt`,
the corrected equation `vᵗ=B` still requires `∂z B=0`.
This suffices locally: take `vˣ=−∫ ∂t B dx`, `vʸ=0`.
At `B=1` both listed forms are closed with the same spatial
part; full-rank uniqueness cannot be extended to this case.

### Free jets and the scaling correction

At fixed b use two local coordinates on the future unit
hyperboloid in `ann(b)`. Its tangent plane projects isomorphically
modulo θ since the normal direction θ is timelike. First and
then second flow derivatives of those coordinates independently
perturb the corresponding row modulo θ with invertible leading
map. This proves open dense rank without freeing forbidden
components.

For `b′=f b`, keep transverse coordinates and use `∂s′=f ∂s`.
Then `J′=f J`, **not** `J/f`. Equivalently the invariant
recursion operator on any covector α killing b satisfies

    (ℒ_(f b) − div(f b)) α = f (ℒ_b − div b) α − b(f) α.

With f equal to one through second order at the event,
rows 0–2 are unchanged and `θ′₃(V)=θ₃(V)−b³(f)` there.
The free third derivative therefore still gives open dense
full-rank rejection. This is a statement about admissible
kinematic jets, not jets restricted by dynamics.

Finally, the translation `λ↦λ+C` changes `λ Dβ` by `C Dβ≠0`
for nonzero C while preserving F. Any additional measured
load constraint must be tested separately. No conclusion
about a velocity from such extra data follows from this audit.
