# Which frame does the asymmetric tensor remember?

## Analytic freeze F1 · 2026-12-12

Pointwise inverse and local smooth extensions only. Use the full covariant
U, time-oriented Minkowski η and known positive α, c and t_p. Separate
[PP §3](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164)
from its [positive load ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
and any additional physical baseline velocity. No evolution or physical
admission. Predictions and rejection controls, before worked checks:

1. Recover q and the future time axis for `0<q<1`, then signed slip and
   spatial wedge. Require exact reassembly for `q=1/2`, boost `3/5`
   oblique to the skew axes. Reject raw lab slots, reversed wedge sign
   and a trace/determinant impostor.
2. At `q=1` reject a nonzero null skew field under the ledger. Exhibit
   distinct admissible frames for one nonzero pure spatial wedge; test
   longitudinal and transverse boosts, a fixed nonzero radius, and open
   unloaded data separately.
3. Predict no uniformly stable point inverse near unloading even on
   ledger states. Compare fixed and growing rapidity, exact and perturbed
   entries. Test whether a smooth nonzero wedge at zero load forces
   second derivatives of S to select a unique frame; require a concrete
   orthogonal lift and a flat countercontrol.
4. Identify what these tests decide for a material current, the load
   split and [same-U histories](AMT-STATE.md). Use exact identities and
   hand substitutions; no tolerances, fits or runs.

## Result · F1 (`b89d626`)

**Loaded U already contains the continuum time axis. At zero load a
nonzero wedge leaves one rapidity undetermined at a point, but fixes
the axis through the curvature of the surrounding load.** A whole open
unloaded patch is different: even the complete U field there need not
encode transport. These are algebraic and smooth-field results of the
stated reading, not source theorems about dynamics.

### Source and scope

Checked vendored Git blobs `03763aeb` (PP), `34f36f42` (Lean 6.1)
against the [recorded pin](AST-BOUNDARY-REVIEW.md#L23) for
[02617fb](https://github.com/lilalittle/asymmetric-tensor/tree/02617fb634d5f106eee3da2daedf8ab296c72378).
[PP 166–177](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L166)
uses `+α t_p ω` with spatial `ω=−Ω`. The comment immediately above
[Lean U_covariant](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L659)
says **plus** the Clebsch wedge; its executable definition **subtracts**
it, agreeing with [PP's matrix](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L198)
and [Lean 13](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L898).
Use the latter sign. Require spatial V and Ω relative to u, as in that
comoving substitution. Unrestricted spacetime gradient inputs to the
Lean function would allow the wedge to contaminate slip.

[PP 105–112](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L105)
uses Euclidean spatial derivatives for `v=L+V+R`, `L=dh`, `R=λ dβ`,
`Ω=dλ∧dβ`. For the covariant inverse take these as local rest-space
data and q as scalar; no global comoving slice assumed. Identifying v
in a specified external frame with the three-velocity of u is an
**additional bridge**, treated below. Joint changes of coordinates
transform every input. This follows the [observer distinction](AST-CONES.md#L131)
and provides no [relativistic admission](../../.tasks/task-shatter-relativity.md).

### 1 · Exact inverse and image test

Split by transpose, `S=(U+Uᵀ)/2`, `A=(U−Uᵀ)/2`. Raise with η only;
`u♭=ηu`, `η(u,u)=−1`. Write `q=α_s²`, `g=1/q−q`. Then

    S = η/q + g u♭⊗u♭,             M = η⁻¹ S
    M u = q u,                     M|u⊥ = I/q
    det M = q⁻²,                   tr M = q + 3/q.

Thus `q=1/√det M` (positive branch; only `|α_s|` absent a sign
convention). No absolute pressure, length or clock calibration follows.
Use neither det U nor ordinary eigenvectors of the covariant array.
For `0<q<1`, `P=(I/q−M)/g=−u⊗u♭`; apply P to any future timelike
vector and normalize to future unit length. Verify the **whole** S
identity, including rank and causal type. The recovered axis specifies
no spatial triad. At `q=1` require `S=η`: adding `k♭⊗k♭` for nonzero
null k preserves both scalar tests (the mixed increment squares to
zero) but fails this equality. `q=0` has no finite PP matrix.

With `(ι_u A)_ν=u^μ A_μν` and `H=I+u⊗u♭` on vectors,

    V = −(c/α) ι_u A,              Ω = −Hᵀ A H/(α t_p)
    A = (α/c) u♭∧V − α t_p Ω.

Here V is a covector. These identities follow by contraction and
restriction to `u⊥`; together they check all six skew components.
Only an oriented triad gives a signed axial triple. Ω is neither R
nor the vorticity of u. Unknown calibrations leave only the scaled
slots. For `e_i=A_0i`, `b=(A_23,A_31,A_12)` in the recovered rest
frame, set `E=|e|`, `B=|b|`. The remaining **necessary** ledger test is

    D = 1−q,      F = D−E²/α³
      F = (v₀²+|L|²)/c² + |R|²/(α c²) ≥ 0.

Under [Lean 6's orthogonality and nonzero gradient](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433),
the last term equals `(r/l_p)² B²/α³`, `r=λ/|dλ|`, `l_p=c t_p`.
[Lean 13a](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L911)
**assumes** the [expanded lock](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213).
For `B>0` one gets the sharp point bound `|r|≤l_p √(α³F)/B`;
equality requires no bulk load. Indeed choose orthogonal gradients of
the required wedge, adjust λ to set r and assign the residual to
`|L|²`. This is pointwise freedom, not a field existence proof.
For `B=0` the regular orthogonal rewrite forces R zero; outside that
chart use R directly. No universal bound on B follows from D alone.

**Oblique substitution.** In η coordinates `t=ct_lab`, use rest coframe
`T=γ dt−s dx`, `X=γ dx−s dt`, `Y=dy`, `Z=dz`, with
`(γ,s)=(5/4,3/4)`. Set `q=1/2` and

    A = −a(T∧X+T∧Y) − k(Y∧Z+Z∧X),    a=α^(3/2)/4, k>0.

Both axial directions are oblique to x. `F=3/8` permits `λ=0`,
`v₀=0`, `|L|²/c²=3/8`. Direct expansion gives
`(S_tt,S_tx,S_xx)=(11,−45,91)/32`, `S_yy=S_zz=2`.
The tx block determinant is `−1`, hence `det M=4`; the mixed block
maps `(5,3)` to `(5,3)/2`. Lab slots are
`e=(−a,−γa,−sk)`, `b=(−k,−γk,sa)`. On the dual rest basis,
`A(u,Y)=−γ²a+s²a=−a`, `A(u,Z)=−γsk+sγk=0`,
`A(Z,X)=s²k−γ²k=−k`; `A(X,Y)=0`, and tx and yz are invariant.
Thus raw lab slots fail and reversing Ω would give `+k` on YZ.

### 2 · Unloaded fibres, with and without a baseline velocity

Without the ledger, S at unity allows **every** future unit u:
the two projections simply repartition A. With positive loads,
`v₀=L=V=R=0`, so `ι_u A=0`. Exactly:

* `A=0`: the full future unit hyperboloid.
* `A≠0`: a solution iff `b²−e²>0` and `e·b=0` in any η-inertial
  frame. Necessity follows in the rest frame by invariance of the
  quadratic contraction and wedge square. Sufficiency: the lab velocity
  in c units must solve `w×b=e`, `w·e=0`, hence
  `w=b×e/b² + ξ b/|b|`, `ξ²<1−e²/b²`. One rapidity remains.
  Every such u yields the **same spacetime Ω** `−A/(α t_p)`.
  Nonzero null data, e.g. `e=(1,0,0), b=(0,1,0)`, require speed
  at least one. The [slot determinant benchmark](AST-TRACE.md#L78)
  does not admit those data as unloaded material.

For `A=−k dx∧dy`, both rest and `(5,0,0,3)/4` work; `(5,3,0,0)/4`
gives `A(u,∂y)=−3k/4`, forbidden. A fixed `|r|>0` rules out the
example, but `λ=0`, `dλ∧dβ≠0` realizes it at a point. On an open
unloaded patch R vanishes identically so Ω vanishes by PP 112 (also
by the smooth product argument below).

**η is not a velocity.** If a prescribed future unit n is supplied
and [PP 10.2's translation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1425)
is identified with drift of u against n, its nonnegative contribution
is `1−(u·n)⁻²`. If charged in F it requires `1−(u·n)⁻²≤F`
(equality for drift alone there). At unity this pins `u=n`; a wedge
must annihilate n. Likewise identifying the vanishing total v with
the n-frame velocity pins u. These are conditional identifications,
not consequences of η. A known n by itself changes no fibre.

### 3 · Exact conditioning and a smooth extension

In a lab η tetrad with `u=(cosh χ,sinh χ,0,0)`, the spatial S
eigenvalues are `1/q,1/q,1/q+g sinh²χ`. Thus the **middle** eigenvalue
gives `1/q` even at rest. For additive spatial spectral error ε its
error is at most ε by the symmetric min-max principle; reciprocal
error ≤ `q²ε/(1−qε)` for `qε<1`. This scale check avoids a boosted
determinant cancellation. It does not validate an off-image tensor.
For exact data `w_i=−S_0i/(S_00+1/q)`; the denominator is `g cosh²χ`.

* At fixed q, in the first state's rest basis, the second state's
  `|ΔS_0x|=g |sinh(2χ)|/2` and `ΔS_00=ΔS_xx=g sinh²χ`.
  With `A=0` and D supplied by `|L|²/c²`, the same finite relative
  rapidity costs arbitrarily little in **all** entries as `q→1`.
  This witnesses inverse sensitivity `1/g` near χ zero. It even
  works for fixed nonzero `A=−k dy∧dz` along x with `λ=0`.
  For growing χ the limit need not be η: choose `sinh²χ=1/g`;
  the increment over `η/q` tends to `(dt−dx)⊗(dt−dx)`, exactly
  the rejected null impostor. No finite limiting u exists.
* `S_tt+S_xx∓2S_tx=g exp(±2χ)`. For independent component errors
  bounded by δ, either sum can err by `4δ`; the small sum can lose
  its sign at `4δ≥g exp(−2|χ|)`. The tx determinant subtracts
  products of order `g² exp(4|χ|)/16` to obtain `−1` at large boost.
  These are algorithmic losses, not new exact degeneracies: with
  known g and axis, `χ=asinh(−2S_tx/g)/2` has absolute derivative
  `1/(g cosh 2χ)` in `S_tx`. Relative lab error still grows into
  absolute error on large entries. In the oblique check, independent
  δ errors in `A_ty,A_xy` can cause `(γ+|s|)δ` error in `A(u,Y)`
  even with exact u. Unresolved data require more precision or a
  different chart, never replacing small g by a floor.

**Curvature discriminator (ours).** Suppose the rest loads and u
extend smoothly with the same ledger. At `D=0` each squared channel
has zero first derivative. In baseline inertial coordinates for any
direction X,

    ∂X S = 0,    ∂X² S = (∂X² D)(η+2u♭⊗u♭),
    ∂X² D = tr(η⁻¹ ∂X² S)/2.

Thus **one** nonzero directional second derivative recovers `u♭⊗u♭`
by division, subtraction and halving. This holds also for varying u:
every derivative of u carries g or its first derivative. If Ω is
nonzero, R zero requires λ zero and both spatial gradients independent.
Choose X spatial unit along `dλ` at that event. Differentiating
`R=λ dβ` there gives

    ∂X² D ≥ 2|∂X R|²/(α c²)
           = 2|dλ|² |dβ|²/(α c²) ≥ 2|Ω|²/(α c²) > 0.

No derivative of a moving spatial basis survives in this term.
Consequently a smooth nonzero wedge on the unloaded locus **forces**
a recoverable second jet. For `λ=κx`, `β=y` in a constant rest
frame, other loads zero, `Ω=κ dx∧dy` and `D=κ²x²/(α c²)` locally.
Boost the chosen u along z while retaining these scalar profiles:
U and all first derivatives agree at x zero, but `∂x² S_tz` changes
from zero to `−(30/16)∂x²D` for the above longitudinal boost.
This saturates the bound and shows first jets are insufficient.
The argument uses access to spacetime derivatives or a sampled
direction of nonzero curvature, not a guarantee for every slice.
At an open unloaded patch all jets vanish for `U−η`; arbitrary
constant u choices remain under the unbridged algebraic reading.

### 4 · Decision for minimal state

* On the regular loaded image use **ten** generic numbers, e.g. three
  for u, q and six rest skew slots in a reproducible triad, subject to
  the ledger. Seven alone specify only a comoving matrix. Given full
  U there, storing another frame duplicates information. Given instead
  a required future timelike label current J aligned with u, reconstruct
  `u=J/√(−J²)` everywhere J exists and store no extra axis. Its proper
  density is not determined by the PP matrix.
* Across unloading ask what sets transport. A smooth loaded limit
  fixes u by continuity where it exists; the second-jet test supplies
  a local witness. On open `U=η` data, same proper density N and two
  constant axes give lab label flux `J^z=0` versus `3N/4` in the
  example. Both constant currents are divergence free. If this flux
  matters, require a bridge, independent current or transport history;
  if all observables ignore it, the ambiguity alone warrants no field.
  Even with the drift bridge a smooth signed onset `w=±ε` in x,
  `q=1−ε²`, `A=0`, gives `S_tx=∓ε³(2−ε²)/(1−ε²)²` while flux is
  linear at onset. No differentiable point decoder of that flux from
  U at rest can reproduce this response. An invertible loaded chart
  need not be a regular dynamical variable at launch.
* Frame recovery cannot undo [W3](AMT-STATE.md#L44): even with the
  frame fixed, equal Ω and split need not fix R or potential-built
  powers. Nor does it supply [thermal history](AMT-STATE.md#L24).
  The frame test, lift test and energy test constrain different missing
  observations. None proves a need to evolve all the potentials.
