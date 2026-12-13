# Independent audit of the directional reference law

## Analytic freeze · AT53

Review [AT53](AMT-REFERENCE-DIRECTION.md) against its freeze at `df0d3f3`.
The proposed answer was visible before this audit. Fix κ, the AT47 drive,
curl convention and rest-frame action. Recompute the isotropic tangent,
signed first nonzero magnetic jet and reciprocal tensor work. Require
uniform first and mixed second physical derivatives over every positive
unimodular A, including independent offsets in the stated relative norm.
Check both null signs, constraint reduction and support of the full frozen
system, including zero optical gap. A pole check alone cannot pass. Record
any needed restriction or counterexample. Analytic only; no campaign.

## Verdict · pass for the frozen η test

Reviewed draft blob `9566fa4` after freeze `802faf4`. The signed jet and
work agree. Neither the weak radii nor the frozen estimates below require
a bound on reference distortion. This concerns physical left increments
and relative reference offsets, not derivatives in raw matrix entries.

### Tensor test

For each original unit line let p be its deformed unit vector, Π=I−ppᵀ.
Right orthogonal factors and positive dilations of F disappear on averaging,
so M is determined by A. For a two-parameter left multiplier U initially
identity with derivatives P,Q and mixed derivative R, direct normalization
gives

    u=p_s=ΠPp,    w=p_t=ΠQp,
    p_st=ΠRp−(p·Pp)w−(p·Qp)u−(u·w)p.

Thus in Frobenius norms `|M_s|≤2|P|`, `|M_st|≤2|R|+8|P||Q|`,
by differentiating both factors of ppᵀ. Differentiation under the
average uses `|Up|≥1−‖U−I‖`. The bound also applies to the fourth
moment's first variation (four terms, each at most `|P|`). In particular
varying the reference first and then testing physical work uses
`U=(I+sP)(I+tQ)` with **R=PQ**, not zero. Unit determinant rescaling
is immaterial. For compatible label jets, factor the perturbed spatial
label gradient as the background gradient times `I−P`; inversion puts
`(I−P)⁻¹` on the left. The rest stretch starts with `I+vvᵀ/2`.
These operations give bounded mixed R in physical variables.

