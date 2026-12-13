# Does CP2 buy persistence after mechanical release?

## Analytic freeze

Audit [CP2](AST-CUBIC-RELEASE.md) at `e060e07`, blob
`3624af9cc15bc9b7a4f0cd49eb6ae843176e8d3b`, conditional on the
[CP1 signed preparation](AST-CUBIC-PREP-REVIEW.md). Fix its finite
scales, bounded C3, either material mass, and lab slicing. OURS under
the [source distinctions](RELATIVITY.md); mathematical review only.

Reject if the doublet admits an unexcluded critical concentration,
if continuation needs data beyond the first singular slice, if a
transport collision loses derivatives or requires a positive rate
floor, or if thermal or taper work can exhaust the strict gap for
every positive rate. Test which constants survive changing horizon.
Require the exact order of quantifiers for local energy, and challenge
any inference about one track, one fixed law, or gross actuator cost.

## Verdict after `7405a3a`

**Pass for signed net work and slice-wise nonvanishing on each
prescribed finite interval.** Gross positive work can exceed the
threshold even in the reversible limit. The critical continuation
belongs to the decoupled reference; the coupled estimate spends a
horizon-dependent smallness allowance.

### Critical tip: two possible gaps

First, the scaling current must control the *whole* potential on the
base. With `z=|u|²`, `V≥z/4+2z³/3` by completing a square. Denote
the energy flux on the last mantle by F(R); positivity and monotonicity
give `F(R)→0` even if the ball energy has a nonzero limit. For the
trace b in [CP2 §2](AST-CUBIC-RELEASE.md#2-why-the-reference-lasts-for-arbitrary-fixed-h)
the annulus mean and radial Cauchy inequality give

    R ‖b(R)‖²_{L²(S²)} ≤ C(F(R)^(1/3)+F(R)).

Indeed choose ρ in the outer half with `ρ³∫|b(ρ)|⁶≤CF`; the
squared L² difference to R costs at most `CF/R`. The mixed mantle
term costs `CR F^(2/3)`. Direct differentiation gives divergence
`z−8z³/3` (quartic cancels) and **outward** mantle density
`−r|b_r|²−b·b_r`. The tip slice at radius h costs `O(h)` since
`‖u‖₂` there is `O(h)` by Hölder. Thus with all integrals over the
corresponding cone or base,

    R ∫base V − (1/2)∫sphere |u|²
      ≤ −∫base D ≤ ∫cone z + o(R) ≤ O(R³) + o(R).

The left inequality uses integration by parts after the square,
including the surface term. This proves small `L∞L⁶` on the final
cone, without assuming small kinetic energy or a scalar maximum
principle.

Second, extending a source by zero is safe for the undifferentiated
Strichartz estimate, **not** for differentiating across the mantle.
On truncated cones the `(4,12)` norm Y obeys
`Y≤A+C sup‖u‖₆ Y⁴` with fixed `A≥1` from energy and the lower powers.
Choose R to make the nonlinear term at `2A` less than A. Continuity
from the base and monotone convergence give finite Y up to the tip;
`‖u‖_{L⁵L¹⁰}⁵≤sup‖u‖₆ Y⁴`. Both this norm and the `L¹L²` source
tail therefore become small. Subtract the retarded tail to get small
free norm on that cone. **Fix the late base slice now.** Its full
free evolution has finite `L⁵L¹⁰`; dominated convergence permits a
small positive tip advance with that same base time and larger ball.

Use the [critical contraction](AST-CHARGE-REVIEW.md#L137) with full
slice data and the nonlinear source restricted to the enlarged cone.
Keep global energy norms for the iterates, small critical norm only
inside; lower powers cost the interval length. Domain of dependence
and local uniqueness identify the old solution on the overlap.
For smoothness, apply the cone estimate to the differentiated
**interior equation** with differentiated smooth base data, restricting
its source afterwards. Equivalently use smooth whole-space Picard
iterates with unrestricted polynomial sources on the short slab,
estimating each derivative only inside the cone by finite propagation.
The top quintic term costs `C‖u‖_{L⁵L¹⁰}⁴` times the top derivative
norm; lower products use five critical norms, or three `L∞L⁶` norms
and slab length. A finite high order suffices for classical restart,
then smooth persistence. The advanced cone contains an open patch
across the old slice. Compact support gives a finite subcover, with
agreement by uniqueness on overlapping backward domains. No uniform
tip advance over all times is needed.

### Contact and rate uniformity

The [label reduction](AST-CHARGE-MECH-EXIT.md#L158) must handle the
collision of transport with transverse **constraint** modes. In a unit
direction n write the principal matrix as `[A B; 0 cI]`, `c=v·n`,
after eliminating memory time derivatives. B enters momentum only.
Do not invert `A−cI` on the full elastic space. Solve
`(A−cI)K=−B` columnwise with `δP=b⊗n`, `δw=−cb`. Compatibility
then holds identically and the remaining matrix at rest is

    α I + (1+α/3) n⊗n.

Its inverse costs at most `1/α`, independent of ν, direction and
reference field. The same construction nearby has a uniform bound
by compactness, including angular derivatives. The triangular change
subtracting K times the transported variables has bounded inverse.
Pull back the positive elastic Hessian symmetrizer (with the spatial
minor correction) and transport identity; append the separate wave
block. No division by c, transverse splitting or relaxation rate.
The [bounded interaction](AST-CUBIC.md) vanishes through second
density order at rest; field gradients are lower order here.

For fixed H the smooth reference on the taper plus H has finite high
norms. In a small fixed first-order `H^r` tube, integer `r≥6`, the
equations bound coefficient time derivatives in sup norm uniformly
for `0≤ν≤1`. The [smooth symmetrizer estimate](AST-CUBIC-REGULARITY.md#L105)
on the difference gives `dX/dt≤C_H(X+ν)` for an equivalent norm X:
the extra principal difference multiplies a known reference derivative,
and the tapered holding input has spatial norm `O(ν)`. With
`X_initial=O(ν)` this closes the tube for sufficiently small ν.
The principal gap alone gives no uniform bound on `C_H` or on the
accumulated Gronwall factor. In particular, convergence on every
compact time interval as ν tends to zero does not exchange the limits.

### Heat is first order; recovery of work matters

Use the [bath and label subtraction](AST-CUBIC-LOSS.md#L87).
Near rest the cold terms start with `δ²/2+(m+1)|v|²/2+α|Z|²/4`
for logarithmic shape Z. The interaction and boosted pressure cost
`O(|δ|³+δ²|v|²)` uniformly for sine; heat contributes `sχΓ²≥0`.
Thus local coercivity suffices on the comparison tube and small CP1
motion. No global positivity away from it is required.

In fact the net bill has a positive linear correction. With C the
prescribed shape input during motion, [R1](SC1-RELAX.md#2-state-and-algebraic-rates)
and `∂μ(sχu^μ)=production` give at identity

    ∫χ dx = ν A + O(ν²),
    A = ∫motion (α s²/2) tr[(dev C)²] dx dt > 0.

Here `γ=I+O(ν)` at fixed scales; the uniaxial interior strain is
nonisotropic on an open set. No extra Lorentz factor belongs in this
spacetime integral. Residual shape energy is quadratic. During the
fixed taper both spatial force and velocity are `O(ν)`, so integrated
power is `O(ν²)`. Consequently `B=E_ref+ν A+O(ν²)` independently
of observation length. Adding heat again to B would double count it.
On the taper and free interval the charge source is cubic or higher
in δ, hence `|Q−Q_ref|=O_H(ν³)` by `‖u‖₂‖δ‖₂‖δ‖∞²` and bounded
cosines. Neither estimate makes the heat negligible at a given τ.

For a contrary gross-work test take a time with CP1 bump b positive.
The interior mean square of `δ=ε b cos(kx₁)+O(ε²)` bounds the
instantaneous excess below by `c ε² L³` for large boxes. Starting
from rest, even the time integral of the positive part of **spatially
integrated** power must reach that value. Yet the scalar source has
`L¹L²` norm `O(ε³ L^(3/2))` on the fixed drive, so the energy identity
and quadratic gap give `|Q_ref|≤C ε⁶ L³`. For sufficiently small ε
and then sufficiently small ν, gross input exceeds release charge.
The signed inequality relies on taking back mechanical work.

### Exactly what cannot disperse?

For the fixed preparation there is `η>0` such that

    ∀ finite H  ∃ ν₀(H)>0  ∀ 0<ν<ν₀(H)  ∀ t∈[0,H]
        ∃ j∈ℤ³ : ∫_{j+[0,1]³} e_scalar(t) ≥ η.

Indeed `Q−B≥Δ/2` forces `∫|u|⁴≥2Δ` by completing the phase
square. On disjoint unit cubes sum `‖u‖₂ ‖u‖₆³`, using local
inhomogeneous Sobolev and `ℓ²⊂ℓ³` on the H¹ norms. Quadratic
coercivity then permits `η=cΔ²/(2E_ref)³`. This rules out uniform
local vanishing along the tested family. It does not locate the same
energy from one slice to the next, force a charge sign in the selected
cube, or exclude most energy radiating. No single positive ν or
timelike track has been obtained for all horizons.
