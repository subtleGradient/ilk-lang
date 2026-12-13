# Can a longer preparation buy an arbitrary unforced interval at fixed law?

## Freeze CP6

Use the [standing](AST-CUBIC-TARGET.md) and [tilted](AST-CUBIC-CONTROL.md)
preparations in the proposed bounded C3 law. Fix M, τ, a minimizing
charge and a sublight pattern velocity before choosing horizon H.
Predict a positive finite-horizon result by lengthening the controlled
dwell. Test whether the scalar high norms during the dwell can grow
more slowly than residual shear decays, using proximity to the smooth
minimizing set, not an assumed uniform pointwise bound. Retain
spatially variable heat in the hyperbolic estimate and show why high
scalar derivatives do not enter its linear growth exponent. Require
smooth release, returned label compatibility, actual unforced evolution,
and a continuous energy track. No infinite-horizon claim or launch.

## CP6 result · a fixed law suffices for every prescribed finite horizon

The preparation depends on the requested duration. No further
material regularity hypothesis is needed **on that finite interval**.
The key is that the scalar background does not occur in the linear
material equation at rest, even when the resting heat is nonuniform.
An exponentially small residual can dominate the cost of high scalar
derivatives if the initial approximation to the minimizing set is
good enough. All times below are lab times in the flat η bath.

### 1. A slow growth estimate during the hold

