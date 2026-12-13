# Independent review of the canonical optical shift

## Analytic freeze · 2026-12-13

Audit [the transform](AMT-OPTICAL-TRANSFORM.md) at `707341b`.
Exact smooth identities in the constant inertial bath, `c=1`, with
the bath and slice transformed together. Apply the [relativity
gate](../../.tasks/task-shatter-relativity.md) to this proposed law
only. No runs or physical admission.

* Introduce a free curl-shift coefficient. Require cancellation of
  mixed brackets, signed energy continuity and both induction laws.
* Test a compact transverse swirl and a curl-free interior control.
  Reject the negative test if either slip has a second-rate mismatch
  that funds rotation, or a smooth choice of lift evades the curl.
  Check the first departure of Q from one.
* Check support by a moving-boundary estimate and both differential
  substitutions. Distinguish field support from lift recovery. Check
  the center, constant load and traveling comparisons separately.

## Verdict · freeze `a48c16a`

**The compact exclusion survives, but the asserted equality `e_tt=d_tt`
is false in general.** The missed term spends more than the available
load. The canonical signs and conditional support claim pass.

### Compact release: the third derivative of π matters

Take `a≡1`, hence `m=Q²`, and the stated `Q=1`, `P=b=r=0` on
the whole slice. Write `w=C d`, with `C=curl`. For example use
`d=ε ζ(|x|²)(−y,x,0)` with a smooth compact radial plateau equal
to one near zero. It is divergence free, `w=2ε ẑ` on the plateau,
and `q=1−|d|²/α³` stays positive for small ε. This supplies
initial constraints, not a formation history.

At release `B_t=w`, `d_t=0`, `d_tt=−C w`. In

    P_t = div(L grad Q) − V′ − Q|B|² − (A′P²+L′|grad Q|²)/2

both `P_t` and `P_tt` vanish identically on the slice. Thus
`Q_t=Q_tt=Q_ttt=0`, including their spatial derivatives. Twice
differentiating the right side leaves precisely

    π_ttt = −2|w|²,       ∂t⁴Q = −2 A(1)|w|².

Q initially bends below one wherever w is nonzero; this gives no
uniform invariant-domain result. For the lower pair,

    e = d − ∂t(πg),        e_t=0,
    e_tt − d_tt = 2|w|²g = 4|w|²d/α³.

This differs even on the plateau off the axis, where `d_tt=0`.
For either slip s, differentiate the ledger in the form
`α³(1−Q)=|s|²−|d|²+|r|²`. At release it requires

    |r_t|² = d·(d_tt−s_tt)
           = 0                         for s=E=d,
           = −4|w|²|d|²/α³             for s=e.

The lower pair fails pointwise wherever both factors are nonzero.
For the upper pair `r_t` must vanish throughout the patch, whereas
`C r_t=w` there. No curl-free addition can fix this. A constant
interior d (cut off via `C[ζ(d_const×x)/2]`) has `w=0` there
and permits `r_t=0` locally. These are necessary tests for smooth
spatial lifts, without assuming that every lift is a Clebsch field.

### Independent sign and work checks

Smear Q against scalar u and `B=b+κ C(πg)` against vector v.
With `{q,π}=1` and the d,b block `−C`, their bracket is
`(κ−1)∫u g·C v`. Thus **κ=+1**. The B,B bracket vanishes by
symmetry of `π F_dd` between the two test curls; the remaining
basic brackets are unchanged. Both divergences are preserved.

Moving C onto M in the variation gives `q_t=AP+g·C M` and
`e=E+gR+π F_dd C M`. Since `π_t=−R`, `d_t=−C M`, this is
`E−∂t(πg)`, so `b_t=C e` yields `B_t=C E`. The curl work is
`M·C E−E·C M=div(E×M)`. Scalar integration by parts contributes
`div(Q_t L grad Q)` and leaves `Q_t R + AP P_t=0` in the total
balance. Thus both flux signs in the reviewed continuity law hold.

### Support in the original fields

In the constrained reduction set `G=grad Q`. For differences
`(z,p,h,j,k)=δ(Q,P,G,D,B)` between smooth solutions, freeze
coefficients at the first solution. Twice the difference energy is

    2W = z² + A p² + L|h|² + a|j|² + m|k|².

Here `G_t=A grad P+A′P G`; coefficient gradients in the curls
likewise use G. Differences of coefficients multiplying derivatives
of the second solution are bounded lower-order terms on a regular
compact patch. The principal outward flux in direction n is
`−AL p h·n − am (j×k)·n`, of magnitude at most `Q W` by
weighted squares. The longitudinal scalar and transverse curl
blocks attain speeds `±Q`. For `0<Q≤1` the boundary contribution
on a ball shrinking at unit speed is nonpositive. The remaining
energy growth is bounded by a constant times the integral of W,
so zero initial difference stays zero inside.

Equality on an open original patch includes all derivatives needed
for G and B. The inverse subtracts F and `C(Pg)` locally; comparison
with cold rest therefore bounds compact perturbation support in
the original variables too. This gives neither a support theorem
for a separately reconstructed curl potential nor control past a
domain exit. The cone uses the bath time and spatial projector of
[the joint-boost convention](AST-CONES.md).

### Other controls

* At the [center](AMT-OPTICAL-CENTER.md), `d=d_t=0` kills `F_tt`,
  while `ΔF=2ε² tr(SᵀS)/α³`. Hence `q_tt=Δq+ΔF` at release.
  The new slip correction above also vanishes there.
* Constant d with `a≡1`, `Q=1`, `P=B=0` has zero reaction and
  speed one, strictly above q for nonzero d. Taking Q as the
  measured scale instead fails the nonzero-slip ledger already
  on this slice.
* On the [traveling lift](AMT-OPTICAL-TRAVEL.md), subtracting F
  leaves only `f²/α³` in the leading Q depression. Since
  `(am)′(1)=2`, the reaction requires `V″(1) f²=α³ f′²`.
  For `f=1+z` at phases zero and one this demands both
  `V″(1)=α³` and `4V″(1)=α³`, independently of travel sign.
  This last test fixes the leading lift; the compact test above
  does not fix its rate.
