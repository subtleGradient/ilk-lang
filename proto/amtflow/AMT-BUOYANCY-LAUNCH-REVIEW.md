# Independent review of AT295 · buoyancy at launch

## Freeze

Audit [AT295](AMT-BUOYANCY-LAUNCH.md), working blob
`e890a467d92ba7db7b32d2d4e03ff93a37979a14` over `0e8fd47`.
Analytic comparison only under [relativistic admission](../../.tasks/task-shatter-relativity.md).

1. Reconstruct stress, momentum rate and axis motion from the
   [AT287 action](AMT-FILLED-OVERLAP.md). Check the full connection
   for an initially resting probe, including time derivatives.
2. Derive the cold-subtracted work flux and its first derivative
   including electric feedback. Test the moment sign and radial control.
3. Check the normalization and limits of the emitted share against
   [AT288](AMT-FILLED-ESCAPE.md). Separate source assumptions, probe
   motion, mechanical reaction, transport and irreversible loss.

## Verdict · passes for the weak flat release

The momentum density and the relative work flux initially develop
down the load gradient. The resting probe accelerates up it. Neither
is the acceleration of the filled axis. These are bath-coordinate
statements for the comparison action, not a test of all PP dynamics.

### Stress and probe

Set `c=1`, `a=δf`, `z=a²`, `|a|<1/256`. On the initial slice
`p=dt`, `r=a dt`, `F=0`. Each non-L term in `T^i_j` has a zero
spatial covector or field factor. The three surviving pressure terms
are the clock background `1/2`, relative kinetic `z/2` and interaction
`2z²`. Thus for `m_i=T^0_i`, conservation gives
`m_t=−(1/2+4z)∇z`. The integral vanishes for compact data, as it
must. A split assigning `−2P_c z` to a static pressure change would
require a correspondingly larger positive remainder in common units.

Compatibility gives `∂₀p_i=∂ᵢp₀=0`, so normalization of `−p^♯`
leaves `∂₀u^i=0` at rest. Consequently `∂₀g₀ᵢ=0` even allowing
`∂₀q≠0`. With `gⁱ⁰=0` the only surviving term in `Γⁱ₀₀` is
`−q ∂ᵢg₀₀/2`. Reparametrizing by bath time adds a term proportional
to spatial velocity, zero here. Restoring `x⁰=ct` gives exactly
`−c² q ∇q/2=c²(1−2z)∇z`, with absolute correction
`2c²z|∇z|` to the weak result. This is coordinate acceleration;
the geodesic's covariant acceleration vanishes.

The [PP split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L155)
does not supply `α_s²=q` for these data. Under that identification
only, the leading term equals the [static slow-probe formula](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L583).
[Lean](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1755)
assumes both `h_geodesic` and `h_archimedes`. No equal-and-opposite
exchange between such a probe and the strain follows.

### Independent flux check via the moving clock

Symmetry of the raised tensor makes the energy flux `m`. Subtracting
the cold tangent gives `J=m−j_φ,sp`; expanding `−T^i_0` gives AT295's
`(p₀−1)j_φ,sp+r₀j_χ,sp−E×H` with AT287's magnetic sign.
Both currents in the difference vanish initially. Compute their rates
without assuming the clock current stays at rest.

Write `l=r_sp`. A spatial variation `h` of p at `p=dt` boosts the
rest frame by `−h`, changing the measured `r₀,l` by `−h·l,−r₀h`.
Thus to first order in departures from launch,
`Q_p,sp=−4a l−2κa E` along the evolution: `p_sp` has zero rate,
the field norm's boost derivative is quadratic in F, and the cross
term's other boost derivative contains both b and l. At launch
`l_t=∇a` and `D_t=−curl H=0`, hence `(1+8z)E_t=−8κz∇a`.
It follows that

    ∂t j_φ,sp = 4z(−4a∇a−2κa E_t)
              = [−8z+32κ²z²/(1+8z)] ∇z,
    J_t = m_t−∂t j_φ,sp = −B(z)∇z/2,
    B(z) = 1−8z+64κ²z²/(1+8z) > 0.

For `G′=B/2`, `G(0)=0`, local conservation gives the second moment
curvature `−2∫(x−x₀)·∇G = 6∫G > 0` for any fixed origin and
nonzero launch. Compact support removes the boundary term. This
tests initial spreading, not monotonic growth. “Outward” means
downhill locally; on the inner slope of a radial shell that is inward.

### Work and radiation

At launch `j_φ⁰=1`, `j_χ⁰=a(1+8z)`. Subtracting the cold energy
and charge increment from `1+a j_χ⁰−L` leaves `z/2+6z²`.
The normalized curvature added in `bccacb4` also checks:
at `κ=1/4`, `1−B=(8z+60z²)/(1+8z)` lies in `(0,8z)` for
positive z. Thus `0<z/2−G<2z²`. The deficit of `6∫G/W`
from the free value 6 is positive and bounded by `48∫z²/W`,
hence by `96δ²K/I`. Reduced spreading does not reverse its sign.

With AT295's `I,K,A`, the leading field numerator divided by exact
work is `δ⁴ A/(I+12δ²K)`. Its deficit from `δ⁴ A/I` is exactly
`12δ⁶AK/[I(I+12δ²K)]`. Dividing the [AT288 field error](AMT-FILLED-ESCAPE-REVIEW.md#3-work-and-the-order-of-limits)
by `W≥δ²I/2` for `δ≠0` supplies the other term in AT295's bound.
The 64 and 16 ratios require `A>0`, doubling small amplitude at fixed
shape, and outgoing work (take late time before small amplitude).

At finite time the measured `∫(|E|²+|b|²)/2` includes bound response;
it need not equal energy already radiated. Smooth radial divergence-free
D and b vanish, yet the displayed `E_t` can be nonzero. This control
retains mechanical spreading with zero outgoing transverse share.
The conserved total permits reversible transfer, not an inferred
attenuation length or an irreversible sink. A claim of self-binding
would still need a distributed reaction and its momentum and work
balance; the probe calculation supplies neither.
