# Independent audit of AT192: fixed-charge ground state

## Freeze

Review [AT192](AMT-NULL-GROUND.md) (draft blob
`1299a5a342ce0d6258175b9d6c3a3067303a8f3b`) as an analytic
falsifier of the [AT181 comparison](AMT-NULL-PUMP.md) only.
Reconstruct the individual currents from the action and the energy
directly from the stress. Reject the witness for a boundary or sign
error, incompatible initial data, residual charge or momentum, reliance
on forbidden parity, loss of the regular domain, or compensation costs
that swamp the gain. Reverse the magnetic sign and remove the coupling
as controls. No physical run or dynamical preparation claim.

## Verdict: pass for the stated charges

The translation energy relative to the common exterior is unbounded
below for each fixed nonzero κ. The decisive term comes from removing
raw clock momentum in the distant annulus. It is not a negative local
stress contribution from the four-form.

### Check the signs without using the common charge

In [AT181's orientation](AMT-NULL-PUMP.md#2-equations-constraints-and-reaction)
write `B(a,c)=∫ a b·∇c dx`. This is antisymmetric by compact support
of b and `div b=0`, even for nonzero exterior clock constants.
In `φ F∧dχ∧dσ`, the rate coefficients for χ and σ are respectively
`−φ b·∇σ` and `+φ b·∇χ`. These shifts are literal symmetries.
The φ shift instead adds `d(χ F∧dσ)` per unit shift to the interaction;
its time boundary density is `−χ b·∇σ`, to be **subtracted** in Noether's
charge. Thus with `N_i=∫(j_i⁰−1) dx` the three charges are

    N₁+κ B(χ,σ),    N₂−κ B(φ,σ),    N₃+κ B(φ,χ).

Equivalently, Faraday's law `ḃ=curl E` gives
`dB(a,c)/dt=∫[a_t b·∇c−c_t b·∇a+E·(∇a×∇c)] dx`,
the negative integrated source S for that ordered pair. This cancels
the raw exchange separately. The sum of improvements is
`κ B(χ−φ,σ−φ)`. No gauge choice, constant offset or compact divergence
changes these integrals.

### Constraints and spatial charges

The proposed core has a compact spatial potential
`A=−sign(κ) λ L C(x/L)` since `b=−curl A`. One can take zero initial
potential rate and zero temporal component. At E zero the rest-axis
electric derivative vanishes: both `∂E I` and `J ∂E J` vanish.
Thus `D=0`, matching `J⁰=0` from the zero φ gradient; closure gives
the other Gauss law. Exact clock gradients and independently specified
smooth rates require `∂t∇φ_i=∇s_i`, not spatially constant rates.
There is no constraint on the ensuing electric rate.

By the [translation stress](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction)
the core momentum is `p=−j₂⁰∇X−j₃⁰∇Y`, since `D×b=0`.
For either profile Z the [matched law](AMT-NULL-EXCEPTIONAL.md#1-derive-the-acoustic-law-from-both-characteristics)
gives `j⁰=(1+2|∇Z|²)^(−1/2)`. In cylindrical coordinates the radial
component of p is even in z and the axial component odd. The radial
unit vector averages to zero in azimuth, as does the direction of
`x×p=(z p_r−r p_z)e_θ`. The annulus has p zero. This uses parity
of the initial integrands only: reflection alone is **not** an AT181
symmetry at fixed κ. No reflection property of the evolution is needed.

### Direct energy ledger

On the inner cutoff plateau `C=(4yz,−4xz,0)` in profile coordinates.
Moving curl onto `f∇h` therefore gives strictly positive
`P_L=|κ|λ³L⁴∫|C|²`. Only the first improvement survives, and its raw
`N₁=0` exactly since the normalized axis is rate independent here.
Hence `Q₁=P_L`, while `Q₂,Q₃=O(λ²L³)`.

At unit rates the relative core energy from the stress is

    Σ N_i + ∫ [Σ_Z (P(1)−P(1−|∇Z|²)) + W−W²/(1−W)] dx,

where `Z=X,Y`, `W=|b|²/2` and the field term is minus the
[magnetic Lagrangian](AMT-NULL-OVERLAP.md). The integral is nonnegative
and `O(λ²L³)` for small λ. In the outer shell, for pure rate s and
momentum n, direct inversion and Legendre transformation give

    n=s/√(3−2s²),    s=√3 n/√(1+2n²),
    e(n)=s n−P(s²)=√3 √(1+2n²)/2−3/4.

Thus `e′(1)=1` and `0<e″(n)≤√3`. Setting `n=1−Q_i M⁻³η(x/M)`
removes exactly Q_i and contributes `−Q_i` to energy plus a remainder
between zero and `√3 Q_i² ∫η²/(2M³)`. All N terms cancel. With
`M=L²`, `λ=L^(−1/2)`, the result is `−P_L+O(L²)+O(L⁻¹)`,
with `P_L` proportional to `L^(5/2)`. Shell rate changes are
`O(L^(−7/2))`; core drifts are `O(L^(−1/2))`, with W and deviations
of the kinetic invariants `O(L⁻¹)`. Each sufficiently large finite
member is inside AT181's local domain.

Reversing b and recomputing the compensation reverses the leading
energy sign. Removing κ leaves just the nonnegative costs. This is a
rest-frame comparison with the exterior and slice carried together
under joint boosts. Support and clock offsets grow; pointwise small
gradients do not imply [localized small data](AMT-NULL-PUMP-DECAY.md).
Energy conservation itself excludes reaching these lower-energy data
from exact rest by isolated evolution.
