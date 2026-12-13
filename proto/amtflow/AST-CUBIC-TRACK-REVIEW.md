# Independent audit of moving cubic cycles

**Analytic freeze · 2026-12-12.** Worktree blobs, in order:
[TRAVEL](AST-CUBIC-TRAVEL.md) `cbd7f09afb8e3b65f1b6cb1c97f072ee587ab59c`,
[TRACK](AST-CUBIC-TRACK.md) `5e3f2307de7d21eda07c4598d78403e1a9b1880b`,
[LOSS](AST-CUBIC-LOSS.md) `4ee51931c5376390b795073ab0a2fdb73c246504`.
Test CT1–3 and the underlying estimates on R³, both R1 masses, fixed
positive proper relaxation time, flat bath frame, strict Q1 potential,
fixed binding q and sublight drift. Try to break the nonlinear stress,
memory and momentum identities, compactness under modulation, frequency
and endpoint estimates, first-moment-free center and infinite-time
restart. Require exact repairs for gaps; distinguish smooth interval
hypotheses from conclusions. OURS, analytic only; no simulation or
[physical admission](../../.tasks/task-shatter-relativity.md).

**Verdict after freeze `fd5f4f2`.** CT1–3 survive conditionally.
**LOSS §Statement, last inequality, fails as a uniform rate** even
for smooth short solutions. The unweighted cubic is still integrable
under its extra hypotheses. Neither travel nor tracking uses that rate.

## A compression counterexample and replacement bound

Fix ε small and a still smaller constant κ positive. Take any smooth
compact vector field W equal to x on the unit ball. For `r↓0` set
initial labels `x+κr² W(x/r)`, velocity and heat zero, `γ=C` (relaxed),
and scalar data exactly a smooth standing minimizer at q. This is a
compatible orientation-preserving perturbation, with `Z=j=0` initially.
On the ball of radius r, `δ=(1+κr)³−1`; outside a fixed multiple of
that ball the material is at rest. Consequently

    B₀ ≍ κ² r⁵,       ‖X(0)‖_p ≍ κ r^(1+3/p).

Here is why the pulse lasts long enough **in the PDE**. Use coordinates
`(t,x)=r(σ,y)` and first-order unknowns (label derivatives, memory,
heat, field and original field derivatives). Subtract the exact
undisturbed standing solution and divide the difference by κr.
On any fixed enlarged y-ball the background and all its scaled
derivatives are uniformly bounded. Initial normalized differences
are uniformly smooth with fixed compact support. In this system
principal matrices are evaluated at background plus κr times the
unknown; algebraic sources acquire r and coefficient differences
against background derivatives have a smooth divided difference.
There is no inverse-r growth.

