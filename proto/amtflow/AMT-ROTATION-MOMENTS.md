# Must a threshold solution have a first nonzero multipole?

## Freeze AT96

Under [AT89](AMT-ROTATION-LONGITUDINAL.md) at top frequency
one, derive or falsify the [AT95](AMT-ROTATION-EDGE.md)
hypotheses. Check exterior elliptic estimates on the constrained
variables, potential integrability, the first Newton moment,
gradient remainders and the all-moments-zero alternative.
Do not assume a decay exponent or strong unique continuation
without verifying it. Analytic only.

## Result · the threshold alternative also fails

At frequency one a nonzero localized top mode would have
a leading exterior harmonic multipole with the differentiated
asymptotics required by [AT95](AMT-ROTATION-EDGE.md).
This contradicts its angular equation. Together with the
[strictly subgap test](AMT-ROTATION-YUKAWA.md) this would
exclude every nonzero smooth periodic whole-state return in
the proposed comparison with AT88–89 regularity, including
mixed polarizations.

### 1. Integrable potential before any rate is known

Take the [AT89](AMT-ROTATION-LONGITUDINAL.md) top four-vector
`Y=(√g Z,W/√g)` at frequency one. Its equation is

    −ΔY=f=M Y.

The matrix M is bounded, as are the first two derivatives
of g by the one-slice hypothesis. In fact `M∈L¹`. To check,
let X collect the harmonics of `r,d,b,p`; this is a finite
array in L², and temporal differentiation is a bounded matrix.
The actual first-order equations give

    curl r=b,       div(g r)=−p_t,
    curl(g d)=b_t,  div d=p,
    curl(g b)=−d_t−g r,     div b=0,
    ∇(g p)=g d−r_t.

Expanding these products gives the ordinary curls, divergences
and scalar gradient as `C(x) X` with C and its first derivatives
bounded. Plancherel's curl-div identity gives X in H¹ and
then H² by differentiating once. Hence on the original slice
`X_slice,∇X_slice,∇²X_slice` are all in L². Differentiating
`1−g=a|X_slice|²` gives `1−g,∇g,∇²g` in L¹ by products;
the matrix formula in AT89 now gives the assertion.

