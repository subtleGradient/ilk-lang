# Does the packet obstruction need a free multiplier offset?

## Independent analytic freeze · 2026-12-13 · OURS

Audit [AT6](AMT-PACKET-JETS.md) at `647e5d4` and the inherited
[algebraic classification](AMT-PACKET-STRESS.md) at `2ffd44e`.
Use their signed order-two coefficient, positive α, fixed jointly
transformed inertial bath, dimensionless rest coordinates, η of
signature −+++, first index transporting and O(3) including parity.
Use the [velocity ledger](AMT-CHANNELS.md#source-and-assumption-ledger)
with other speeds zero. Test smooth **local** spatial lifts
`r=l ∇β`, `b=curl r`, `α³D=e²+r²` with transverse
`ė=−curl b, ḃ=curl e`. Distinguish all lifts from regular patches
requiring `∇l·∇β=e·r=0` and `l`, `e×b`, `∇l`, `∇β` nonzero.

Exact falsifiers, no numerical tolerance:

1. Check both curls, regularity, time compatibility, and whether the
   offset changes the represented state. Challenge the need for the
   offset with `l=−y`, time-dependent β and opposite plane movers:
   isolate the `y²` coefficient and test whether their product spans
   an open set of frequencies. Identify what matching would exclude.
2. Try to hide a scalar load in higher jets, second skew, or a
   wavelength-dependent lift. Require a polynomial identity at fixed
   amplitude order, including the single-divergence variant.
3. Independently recover the algebraic kernel, exhibit a completion,
   and check signs, energy flux and the sharp cone bound. Do not
   transfer necessity to a domain missing the probes.

This is a balance identity test under [relativistic admission](../../.tasks/task-shatter-relativity.md).
No physical preparation, evolution, signal or campaign is admitted.

## Verdict · pass, with a stronger local result

Both proofs hold in their stated classes. **Even the regular orthogonal
class gives the two Maxwell weights** if it admits the plane and curved
patches below and their dilations. Neither a variable multiplier offset
nor a singular chart is needed. This extends, rather than assumes, the
all-lift result. It does require more than induction for one selected
family: the stress must balance every probe. No global matching theorem
follows.

### Regularity and the offset

In AT6 put `C=cos(kt)`, `X=cos(kx)`. Then `r=(f−y C)X x̂`,
`−∂y r_x=C X=b_z`, and

    ∂x e_y = −k sin(kt) X = ∂t b_z,
    ∂x b_z = −k C sin(kx) = ∂t e_y.

These are the two required signs; both divergences vanish. The two
gradient directions are y and x. On the indicated box all required
norms are positive, `e·b=0` too, and the perpendicularities hold for
the whole time interval. Indeed `ṙ−e=∇(ḟ β+k y sin(kt) β)`.
An arbitrary offset preserves induction, not `ṙ=e`. It changes D:
it is not a relabeling. For `δf=ε exp(ωt/2)` the quadratic change is
`ε² exp(ωt)(1+cos(2kx))/(2α³)`. A constant-coefficient scalar
operator `L(∂t,Δ)` annihilating that coefficient has
`L(ω,0)=L(ω,−4k²)=0`, an open-set test as k and ω vary.
This compares **different** states. For identical initial lifts one
could instead use `δf=ε(exp(ωt/2)−1)` and separate the three time
exponentials for `ω≠0`.

### A fixed multiplier suffices

Let `u=x+t, v=x−t`. For arbitrary smooth profiles p and q (here q
denotes a mover, not the PP scale) take

    B=p(u)+q(v),   E=p(u)−q(v),   β=P(u)+Q(v),   P′=p, Q′=q,
    l=−y,   r=−y B x̂,   b=B ẑ,   e=E ŷ.

Then `β_x=B, β_t=E`, `B_t=E_x, E_t=B_x`, `curl r=b` and
`ṙ−e=−∇(y E)`. Both divergences and all three dot products
`∇l·∇β, e·r, e·b` vanish identically. Work where `y B E≠0`.
The radius rewrite is regular (`|∇l|=1`). The key separation is

    α³D=E²+y² B².

Every wave jet is independent of y. In the double divergence the
coefficient of `y²` therefore forces `L(∂t,∂xx) B²=0`: derivatives
hitting `y²` lower its degree. Choose `p=exp(su), q=d exp(wv)`
near the origin with `0<d<1/2`. The coefficient of d gives
`L(s−w,(s+w)²)=0` for every real s,w. These arguments cover the
whole half-plane with positive second coordinate. Thus **L is zero**.
A single traveling profile would only test a dispersion curve.

Fixing `l=0` on the plane `y=0` in a smooth extension already
eliminates the additive offset in this chart. The proof uses an
interior box away from that plane. More generally a matched trace
of ṙ where `∇β≠0` fixes the [regular rate difference](AMT-LIFT-RATE-REVIEW.md#regular-chart-reconstruct-first-then-count-rates)
`C∇β` on its connected patch. That does not by itself exclude these
waves. Conversely this lift grows in y and is not periodic there.
Requiring compact support, a global chart, a prescribed potential
rate or `ṙ=e` needs a fresh domain check. The [annular argument](AMT-PACKET-STRESS.md#why-no-other-coefficients-survive)
uses parallel r and e where both are nonzero, so cannot settle that
global orthogonal question.

### Derivative and scaling checks

Write the symmetric coefficient as `H(∂)D + T[e,b] + J`, with H
linear, T quadratic and J linear in second skew. Skew stress itself
has zero double divergence by commutation. For J the scalar symbol
can only pair a polar input with the spatial covector ξ times a
polynomial in time frequency and `|ξ|²`; no axial covector can be
built from ξ alone. Transversality kills the former. The same holds
for the **energy** divergence of J, not necessarily its momentum
divergence. This needs isotropy, no extra direction, and exact
coefficient constraints.

Thus `L=∂μ∂ν H^{μν}` starts at degree two. In the unrestricted
class the affine lifts give respectively `2H⁰⁰(0)/α³` and
`2Hˣˣ(0)/α³`, with constant wave fields and no higher load jets.
Isotropy kills the remaining bare slots. They are not both regular
probes. The pure exact form in AT6 instead gives the linear variation
`2g₀ exp(ωt+ky)/α³`, testing the full polynomial, but has zero wedge.
The fixed-multiplier test above avoids both qualifications.

For separate conservation without J, apply the same `y²` extraction
to each component of `∂μ H^{μν}`. Rotate the planes: the product
exponential tests `(s−w,(s+w)n)` for every unit n, hence the entire
vector symbol vanishes. With J and solenoidal skew energy flux,
only the energy row is needed and the scalar argument still applies.
Zero double divergence alone cannot justify this step. For example
`H⁰⁰=Δ, Hⁱʲ=−δᵢⱼ ∂tt` with zero mixed slots has zero double
divergence but generally nonzero single divergence. AT6's Hessian
improvement instead has zero single divergence and density `ΔD`,
whose compact integral vanishes by parts.

Dilate coordinates by λ positive, evaluating at the inverse image of
the tested event. Compose e,b with the dilation and multiply the
composed r by `λ⁻¹`. One realization
uses composed l and `λ⁻²` times composed β. This preserves both
orthogonalities and induction (and `ṙ=e` if present); for `l=−y`
one may also rescale the potentials reciprocally. The rotational
load scales as `λ⁻²`, so even a two-derivative load stress could
contaminate the leading wave test **before** eliminating L. After
elimination at signed amplitude order for each separate λ, a wave
monomial with m internal derivatives contributes
`λ^(m+2)` to double divergence, `λ^(m+1)` to single divergence.
Polynomial uniqueness isolates the algebraic term without any
uniform small-amplitude neighborhood or exchange of limits.

### Algebraic necessity on regular patches

Use `W=(e²+b²)/2`, `F=−e×b`, `P=W I−eeᵀ−bbᵀ`. The curl signs
give `Ẇ=−div F` and `Ḟ=−div P` by the solenoidal vector identity
`v×curl v=∇(v²/2)−(v·∇)v`. Parity excludes the mixed pseudoscalar
and mixed dyad. Subtract the Maxwell multiple matching the sole
mixed vector F. Write the residual as

    density A e²+B₀ b²,    pressure C e²+H₀ b²,    dyads U eeᵀ+V bbᵀ.

On the fixed-multiplier planes both dyads have zero double divergence.
At the event the values and first two x derivatives of E,B are
independent since p,q have independent jets. Half the residual
double divergence is

    (A+C) E E″ + (B₀+H₀) B B″ + (B₀+C) E′² + (A+H₀) B′².

Even restricting to nonzero E,B forces `A=B₀=−C=−H₀`.
For solenoidal v write `R(v)=tr((∇v)²)`. The dyad contributes R;
the wave equations and `|curl v|²=|∇v|²−R(v)` reduce the remaining
test to `(U−2A)R(e)+(V−2A)R(b)=0`.

**Curved control (additional check after freeze).** Take static
`β=x, l=d yz` and independent nonzero constants c₁,d:

    r=d yz x̂,   b=d(0,y,−z),   e=c₁(0,z,y).

Both fields are curl-free and solenoidal; `curl r=b`. On `yz≠0`
the gradients are orthogonal, e is parallel to `∇l`, and e,b are
nonzero and perpendicular. Thus the patch remains regular. Direct
matrix squaring gives `R(e)=2c₁²`, `R(b)=2d²`. Independent variation
forces `U=V=2A` without setting either field to zero. This control
also uses induction rather than `ṙ=e`. The residual is now
`2A diag(W,−P)`, exactly the missing second weight.

### Converse and limits

Adding back Maxwell gives the symmetric part of the conserved current

    [ a W   h Fᵀ ]
    [ a F   h P  ].

Both columns of blocks conserve by the two product identities above.
Any other skew completion differs by a conserved skew. The symmetric
energy divergence is `(h−a) div F/2`; on the planes `F_x=q²−p²`
need not be constant. Thus zero skew energy divergence forces `a=h`
at algebraic order after the energy-row test. This is not uniqueness
of derivative stress or a second-order induction law.

For the displayed completion the map on the charge index is
`diag(a,h,h,h)`. It preserves the closed future cone iff `a≥|h|`.
Maxwell maps future observers to causal energy currents with the
usual minus metric contraction: in each observer frame
`4(W²−|F|²)=(e²−b²)²+4(e·b)²`. The diagonal map is metric
self-adjoint, so either contraction works by composition and
continuity. Conversely `q=0, p≠0` is regular away from `y=0` and
the bath row requires `a W≥|h F|=|h|W`. This bound concerns that
completion only. Conservation fixes no absolute scale; matching
the [traction work](AMT-WAVE-CURRENT.md) to the **energy column**
would fix `a=1/α`, not h. Neither this completion nor a conserved
improvement supplies the missing reciprocal bulk exchange.
