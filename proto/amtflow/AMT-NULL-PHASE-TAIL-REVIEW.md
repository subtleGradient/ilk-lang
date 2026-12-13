# Independent audit of AT207 quiet-end uniqueness

## Freeze

Audit [AT207](AMT-NULL-PHASE-TAIL.md), working blob
`965865f8e27ff8b7b20d973415a40aeda22c61a8`, in the
[AT206](AMT-NULL-PHASE-DRIFT.md) exterior chart. Analytic check
of this candidate only. Reject or narrow the claim if:

1. Exact traveling equations leave an uncontrolled term after
   Maxwell closure or differentiation of the subsonic clock rows.
2. The common weight loses a sign, a derivative or a power of the
   large parameter on either side of sound.
3. Absorption, removal of cutoffs or propagation across arbitrary
   slabs needs more regularity or decay than stated.

Check the meaning of zero, both end orientations and the excluded
speeds separately. No physical evolution or simulation is inferred.

## Verdict · passes for F and g

The frozen text matches `54c4710`. For each fixed `0≤V<1` except
`V=1/√3`, the hypotheses force `F=g=0`. Thus each clock is `t`
plus a constant. If only entries and their derivatives are prescribed,
the constants are **not** fixed: even a nonzero constant relative X
solves the equations. As [AT193](AMT-NULL-PHASE.md) notes, generic
changes of X are not symmetries. Zero clock offsets require exterior
normalization. No extra decay of the offsets is needed for the proof.

### Reduction

Write `q_i=dt+p_i`, `p_i=g_i·(dr−v dt)`. Then `dX` is a linear
combination of the p's. In the [source equations](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
with coefficient `f′(X)`, the triple wedge of q's contains at least
two p's and each scalar exchange contains F. Differentiating the
gauge source once therefore costs at most `C|g|`; differentiating
scalar exchange costs at most `C(|F|+|∇F|)`. The coefficient and
its derivative are bounded even if X winds.

In the [overlap action](AMT-NULL-CLOCK.md), the invariant numerator
has four F factors and W has two. Varying F leaves at least three
in the nonlinear effort; varying the axis acts only through W and
leaves six. Smooth coefficients on the regular compact range and
bounded first and second derivatives of `U=(F,g)` thus bound two
derivatives of either correction by `C|F|`. Curling the linear
divergence gives the component wave operator by closure, up to
overall sign. On traveling entries `Δ−∂t²=P_D`. This recovers
`|P_D F|≤C|U|` without dividing by a field amplitude.

For `Y=(1−v·g_i)²−|g_i|²`, the [matched derivatives](AMT-NULL-EXCEPTIONAL.md)
give quadratic pressure `(3(v·g_i)²−|g_i|²)/2`, hence `P_d`
up to sign. The remaining current Q starts at second order in g.
Its divergence costs `C|g|`; a further derivative costs
`C(|g||∇²g|+|∇g|²)≤C′(|g|+|∇g|)`. Together these give both
clock bounds, including the axis reaction. In particular this step
uses second derivatives of **g**, not merely of the clock potentials.

### Weighted estimates

Put `h=φ′`, `h′=1`, `u=exp(τφ)w`, `M=N(P_A w)`. With AT207's
split, `[S,K]=−4A²τ∂x²+4A²τ³h²`. Integration gives the two
positive terms quoted there, so `‖Su‖≤M` and
`‖u‖≤‖hu‖≤M/(2Aτ^(3/2))` on the support. More explicitly,

    A‖u_x‖²+‖∇⊥u‖² ≤ M²/(2Aτ^(3/2)) + M²/(4Aτ).

Undoing conjugation adds at most `τ‖hu‖` to the derivative norm.
This proves the required gain for each positive A even on the
unbounded end. For `d>0`, apply it to `w=χU`; the differentiated
source uses `χ∇U=∇w−χ′U e_x`. Both volume terms are absorbed
since their coefficients are fixed and the smaller gain is `√τ`.

For `d<0` the longitudinal mass matrix is `B=diag(−d,1,1)`;
each transverse matrix couples its component to the first with
both entries `−1`. Pairing the conjugated system with `exp(τφ)χg`
in real part leaves only `−τhB` in the integral. The cutoff error
is `χ′Bg`. Thus the smaller coupled gain is now order τ and no
derivative of R is needed. Reversing the longitudinal orientation
changes the signed velocity but neither squared speed; one can
choose an oriented spatial frame with the quiet end on the right.
At sound B loses rank and at light the Maxwell gain vanishes.

### Limits

First truncate above, then remove transverse cutoffs on finite
slabs. Commutators are bounded by first derivatives and entries
times cutoff derivatives of order one or two, so slab H² suffices.
For the infinite end take the upper transition on `[L,L+1]`.
At fixed τ its error tends to zero by weighted H¹ there since
`τφ(x)≤τx²+C(τ,l)`. In fact for the supersonic relaxation one
can absorb on the doubly truncated functions before taking L to
infinity: only F and `∂x F` enter the upper Maxwell commutator
and only g enters the clock one. Retain the pointwise derivative
bounds. No uniform-in-τ cutoff limit is needed.

For any fixed target slab starting at `r>l+1`, the resulting
unweighted norm is bounded by `C_l exp(−τ[φ(r)−φ(l+1)])`.
Take τ to infinity, then vary l. This proves the quiet half-space
and stated faster-than-Gaussian conclusions; neither finite work
alone nor a single fixed Gaussian rate supplies this limit.