We will use the following rate transfer for any fixed `s>0`.
If `Y=O(R⁻ˢ)` at `R=|x|→∞`, so are Y's first derivatives
by interior estimates as in [AT94 §1](AMT-ROTATION-YUKAWA.md#1-decay-of-all-modes-below-threshold).
Every lower mode decays exponentially by that same section:
the positive mass gap there is needed only for the individual
mode, and M for each mode tends to zero. Thus `X=O(R⁻ˢ)`
from the first derivatives of the potentials. On any distant
unit ball centered at x we further have

    ‖X‖_{W²,⁴} ≤ C_s R⁻ˢ,     ‖M‖_{L⁴} ≤ C_s R⁻²ˢ.

Indeed apply the L⁴ curl-div estimate to cutoffs on nested
balls of radii 3,2,1 and then to the first derivatives, using
the bounded C and ∇C above. The estimate is the boundedness
of double Riesz transforms on L⁴ applied to `−Δv=curl curl v−∇div v`;
the scalar row already supplies the full gradient. The second
bound follows by the product rule and local `W²,⁴⊂C¹`.
In particular `∇g=O(R⁻²ˢ)`. A weaker **pointwise** bound
`M=O(R⁻ˢ)` follows from the original bounded second derivatives
on the selected slice and the first derivative estimate. We
do not infer pointwise Hessian decay at twice the rate.

### 2. From L² to the first possible dipole

Y is bounded and tends uniformly to zero by H². With
`K(x)=1/(4π|x|)`, `Y=K*f`: the convolution with the bounded
L¹ source tends to zero (split the singularity and the tail),
and the harmonic difference vanishes by Liouville.
In fact `Y=O(R⁻¹)`. Split M into a fixed compact interior
and an exterior part Mₑ. The term `K*(Mₑ Y)` is a contraction
both in bounded functions and in the norm
`sup (1+|x|)|Y|` for sufficiently distant split radius.
For the latter use

    (1+|x|)/[(1+|y|)|x−y|] ≤ 1/|x−y| + 1/(1+|y|).

The uniform convolution norm of `|Mₑ|/|x−y|` tends to zero
by splitting at distance d and bounding by
`C d² ‖Mₑ‖∞+d⁻¹ ‖Mₑ‖₁`. The compact contribution lies in
both spaces, so uniqueness of the bounded solution proves
the weighted estimate.

For `1≤s≤2` with `Y=O(R⁻ˢ)`, the first absolute moment of
f is finite since M is integrable. On `|y|<R/2` replacing
`K(x−y)` by `K(x)` costs `O(R⁻²)` after integration. The
omitted constant term on `|y|≥R/2` costs the same or less.
On this exterior set the remaining convolution is bounded by

    C R⁻ˢ sup_x ∫_{|y|≥R/2} |M(y)|/|x−y| dy = O(R^(−4s/3)),

using the preceding split at `d=R^(s/3)` and the pointwise
rate transfer. Thus `Y=K(x)∫f+O(R⁻²+R^(−4s/3))`.
At s one a nonzero monopole is impossible by L². Repeating
with exponents `4/3,16/9` reaches `Y=O(R⁻²)`.

### 3. A first multipole or decay to all orders

Suppose inductively `Y=O(R⁻ᵐ)` for integer `m≥2`, and all
earlier terms through degree `m−2` vanish. Then `∫|y|ᵐ|f|`
is finite by `M∈L¹`. Taylor expand the Newton kernel in y
on `|y|<R/2` through degree `m−1`, including one derivative
in x when desired. For derivative order `j=0,1` the remainder
after integration is `O(R^(−m−1−j))` by this moment. The
same bound pays for extending all Taylor coefficients to
all y, since for `k≤m−1` the tail moment of order k costs
`O(R^(k−m))`.

For the actual exterior integral, the portion `|x−y|≥R/2`
is bounded by that same moment estimate. Within `|x−y|<R/2`,
the local L⁴ norm of f per unit ball is `O(R⁻³ᵐ)` by §1.
The kernel derivative is locally L^(4/3) even for j one.
Covering unit-thickness shells around x by `O((1+k)²)` unit
balls at distance k gives in sum `O(R^(2−j−3m))`, within
the required bound. This proves the differentiated expansion

    Y=H₄+O(R^(−m−1)),     ∇Y=∇H₄+O(R^(−m−2)),

where H₄ is the degree `m−1` Taylor moment against derivatives
of K, homogeneous of order `−m` and harmonic away from zero.
The g weights do not change it, since `1−g,∇g=O(R⁻²ᵐ)`.
The temporal component must have zero leading term by
`i W=g div(g Z)` and the differentiated estimate. Thus a
nonzero H₄ would supply precisely [AT95's spatial multipole](AMT-ROTATION-EDGE.md)
with `l=m−1` and `∇W=o(R⁻ᵐ)`. This is impossible. Induction
gives decay of Y and its first derivatives faster than every
inverse power, and §1 gives `sup R²|M|<∞`.

### 4. The flat alternative is zero

For smooth v supported on a compact annulus, set `t=log R`.
In `dt dΩ`, for any positive half-integer τ that is not an
integer,

    (τ/2) ‖R^τ v‖₂ ≤ ‖R^τ R² Δv‖₂.

Indeed `R²Δ=∂t²+∂t+Δ_S`. Conjugate by `exp(τt)` and use
temporal Fourier variable ξ here for **log radius**, not
physical time. At spherical degree l the factors are
`iξ−τ−l` and `iξ−τ+l+1`, with moduli at least τ and 1/2.
Apply componentwise to Y cut off inside radius ε and equal
to Y beyond `2ε`, removing an outer cutoff at fixed τ by
the all-orders decay. Absorb `R² M` for sufficiently large
τ. The inner commutator costs at most `C_ε (2ε)^τ`.
Taking τ to infinity excludes Y outside `2ε` and arbitrary
ε gives Y zero. There is no analyticity assumption at infinity.

This contradicts a nonzero top harmonic at the gap. All
frequencies and estimates are on the material rest foliation
selected by the coupled return theorem. The exclusion concerns
the smooth globally returning state, not a locally oscillating
core with escaping radiation or a different source completion.
Analytic deduction after `94076a2`.
