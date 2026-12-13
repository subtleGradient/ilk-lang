# Q1 independent audit: what is bound at fixed charge?

**Analytic freeze · 2026-12-12.** Review [Q1](AST-CHARGE.md), blob
`f79fcb9b90eb54b67e44e12a9f793e844d83d4fb`, on flat Minkowski space,
three unbounded spatial dimensions, `c=1`, `M>0`, Q1's strict parameter
inequalities. Test the critical-power limit, stress and charge on tilted
slices, constrained rest tangent and free threshold. For the additional
minimum test allow arbitrary complex energy data on the invariant branch;
loss by dispersion, splitting or critical concentration would defeat
compactness. No campaign or [physical admission](../../.tasks/task-shatter-relativity.md).

**Verdict.** No contradiction found in Q1. Its binding witness implies
existence and orbital stability of a **set of scalar ground states** at
that charge. The two variational problems need not have been solved by
the same profile. Neither the witness individually nor the material
inherits this stability result.

## Independent checks

* Write `N=∫F²`. At `−∫W=1`, `1+aN/2 ≤ const √N A^(3/2)`.
  Thus `A` cannot vanish and bounded `A` bounds `N`. Radial decreasing
  functions have `F(r)² ≤ 3N/(4πr³)`, giving uniform fourth-power
  tail control; local Rellich suffices. The critical sixth power can
  only decrease in the weak limit, the right direction for this
  constraint. Shrinking by volume factor `1/(−∫W)` removes any slack.
  Differentiating the quotient gives the stated `A/6`; if the normalized
  optimizer is H, use `F(x)=H(x/√(A_H/6))`. The truncation test is
  admissible in H¹. Boundedness and elliptic estimates justify the
  exterior comparison and decay of derivatives.
* On the resulting solution `∫W=−A/6` by dilation; testing by F then
  gives `C=4B`, `D=3B−A`. In particular `E−ωQ=A/3`. Since
  `(∫F⁴)² ≤ N∫F⁶`, `A/B ≤ 3−16λa/g²`. The required strict inequality
  is `A/3 < (M−ω)ωN`, exactly Q1's test. At the witness the upper
  bound is `1/4`, below `3ω/(M+ω)` since `ω>M/11`. The quadratic
  radiation threshold is sharp by spreading a fixed L² packet with
  initial velocity `iM U`. It is not an inequality for interacting data.
* At unit density both field sources and their first density derivatives
  vanish. The material pressure, not its density derivative, is constant.
  For the [R1](SC1-RELAX.md) tangent put `K=1+φ`, `w=m+1`. With
  density increment q, velocity v and tensile deviator σ, the principal
  equations are `q_t=−div v`, `w v_t=−K∇q+div σ`,
  `σ_t=2α dev sym ∇v`. Thus in direction n the velocity stiffness is
  `αI+(K+α/3)n⊗n`. The positive symmetrizing energy is
  `(Kq²+w|v|²)/2+σ:σ/(4α)`; stationary components include memory
  and heat in rest variables (one can retain natural metric increments
  with algebraic rates and reconstruct elastic strain from σ).
  Compatible label data restrict this system. The scalar waves decouple
  at linear order. Variable K contributes lower-order terms, including
  `−q∇K`; the cone estimate on smooth bounded time slabs follows by
  integrating the energy outside the maximal cone and applying Grönwall.
  The witness satisfies `1/√8 < 1/2−4/411` even for the lighter bath.
  This is a tangent statement; [acoustic pumping](AST-CHARGE-SOUND.md)
  is compatible with it. Q1's arbitrary smooth branch solutions need
  not all have causal material tangents.
* After bath subtraction, rest `T⁰ⁱ=0` and
  `Tⁱʲ=F_i F_j−δij(|∇F|²/2+W)` integrate to zero spatial stress
  by radiality and dilation. All stress components and `j⁰=ωF²`,
  `jⁱ=0` are time independent. For any boost direction the lab volume
  element on a constant lab time slice is `d³x_rest/Γ`; transforming
  the field tensor and current therefore yields `Γ(E,vE)` and Q.
  Only the field is transformed: the material exchange is identically
  zero. Differentiating the phase along the center versus at a fixed
  point gives `ω/Γ` versus `Γω`. There is no rest orbital momentum
  density. Direct divergence gives `ψδ²/2−φδ³/3` with Q1's sign,
  so a conserved scalar charge cannot be assumed under compression.

## Stronger result on the invariant branch

Identify U with `u=φ+iψ`, velocity h, `Q=Im∫ūh`, `N(u)=∫|u|²`,
`A(u)=∫|∇u|²`. For fixed `q>0` minimize over `H¹×L²` at `Q=q`.
Orthogonal projection in the real velocity space gives exactly

    E(u,h) = J_q(u) + ‖h−iqu/N(u)‖₂²/2,
    J_q(u) = A(u)/2 + ∫V(|u|) + q²/(2N(u)),    I(q)=inf_{u≠0} J_q(u).

