# Can the symmetric connection hold the exterior up?

## Freeze B3

Analytic challenge at [PP §5](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423):
keep the exact Levi-Civita connection of S for zero skew instead of
dropping the connection as in [the annular test](AST-BOUNDARY-MASS.md).
Use the linear stress deviation, test η raising and S raising separately.
Predict no stationary radial `r⁻⁴` load with either zero radial tensor
velocity or inverse-square radial drift. Test a general weak exterior
via an explicit error bound relative to tangential stress, including
angular dependence. Compare a nonvanishing background current and
identify why the argument need not transfer. No simulation.

## Result · neither raising convention restores the tail

Use η Cartesian coordinates `x⁰=ct`, `u·ηu=−1`, `D=1−q`,
`0<q≤1`, and

    S = −q u♭u♭ + q⁻¹(η+u♭u♭),       ♭ by η.

Take `J` to be `S−η` with both indices raised, in units of `P_c`.
Impose `∇^S_μ J^{μν}=0` using [LC(S)](AMT-CONNECTION.md#what-determines-the-connection).
This is the torsion-free metric-compatible reading, not a choice
forced by torsion alone. In particular, raising with η and then
differentiating does not make η parallel. No matter velocity is
inferred from an observed radius.

There are two useful decompositions. In the η rest frame the upper
entries are `diag(e,p,p,p)`. In an S-orthonormal rest frame they
are `diag(ε,P,P,P)`, with `ε=q e`, `P=p/q`. Direct raising gives:

| Raising | e | p | ε | P |
|---|---:|---:|---:|---:|
| η | D | D/q | qD | D/q² |
| S | D/q² | qD | D/q | D |

### Exact radial test

For stationary radial `u=γ(1,v n)`, the S-unit velocity is `U=u/√q`.
Since `S(U,·)=√q u♭`, the mixed radial energy component is
`J^r_0=−(ε+P)γ²v` with lowering by S. The stationary Killing vector
and symmetry of J give a conserved current; `√−det S=1/q` in Cartesian
coordinates. Spherical flux conservation requires

    r² (ε+P) γ² v / q = constant.

This includes the off-diagonal metric term. For `D∝r⁻⁴` and bounded
γ at infinity the constant is zero. Hence wherever loaded, v must
vanish. This excludes either sign of the printed inverse-square
through-flow if assigned to u, regardless of the inner boundary.

At v zero the radial equation is hydrostatic:

    0 = ∂r P + (ε+P) ∂r log √q = C(q) ∂r q,
    Cη = −(2−q)/q³ + D(1+q⁻³)/2,
    CS = −1 + (1−q²)/(2q²).

Both coefficients tend to −1 at q one. In fact `Cη<0` throughout:
`2q³ Cη=−4+2q+D(1+q³)≤−2`. The isolated zero of `CS` at `1/√3`
cannot support a smooth interval of varying q. Thus even treating
the radial speed only as a load, not a drift of the tensor frame,
does not yield that exterior. No expansion in speed was used.

### A quantitative test without spherical symmetry

Allow time dependence. Define `K=J/q`, the densitized current.
In these Cartesian coordinates its momentum equation reads

    ∂μ K^{μi} = −Γⁱ_{μν} K^{μν}.

Let `g(r,t,n)` be the Euclidean matrix operator norm of
`n_i Γⁱ_{μν}` in these coordinates. This is a comparison with the
specified flat baseline, not an invariant norm of a connection.
Both rows of the table give a positive semidefinite **ordinary matrix**
J, preserved by congruence. In the lab, with `z=|u_sp|²`,

    tr_E J = e+3p+2(e+p)z,
    tr₃ J−J_nn = 2p+(e+p)|u_sp,tangent|² ≥ 2p.

Hence a sufficient exterior condition at loaded points is

    r g [e/p+3+2(e/p+1)z] ≤ 2(1−δ)                 (δ>0).

At unloaded points the whole current vanishes. Indeed the absolute
radial connection force is bounded by `g tr_E K`; this consumes at
most `1−δ` of the tangential term in the [annular multiplier](AST-BOUNDARY-REVIEW.md#moving-proof-on-lab-slices)
at zero tube velocity. The inner ramp is still nonnegative. For a
target annulus `[a,b]` the lower bound becomes `2δ D/b` since
`p/q≥D` for both rows. The endpoint and outer-shell terms are exactly
those of the flat estimate with K replacing J. Thus the same local
endpoint and mean shell hypotheses exclude positive mean load there.
This requires the inequality over the multiplier support, not just
the observation annulus.

For example `q≥1/2`, `z≤1` imply `e/p≤8` and the bracket is at most
29. Then `r g≤1/29` leaves at least half the support deficit. These
are sufficient analytic inequalities, not fitted cutoffs. More generally
bounded z, `q→1` and `r g→0` uniformly suffice beyond some radius.
A smooth stationary tail with `D=O(r⁻⁴)`, `∂D=O(r⁻⁵)`, bounded u
and `∂u=O(1/r)` has `Γ=O(r⁻⁵)` directly from S and its bounded
inverse. Small amplitude without derivative control is insufficient.

### What would change the result?

A background proportional to `S⁻¹` with constant coefficient is
separately conserved and changes nothing. A constant η-raised
background need not be: its covariant derivative can be first order
in `∂S`, not suppressed by D. For example at static u,
`∇^S_μ η^{μi}=−(q+1/q) ∂i q/2`
in Cartesian coordinates: the volume trace gives `−∂i log q`,
the time connection `−q ∂i q/2` and the spatial sum `∂i q/(2q)`.
For `J+kη⁻¹` the exact static residual is therefore
`[q C(q)−k(q+1/q)/2] ∂i q`. Only `k=−1` cancels its leading
coefficient at q one. Even that choice fails on a varying interval:
at `q=1/2` the bracket is `−29/8` for η raising and `3/2` for S
raising, and both functions are rational. Such a term requires
an independently justified total current. Skew, torsion, additional
exchange, or large derivative tails also require separate estimates.
These are changes of hypothesis, not demonstrated support. Analytic
result following `574c5c7`.
