# What must support the pressure deficit?

2026-12-12 · OURS, conditional screen before trying more spin-only material laws. Source: [Cavitation Mechanics 142–159](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142) at `02617fb`. Use **material** speed, not the phase velocity. Neither of the reductions below is the full asymmetric tensor.

## A size-independent pressure budget

Assume the [steady circular model](SHATTER-CLOSURE.md#1-the-wall-speed-radial-balance-for-a-general-swirl): purely tangential motion with no normal stress besides pressure. Let R be the radius of a cylindrical vacuum wall, B the radius where the pressure is measured, ρ ≤ ρ₀ between them, and |u| ≤ v_s throughout. The exact radial momentum balance implies

    P(B) − P(R) = ∫[R,B] ρ u² d ln r ≤ ρ₀ α c² ln(B/R).

Using P(R)=0 and the source's P_c = ρ₀ c²/2 gives

    fraction of P_c supportable by spin alone ≤ 2α ln(B/R).

Even if **every layer** moves at its full shear limit, B/R=10 supplies at most 3.36%; B/R=100 supplies 6.72%. Reaching full ambient pressure needs B/R ≥ exp(1/(2α)), about 6×10²⁹. This is a necessary bound, not a vortex solution. It allows vorticity; there is no Bernoulli assumption. If instead u falls as 1/r, the full infinite exterior supplies at most α ≈ 0.73%. Increasing N at fixed geometry changes none of these numbers.

This bounds the fraction reached at any finite B even when exact ambient pressure is reached only asymptotically. It does not apply if v_s caps only a different velocity channel, if the material is allowed to move at c, or if other stresses or nonstationarity do the work. The [G35 release](G35.md) itself has shear amplitude .20c > v_s; its angular speed proxy is not the preprint's separated channel. Its observed deficit is not a measurement of this bound.

## Does switching to relativistic momentum fix that?

Take a different conditional model: a local isotropic relativistic perfect fluid, total comoving energy density ε including rest energy, pressure P and enthalpy density w = ε+P. In units c=1, its stress tensor is w Uᵘ Uᵛ + P ηᵘᵛ. Radial balance in the same geometry is

    dP/d ln r = w β²/(1−β²),     β = u/c.

If w ≤ w₀ = ρ₀ c² = 2P_c, the preceding bound changes only by 1/(1−α). More strongly, if the following identifications all hold, a regular finite-speed vacuum wall is impossible in this class:

1. The source's reference inertia is **w₀/c²** and P_c is absolute bulk pressure against a zero-stress vacuum.
2. A single stable barotrope spans 0 ≤ P ≤ P_c with 0 < dP/dε ≤ 1 on the interior (local causal sound) and ε(0) ≥ 0.
3. The wall feels no extra stress.

Then ε(P_c)=P_c. Integrating dε/dP ≥ 1 forces ε(0)=0 and **ε=P throughout**. The radial equation becomes dP/d ln r = 2P β²/(1−β²). Bounded subluminal speeds on a finite annulus cannot raise zero pressure to positive pressure: the multiplicative growth factor stays finite. This applies to any circular swirl profile in that class. No singular denominator should be replaced by a small number.

This is **not a theorem about AMT**. Reference inertia need not equal enthalpy density, pressure reserve need not equal absolute pressure, and asymmetric, shear or field stresses need not vanish. [SRVOID](SRVOID.md) changes the parcel kinetic term but does not implement the perfect-fluid stress tensor. Its bounded parcel speeds cannot establish the signal cone of that tensor or of its own interacting medium.

## Decision

Do not try to beat the first inequality with another shear-amplitude sweep. In a candidate stationary state, measure **total normal momentum balance**, including contributions from both fields and deviatoric stress, relative to the moving wall. In an axisymmetric ring, measure curvature, secondary flow and acceleration separately: the cylindrical integral does not prove a result for a torus. A source-consistent alternative has to specify which stress supplies the missing load and show that it does not require a box under tension. The [traction audit](OPENING-TRACTION.md) is the unresolved bridge.
