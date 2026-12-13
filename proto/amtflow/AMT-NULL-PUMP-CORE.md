# How much differential clock excitation can support a moving core?

## Freeze AT187

Extend [AT176](AMT-NULL-RESIDENCE.md) to the full
[AT181](AMT-NULL-PUMP.md) law with arbitrarily large
finite total perturbations. Control the sources using
the spatial clock differences rather than high derivatives
or the common clock level. Seek a scale-sensitive
necessary cost, a bound for intermittent excesses, a
velocity range and a moving-ball residence estimate.
Check common shift work and long tails. Analytic only.

## Result · a recurrent weak core needs differential clock motion

The three-clock model has an obstruction intermediate
between [AT183 small-data scattering](AMT-NULL-PUMP-DECAY.md)
and [AT186 rigid translation](AMT-NULL-DRIFT.md). A
deforming core moving below sound cannot have positive
mean energy at late times if the **relative tilt** of
the clocks stays sufficiently small in spatial L³.
No high derivatives, support radius or initial moment
occur. Isolated episodes of larger tilt have a quantified
cost. This is conditional on smooth existence and a
uniform total slice bound, with a separate sufficient
condition for that bound.

### 1. Quantities in the exterior clock chart

Use `ψ_i=φ_i−t`, `a_i=∂t ψ_i`, `g_i=∇ψ_i`, E,b
in the fixed exterior rest frame, and

    d²=Σ(a_i²+|g_i|²)+|E|²+|b|²,    Z=d²/2+Σa_i²,
    v_i=−g_i/(1+a_i),       D_v=max_{i,j}|v_i−v_j|,
    Λ(t)=C_S |κ| ‖D_v(t)‖₃,

where `‖f‖₆≤C_S ‖∇f‖₂` on three-space. Write
`ℰ=sup_t ∫Z<∞` over the observation interval. Impose
`d≤1/64` and define a fixed constitutive constant

    K=1+sup_{d≤1/64} ‖∂³L₀‖,

where L₀ is the metric-dependent Lagrangian of AT181
as a function of these entries. This finite norm uses
the exact smooth law on a closed ball strictly inside
its domain, not an amplitude-dependent fitting parameter.
For some `0<β≤1` require

    √3 v + 128 K sup d ≤ 1−β.

For a Lipschitz detector path c with `|c′|≤v`, any
radius R and duration `T≥R`, put `δ=β/512`. Then

    (1/T)∫₀ᵀ ∫_{|x−c(t)|≤R} Z dx dt
       ≤ C(β) ℰ [(R/T)^δ
                + (1/T)∫₀ᵀ (Λ(t)−β/512)₊ dt].

In particular repeated visits with a fixed positive
energy and positive lower time fraction require a
nonvanishing time-averaged excess, unless another
hypothesis fails. At fixed amplitudes spatial dilation
by L multiplies Λ by L: the test distinguishes a
broad differential disturbance from a narrow one.

### 2. Relative currents and an energy qualification

Subtract the constant and `Σa_i` from L₀. Use the
[AT176 currents](AMT-NULL-RESIDENCE.md#1-subtract-the-clock-at-the-action-level)
with sums of the scalar terms and with j_i,k_i the
subtracted temporal and spatial clock currents. The
relative momentum p and stress T still obey exact
momentum balance: subtracting gradients and linear
pressure cancels by compatibility. The raw shift
divergences are now `κ S_i`. The relative energy
needs the [AT183 improvement](AMT-NULL-PUMP-DECAY.md#1-statement-and-common-shift-work).

Taylor's theorem bounds the remainder beyond
`½[Σ(3a_i²−|g_i|²)+|E|²−|b|²]` by `K d³/6`
and its gradient by `K d²/2`. Thus the tangent energy
lies between `Z/2` and `2Z`, and `|p|,‖T‖≤10Z`,
`|j|+|k|≤6d` in Euclidean array norms. In particular
a sufficient bound for uniform ℰ from conserved work is

    C_S |κ| min_{i<j} ‖g_i−g_j‖₃ ≤ 1/32

on each slice. Choose the smaller gradient difference
as ∇Y in the improvement `±κ X b·∇Y`, with X another
difference and orientation chosen to preserve the same
exterior product. Its absolute integral is bounded by
`C_S |κ| ‖∇X‖₂ ‖b‖₂ ‖∇Y‖₃ ≤ (1/8)∫Z`.
Equivalent choices differ by an integrated spatial
divergence or a multiple of `∫Y b·∇Y=0`. This is a
condition on spatial gradients, not on D_v alone.

For noncompact tails choose the L⁶ representatives
of ψ_i as in AT176. The choices persist on finite
intervals since the temporal derivatives are in L².
The improved flux is integrable: the extra term has
size at most a constant times `|κ X| d²`, by the
four-form expression, and `d∈L²∩L³`. Radial cutoff
errors vanish on finite intervals with locally bounded
slice integrals. The same Hölder estimates justify the
spatial divergence equivalences. Thus the improved
integral is constant, without assuming the three raw
shift charges separately conserved.

### 3. Moving virial and the cost of the source

Put `y=x−c(t)` and

    V=y·p−Σ ψ_i j_i,     J_j=T_jk y_k−Σ ψ_i k_ij.

The exact multiplier identity is

    V_t+div J=tr T−c′·p−Σ(a_i j_i+g_i·k_i)−κ Σψ_i S_i.

The terms preceding the source are at least β Z.
Indeed their quadratic part is `Z−c′·p₂` with
`p₂=−3Σa_i g_i−E×b`, `|p₂|≤√3 Z`. The Taylor
bounds in §2 cost at most `16 K d³` by contracting
the remainder gradients with the state in the trace,
momentum and shift products. The stated margin suffices.

In contrast to a bound by all clock gradients, each
four-form `S_i d⁴x=F∧dφ_j∧dφ_k` has a factor
`v_j−v_k`: write `dφ_j=(1+a_j)(dt−v_j·dx)`
and subtract the corresponding unit-time form for k.
Thus `|S_i|≤4d D_v` since `d≤1/64`.
With `ρ=√(R²+|y|²)`, `w=(R/ρ)^δ`, weighted Hardy
as in [AT176](AMT-NULL-RESIDENCE.md#3-the-clock-need-not-be-square-integrable)
gives `‖√w ψ_i/ρ‖₂≤4‖√w g_i‖₂`. Applying ordinary
Sobolev to `√w ψ_i` consequently yields

    ‖√w ψ_i‖₆ ≤ C_S(1+2δ) ‖√w g_i‖₂,
    ∫w |κ Σψ_i S_i| ≤ 32 Λ(t) ∫w Z.

The last step is Hölder with exponents 6,3,2 and
Cauchy–Schwarz over the three clocks. This costs at most
`(β/16)∫w Z + 32(Λ−β/512)₊ ℰ`.

Finally cut off w at `ρ=2T` through `4T` as in AT176.
The derivative of w costs at most `68δ∫w Z` using
`|J−c′V|≤20ρ Z+6|ψ| d` and the summed Hardy estimate.
Both absorbed terms use the full weighted integral;
its part beyond `2T` costs at most `C(R/T)^δ ℰ`.
The cutoff derivative costs the same by unweighted
Hardy, and each endpoint costs `C T(R/T)^δ ℰ`.
Integrating the positive remaining bulk term proves §1.

The result allows large total work but not arbitrary
large tilt for free. Exceeding the threshold does not
predict a core. It leaves rapid motion, large gradients,
insufficient tail bounds and singular histories open.
The tilted velocities and volume norms are defined with
the launch apparatus, transformed together under joint
boosts. Analytic deduction after `f5fc41b`.