For the uniform local Cauchy estimate use the
[label symmetrization](AST-CHARGE-MECH-EXIT.md#L158): here the rest
trace stiffness is **1** since `H_ss(1,U)=0`. After the constant
minor adjustment the spatial quadratic is
`α|D|²/2+(1+α/3)(tr D)²/2`, time Hessian `wI` for the Lagrangian.
The transport columns from memory and heat are removed by solving
the acoustic matrix at transport speed (rest eigenvalues α and
`1+4α/3`, uniformly invertible nearby); field derivatives are state,
not principal couplings. Thus the smooth directional symmetrizer
and finite propagation bounds are uniform. The usual local smooth
hyperbolic estimate (e.g. scaled H⁵ for differences) gives common
positive σ-time and bounded first derivatives of the normalized
differences. One may localize to the enlarged ball by finite speed,
using the exact background elsewhere. Heat stays nonnegative by R1.
Thus material gradients are `O(κ)` in original coordinates, supported
in volume `O(r³)`; all extra gradient and product hypotheses hold.
Alternatively the constant compressed interior follows its homogeneous
ODE until the first incoming front: no spatial force, no shear rate,
constant density. In particular `δ≳κr` on `|x|<r/2`, `0<t<cr` with
c independent of r.

Hence the left side is at least `const κ r^(7/3)`, while the claimed
right side is `O_p(κ r^(5/2))` for all stated p. The mistake is taking
a cube root of `Cε∫d²` as though it gave `O(√B₀)`.

**Repair:** retain the low-frequency proof and replace `√B₀` in the
final unweighted estimate by `B₀^(2/5)` for `B₀≤1`. Indeed for the
smooth high part of a, `‖a_hi‖₂≲d`, `‖∇a_hi‖∞≲ε`, so the Lipschitz
ball bound gives `‖a_hi‖∞≲ε^(3/5)B₀^(1/5)` using `sup d≲√B₀`.
The same bounds hold for `δ−a=−s(Γ−1)` by the quadratic estimates.
Integrating sup norm times squared L² costs `O(ε^(3/5) B₀^(6/5))`.
For low a the slow cluster has heat decay and Z input gains one
frequency by projection off the zero-frequency slow space. The
Fourier Hölder exponent `3(1/p−1/3)/2` exceeds `1/3` precisely for
`p<9/5`; differentiated `L^{3/2}` flux, Z remainder and `L¹` force
give time kernels bounded by `C/(1+t)` including the fast part.
Young with `1/2+5/6=1+1/3` gives `O(√B₀)` for forced low a.
No sharp replacement exponent claimed.

## Nonlinear and frequency checks used by CT2

With material velocity v put `D=(I−vvᵀ)^(-1/2)`,
`A=Γ^(−2/3)D²`. Since the rest label matrix is `P D⁻¹`, rest shape
is `B=Γ^(−2/3)D L D`. Direct differentiation of the inverse metric
in [R1](SC1-RELAX.md) gives the exact memory contribution to
`(∂t+v·∇)L`:

    −[L A L − tr(A L)L/3]/(Γτ).

The remaining terms are stretching and `−2L div v/3` as in LOSS.
Thus the deviatoric relaxation error is quadratic in Z,v; dissipation
uses `|dev B|²`, controlling Z² up to `O(|v|⁴)`. No lab acceleration
term belongs in L. For rest energy e and stress S including interaction,

    T_m^00 = Γ²(e+vᵀSv),       j = Γ² e v + Γ D S v.

The added terms are H and `(sH_s−H)I` respectively in e,S. Thus
`j−wnv` has no linear part; heat left after subtracting `nχ` from
relative energy is `nχ(Γ−1)`. These give both mechanical coercivity
and TRACK's flux bound. From `P_i=−∫U_t·∂iU` the sign is
`P_i′=+∫H_U·∂iU`, opposite material force, while `E′=−∫H_U·U_t`.
The excess flux integral need not itself be conserved.

* For high h of δ, `‖h‖∞≲ε^(3/5)d^(2/5)` after equivalence of b,d
  (use b first). Thus `‖h‖₉³≲ε^(7/5)d^(8/5)` and the high torque
  costs `O(ε^(4/5)d^(11/5))`. Both meet LOSS since `d≲ε`.
  The low torque uses two L⁶ factors and one small L³ against U in
  L³. For unbounded pressure `Uδ²`, pair L⁶ with L³ or L²;
  `‖h‖₆²≲ε^(4/5)d^(6/5)` and `‖h‖₄²≲εd`. This also closes the
  b,d comparison using `a−δ=O(v²)` and `j−wv` before absorption.
* Transport `v·∇Z` uses low L⁶ times L³ and high L² times L∞.
  In the two compensators, `∇K` costs at most Λ, `K` maps to L⁶
  at cost Λ, and the shear symbol squared is
  `|k|²|j|²/2+|k·j|²/6`. Hence a multiple greater than one of C₂
  dominates the positive longitudinal continuity term; absorb mixed
  terms into small Λ squares plus Z². Integrated Z² costs retained
  heat and `O(ε²∫d²)`. No derivative of χ or scalar coefficient
  is needed. This yields the two-endpoint bound, independent of the
  disputed unweighted estimate.
* CT1's symmetric mollification balances at `R³=d/ε`, giving
  `‖h‖∞²≲εd`. CT2 instead pairs `lh²` in L² at cost
  `‖l‖∞‖h‖∞‖h‖₂≲εd²`; `l²h,l³` cost `O(d³)`. Extra factors are
  bounded. For pure high powers integration by parts differentiates
  `hᵖ/p` against **bounded sine**, costing `Cε^(p−2)d²`, with
  vanishing cutoff error by L¹ of `hᵖ`. This is an impulse estimate;
  the same operation cannot bound absolute work.

## Lab minimizers and the track

Expanding the two TRAVEL squares adds `ω²N/2−ωQ` to the unmodulated
energy, exactly canceled by `Q²/(2N)`. The longitudinal phase term
in Q is essential. `N≥Q²/(2J_v)` by Cauchy on `(b,∂y f)` with
unit coefficient vector. Replacing Q by q in the reduced cost is
therefore uniformly Lipschitz near q at bounded energy. Conservation
of `E+M` and the impulse and torque bounds then absorb the terminal
material error for fixed drift; no absolute work estimate enters.

The [rest compactness proof](AST-CHARGE-REVIEW.md) applies: strict
binding prevents vanishing via the quartic term; dilation lowers
cost per charge strictly at binding, excluding a positive mass split
by assigning charge proportionally to mass. Once the remainder has
zero limiting mass, positivity and minimality exclude gradient and
critical bubbles. The residual velocity square tends to zero.
After translation, inverse modulation introduces only a constant
unit phase (extract a subsequence); strong H¹ continuity follows by
density, not a first moment. A check avoiding radiality entirely:
for any exact minimizing datum, hold it fixed and vary drift W.
`Γ_W(E−W·P)≥I(q)` touches at V, so differentiation gives `P=VE`,
then `E=Γ_V I(q)` for **every** minimizer.

Compactness modulo translation gives uniform L¹ tightness modulo
centers by strong energy continuity through degree six. For TRACK's
subtracted convex functional the radial derivative at distance 2R
is at least `RB(1−7θ)` (B now total excess energy). The minimizer
is unique by strict interior convexity. At fixed x, differentiating
the gradient gives `−∫D²Φ(x−z)J(z) dz` since the z derivative has
negative sign. Cutoff errors are bounded by constant times R times
total flux norm divided by cutoff radius. Thus the gradient is
uniformly Lipschitz in time. Near each root the core lies within
3R, leaving R of Hessian margin; the same positivity persists locally
by continuity, giving a locally Lipschitz root. Inverting its Hessian
and subtracting V costs only the integrated flux mismatch and the
tail where `‖I−D²Φ‖≤1`. This verifies the stated speed and ball
fraction without differentiating any chosen translation.

Finally the [low-band restart](AST-CUBIC-SCATTER.md#why-the-mechanical-conclusion-is-global)
uses dual Sobolev for `|D|⁻¹f`, and N pairs only with Z or a derivative
of j. Forced squared norm is bounded by the integrable source tail;
fixed restart data decay by dominated convergence off the null set
`k=0`. High squared norm is time integrable. For `L=M−∫nχ`,
`|L′|≤‖H_U‖₂‖U_t‖₂+∫R_loss` is uniformly bounded by small-state
energy control. Repeated positive excursions would therefore force
infinite high-band integral. Uniform amplitude decay follows for
δ,v,Z by their spatial Lipschitz bounds, then for a,j algebraically
(no uniform gradient of j assumed). Heat need not decay. All this
requires the smooth compatible tube on every prefix with the same
small constants; neither small initial energy nor the center estimate
propagates that tube or establishes formation.
