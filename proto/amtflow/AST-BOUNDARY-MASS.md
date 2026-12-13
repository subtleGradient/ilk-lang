# Does the inverse-square boundary work give a closed rest mass?

## Freeze B1 · analytic source challenge

Test [PP 2016–2055](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2016)
at `02617fb`. Grant the exterior energy and the magnitude of its radial
traction. Test both signs in a stationary spherical flat-η completion
with symmetric conserved stress, no exterior body force or net energy
flux, and an isolated total system. Predict the exterior alone fails
the boost of a rest mass. Derive a necessary compensating stress and
its energy cost under a dominant energy bound on **excess** stress.
Challenge the bound by distinguishing total from excess positivity
in a pressurized bath. Check a regular interior stress and a thin wall
as analytic controls. No physical runs or claims of stability.

## B1 result · the exterior carries integrated stress

**The exterior energy alone does not transform as the energy of a
closed particle.** This is a conditional relativistic consistency test,
not a mass prediction. It grants more than the [exterior flow
argument](AST-ISOCHORIC.md) establishes. The [Lean boundary calculation](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4855)
does not establish an isolated conserved four-momentum.

Let `A=κc/(8π²)>0`, `P=A/r⁴`, inner radius R. The exterior integral
and the quoted work are the **same** number,

    E = ∫_R^∞ P 4πr² dr = 4πA/R = κc/(2πR).

The integral of a uniform radial traction vector over a sphere vanishes;
`4πR²P(R)` is a generalized force magnitude for changing the radius,
not a net translation force. Also `−dE/dR=+4πR²P(R)` at fixed κ:
if E alone is a potential it favors expansion. It has no minimum.
An inward force would require another term or a different work convention.

Work in the resting exterior frame, `x⁰=ct`, using positive pressure
for positive spatial momentum flux. Assume these are *excesses* over
a uniform background transformed together with the configuration.
Take `T⁰⁰=P`, `T⁰ⁱ=0` outside, and `p_r=σP`, `σ=±1`. This tests
identifying the printed scalar pressure magnitude with radial stress.
For a static symmetric tensor with spatial part
`p_t I+(p_r−p_t)nnᵀ`, `n=x/r`, conservation gives

    p_r′+2(p_r−p_t)/r=0,     p_t=−σP.

Isotropic pressure alone fails this equation. The trace is `−σP`;
angular averaging gives `∫ext Tⁱʲ d³x=−σ E δᵢⱼ/3`. For an active
boost bringing the center to `+βc` along x, integrate on the new
simultaneous slice. Stationarity permits the volume change `1/Γ`;
the two upper tensor indices each transform. Exactly,

    E′ext = Γ E(1−σβ²/3),     c P′x,ext = Γ β E(1−σ/3).

Neither sign gives `(ΓE,ΓβE)` for nonzero β. At `β=3/5`, the
energy and momentum in units of E are `(11/10,1/2)` for positive
radial pressure and `(7/5,1)` for radial tension, versus `(5/4,3/4)`
for a closed mass. This is expected for a subsystem exchanging
traction at its boundary. It is not a failure of Lorentz covariance.

## What completion costs

For the whole static isolated stress, integrate
`∂k(xⁱ Tᵏʲ)=Tⁱʲ` distributionally. The infinity term is `O(1/r)`;
internal interfaces must cancel. Thus the rest of the system must
supply `+σE I/3` in integrated spatial stress. This cancels both
boost corrections. If its excess stress separately obeys the dominant
energy condition, then `|Tⁱⁱ|≤T⁰⁰` in this frame, so

    E_rest ≥ E/3,       M c² = E+E_rest ≥ 4E/3.

Here `E_rest` denotes the contribution **besides** the exterior.
Two controls fix the factors and signs:

* A uniform ball with pressure `σP(R)` and energy density `P(R)`
  matches normal traction with no surface force. Its energy is `E/3`,
  saturating the static bound. This is stress bookkeeping, not a
  causal constitutive law or a stability calculation.
* For an empty excess interior and a stationary tangential membrane,
  write `T_sp=Π(I−nnᵀ)δ(r−R)` on the wall. Its divergence is
  `−2Πn δ(r−R)/R`; the exterior step contributes `+σP(R)n δ(r−R)`.
  Thus `Π=σRP(R)/2`. Surface energy per area at least `|Π|` costs
  `E/2` in total. A tension-only wall has `Π<0` and matches only
  negative radial stress here. A prescribed wall is not evidence of birth.

Consequently imposing both `R=ℏ/(Mc)` and `κ=h` already spends the
entire rest energy on the exterior. The above positive-excess
completions cannot then fit. More generally the ball bound would
require `κ≤3h/4` at that radius, the membrane bound `κ≤2h/3`.
These are conditional incompatibilities, **not** replacement constants.

## Countercontrol: a bath changes the inference

