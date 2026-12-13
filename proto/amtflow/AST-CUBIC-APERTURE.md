# How much work can actually reach one candidate core?

## Freeze CS7

Localize the [Q3 conversion estimate](AST-CHARGE-COST.md) to a
backward light cone in the proposed flat bounded C3 law. Require a
proof that the **relative** material flux cannot outrun light in a
specified small neighbourhood, including anisotropic stress and heat.
Use the conserved exchange, not a claim about characteristic speeds
alone. Predict a finite-time prelaunch exclusion for all target
locations from compact power envelopes or neutral Cauchy energy,
without assuming global binding, a fixed center or negligible work
outside the cone. Analytic only.

## Result · a local work and time exclusion

Fix a target ball of radius r at lab time T in the far-rest flat η
frame, `c=1`. No fixed trajectory is required. Only recoverable
energy initially in the enlarged ball of radius `r+T` and mechanical
power in its shrinking light cone can supply scalar energy there.
Even that budget cannot convert arbitrarily fast. This is a
necessary condition for a target **energy**, not a binding criterion.

### 1. A pointwise flux certificate

For [bounded C3](AST-CUBIC.md), `α=1/137`, either mass, require on
the cone

    |δ|≤1/100,   |q|≤1/100,    spectrum(B_el) ⊂ [9/10,11/10],
    χ≥0.

Here `q=Γv` is the spatial four-velocity, not internal charge,
`δ=s−1`, `w=m+1`. These are sufficient proof bounds, not numerical
limits imposed on states. The shape is the positive symmetric
[rest tensor](SC1-RELAX.md#L112) of determinant one in rotation-free
boost axes. Write `Z=dev B_el`, `Φ=(tr B_el−3)/2`, `p_e=αs²`,
and H for the interaction. The domain lies inside the proven
acoustic margins; signal support alone would not imply the following
energy inequality.

Subtract the constant bath and excess label current as in
[the lab budgets](SC1-RECURRENCE.md#4-lab-budgets-without-assuming-label-compensation),
then subtract `sχu` as in [CP5](AST-CUBIC-HEAT-TRACK.md). The
remaining thermal term is `sχΓ(Γ−1)(1,v)`, future causal. Excluding
that term temporarily, the material density D and flux J are

    D = δ²/2 + H + p_e Φ
        + s(m+s+H_s)|q|² − w s(Γ−1)
        + p_e (2Φ|q|²−qᵀZq),
    J = s[Γ(δ+H_s)+w(Γ−1)]q + 2Γp_e Φ q
        − p_e [I+qqᵀ/(Γ+1)] Zq.

These follow by boosting the rest stress, including the interaction
pressure `sH_s−H`. In particular density is proper, not the
spatial determinant. Since `|H|≤0.0034 δ²`, `|H_s|≤0.0101|δ|`,
`Γ−1≤|q|²/2`, `Γ≤1.00005`, `‖Z‖op≤0.2`, one obtains

    D ≥ 0.496 δ² + 0.72 |q|² + p_e Φ,
    |J| ≤ 1.022 |δ||q| + 0.011 |q|² + 0.021 p_e Φ
          + Γ p_e ‖Z‖op |q|.

For instance the kinetic coefficient before the Z correction is
at least `0.99(0.75−0.01−0.000101)`. The scalar function
`x−1−log x` has second derivative at least `1/1.1²` here. Summing
over eigenvalues and using unit determinant gives `|Z|²≤4.84 Φ`
in Frobenius norm. Young's inequality spends `0.496 δ²` and
`0.5 p_e Φ` on the two cross terms, with total velocity cost
including the explicit term at most

    1.022²/(4·0.496) + 0.011 + 4.84 Γ² p_e/2 < 0.56.

Thus `|J|≤D`. Restoring the thermal remainder preserves causality
and the density lower bound. Denote this recovered material current
by `(D_m,J_m)`. The discarded rest heat has not disappeared:
the scalar plus recovered current has divergence `f⁰−R_loss`,
where `f⁰=v·f_sp` is lab mechanical power and `R_loss≥0` is R1
production. The scalar current alone is future causal by positive
V and Cauchy–Schwarz.

### 2. Shrinking balls and conversion

Let `C_t=B_{r+T−t}(x₀)`, `E(t)=∫_{C_t}ρ_scalar`, and set

    W = ∫_{C_0}(ρ_scalar+D_m) + ∫₀ᵀ∫_{C_t} max(f⁰,0).

The positive part bounds supplied work; the exact balance uses signed
power. It is not a repair of the state or a replacement for recording
net work. Integrating on the shrinking balls loses outward terms
`ρ+J·n≥0`. Hence `E(t)+∫_{C_t}D_m≤W`, even if much larger energy
is present beyond the cone. Scalar energy can grow only by its
material source. For `d(t)=sup_{C_t}|δ|`, the [Q3 exchange](AST-CHARGE-COST.md#3-time-and-compression-must-also-be-available)
now gives

    E′ ≤ √(2/0.496) d² √(1/9+d²/16) √[E(W−E)].

There is deliberately no absolute value on the left: scalar energy
can exit the shrinking region rapidly. Starting from zero fields,
reaching any `0<E_req≤W` in the terminal ball requires

    arcsin √(E_req/W)
        ≤ (1/√(2·0.496)) ∫₀ᵀ d² √(1/9+d²/16) dt.

Use interior levels and continuity at both endpoints. If W vanishes
or is below the request, the target is impossible without division.
With initial field energy use the difference of the two arcsines.
The radius shrinks at light speed, not the material or pattern speed.

### 3. What is decidable before a launch?

Given a prescribed spatial force envelope `|f_sp|≤F`, replace the
power term by `0.01 F` and d by `0.01` for a conservative test on
this domain. For each possible center integrate the initial energy
and envelope on its own cone, or use an upper bound on the supremum
of those budgets. A sufficient exclusion for all centers follows
if even that largest budget fails the necessary inequalities. For
example with zero fields, no drive after time zero and initial
recoverable density at most e₀, the uniform budget is at most
`(4π/3)(r+T)³ e₀` regardless of total occupied volume. At half
conversion of the cone budget the time must be at least

    (π/4) √(2·0.496) / [10⁻⁴ √(1/9+10⁻⁴/16)]

in the fixed normalized units. This uses only the domain and local
energy, not small derivatives or a global scattering assumption.
For a known moving reference the requested energy must be its
actual lab ball integral, not its entire boosted energy assigned to
a finite ball. For unknown structures no universal r or E_req is
inferred. If the domain fails before T the exclusion is unresolved
beyond that event. Analytic result after `e217897`.
