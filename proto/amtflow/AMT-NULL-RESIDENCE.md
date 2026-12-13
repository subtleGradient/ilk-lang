# Can weak overlap and its clock sustain a moving core?

## Freeze AT176

For the actual coupled [AT175](AMT-NULL-CLOCK.md) equations
derive a finite perturbation energy and momentum by removing
the uniform clock background. Test [AT135's moving virial](AMT-ROTATION-GAPLESS-CORE.md)
with a clock shift multiplier. Require a quantitative
nonlinear weak-domain condition, no L² clock-potential
assumption, noncompact radiation, explicit velocity range
and a time-average estimate or counterexample. Analytic only.

## Result · no positive-density residence below the acoustic speed at weak load

Use the clock's uniform exterior rest chart. For a smooth
[AT175](AMT-NULL-CLOCK.md) history set `ψ=φ−time`,
`a=ψ_time`, `g=∇ψ` and take E,b in this fixed chart.
Write

    d²=a²+|g|²+|E|²+|b|²,        Z=(d²+2a²)/2.

Assume finite total perturbation energy with locally
bounded slice integrals, and let `0<β≤1`. A sufficient
global condition for the estimate below is

    √3 v + 256 sup d ≤ 1−β.

For any Lipschitz center c with `|c′|≤v`, duration `T≥R₀>0`
and the positive relative density H derived below,

    (1/T) ∫₀ᵀ ∫_{|x−c(t)|≤R₀} H dx dt
       ≤ C(β) ℰ (R₀/T)^(β/256),       ℰ=∫H dx.

The condition is sufficient, not optimized. It is on
the whole history, not just the observed core, and uses
the speed of the chosen detector relative to the clock.
The argument does not assume global existence.

### 1. Subtract the clock at the action level

Use `L₀=L−1/4−a`. This removes a constant and a total
derivative. With `j=L₀,a`, `k=L₀,g`, `D=L₀,E`,
`B=−L₀,b`, the perturbation translation currents are

    H=a j+E·D−L₀,              F=a k−E×B,
    p=−j g−D×b,               T_ij=L₀ δ_ij + (b·B)δ_ij
                                      −k_i g_j−D_i E_j−b_i B_j.

Thus `H_t+div F=0`, `p_j,t+∂i T_ij=0`, `j_t+div k=0`
by the equations and both divergence constraints. This
is the finite relative translation current; it need not
have `F=p` after subtracting the clock shift charge.
Use the full AT175 tensor for physical boost balance.
No separately finite integral of a or j is assumed.

Let `y=x−c(t)` and define a scalar multiplier density
and its flux

    V=y·p−ψ j,     J_i=T_ij y_j−ψ k_i.

Then

    V_t+div J=tr T−c′·p−a j−g·k.

The clock shift multiplier is essential: at quadratic
order the right side is exactly `Z−c′·p₂` with
`p₂=−3a g−E×b`, `|p₂|≤√3 Z`. Thus this estimate
does not treat the slow sound and the light characteristics
as the same cone.

### 2. Bound the nonlinear error in the actual currents

Here are explicit conservative estimates. On `d≤1/256`,
in particular `d≤1/16`, write

    L₀=(3a²−|g|²+|E|²−|b|²)/2 + N,
    N=a(a²−|g|²)+(a²−|g|²)²/4 + R/(1−W).

R is the invariant of AT175. The velocity of the clock
is `u_sp/u⁰=−g/(1+a)` with magnitude at most `1/15`.
Its derivative in any unit state variation has norm
below two. With `W₀=(|E|²+|b|²)/2`, the moving energy
formula of AT175 gives `W≤2W₀≤d²`, so the clock and
field domain conditions hold. Also `|∂state W|≤10d`:
in that formula `|δW₀|,|δ(E×b)|≤d`, the Maxwell
spatial stress variation has norm at most `4d`, and
`|δγ²|≤1` at these velocities. Here all state variations
have Euclidean norm one. Since `|X|≤d²/2`, `|δX|≤2d`,
the quotient rule and the explicit clock polynomial give

    |N|≤2d³,        |∂state N|≤10d².

Consequently `|H−Z|≤12d³`, `|p−p₂|≤20d³`,
`‖T−T₂‖≤42d³` in operator norm, and the error in
`a j+g·k` is at most `10d³`. For the virial one can
bound the trace directly: `3N` costs `6d³`, the
`b·δB` net term `20d³`, and the other two contractions
at most `20d³` combined. Hence the total error including
the moving center is at most `76d³≤152d Z`. In particular

    Z/2≤H≤2Z,         V_t+div J ≥ β Z.

Also `|p|,|F|,‖T‖≤10Z`, `|j|+|k|≤6d` by the same
bounds. Spatial cutoffs at infinity in the energy
identity now give conservation of ℰ by the assumed
local time bound. No boundary flux of the infinite
uniform energy was subtracted after integration.

### 3. The clock need not be square integrable

Choose the additive constant so `ψ∈L⁶` on one slice.
Such a representative exists by the homogeneous Sobolev
inequality for `∇ψ∈L²` in three dimensions. On finite
time intervals the difference from that slice is in H¹
by `a∈L²` and the gradient bound, so the same choice
works throughout. Put `ρ=√(R₀²+|y|²)`, `δ=β/256`,
`w=(R₀/ρ)^δ`. As in [AT135](AMT-ROTATION-GAPLESS-CORE.md#3-endpoints-and-interpretation),
integration of `div(w y/ρ²)≥(1−δ)w/ρ²` gives

    ∫ w ψ²/ρ² ≤ 4/(1−δ)² ∫ w |g|² ≤ 16 ∫ w d².

Approximation by compact cutoffs is valid: the squared
gradient error from a cutoff derivative on a radius-L
annulus is bounded by a constant times the squared L⁶
norm there, tending to zero. The unweighted estimate
also holds. No mass term for the clock is introduced.

Integrate the multiplier identity with weight w times
a smooth cutoff χ equal to one through `ρ=L` and zero
beyond `2L`, `|∇χ|≤2/L`. Take `L=2T`. Since the
weights translate with the detector, their error flux
is bounded by

    |J−c′ V|≤20ρ Z+6|ψ|d.

The derivative of w therefore costs at most
`δ(20+48)∫w Z` by Cauchy–Schwarz and weighted Hardy.
This is below `β/2` times the weighted integral; its
portion beyond L is charged to `C(R₀/L)^δ ℰ`. Cutoff
derivatives cost the same exterior order by unweighted
Hardy. Endpoint integrals of `wχ V` cost at most
`C L(R₀/L)^δ ℰ` since `ρw` increases. Time integration
and `w≥2^(−δ/2)` on the observed ball give the claim.

The estimate excludes a positive average core in the
specified regime even in the presence of incoming or
outgoing finite radiation. It leaves fast motion, rare
returns, stronger data and breakdown of smoothness open.
The clock rest frame, solution and detector are transformed
together in a change of observer. Analytic deduction after
`eb76f53`.
