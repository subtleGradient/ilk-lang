# Independent check of periodic clock rigidity

## Freeze ATR86 · 2026-12-13

Target: [AT86](AMT-ROTATION-CLOCK.md), working-tree Git blob
`7cb566b8fdb78c1a297cac5710fb422fddd606bf`. Exact analytic checks
under the [relativity gate](../../.tasks/task-shatter-relativity.md)
in the [AT85](AMT-ROTATION-BAND.md) bath rest slicing. Transform
the bath and slice with the fields. No runs or physical admission.

1. Reconstruct the signed work current and stationary response
   independently. Reject a missing factor, unsupported flux bound,
   or division at a zero of either current.
2. Test recurrence on infinite volume, including escape, convergence
   to stagnation and finite returns. Reject reliance on finite total
   volume or recurrence of every orbit.
3. Check phase transport by varying the initial phase. Reject a wrong
   Riccati sign, finite accumulated steepening on recurrent paths,
   or a gap at the zero set. Test loss of strict steepening as a
   control. Separate clock rigidity from spectral or vector rigidity.

## Verdict · freeze `d9aa317`

**Pass.** A smooth periodic solution in this class with finite energy
on one slice has stationary H and g. This does not force stationary
vectors or a finite spectrum.

### Signed work and support

Use [AT64](AMT-ROTATION-MASS.md) normalized units (signal bound one),
`a>0`, `2/3<g≤1`, `p=w=0`. Put `2Z=|d|²+|b|²+|r|²`.
With `g=1−2aZ`, `H=Z(1+g)/2`, `E=gd`, the oscillator terms cancel:

    H_t = −E·curl(gb) + gb·curl E = div(E×gb).

Independently the [AT65](AMT-ROTATION-RECOIL.md) axis variation
per common normalization is `(1/g−g)b·(v×E)` for velocity variation
v. The [cold label balance](AMT-ROTATION-HARMONIC.md#1-what-the-material-actually-measures)
sets its coefficient's time derivative to zero without freezing g.
Thus `P=(1−g²)d×b`, whereas `F=−g²d×b`. On `P≠0` the multiplier
of P in F is `−g²/(1−g²)=1−1/(4aH)`. At `P=0` either the cross
product vanishes or `g=1` forces `Z=0`; both give F zero.

`|F|≤g²Z≤H≤5/(36a)`. Integrating on a ball shrinking at unit speed
gives boundary integrand `−F·ν−H≤0`; start with radius `R+Δt`
and let the final R tend to infinity. This bounds every slice over
one forward period by the initial energy. Thus `W=⟨F⟩` is bounded
and integrable, with `div W=0` by periodicity. On `P≠0` the multiplier
is strictly negative throughout the period, so averaging cannot
shrink the support there. All inversions below are local to `W≠0`.

### Volume recurrence

Bounded smooth W gives a complete flow; zero divergence gives unit
Jacobian. Write T for its time-one map. For the no-return set D in
any bounded ball, `T^j D` are disjoint by invertibility. In fact

    ∫_D ∫₀^∞ |W(Φ_s x)| ds dx
      = ∫₀¹ ∫_{⋃_{j≥0} T^j D} |W(Φ_u x)| dx du ≤ ‖W‖₁.

Hence almost every such path has bounded displacement for all times.
Even convergence to a stagnation point cannot save positive volume:
partition by integer bounds on path length. Each bounded piece has
disjoint equal-volume iterates inside one finite ball, hence is null.
Finite visitors in the ball lie in `⋃_{j≥0} T^(−j) D` by last visit.
A countable ball basis now gives recurrence almost everywhere, with
one exceptional spatial set independent of phase. Constant nonzero W
on all space illustrates why zero divergence alone would fail.

### Phase variation

Write `M=⟨1/(4aH)−1⟩`, `F=Wy`. Then `H=1/[4a(1+My)]`.
Conservation is `W·∇y+H_y y_t=0`, with
`H_yy=M²/[2a(1+My)³]>0`. Along the characteristic starting at
phase τ, y stays `y₀=y(x,τ)` by the chain rule. Lift time off the
period circle and differentiate the arrival phase:

    t(s,τ) = τ + ∫₀ˢ H_y(Φ_u x,y₀) du,
    J = ∂τ t = 1 + z₀ ∫₀ˢ H_yy(Φ_u x,y₀) du,
    z(s) J = z₀,                  z=y_t.

This gives `z′=−H_yy z²` and rules out `J=0` for nonzero initial
slope. Every finite path stays compactly inside the nonzero set by
flow uniqueness. At recurrent x take concentric balls there with
radii r and 2r, the larger closed. Each integer return to the inner
ball gives at least `min(1/2,r/‖W‖∞)` time inside the larger, where
`H_yy(·,y₀)` has positive minimum. These intervals are disjoint.
Thus a negative slope would force J through zero in finite time.
Periodicity then forces zero slope at every phase, and continuity
extends this to the whole open set. On the interior of `W=0`,
F vanishes identically so `H_t=0`; continuity handles its boundary.
Finally `g_t=−2aH_t/g`.

As a scalar control on a unit circle with `W=1`, replace H by
`3−y` and take `y=1+½ sin(2π(t+x))`. Conservation, recurrence
and unit mean y all hold, yet `J=1` and the clock variable oscillates.
It is the strict curvature of the actual work relation that excludes
this transport, not recurrence alone.
