# Independent audit of the sonic transverse edge (AT208)

## Freeze

Review [AT208](AMT-NULL-PHASE-EDGE.md), draft blob
`1e3068c674fe56f97215326d0a84b5d6c145d7af`, against the
[AT193 comparison](AMT-NULL-PHASE.md). Analytic falsifier only.
Require all four checks:

1. Recompute the sonic current and bound the full exchange even where
   the longitudinal numerator changes sign.
2. Transform both Maxwell equations and check stationarity, slice
   measure and the clock rows in the same coordinates.
3. Verify the sign and coercivity of the common first-order estimate
   without longitudinal control of transverse clock derivatives.
4. Justify cutoff removal from finite work, the order of limits and
   elimination of any invisible planar remainder. Distinguish a quiet
   half-space from decay.

## Verdict · pass for the stated sonic edge

No gap found in the four steps. This excludes compact smooth rigid
perturbations at sound in this comparison. It does not establish the
same conclusion from finite work alone.

### Clock cancellation and reaction

Put `ξ=x−ct`, `A=1+2ch`. The [matched pressure](AMT-NULL-EXCEPTIONAL.md)
gives `2P′=1/B`. Substituting `Y=(1−ch)²−h²−|w|²` and `3c²=1`
gives `B²=A²+2|w|²`. The reduced flux is
`jˣ−cj⁰=[−h−c(1−ch)]/B=−cA/B`. Multiplying its divergence and
that of `−w/B` by B gives

    −div⊥ w + w·∇⊥ log B
      − 2c (|w|² A_ξ − A w·w_ξ)/B².

The last two terms are bounded by `C|w|` using the assumed derivative
bounds and `B²>0.8`, even at `A=0`. A longitudinal derivative can be
large; it enters the constant, not the norm to be absorbed.

In the [axis interaction](AMT-NULL-CLOCK.md) `R/(1−W_rest)`,
R is quartic in F and independent of the clock. Differentiating
`W_rest` in the clock gradient retains two field factors. Thus the
axis current has at least six, and the nonlinear gauge effort at
least three. One spacetime derivative loses at most one. The rate
bounds and bounded h keep the axis boost bounded, so the rest energy
bound controls lab F and all denominators stay separated from zero.
In the [exchange equations](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
the periodic slope is bounded by `|κ|`; each S contains F and J
vanishes with all transverse entries by rank. This proves the joint
residual bound without discarding either reaction.

### One slice for both systems

With `X=γξ`, `T=γ(t−cx)`, the bath covector becomes
`γ(dT+c dX)`. Clock gradients and F are stationary, even though the
clocks themselves are not. The ordinary Maxwell residual transforms
as a four-vector r and closure as a three-form equation. In the
above exchange conventions this gives

    div E′=r⁰,   curl b′=−r_sp,   div b′=0,   curl E′=0

with r here in boosted components. The transverse clock entries and
derivatives are unchanged. On a constant T slice `dX=γ dξ`; rigidity
allows the same profile integral as on a lab slice up to that factor
and fixed component transformations. No invariance of relative work
under boosts is required.

### First-order estimate and tails

For compact test rows `−C_y` is an isometry and the tangential
operator L is symmetric by integration by parts. Consequently
`2 Re〈v_y,Lv〉=0` after integration, while
`−τ∫φ′ ∂y|v|²=τ∫φ″|v|²`. The translated quadratic has `φ″=1`.
This proves the positive square-root gain also for the clock rows
at each fixed X, then integrated in X.

Let U collect the transverse entries and boosted fields. The
[work floor](AMT-NULL-PHASE.md#2-bound-the-metric-dependent-work-even-with-large-common-boosts)
controls U and h in L². With the rising cutoff η of AT208, support
in y lies in `[l,b]`. An additional radius N cutoff in `(X,z)`
costs at most `C exp(τφ(b)) ‖U‖₂/N` in the first-order equations.
Send N to infinity **first**. Bounding the right side directly by
the residuals avoids any need for global L² derivatives. For every
`l+1<s<b` this leaves

    (√τ−C) ‖U‖_{L²(y≥s)}
      ≤ C_l exp(−τ[φ(s)−φ(l+1)]).

Taking τ to infinity and varying l proves `U=0`. Then
`∇⊥h=∂ξ w=0`; a nonzero transverse constant would have infinite
plane norm. Only constant clock offsets remain free. Without the
quiet edge the upper weight need not be bounded on the support;
ordinary decaying tails do not justify this limit.
