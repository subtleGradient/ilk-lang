# Can critical density gradients replace the CT5 slope budget?

## Analytic freeze · after `9c82886`

OURS. Keep [CT5](AST-CUBIC-SPIKES.md), both masses, fixed finite
positive proper R1 time, [bounded C3](AST-CUBIC.md), smooth isolated
compatible solutions in the flat bath frame on R³, fixed binding q
and sublight pattern velocity. Replace both slope conditions by

    sup_t (‖(δ,v,Z,χ)‖∞ + ‖∇δ‖₃ + ‖∇Z‖₃) ≤ ε,    χ≥0.

Use only scalar energy. Predict that the compensated force survives
by moving a derivative but the instantaneous impulse and torque
estimates fail even near the moving set. Test compatible concentrating
data, uniformity on actual smooth intervals, and what remains of
orbital control on finite versus arbitrary durations. Distinguish
failure of a proof from dynamical instability. No campaigns or
[physical admission](../../.tasks/task-shatter-relativity.md).

## Result after `0f843d8`

**Mechanical dissipation survives. Uniform orbital control from these
norms alone remains open.** There is an energy-only orbital estimate
with growth at most `exp(C ε⁴ T)`, improved below to an amplitude
integral. The CT5 instantaneous exchange bounds are false. This last
statement concerns actual smooth Cauchy data, but the counterexamples
do not show cumulative drift comparable to the initial orbital error.

### 1. The material force only needs a negative norm

Use [LOSS notation and compensators](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient),
with C3's bounded coefficients. Write `D=D_m`, `A=H_U`,
`f=−A·∇U`, `a_* = ‖δ‖∞`. On the CT5 small L² bootstrap,
`‖δ²‖₂≲εd`: split `δ=l+h` at unit frequency and use
`‖l‖₆+‖h‖₂≲d`, `‖l‖₃+‖h‖∞≲ε`. For each `(p,u)=(3,φ),(4,ψ)`
the exact force contribution is

    −∇(δᵖ sin u/p) + sin u δ^(p−1) ∇δ.

