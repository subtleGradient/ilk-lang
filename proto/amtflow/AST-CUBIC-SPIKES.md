# Does a brief focusing event invalidate the moving-core estimate?

## Freeze CT5

Analytic only, [bounded sine law](AST-CUBIC.md). After the
[gradient counterexample](AST-CUBIC-REGULARITY.md), retest the
[conditional moving-set and tracking estimates](AST-CUBIC-TRACK.md).
Predict no need for uniform Lipschitz bounds on velocity or memory:
move a derivative in the compensated energy, retaining `∇Z` in L³.
For density allow an integrable excess over a small background
gradient, with no bound on peak height. Check nonlinear force and
momentum estimates separately, including loss of constants over
long times. Test the counterexample itself against the new hypotheses.
Do not assume the unweighted cubic rate or global smooth existence.

## Result · the height of the spike need not be bounded

The **time integral of excess density slope** suffices in place
of a uniform slope bound. The constants can grow exponentially in
that integral. This does not prove that solutions stay smooth, or
even that the integral remains finite at a potential singularity.

### Statement

Use the CT2 hypotheses on the law, frame, compatibility, isolation
and regularity of individual solutions, and its [moving initial error](AST-CUBIC-TRAVEL.md#ct2-result--yes-for-orbital-control-not-a-bound-on-absolute-work)
`B₀`. Keep the motion measured in the far-rest η frame; v below
is the material velocity, not the reference pattern velocity. Require
on the interval

    ‖(δ,v,Z,χ)‖∞ + ‖∇Z‖₃ ≤ ε,       χ≥0,
    L(t)=‖∇δ(t)‖∞,      r(t)=(L(t)−ε)₊,      ∫₀ᵀ r(t)dt ≤ R.

Here ε is sufficiently small for the law, q and reference velocity.
The positive part only splits an integral in the proof; no state,
derivative or measured sample is altered. In fact the proof works
for any nonnegative majorant `L≤ε+r`. There is no uniform smallness
condition on `∇v` or `‖∇Z‖∞`. With `B₀ exp(CR)` sufficiently small,
the CT2 conclusions on orbital closeness and [CT3 concentration and
motion](AST-CUBIC-TRACK.md) hold, with error estimates depending on R.
This is a statement on arbitrary smooth intervals with those controls.

### 1. Move the velocity derivative

Use the quantities X, d, `K₀` and compensators of [LOSS](AST-CUBIC-LOSS.md#compensation-without-differentiating-a-scalar-coefficient).
On the usual small bootstrap `d≤Cε`. The low/high decomposition at
unit spatial frequency gives

    ‖v_lo‖₆+‖v_hi‖₂+‖Z‖₂+‖K₀j‖₆+‖∇K₀j‖₂ ≤ C d,
    ‖K₀j‖₂ ≤ C d.

The comparisons of d with the density/velocity version and the
quadratic flux bounds need only the small amplitudes here: the sine
response is bounded. The [exact L transport equation](AST-CUBIC-TRACK-REVIEW.md#L88)
leaves, besides quadratic algebraic terms, constant contractions of
`v∇Z` and `Z∇v` in the memory remainder. There is no gradient of
the independent heat. Indeed `L=Z+I t(Z)/3` in that equation, with
`t(0)=3`, `t′(0)=0` from the determinant constraint. More precisely
the coefficients multiplying `∇v` after linear subtraction are
smooth functions `B(Z)=O(|Z|)` with bounded derivatives.

Pair with `Y=K₀j`. For each such coefficient integrate by parts:

    ∫ Y B(Z) ∂v = −∫ (∂Y) B(Z) v − ∫ Y B′(Z) (∂Z) v.

The first term costs `Cε d²` by `‖Zv‖₂≤Cεd`. In the second, and
in transport, pair `∇Z` in L³ with `(Y,v_lo)` in `(L²,L⁶)` or
`(Y,v_hi)` in `(L⁶,L²)`. Both cost `Cε d²`. Spatial cutoffs have
vanishing error by the same product bounds. Estimating the entire
memory remainder in L² before this pairing would lose the advantage.

### 2. Density slope costs at most one power

Write `δ=l+h` for low and high parts. As before
`‖l‖₆+‖l‖∞+‖h‖₂≤Cd`, `‖h‖∞≤Cε`, `‖∇h‖∞≤CL`.
The Lipschitz ball inequality gives the second independent bound
`‖h‖∞≤C L^(3/5)d^(2/5)`. For the material force f use

    ‖f‖_{6/5} ≤ C ‖∇U‖₂ ‖δ‖₉³,
    ‖h‖₉³ ≤ ‖h‖₂^(2/3) ‖h‖∞^(7/3)
            ≤ C d^(2/3) ε^(3/2) (L^(3/5)d^(2/5))^(5/6)
            = C ε^(3/2) L^(1/2) d.

The low term costs `Cd³`. The scalar gradient L² bound follows
from positive potential and total energy. Thus the force pairing
costs at most `C(ε+r)d²`, using `√(εL)≤(ε+L)/2`.
The high charge source has integral bounded by

    C ‖U‖₆ ‖h‖₂^(5/3) ‖h‖∞^(4/3)
      ≤ C d^(5/3) ε^(1/2) (L^(3/5)d^(2/5))^(5/6)
      ≤ C (ε+r) d².

The low torque costs `Cεd²` as before. For momentum exchange use
[CT2's spatial integration by parts](AST-CUBIC-TRAVEL.md#ct2-result--yes-for-orbital-control-not-a-bound-on-absolute-work):
the pure high powers now cost `CL d²`, and mixed powers still cost
`Cεd²`. In particular **no squared L** is required in the budget.

### 3. Close on every prefix

Write `D=D_m`, `I(t)=∫₀ᵗ d²`. The same signed compensation, heat
and moving variational inequalities now give

    I(t) ≤ C[D(0)+D(t)] + C∫₀ᵗ r d²,
    ∫₀ᵗ (|P′|+|Q′|) ≤ Cε I(t) + C∫₀ᵗ r d²,
    D(t) ≤ C B₀ + Cε I(t) + C∫₀ᵗ r d².

The first line already absorbs small multiples of I; the third uses
`J_V≥I_scalar(q)−C|Q−q|` at fixed sublight pattern velocity V.
Absorb once more and use `d²≤CD` to obtain by Gronwall

    D(t)+I(t)+∫₀ᵗ (|P′|+|Q′|) ≤ C B₀ exp(C∫₀ᵗ r).

The smallness condition in the statement keeps Q near the binding
charge and closes the L² bootstrap. The CT3 current and center
construction uses small amplitudes and orbital compactness, not
gradient bounds. Thus it still applies. A bounded R does not give
CT1's absolute scalar work estimate.

### 4. What happens at the counterexample focus?

For the [CT4 sequence](AST-CUBIC-REGULARITY.md) each fixed N has a
smooth normalized comparison on a finite slab of length N. In physical
units the slope is bounded there by `C_N√N` and the duration is `hN`.
In the same diagonal choice one can additionally impose
`h C_N N^(3/2)<1/N`. Then the integral of L tends to zero although the
peak diverges. All other CT5 bounds already tend to zero. Thus the
original gradient spike really is compatible with this estimate
through its focus. No extension past that tested slab is implied.

If the CT5 bounds hold globally with finite R, the mechanical decay
step of CT3 also survives. For low frequencies the force estimate
above gives `∫‖f‖_{6/5}²<∞` since `∫(1+L)d²<∞`. Write the derivative
memory remainder as a divergence of `O(Zv)` plus terms bounded by
`C|v||∇Z|`. After low projection, the divergence costs `Cεd` in L²;
the other terms have the same bound by low v in L⁶, high v in L²
and the fixed low projection mapping `L^{6/5}` to L². This restores
the [low restart estimate](AST-CUBIC-SCATTER.md#why-the-mechanical-conclusion-is-global).
CT3's Lipschitz-in-time bound for the integrated mechanical energy
uses amplitudes only. No analogous assertion about unbounded R or
the scalar scattering estimate is made. Analytic result after `a95f64f`.
