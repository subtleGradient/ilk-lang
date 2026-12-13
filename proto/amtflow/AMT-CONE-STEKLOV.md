# Can conservation itself eliminate oscillatory pressure on a regular normal flow?

## Freeze AT270

Use [AT269](AMT-CONE-MATERIAL.md) with a smooth
material congruence normal to a spacelike foliation.
Test whether locally square-integrable rest pressure
and weak flat conservation through launch force
proper-time regularity of q. Try temporal Steklov
averages to retain the sign of the equation of state
without differentiating raw pressure. Include variable
geometry, acceleration, launch and the scope of the
extension by zero. Analytic only.

## Result · square-integrable pressure forces regular material histories

In a smooth orthogonal material chart the weak
flat PP current with `p∈L²_loc` forces `∂s q` and
the spatial derivatives of p in local L². Here s
is foliation time, with smooth positive lapse.
Thus q is absolutely continuous on almost every
local material line. Under these assumptions through
launch in the cold cylinder the full open light
domain follows by [AT269](AMT-CONE-MATERIAL.md).
This needs no q margin or imposed temporal trace
of pressure. The regular material chart and second
pressure moment are substantive restrictions.

### 1. Scalar equation through launch

Set `P_c=1` by scaling the stress. In the original
inertial coordinates the [cold trace identity](AMT-CONE-HOLE.md#2-a-cap-wholly-inside-the-launch-patch)
gives `∂μ∂ν S^μν=0` distributionally even across
launch after extension of S by zero **inside the
cold patch**. Indeed the only boundary terms are
the initial energy and the divergence pairing of
initial momentum. This is not a zero extension
of an arbitrary first-order solution.

Use a smooth chart `(s,Y)` with metric
`−n² ds²+g_ij dYⁱdYʲ`, `u=n⁻¹∂s` on load.
Require the chart through any launch point used;
set e and p zero on the added past. In this chart
`S=e u⊗u+p(η⁻¹+u⊗u)` contracts the covariant
Hessian of a test with coefficients `e/n²` in
time and `p g^{ij}` in space, without mixed
second derivatives. Include the volume Jacobian
J. Expanding the distributional equation by the
product rule and dividing by `J/n²` gives

    e_ss + div_Y(A ∇_Y p)
       + b e_s + c p_s + div_Y(B e+C p) + D e+F p = 0,      (1)
    A=n² g⁻¹,        e=p/(1+p)=1−q.

Indeed the second derivatives initially act on
`J e/n²` and `J g^{ij}p`; connection terms have
only one derivative on smooth multiples of e,p.
All lower coefficients are smooth and bounded
with the needed derivatives on compact subboxes,
and A is uniformly positive there. Acceleration
and changes of spatial metric have not been dropped.

### 2. A preliminary bound to handle variable coefficients

Write `f_h(s)=h⁻¹∫₀ʰ f(s+r) dr`. Use small
`0<h≤H` on an interior box with fixed extra room
for translations and spatial convolution at scale
δ. All norms below are local there; constants may
depend on the larger box, coefficients and L²
norms of e,p, not h or δ. Write `p_{h,δ}` for
the spatial mollification of the average, and
fix a smooth compact cutoff χ. Put

    X_δ(h)=‖χ ∇_Y p_{h,δ}‖₂.

The averaged spatial flux after mollification is
`A(s+h)∇p_{h,δ}+R` with

    ‖χ R‖₂ ≤ C + (C/h) ∫₀ʰ r X_δ(r) dr.                 (2)

First commuting a smooth coefficient through
spatial convolution of a derivative costs bounded
L²: integrate by parts on the kernel, using
`|A(Y′)−A(Y)|≤C|Y′−Y|` and uniform L¹ bounds
on `|Y| |∇kernel_δ|` and the kernel. Then integrate
by parts in r using `∂r(r p_{r,δ})=p_δ(s+r)`.
The remaining flux is precisely the integral of
`−r A_s(s+r)∇p_{r,δ}/h` besides the commutator.
For lower terms `(b e_s)_h=b(s)∂s e_h+O_L²(1)`
by the same endpoint subtraction and integration
by parts; likewise for c and p. Spatial divergence
lower terms retain bounded L² flux.

Test the averaged mollified equation with
`χ² p_{h,δ}`. Time integration by parts is valid
for H¹ averages (use smooth approximation).
For now bound both time derivatives of the averages
by `C/h`. Ellipticity, (2) and Cauchy–Schwarz give

    X_δ(h) ≤ C/h + (C/h) ∫₀ʰ r X_δ(r) dr                 (3)

for `H≤1`: the time pairing costs `C/h²`, spatial
cutoff terms cost `C(X_δ+‖χ R‖₂+1)` and the
flux error costs `‖χ R‖₂ X_δ`. For fixed δ,
`sup h X_δ(h)` is finite by convolution. Multiply
(3) by h and take that supremum on `(0,H]`;
choosing `CH<1/2` bounds it independently of δ.
Weak compactness now gives `‖χ ∇p_h‖₂≤C/h` for
every h. Cutoffs may be chosen equal to one on
any smaller box. This preliminary step avoids
assuming spatial differentiability of an average
when the spatial metric depends on time.

### 3. Recover the nonlinear sign before taking h to zero

Now use the averaged equation **without** spatial
mollification. Its principal flux is
`A(s+h)∇p_h+O_L²(1)` on smaller boxes by the
exact integration by parts of §2 and the preliminary
bound `r‖∇p_r‖₂≤C`. The integral formula holds
in distributions and the remainder is in L² by
that bound. The same lower estimates apply.

Test with `χ² p_h` on a smaller box. The two
principal terms after changing the overall sign
are

    ∫ χ² [(∂s e_h)(∂s p_h) + ∇p_h·A(s+h)∇p_h].

The first product is a product of **endpoint
differences**, not differentiations through the
nonlinear law. Exactly,

    (∂s e_h)(∂s p_h)
       = |∂s p_h|² / [(1+p(s+h))(1+p(s))]
       ≥ |∂s e_h|².

All spatial errors cost `C(1+‖χ∇p_h‖₂)` and
the time cutoff and b terms cost at most
`C(1+‖χ∂s e_h‖₂)`. Crucially the remaining
`∫χ² c p_h ∂s p_h` equals
`−∫∂s(χ² c) p_h²/2`, uniformly bounded. Hence
both `‖χ∂s e_h‖₂` and `‖χ∇p_h‖₂` are bounded
independently of h. Passing weakly gives the
claimed derivatives. Fubini and the one-dimensional
Sobolev theorem yield continuous representatives
on almost all material lines, also in proper time
since `dτ=n ds` there.

This contradicts the required two essential
endpoints in any exposed material box. The
argument is exact in the jointly transformed
apparatus. No averaging persists in the law or
the observation. It does not establish a physical
pressure moment, a hypersurface-orthogonal axis
for PP, or existence of a nontrivial solution.
Analytic deduction after `82d0655`.