Let D be skew with `ax D=b` in [AT47's convention](AMT-ENTROPY-COMMUTATOR.md).
Since `b·ax[M,B]=D:[M,B]/2`, the added symmetric gradients at fixed
flux are `G_M=κh²[D,B]/2`, `ΔG_B=κh²[M,D]/2` and the n derivative
is `2κh b·ax[M,B]`. For arbitrary symmetric P,

    −G_M:M_s = P:(−G_M M−M G_M+2⟨(p·G_M p)ppᵀ⟩).

The trace cancels, including for anisotropic M. A common rotation
conjugates both shapes and rotates b, leaving the scalar invariant.
Only the natural shape has relaxation work; use the **total** B gradient
in [AT45's exchange](AMT-ENTROPY-EXCHANGE.md). In particular there is
no separate heat source for changes of direction.

### First curl from zero field

At isotropy the mean variation for symmetric P is
`2P/3−2(I tr P+2P)/15=2 dev P/5`, while `δA=2 dev P`.
In a principal basis of A the sign flips of the integration variables
kill all off-diagonal entries of M, also at repeated eigenvalues.
Consequently the quadratic Taylor remainder commutes with A exactly.

For the [prescribed potential drive](AMT-ENTROPY-COMMUTATOR.md#3-exact-early-time-shape-jets)
the integrated lab gradient and rest stretch give `A−I=t²S+t³T+O(t⁴)`
with `S=dev(∇a+aaᵀ)`, `T=dev(2∇c₂/3+ac₂ᵀ+c₂aᵀ)`.
The proper volume gives `h=−t²(div a+|a|²)/2+O(t³)`. Integrating
`−(B−I)/τ` yields `B−A=−t³S/(3τ)+t⁴(S/(12τ²)−T/(4τ))+O(t⁵)`:
transport and common stretching of the difference start at rate order
four. Initially J is at least order eight by the two shape departures
and h², so the zero-field curl recursion gives no feedback at these
orders. Commuting M with **B−A** removes the order-five term and leaves
`t⁶(1/3−1/4)[S,T]/(5τ)`; the remainder contributes only from order seven.

Near the origin `S₁₁−S₂₂=2ε+O(|x_vec|²)`, S diagonal,
`T₁₂=2δx²+O(|x_vec|⁴)`. Hence the order-ten coefficient is
`J₁₀=κ ε³δ x² ẑ/(15τ)+O(|x_vec|⁴)`. In lab variables the magnetic
boost adds `−J×v` to displacement, and `L−I=O(t⁴)`. Thus

    E₁₁=−curl J₁₀/11+J₁₀×a,
    b₁₂(0)=curl E₁₁(0)/12=κ ε³δ ẑ/(990τ).

The boost product is spatially cubic; `−curl curl(x² ẑ)=2ẑ`.
The central line stays at rest. Either drive reversal flips this jet;
κ zero or pointwise commuting shapes throughout give homogeneous curls.

### Uniform full symbol

Use [the moving action and constraints](AMT-ENTROPY-COMMUTATOR-MARGIN.md)
at a rest event. Write `r²=h²+tr(log B)²`, f for field norm. In
`j=κ M_bᵀ h² ax[M,B−I]`, the magnetic projection M_b and its first
two derivatives are bounded near rest. The three small factors h,h,B−I
each have bounded first and second derivatives. The tensor test therefore
bounds orders zero through two of j by `C|κ|r^(3−k)` for order k.
This includes the mixed offset/work variation. Independent density and
B offsets use ordinary smooth charts near n=1,B=I. No pure field Hessian
is added; both `−2j′·δfield` and `−j″·field` must be kept.

For unit l, `x=(v,e)`, `T_l x=(v⊗l,l×e)`, test either `y=±T_l x`.
At rest the bare null form is `(m+1−α)|v|²−(1+α/3)(l·v)²`;
retain `μ=(1/2−4α/3)/2>0` for both masses by continuity. Subtracting
vacuum leaves the boost congruence of `diag(L⁻¹−I,I−L)`, whose rest
blocks dominate `r²I/2` by `|h|‖log B‖≤r²/2`, with derivatives
`O(r),O(1)`. Thus with a common A-independent constant C,

    N ≥ (μ−a)|v|²+(l·e)²+r²|e|²/2−2rd|v||e|,
    a=C(f²+|κ|rf),    d=C(f+|κ|r).

Choose radii so `a+4d²≤μ/2`; this leaves `r²|e|²/4` and half μ.
At r zero precisely transverse vacuum waves with v zero attain equality
in the nonnegative null test. No inverse optical gap was used.

Write the action Hessian as `x·U x+2x·V y−y·H y`. Replace the bare
reference spatial form by `α|P|²+(1+α/3)(tr P)²` (same rank-one
symbol). The positive U,H at zero persist uniformly by the bounds above,
including the zero-field mixed spatial term. For `y=(P,g)` the equations
`y_t=T_i∂i x`, `(Ux+Vy)_t=T_iᵀ∂i(Hy−Vᵀx)` preserve gradient rows,
magnetic divergence and Gauss for total lab displacement. Twice the
energy plus either signed flux completes to
`(y±T_l x)·H(y±T_l x)+N(x,∓)`. This gives unit support speed and
positive time form on timelike normals.

### Independent data and support

Give δA the minimum norm of trace-free Q solving `δA=QA+AQᵀ`;
`δA A⁻¹/2` witnesses existence. For a common P, `dev P` is a lift.
The injection into `(δ log n,δA,δB)` is uniformly bounded and bounded
below on `P=p⊗l`: already `|K_I(P)|²=2|p|²+2(p·l)²/3` for the B
variation, stable near I. Split off the orthogonal complement in this
product norm. Its eight coordinates are stationary at principal order,
with bounded forcing into the moving block by the mixed tensor estimate.

On `y∈im T_l` and transverse electric displacement, a moving zero
mode would have `T_l x=0`, hence v zero and e longitudinal. Gauss gives
`x·(Ux+Vy)=0`; the other equation gives `y·(Hy−Vᵀx)=0`. Addition
forces zero. This inverse is **uniform**: any sequence of unit near-kernel
vectors has a convergent subsequence together with l and the bounded
matrices U,V,H, retaining coercivity and the constraints in the limit
(`T_l` has constant rank). This uses no compactness of A. In total
displacement coordinates the symbol `(Du+Rz,0)` therefore splits by
`u↦u+D⁻¹Rz` with bounded shift. Compatible data inherit the estimate.

That frequency-dependent split alone cannot prove support. Instead set
the auxiliary gradient P initially zero and keep all initial shape and
density perturbations as stationary offsets. Their spatial derivatives
force the equations locally. One time derivative removes them; initial
rates are local since U is invertible. On a ball empty of original data
the rates vanish initially and then throughout its shrinking unit cone
by the flux bound. Integrate back there, recovering the original strains
from P and offsets. This covers independent as well as compatible data
without a spatial inverse. The result supplies neither nonlinear
continuation nor [PP velocity admission](AMT-ENTROPY-VELOCITY.md).
