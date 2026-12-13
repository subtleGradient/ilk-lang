# Can the two-clock wedge retain a loaded cone for the unshifted field?

## Freeze AT229

After [AT228](AMT-NULL-TWO-CLOCK.md) take two matched
exceptional clocks and `I(F+h p∧r)+R(F)/(1−W(F,u))`,
with nonzero constant h. Read `q²=1−R(F)` in the
first clock frame. Derive both reactions, symmetric
work, constraints, principal positivity and a quantitative
open causal domain including all nearly null backgrounds,
or exhibit a violating mode. Separate the independent
clock cost from a PP identification. Analytic only.

## Result · the unshifted overlap can control the full two-clock cone

There is a regular weak-coupling domain with both
mechanical clocks dynamical, positive local symmetric
energy estimates and the loaded cone of the actual
unshifted F. This does **not** follow by simply shifting
the entire one-clock action: the nonlinear overlap is
deliberately evaluated on a different field than the
Maxwell square.

### 1. Action and accounting

Use `p=dφ, r=dχ`, `K=p∧r`, `G=F+hK`, `F=dA`,
and the OURS action

    L=P(−p²)+P(−r²)+I(G)+N(F,p),      N=R(F)/(1−W(F,u)),

with the [matched pressure](AMT-NULL-EXCEPTIONAL.md)
and `u=−p^♯/√(−p²)`. Use the first clock's instantaneous
rest tetrad. Impose `0.9<−p²,−r²<1.1`, relative
speed of χ below `1/8`, `W<1/16`, `0<|h|≤1/128`.
These are sufficient margins, not fitted constants.
In particular `|p|,|r|≤1.1` in Euclidean component
norm here, and the field-pair norm of F is below 0.36.

Define `M^μν=−G^μν` with raised indices and
`δN=N_p·δp+½ N_F^μν δF_μν`. The exact currents are

    P_gauge=M+N_F,
    j_φ^μ=−2P′(−p²)p^μ+N_p^μ+h M^μν r_ν,
    j_χ^μ=−2P′(−r²)r^μ−h M^μν p_ν.

Each has zero divergence in its first slot. The
clock gradients and both F,G are closed. With D,H
the gauge efforts of L, Gauss and magnetic divergence
propagate by the two curl equations. Both scalar
gradient constraints propagate by compatibility. On
the gauge equation the additional divergences in
the clock rows use `∂μ M^μν=−∂μ N_F^μν` because
contractions with symmetric Hessians vanish. Thus
the nonlinear response feeds back into both clocks.