**Claim:** whenever `I(q)<Mq`, every minimizing sequence is strongly
compact up to translations and subsequences. Q1 supplies such a q.
So do all sufficiently large charges: take a smooth cutoff ball of
radius R, unit transition thickness and plateau `r²=3g/(4λ)`, choosing
R so `N=q/μ`, `μ²=M²−a_c`. Then `J_q=μq+O(q^(2/3))`. Here
`2V≥μ²|u|²` gives `μq≤I(q)`, while spreading gives `I(q)≤Mq`.

**Strict splitting inequality.** Bounded cost at fixed charge bounds
the H¹ norm and keeps N away from zero. If `I(p)<Mp`, gradient energy
along any minimizing sequence at p has positive liminf: otherwise
Sobolev and interpolation kill the quartic gain, leaving at least
`M²N/2+p²/(2N)≥Mp` in the limit. For `t>1`, setting
`u_t(x)=u(x/t^(1/3))` gives

    J_{tp}(u_t) = t J_p(u) − (t−t^(1/3)) A(u)/2.

Consequently `I(q)/q < I(p)/p` for every `0<p<q`: use dilation if
p binds and the free threshold otherwise. Adding the two comparisons
gives `I(q)<I(p)+I(q−p)`. Opposite signs cannot improve a split:
I is increasing by its formula and the extra nonzero charge costs
positive energy.

**Compactness.** For a minimizing sequence `u_k`, the quartic integral
stays bounded below by the strict gap. Some translated unit cube thus
retains positive L² mass: on each cube interpolate L² and L⁶ to bound
the fourth integral by `const ‖u‖₂ ‖u‖_{H¹}³`, then sum using the
global H¹ bound. Translate and extract a weak H¹ limit `u≠0`, with
local strong L² and almost everywhere convergence. Write `r_k=u_k−u`,
`N(u_k)→n`. Gradient and mass split by weak convergence, fourth and
sixth integrals by the Brezis–Lieb lemma. If `N(u)<n`, assign
`p=q N(u)/n`; then

    J_q(u_k) = J_p(u) + J_{q−p}(r_k) + o(1)

because the limiting charge-to-mass ratios coincide. This contradicts
strict splitting. Hence `N(r_k)→0` and the charge term converges.
The remaining cost `A(r_k)/2+∫V(|r_k|)` must tend to zero by minimality
and positivity, excluding even a critical bubble. This proves strong
H¹ convergence and the projection identity gives strong L² convergence
of velocities.

**What minimizes.** Taking modulus and decreasing rearrangement
produces a real radial minimizer F. Variation gives Q1's elliptic
equation at `ω=q/N(F)`. The same Pohozaev identities apply (truncate
above a large root first for boundedness, use cutoff dilation at
infinity); `C=4B` forces `a>0`, and `∫W<0` forces `a<a_c`.
Thus this too is an exact standing solution with the Q1 amplitude
bound. In fact for any minimizer the modulus minimizes, is smooth
and strictly positive by the same elliptic argument, and equality
in the gradient inequality forces constant spatial phase. No uniqueness
or selection of ω at prescribed q was used.

**Stability as a set.** Let S be all minimizing pairs at q including
translations and phases. Energy and charge are conserved for the scalar
flow `u_tt−Δu+M²u−g|u|²u+λ|u|⁴u=0`. Data with `E→I(q), Q→q`
have distance to S tending to zero: correct h by `i(q−Q)u/N`,
an `o(1)` change by coercivity and `|Q|≤√N ‖h‖₂`, then apply compactness.
Continuity of E and Q uniformly on bounded sets now precludes escape
from any prescribed energy-space neighborhood for data sufficiently
close to S, throughout their lifespan.

For clarity, extension in time here uses **local** critical wave theory,
not a continuation criterion based solely on bounded energy. Modulo
translations S is compact, so the free wave `L⁵_t L¹⁰_x` norm is
uniformly small on sufficiently short intervals for data in a small
tube about S (wave Strichartz, absolute continuity, finite cover and
translation invariance). In the Duhamel iteration with bounded
`C_t H¹ × C_t L²` data norm and small `L⁵_t L¹⁰_x` norm, the quintic
has `L¹_t L²_x` norm bounded by the fifth power of the latter; the
linear and cubic terms cost `O(T)` by H¹ embedding. The corresponding
difference estimates give contraction by the inhomogeneous wave estimate
for `T≤1`. Smooth approximation gives conservation in this solution
class. Thus a common positive restart time exists in that tube; the
no-escape argument inside it yields global forward and backward scalar
orbital stability.

This topology does **not** control pointwise φ: a smooth bump of fixed
height and shrinking radius can be arbitrarily small in H¹. Even an
exactly resting bath need not keep its material cone margin under such
scalar perturbations. The theorem concerns the reduced scalar flow
only, with no conclusion about formation, boosted stability, or the
coupled evolution.
