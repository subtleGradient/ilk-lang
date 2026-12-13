# Can a neutral mechanical actuator cross the scalar binding threshold?

## Freeze CP1 · deliberately manufactured reverse control only

Use [bounded C3](AST-CUBIC.md), [Q1 potential](AST-CHARGE.md) at
`M=g=1, λ=8`, fixed finite positive R1 time, both masses. Start at
uniform full rest, no fields or rates. Use compact, smooth mechanical
loading, no independent scalar source. Test a rapidly varying lab
density with zero mean deviation, harmonic one of amplitude ε and
harmonic two of amplitude ε², in the interior of a large finite box.
Try to make the scalar data at release satisfy `E_scalar<M|Q|` by
controlling the two temporal quadratures of the spatially averaged
source. Require the exact nonlinear equations, label compatibility,
causal material margins, a finite scale choice and global error control
including the transition layer. Compare signed reversal, one harmonic,
gradient cost and residual mechanical work. Do not count scalar-only
binding as full capture or this actuator as a discovery launch.

## CP1 result · strict scalar inequality at finite release

**Yes for the scalar sector.** Start with no initial wave and use
only a mechanical body force. The mechanism is that the spatial
means of the cubic and quartic density sources can have different
histories. For a suitable drive the two emerging fields finish a
quarter phase apart. The attractive quartic potential then makes
their energy strictly less than the free-wave cost at the charge
on that slice. No assumption of subsequent charge conservation enters
this calculation.

### 1. Compatibility and forcing

Use `c=1` and lab time `0≤t≤T` with any fixed `T>0`. Let b be
a smooth nonnegative nonzero bump supported in an interval of length
less than π in `(0,T)`. Let c(t) be a signed smooth function supported
where b is positive, to be selected by two scalar conditions below.
Put

    d(t,y)=ε b(t) cos y + ε² c(t) cos(2y),
    p(t,y)=ε b(t) sin y + ε² c(t) sin(2y)/2.

For a cube `[-L,L]³`, choose a smooth cutoff ζ equal to one there,
zero outside its unit enlargement with derivatives bounded independently
of L. The three material labels are

    (x₁+ζ(x) p(t,kx₁)/k, x₂, x₃),          k≥1.

This is a global diffeomorphism for small ε by strict monotonicity
in x₁. Lab density n is the spatial determinant, equal to `1+d`
inside and `1+ζd+ζ₁ p/k` everywhere. It has exactly zero integrated
excess. Label advection gives `v₁=−ζ p_t/(kn)` and `v₂=v₃=0`;
proper density is `s=n√(1−|v|²)` and **not** the lab determinant.
Thus `δ=s−1=d+O_T(ε²/k²)` inside, and `|δ|≤C_T ε` everywhere.
Labels return to identity and velocity to zero before the release.