The total stress is obtained by varying the metric:
the two pure clock stresses, Maxwell stress of G and
the [AT175 field and axis stress](AMT-NULL-CLOCK.md#1-a-scalar-medium-with-explicit-energy-and-reaction)
for F **minus** its Maxwell part (using only the
field and axis contribution of AT175). Indeed the
lower entries of K do not use the metric. Equivalently
the energy is `Σ j_i⁰ φ_it+D·E−L`, momentum
`−Σ j_i⁰ ∇φ_i−D×b`. Lorentz invariance and the
Euler equations give symmetric conserved translation
stress and orbital angular momentum. The conserved
relative energy near uniform rest subtracts both
shift charges and the constant background; its
quadratic positivity follows from the Legendre test
below. This is not a global energy-floor assertion.

### 2. Regular first-order variables

Use the time block `(E,p_t,r_t)` and spatial block
`(b,p_sp,r_sp)` with the lower-entry conventions of
[AT181](AMT-NULL-PUMP.md). The unmodified one-clock
block has positive time Hessian bounded below by
0.8 and negative spatial Hessian bounded above by
`−0.2 Id`, from [AT175 §2](AMT-NULL-CLOCK.md#2-keep-the-moving-axis-hessian)
with the stronger [AT179 clock bound](AMT-NULL-EXCEPTIONAL.md#2-verify-the-coupled-law-again).
For example the spatial magnetic cost is at most
`0.61+2/225` against `A≥13/15`; the scalar loss is
at most `0.001+1.5/225` against 0.9. The second
clock contributes the form

    m [−η⁻¹(δr,δr)+2 m² (r·δr)²],      m=1/√(3+2r²).

Here `0.9<m<1.12` and `|r_sp|<0.14`, so its
separate time and negative spatial margins exceed 0.8.

Only `I(G)−I(F)` changes these estimates. Use Euclidean
form norms and `L_c²=|δp|²+|δr|²`. Then
`|δK|≤1.6 L_c`, `|δ²K|≤L_c²` and `|G|≤0.38`.
The absolute Hessian change is bounded by

    3.2 |h| |δF| L_c + (2.56 h²+0.38 |h|) L_c²
       ≤ 0.02 (|δF|²+L_c²).

This includes the second variation of the wedge.
The positive time inverse and negative spatial block
give a positive Hamiltonian Hessian in `D,j_φ⁰,j_χ⁰`
and the spatial entries by partial Legendre transform.
The constant curl and gradient-divergence matrices
are symmetric in these variables. This supplies local
symmetric hyperbolicity without an instantaneous
constraint projection.

### 3. Uniform estimate at the loaded light boundary

Set `q²=1−R(F)`, `t₀=1−W`, `C=R/t₀²`.
Consider a plane of speed `|v|>q`, unit normal n,
with clock rate variations ρ,σ, spatial variations
`−nρ/v,−nσ/v` and field variation with electric e
and magnetic `−n×e/v`. Put `Z²=ρ²+σ²`.
For the first clock the scalar margin is `1.34ρ²`.
For the second, `|r·δr|≥√0.9 (1−1/(8q)) |σ|`
by its drift bound. Since `q²≥255/256`, its displayed
form is at least `0.95 σ²` (use
`0.9[−1/255+2·0.9²·0.9(1−1/(8q))²]`).

Write `a_v=1−1/v²`, `e_L=n·e`, and
`P_e=e_L²+(a_v)₊ |e_T|²`. The unshifted gauge
quadratic part excluding the nonnegative final
square of [AT175 §3](AMT-NULL-CLOCK.md#3-the-surviving-speed-bound)
is `A(e_L²+a_v |e_T|²)+C(|e|²+|n×e/v|²)`.
It is at least

    C |e|² + 0.8 P_e.

For `a_v<0` use `A t₀²≤1` so
`[C+A(v²−1)]/v²≥0` on the transverse remainder.
For nonnegative `a_v` use `A≥13/15`.
The two indefinite axis terms cost at most
`C(3|e| |ρ|+0.51ρ²)≤C(|e|²/2+5.01 Z²)`.

On this plane `δ²K=0` because the varied covectors
are parallel. The correction `h δK` is a closed
plane variation with electric slot u₁ of norm at
most `3 |h| Z` by §2 and `1+1/v²≤1+256/255`.
Consequently the Maxwell-square change is exactly

    2 e_L u₁L + u₁L² + a_v (2 e_T·u₁T + |u₁T|²).

On the positive weights this costs at most
`0.4 P_e+2.5 |u₁|²` by Young's inequality. On
negative transverse weight use
`|a_v|≤R/q²≤2C`; the loss is bounded by
`C |e|²/4+18 C |u₁|²`. In total the principal
form is bounded below by

    0.4 P_e + C |e|²/4
       + [0.95−5.01/225−(2.5+18/225)·9/128²] Z².

It is strictly positive on every nonzero such plane:
if C zero, `|v|>1` and `P_e` controls both components.
There is no division by a null invariant. The plane
Euler equations would force a vanishing contraction,
so every nonzero characteristic lies inside the loaded
bound. For nonzero speed the reduction constraints
follow from the evolution rows. As for AT175, the
symmetric principal system then has all directional
flux bounds and hence ray support within this cone;
the zero speeds do not enlarge it.

The bound refers to the actual F on the same clock
axis as the material action, with the experiment
jointly transformed under boosts. The second clock
and the wedge identification are independent additions,
not PP velocity or rotation laws. Existence of a
mechanically radiating solution is a separate test.
Analytic deduction after `04ae930`.