The excess dominant energy condition does not follow by subtracting
two ordinary dominant tensors. In the uniform ball control set the
interior excess energy to zero while retaining its pressure. Add a
uniform resting background with `ε₀>|p₀|+P(R)` throughout space.
The absolute stress now obeys the dominant bound everywhere, and
normal traction still matches. The total excess has energy E and
zero integrated stress, so its boost is correct. This construction
supplies no mechanism for changing pressure at fixed energy. It
shows exactly why absolute energy positivity alone cannot rule it out.

Keep the integrated stress test even when the mass bound does not
apply. A candidate needs its own interior energy, momentum exchange,
boundary work and response to radius changes. If the exterior instead
exchanges momentum with a metric, spin current or another field, include
that exchange before using the static balance. A time-dependent through-
flow or a different physical geometry requires its own slice calculation.
These analytic controls follow freeze `220fe76`; no evolution was run.

## Freeze B2 · can the printed current supply the exterior?

Use the [PP current and positive load ledger](AMT-SCALE.md#L196) with
flat partial conservation on the exterior **only**. Test an annulus
outside any unknown core. Predict even arbitrary inner stresses cannot
maintain a stationary loaded exterior. Test nonperiodic mean occupancy
using an outward radial multiplier and a large outer cutoff, allowing
skew momentum that need not be spatially integrable. Require a bound
on the cost of the cutoff, identify where it fails and check against
the signed tangential stress from B1. Analytic only.

## B2 result · a core alone cannot fix this exterior

There is a stronger obstruction for the actual printed algebra. Even
allowing an arbitrary core, the PP spatial stress has the wrong sign
in the **tangential** directions for a static positive-pressure tail.
The result extends to time averages without assuming spherical flow,
recurrence or any boundary law inside the excluded ball.

Take `x⁰=ct`, `∂μ J^μi=0` on `r>r₀`, and the same η-raised deviation
as in [the full-space virial](AMT-SCALE.md#virial-independent-of-allowed-variations).
For `C₁≥0` including zero, `X=U:U−4≥0` by [the load bound](AST-TRACE.md).
In any fixed η inertial frame with spatial four-velocity components u
of the tensor rest frame, the symmetric spatial part is

    S = [(P_c+2C₁X)/q−P_c] I + (P_c+2C₁X)(1/q−q) uuᵀ
      ≥ P_c D I,         D=1−q.

This matrix inequality is stronger than a positive trace. It uses
the exact boost, not a slow-flow approximation. Denote `g_i=J^0i`.
Assume on the exterior uniform slice bounds `∫tr S≤M`, `‖g‖₂≤G`.
For the linear current in a fixed tensor rest frame they follow from
`∫P_c D≤E₀` and `q≥q_min>0`: `M=3E₀/q_min` suffices and
`G²=P_c α³ E₀` suffices by the slip ledger. Here `q_min` must be a
property of the solution, never a clamp. In a varying frame the
boosted wedge can enter g, so verify G separately. A uniform bound
on the load alone is not a general bound on that momentum.

Fix any annulus `a≤r≤b` with `r₀<a`. Choose a smooth nondecreasing
function f zero near and inside `r₀`, one from a onward. Multiply
momentum by `V=f(r) n ζ(r/L)` with `L>b`, `0≤ζ≤1`, ζ one through
unit radius and zero from two onward. Its derivative is symmetric;
the skew spatial stress drops out everywhere. With `w=f ζ`,

    S:∇V = w′ S_nn + (w/r)(tr S−S_nn).

Only the outer derivative of ζ can give a negative term. On the
annulus the second term is at least `2P_c D/b`. Integrate over any
slab of coordinate length H in `x⁰`. Since the spatial integral of
`S:∇V` equals the change of `∫g·V` per unit `x⁰`, Cauchy–Schwarz gives

    (2P_c/b) mean_H ∫annulus D
      ≤ 2G √(32π/3) L^(3/2)/H + M ‖ζ′‖∞/L.

There is **no inner boundary term**. With a fixed reference length
`L₀>0`, take `L=L₀(H/L₀)^(2/5)` for sufficiently large H. The mean
load is `O(H^(−2/5))`, uniformly in start time. For static or periodic
stress use exact endpoint cancellation over whole periods instead;
only a finite mean M is needed, with no global bound on g. Sending L
to infinity then forces zero load on every exterior annulus. For the
printed pure longitudinal tail `D=A/(P_c r⁴)` the annular integral
is `4πA(1/a−1/b)>0`, directly contradictory.

**Sign control.** In B1, `p_t=−p_r` gives a radial integral proportional
to `∫(w′/r²−2w/r³)dr=[w/r²]=0`. That exterior passes the multiplier
because one principal stress is negative. Supplying compensating
stress solely inside `r₀` cannot create this sign outside. A viable
revision must change exterior exchange, stress, geometry or another
hypothesis of the estimate. This is not an exclusion of incoming
transients, isolated late peaks, the distinct modular stress, or a
covariant divergence law with nonzero connection terms.