Fix the law, q, and velocity V as in the freeze. Write `S` for the
moving minimizing set. Its exact waves have uniformly bounded spatial
Sobolev norms of any fixed order: the [elliptic equation and amplitude
bound](AST-CHARGE-REVIEW.md#L117) give H² from H¹, then iterate using
the H² algebra. Frequencies are bounded and the fixed boost has finite
coefficients. By [moving compactness](AST-CUBIC-TRAVEL.md#3-the-right-moving-variational-problem-on-a-lab-slice),
conservation of scalar E,P,Q during the identity hold keeps the data
within any specified small energy distance σ of S if prepared
sufficiently accurately. This is uniform over the entire hold.

For an integer `r≥6` let `N_r` be the sum over spatial derivatives
of orders up to r of their massive linear wave energy norms
`‖(∇u,u_t,Mu)‖₂`. For any `a>0`, by taking σ sufficiently small,
the smooth held wave satisfies

    N_r(t) ≤ C_data,a exp(a t).

Here is the important dependence on σ. On each unit interval choose
an exact moving wave L close at the left endpoint. For `w=u−L`,
`‖w‖_{L⁵L¹⁰}+sup N₀(w)≤Cσ` by the [critical difference estimate](AST-CUBIC-CONTROL.md#L146):
split into a uniformly finite number of short pieces using the
uniform smooth bounds for L, absorb the quintic difference and
iterate. The same estimate works for an additional small L¹L²
source. Write Y for `sup N_r(u)` plus the sum of `L⁵L¹⁰` norms of
spatial derivatives through r on this interval. For the polynomial
nonlinearity `P(u)=g|u|²u−λ|u|⁴u` one has

    ‖P(u)‖_{L¹Hʳ} ≤ C(1+sup N_{r−1}(u)) + C σ (1+Y).

Indeed every monomial of degree j≥2 in w is a product of five
or three factors. For five use the spatial product estimate
`‖∂^r ∏f_i‖₂ ≤ C Σ ‖f_i‖_{W^{r,10}} ∏_{l≠i} ‖f_l‖₁₀`
by derivative interpolation, then Hölder in time. At least one
undifferentiated norm of w remains. For three use spatial exponents
6 and uniform H¹ control of w, with `W^{r,6}` bounded by H^{r+1}.
Terms linear in w have smooth coefficients and cost only Hʳ of w,
one order below the top energy. The pure L terms are bounded.
Interpolation with bounded N₀ gives `sup N_{r−1}≤bY+C_b` for
arbitrarily small b. Linear wave Strichartz and energy give
`Y≤C(N_r(left)+‖P‖_{L¹Hʳ})`; absorb for small b and σ. Crucially
the free evolution has **unit** norm in the endpoint energy estimate,
so

    N_r(right) ≤ N_r(left) + C‖P‖_{L¹Hʳ}
               ≤ (1+C′(b+σ)) N_r(left) + C′_b.

Choose the multiplier strictly below `exp(a)` and iterate. This
does not claim subexponential growth for arbitrary data in a fixed
tube. The tube is chosen for the desired exponent, before choosing
the finite actuator. Smooth persistence follows by the same estimates.

### 2. Reference material and size of the residual

Fix one such finite actuator, including all cutoffs and carrier
frequencies. During the subsequent hold of duration W, labels are
identity, velocity zero, and the scalar is autonomous. At every
point the sum of heat and residual shear energy is constant. Write
`χ_*` for this sum per label at rest. It is smooth, compactly
supported and stationary. Its spatial derivatives can be large but
are now fixed. The limiting material state with this heat, identity
memory and identity labels solves the unforced equations exactly
with **any** free nonlinear scalar wave: heat multiplies rest mass,
not rest pressure, and `H=H_s=H_ss=0` at `s=1`.

By [fixed-strain relaxation](AST-CUBIC-HOLD.md#4-are-the-initial-conditions-compatible-with-cp1)
the actual material difference from this state, in Hʳ of label
derivatives, rates, log memory and heat, is `O_data(exp(−βW))`,
say `β=1/(2τ)`. The same holds in Hʳ for the holding spatial force
using one additional derivative of the same smooth data. Continue
this force with a smooth multiplier tapering to zero in one lab
time unit, using the actual velocity for `f⁰=v·f_sp`. This does not
impose identity labels during taper. Observe H more units unforced.
The constants below may depend on H and the fixed preparation but
not on W. Neither holding nor taper counts toward H.

### 3. Why a large scalar norm does not multiply the linear growth rate

Let X denote the first-order material difference above, u now the
actual scalar, `K=1+N_r(u)`. On the taper and observation interval
one can use the following estimates, with a finite integer p depending
on r, not on the actuator:

    dY_m/dt ≤ C_* Y_m + C_* K^p Y_m² + C_* exp(−βW),
    ‖H_U‖_{Hʳ} ≤ C_* K^p Y_m³,            Y_m ≍ ‖X‖_{Hʳ}.

They hold on a bootstrap where `K^p ‖X‖_{Hʳ}` is sufficiently small.
Here are details of the derivative count, which matters because the
scalar may have high frequencies. Use [the compatible label reduction](AST-CUBIC-REGULARITY.md#L105)
with the spatial minor correction and transported memory and heat.
**Correction after [independent review](AST-CUBIC-DWELL-REVIEW.md):**
the cold correction alone fails on a trace-free diagonal variation
when `χ≥α`. Also subtract `χ Hess_P(det P)` from the expanded
principal spatial coefficient. This multiplies the identically
zero Piola divergence of a compatible gradient by χ; do not move χ
inside that divergence. Use the review's triangular energy for the
transport columns. No change to physical stress or heat evolution.
In solved form its material matrices A multiply spatial derivatives
of material variables only. Field derivatives are separate first-order
wave variables. The added stress is
`sH_s u_m⊗u_m+(sH_s−H)η` with material four-velocity `u_m`.
It is quadratic in δ; its derivatives with respect to field values
are still quadratic. Consequently:

* The A at the reference are independent of the wave. The wave-dependent
  matrix changes are `O(X)` times smooth bounded functions of field
  values. Their Hʳ and Lipschitz norms are bounded by `C_*K^p‖X‖_{Hʳ}`
  by the chain rule. Explicit field-gradient terms in momentum,
  including reciprocal exchange, cost `C_* K^p ‖X‖_{Hʳ}²`.
* When subtracting the stationary reference, the only nonconstant
  reference column is heat. In the unsolved system its spatial
  coefficient vanishes at material rest for **all** field values:
  transport has velocity zero and `sχ u_m⊗u_m` has no spatial
  heat-gradient coefficient there. The wave-dependent change to
  this column from inversion of the time matrix is therefore
  `O(X²)`, not `O(X)`. The same argument applies to products with
  algebraic relaxation, which vanishes at the reference. Thus the
  linear lower-order coefficients involve only the fixed background.
* Use the smooth directional symmetrizer of the reduction for the
  variable principal part, not a forcing estimate on `X∇X` in Hʳ.
  In the differentiated energy inequality the commutator with
  spatial derivatives costs
  `C(‖∇A‖∞‖X‖_{Hʳ}+‖A−A_far‖_{Hʳ}‖∇X‖∞)`.
  The order-zero symmetrizer and its time derivative have bounded
  symbol seminorms: spatial derivatives through order four are
  controlled by Hʳ, time derivatives through spatial order three
  by the solved equations and H^{r−1}. In particular differentiating
  wave dependence produces either `X ∂u` or `∂X` times bounded
  functions; `∂t X` is small by the equation, including the taper
  (take also `K^p exp(−βW)` small). Equivalently use the standard
  first-order microlocal energy estimate for a smooth positive
  symmetrizer with Lipschitz coefficients and bounded angular
  derivatives. Positivity is uniform near this fixed background.
  These estimates yield the displayed inequality, enlarging p for
  finitely many products. The second bound follows directly from
  `H_U=(δ³ cos φ/3,δ⁴ cos ψ/4)`.

### 4. Close for fixed H

Choose `0<a<β/(2p)` before selecting the actuator. Bootstrap
`K≤C_H exp(aW)` and `Y_m≤C′_H exp(−βW)` from the start of taper.
The material inequality gives the second bound with slack by
Gronwall on `1+H` for large W. The scalar source tends to zero
in L¹Hʳ. The low-order difference estimate on successive unit
intervals keeps the actual wave within `o_W(1)` in energy and
`L⁵L¹⁰` of the freely continued held wave for this fixed H.
Use initial tube width with slack in §1. Its higher-order unit
estimate with this extra source then gives the first bootstrap
bound with slack, taking `C_H` large before increasing W. These
arguments hold on every prefix. Local continuation thus reaches
the entire requested interval with positive acoustic margins,
compatible labels and nonnegative heat. The [thermal center](AST-CUBIC-HEAT-TRACK.md)
tracks the scalar core to any prescribed positive speed and energy
fraction tolerances by taking the initial tube sufficiently narrow
and W sufficiently large. The fixed heat profile contributes to
total work throughout; no total-work threshold is assumed here.

Thus for each H there exists a smooth finite preparation at the
same law. The hold can grow with H; the argument does not exchange
these quantifiers. Neither a specific phase at switch-off nor a
spontaneous survivor is inferred. Analytic deduction after `a86909b`.