The potential has L² norm `≲ε²d`, the second term L^{6/5} norm
`≲ε²d` by `1/2+1/3=5/6`. Thus `‖f‖_{Ḣ⁻¹}≲ε²d` by dual Sobolev.
Both tests `K a,K₀*Z` have gradient L² norm `≲d`. This is enough
for the two signed pairings, and for the low-band restart which
uses `‖|D_x|⁻¹ f‖₂`. With [CT5's memory integration by parts](AST-CUBIC-SPIKES.md#1-move-the-velocity-derivative)
and unchanged retained heat,

    ∫₀ᵀ d² dt ≤ C [D(0)+D(T)].

In fact **this line alone needs only bounded total excess energy**.
For a fixed energy bound the material L² norms and `‖χ‖₁` are
bounded by coercivity. In the L² flux estimates each low factor
in L⁶ still pairs with a small L³ factor by interpolation
(`O(ε^{1/3})` or better); a high factor in L² pairs with a small
amplitude. This also proves the `b≍d` comparison by absorption,
starting with b on the density/velocity side. Here
`‖δ²‖₂≲ε^{1/3}d`, still sufficient. No L^{3/2} flux estimate is
needed. Thus on a global such interval `∫d²<∞` independently of
orbital control. [CT5's low restart](AST-CUBIC-SPIKES.md#4-what-happens-at-the-counterexample-focus)
and [CT3's excursion argument](AST-CUBIC-TRACK.md#3-if-the-regular-interval-lasts-forever)
give `‖X‖₂→0` and a scalar energy limit: the low forced tail costs
the tail of `∫d²`, high squared norm is integrable, and the mechanical
energy excluding heat has bounded derivative by `‖A‖₂‖U_t‖₂+∫R_loss`.
This does not give an integrable rate of exchange.

### 2. Concentration distinguishes the three estimates

Take a smooth compact vector W equal to y on the unit ball, with
`y=(x−x₀)/r`, and labels `x+κr W(y)` for fixed sufficiently small
positive κ. Start at rest with relaxed metric `γ=C` and no heat.
Then `δ=Dκ(y)=det(I+κ∇W)−1`, `Z=j=0`, `‖∇δ‖₃≲κ`,
`D(0)≍d(0)²≍κ²r³` (the fixed low band has negligible mass).
The inner ball has constant positive compression. Add smooth scalar
bumps to an exact moving datum, keeping its time derivative. One
may translate the datum far enough for its values and first spatial
derivatives on the entire perturbation to be `O(r¹⁰)` by smooth decay.
All examples below tend to the orbit in energy space, hence `B₀→0`
in [CT2 notation](AST-CUBIC-TRAVEL.md#ct2-result--yes-for-orbital-control-not-a-bound-on-absolute-work).

* **Impulse.** Add `φ_b=b F(y)` with F smooth compact and
  `∫Dκ³ ∂₁F ≠ 0` (take `F=∂₁(Dκ³)`). Fix b sufficiently small
  so inserting `cos(bF)` preserves nonvanishing. Then
  `|P₁′(0)|≍r²`, whereas the squared scalar perturbation norm is
  `O(r)`. The signed integral itself is too large relative to d².
* **Charge.** Instead add `ψ_b=r^(−1/4) F(y)` with F nonnegative,
  nonzero and supported strictly inside the inner ball. Now
  `Q′=∫(ψ cos φ δ³/3−φ cos ψ δ⁴/4)` is of order `r^(11/4)`,
  with squared gradient error `O(r^(1/2))` and sextic integral
  `O(r^(3/2))`. Rotation of the two-component field is unbounded
  even though each sine is bounded.
* **Strong force norm.** Add `φ_b=b F(y) sin((x₁−x₀₁)/r^(5/4))`
  with F supported inside and one on a smaller ball, b fixed small.
  The squared gradient error is `O(r^(1/2))`. On that smaller ball
  `cos φ` stays positive and the oscillatory derivative has size
  comparable to `r^(−5/4)` on a fixed volume fraction. Thus
  `‖f‖_{6/5}≳r^(5/4)` versus `d≍r^(3/2)`. This does not contradict
  the negative norm bound; the fast signs matter.

Each datum is compatible and strictly inside the assumed tube for
κ small. For each fixed r the [local Cauchy reduction](AST-CUBIC-REGULARITY.md#2-realize-it-in-the-exact-equations)
applies: the acoustic and transport inversion margins depend on
small material amplitudes and bounded sine coefficients, not a
uniform bound on scalar derivatives. Higher norms are finite but
may grow with `1/r`. Continuity gives a positive smooth interval
retaining the tube and the strict bad ratios, so even prefix bounds
by a fixed multiple of `∫d²` fail. There is no uniform lifetime in
this argument. In particular one cannot multiply these rates by
a fixed lab time. In the first example even a duration r at the
initial rate would cost only order `r³` against a scalar gradient
cost of order r.

### 3. A quantitative finite-duration repair without extra derivatives

Here is a way to avoid assuming a quadratic distance bound to the
minimizing set. On each slice let

    G = J_V − I(q) + C₀ |Q−q| ≥ 0

for Q near q and `C₀` sufficiently large. Then U splits as W plus
an error of H¹ norm `≲√G`, with `‖W‖_{W^{1,∞}}≲1`. W here is a
comparison function, unrelated to the label bump. No time derivative
of this choice is used.

Indeed take z to be the demodulated profile g in the
[lab square completion](AST-CUBIC-TRAVEL.md#3-the-right-moving-variational-problem-on-a-lab-slice).
With potential coefficients M, g₄, λ of [Q1](AST-CHARGE.md) define

    L(z)=∫ (|∇z|²/2 + V_pot(|z|)) + q²/(2‖z‖₂²).

Then `0≤L(z)−I(q)≤G` by replacing Q by q in that identity.
The H¹ norm is bounded and `N=‖z‖₂²` bounded away from zero.
On a uniform H¹ neighborhood the second derivative is bounded as
a bilinear form by Sobolev through degree six. Taylor descent along
any real unit direction with step `√G` and either sign gives
`‖L′(z)‖_{H⁻¹}≲√G` for small G (at zero use minimality).

Solve the auxiliary elliptic equation

    (1−Δ)w + λ|w|⁴w = (1−M²+q²/N²)z + g₄ |z|²z = S.

Strict convex minimization gives a unique H¹ solution. Subtraction
and monotonicity give `‖z−w‖_{H¹}≤‖L′(z)‖_{H⁻¹}`. Moreover S is
bounded in L²; testing by w and by negative second differences
gives a uniform H² bound (the nonlinear difference pairing is
nonnegative, and the second difference in L² is bounded by the
gradient of the first difference). Thus w is bounded. For the
gradient bound, **replace z by w on the right** to define S₁
with the same constant coefficient. Then `‖S−S₁‖₂≲√G` by H¹
embedding, and `‖S₁‖₆≲1`. Set

    w₁=(1−Δ)⁻¹(S₁−λ|w|⁴w).

Thus `‖w₁−w‖_{H²}≲√G` and `‖w₁‖_{W^{2,6}}≲1`. Undo the bounded
frequency modulation and fixed spatial rescaling on w₁ to get W.
This elliptic comparison is solely a slice inequality.

Return to the small bootstrap. In P′ and Q′ all powers involving
l cost `Cεd²` by CT2's mixed product bounds. For pure high powers
keep the actual bounded cosines; pair W or its gradient in L∞
with `‖hᵖ‖₁≲a_* d²`, and the error or its gradient in L² with
`‖hᵖ‖₂≲a_*² d`. Hence

    |P′|+|Q′| ≤ Cε d² + C a_*² d √G
               ≤ (Cε+η)d² + Cη⁻¹ a_*⁴ G.

By total energy conservation and `E=J_V/Γ+V·P`,
`D+G≲B₀+∫(|P′|+|Q′|)` on each prefix. Apply §1, take η then ε
small enough to absorb the d² cost, and use Gronwall:

    D(T)+G(T)+∫₀ᵀ(d²+|P′|+|Q′|) dt
        ≤ C B₀ exp(C∫₀ᵀ ‖δ‖∞⁴ dt) ≤ C B₀ exp(C ε⁴ T).

As in CT5 require this upper bound sufficiently small to close
the bootstrap by continuity. This yields orbital compactness and
[tracking](AST-CUBIC-TRACK.md) for fixed durations, or uniformly
for families with bounded amplitude integral. In particular a
diverging spatial slope budget on a fixed time interval need not
enter the estimate.

### 4. Remaining PDE question

Critical scaling makes `‖∇Dκ(·/r)‖₃` independent of r. A sequence
of shrinking bumps can have summable squared L² costs over unit
intervals and a nonsummable fourth-power amplitude cost. This is
only a norm obstruction: such a prescription is not a solution.
Neither §1 nor the short-lived examples control repeated overlap
of scalar gradients with moving concentrations. A uniform extension
would need another argument, for example a spacetime estimate on
that overlap or signed cancellation in the moving variational balance.
No shock, instability, global continuation or formation follows here.