Solve the R1 material ODEs along this motion from natural metric I
and zero heat. The instantaneous shape input is `I+O_T(ε)`, so
smooth ODE dependence gives `γ−I=O_{T,τ}(ε)`, positive memory,
and `0≤χ≤C_{T,τ} ε²` uniformly, independent of k,L. This uses
proper time, not a lab replacement for the relaxation rate. For
sufficiently small ε the entire motion stays within the [bounded
all-direction margins](AST-CUBIC.md#all-directions-including-anisotropic-material).
Determine the four-force by `f^ν=∂μ T_m^{μν}+H_U·∂^νU` after solving
the wave equation below. Label and thermal balances give `u·f=0`
identically. This is a manufactured mechanical drive, including any
stress needed to hold the labels fixed during the final dwell. It
is compact in space, zero before onset and removed at T without an
impulse. If residual stress remains, removal is a step in force, not
a smooth extension of the imposed motion. Smooth switch-off is
addressed below. There is no scalar actuator. Forces and their spatial
derivatives need not be small as k grows.

### 2. Set the two temporal quadratures

With `U=(φ,ψ)` the actual equation on the driven slab is

    U_tt−ΔU+U = |U|²U−8|U|⁴U − (δ³ cos φ/3, δ⁴ cos ψ/4).

First solve an auxiliary **spatially uniform** ODE for u from zero
values and rates: drop Δ and replace `δ³/3,δ⁴/4` by the periodic
means of `d³/3,d⁴/4`. Their leading terms are

    ε⁴ b²c/4,       ε⁴ 3b⁴/32 + O(ε⁶),

using `mean(cos² y cos 2y)=1/4`. The first formula is exact.
Write `u=ε⁴ z`. The scaled ODE is smooth at ε zero and the limiting
equation is `z_tt+z=−(b²c/4,3b⁴/32)`. The second component's final
value and derivative cannot both vanish: the integral against
`exp(it)` of the one-sign source in a subinterval shorter than π
is nonzero. The first component's final pair depends linearly on c
via integration against `sin(T−t),cos(T−t)` weighted by b².
Choose two smooth bumps within `b>0` at distinct times with linearly
independent images (by narrowing about two noncollinear phases).
Vary their two coefficients.

Let `J(x,y)=(−y,x)`. Enforce `z_t(T)=J z(T)` or `−J z(T)`. At
ε zero the Jacobian in the two coefficients is invertible by the
preceding independence. The implicit function theorem selects bounded
coefficients for every sufficiently small ε with the **exact** nonlinear
endpoint relation and `|u(T)|≍ε⁴`. This selects an actuator waveform,
not a parameter of V or a specified final spatial profile. In the
averaged problem changing c to −c flips only the first field, so
reverses charge. A single first harmonic has zero averaged cubic
source and cannot produce this nonzero averaged charge.

For the positive orientation the uniform charge density is `|u(T)|²`.
The scalar energy density minus charge density at that slice is

    −|u|⁴/4 + 8|u|⁶/6 = −D_ε < 0

for small positive ε; `D_ε≍ε¹⁶`. The opposite orientation gives the
same margin relative to minus charge. A generic phase mismatch can
overwhelm this small gap. This is not evidence of generic capture.

### 3. Pay for the gradients rather than dropping them

Fix ε before taking k large. Compare first with the spatially periodic
solution of the exact equation in the interior, repeated in x₁ with
period `2π/k`, independent of the other two coordinates. It agrees
with the finite-box solution at distance greater than T from the
cutoff by finite propagation. Solutions remain uniformly small in
value on this fixed slab: use the three-dimensional retarded wave
formula treating the mass as a source. On `|U|≤1` the right side
including mass is bounded by `C(|U|+ε³)`; the spherical integral
costs at most `t−t′` in sup norm. The Volterra estimate closes
`sup|U|≤C_T ε³` from zero data. For fixed smooth finite k,L all
higher derivatives then continue on the slab by differentiated wave
estimates. The argument applies to periodic data sources as well.

Evaluate the difference of the exact and averaged sources at u.
It is a finite trigonometric sum with nonzero spatial frequencies
`jk`, smooth time coefficients uniformly bounded with their first
time derivatives, plus an `O_T(k⁻²)` remainder from proper density.
For each nonzero harmonic use the zero-data linear Klein–Gordon
propagator with `Ω_j=√(1+j²k²)`. The derivative and Ω_j times
the solution are integrals of cosine and sine against the time
coefficient. One integration by parts bounds both by `C_T/k`.
The proper-density remainder costs `O_T(k⁻²)` by energy. The rest
of the difference is Lipschitz in `U−u` with a uniform constant on
the small value range. Duhamel and Gronwall in **mean squared**
energy per period therefore give

    sup_t [mean (|U−u|²+|U_t−u_t|²+|∂₁U|²)]^(1/2) ≤ C_T/k.

This controls field gradient energy as well as the charge and
potential errors. Take k finite so the mean error in energy minus
signed charge is below `D_ε/2`. No homogenized material evolution
has been substituted for the actual one.

### 4. A finite box and actual release

Choose L large with the interior cube of half-side `L−T` spanning
an integer number of periods. The complement in the disturbed
region lies in a layer of bounded thickness about the box boundary.
Its scalar energy is at most `C_T ε⁶ (1+L)²`: cover it by unit
balls and use the backward light-cone energy estimate on each,
zero data, positive V and bounded forcing `C_T ε³`. Explicitly,
the square root of energy in a shrinking ball grows by at most
the integral of the L² source norm divided by `√2`, since the
outgoing boundary term is nonnegative. Charge magnitude in that
layer is bounded by energy divided by `ω₀` by the quadratic gap.
Thus the negative volume term eventually dominates the surface
cost. For large finite L the exact full-space data satisfy

    E_scalar(T) < |Q_int(T)|,       M=1.

All scales have been chosen in order: time and law, then ε, k and
finally L. For a smooth release fix these finite scales. Continue
the holding force smoothly past T, multiplied by a smooth taper
from one to zero over a short interval. Specify the spatial force
and use `f⁰=v·f_sp` for its time component. On the regular near-rest
material branch the [local hyperbolic estimate](AST-CUBIC-REGULARITY.md#L105)
gives a common short time for such bounded spatial forcing: its
spatial Sobolev norms are bounded independently of taper duration,
and the first-order energy estimate needs no time derivative of
that force. All coefficients are smooth at these fixed scales.
The state changes continuously in energy, uniformly over the short
tapers, so the strict inequality and cone margins survive to a
fully smooth switch-off. There is no claim of a time uniform in k.

### What has and has not crossed

For this loading H and the shear relaxation are real work terms.
Before taper at identity labels the scalar energy is only part of
the bill: residual memory and heat have nonnegative energy. Their
`O_{T,τ}(ε²)` per-volume bound is much larger than the guaranteed
`O(ε¹⁶)` binding margin. The scalar comparison alone does not show
that the **total** work is below the free threshold. The material can
continue to exert torque, total charge can change and the disturbed
region need not resemble one minimizer. The actuator is extended,
coherent and deliberately timed. Neither a spontaneous launch, a
long-lived remnant nor agreement with PP follows. Analytic result
after `747026d`.
