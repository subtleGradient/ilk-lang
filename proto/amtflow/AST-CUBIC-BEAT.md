# Do unequal cycles actually transfer charge downhill?

## Freeze CS2

Use [CS1](AST-CUBIC-SPECIES.md) and [CI1](AST-CUBIC-PAIR.md).
Take two different minimizing charges, larger on the right, starting
in phase with their own proper frequencies. Predict initial transfer
to the larger cycle's half-space from the frequency difference.
Test an entire beat period on the actual nonlinear equation, initial
zero total momentum, signed energy transport, reversed phase, and
whether any leading net transfer persists. Keep unequal tail exponents,
the two fixed charges before separation grows, and the distinction
between local absorption and a current in the gap. Analytic only.

## Result · initially downhill, then back again at leading order

Assume the [frequency ordering](AST-CUBIC-SPECIES.md) for attained
charges `0<q_L<q_R`. In the same flat relativistic bath put their
centers at `∓a e₁`, `D=2a`, with rest frequencies `ω_L>ω_R>0`.
Write `δω=ω_L−ω_R`, `κ_i=√(M²−ω_i²)`, so `κ_L<κ_R`. Use as data
the values and time derivatives at zero of

    u_s=exp(iω_L t)L + exp(iω_R t+iθ₀)R,

where L,R are the translated real profiles. Only the initial data
are summed. At `θ₀=0,π` the rate is imaginary and the field real,
so initial momentum density vanishes everywhere. The isolated charge
labels do not add exactly: the total charge includes
`(ω_L+ω_R)cos θ₀ ∫LR`. No switch to a new frame or adjustment of
the frequencies is made. As in CI1 the resting material and zero
heat are exact, the scalar stress is conserved and the signal cone
is that of η. The proper frequencies are those of the two isolated
solutions, not fixed constraints on the nonlinear evolution.

### Currents

On `x₁=0` put `r=√(a²+|x⊥|²)`, `f_i=F_i(r)`, `d_i=−aF_i′(r)/r`.
The left derivative is `−d_L`, the right one `d_R`. Let `θ=θ₀−δω t`.
For the comparison sum the rightward fluxes of charge and energy
are `−sin θ` times, respectively,

    f_L d_R + f_R d_L,       ω_L f_L d_R + ω_R f_R d_L.

These follow from `−Im(u* ∂₁u)` and `−Re(u_t* ∂₁u)`. Their plane
coefficients C and B obey

    C = −2πa ∫ₐ^∞ (F_L F_R)′ dr = 2πa F_L(a) F_R(a)
      ~ 2π A_L A_R exp[−(κ_L+κ_R)a]/a,
    B/C → (ω_L κ_R+ω_R κ_L)/(κ_L+κ_R).

The ratio follows uniformly for `r≥a` from the [radial tails](AST-CUBIC-PAIR.md#2-exact-slice-and-asymptotic-coefficients).
Thus the leading energy per transferred charge lies strictly between
the two isolated frequencies. It is not either cycle's energy
derivative alone. The other half-space gains the opposite amount.

### Nonlinear error over a beat

Fix `H=2π/δω` before increasing D. At each plane point on that
slab the two isolated waves and their first derivatives on the
backward cone are bounded by `C_H f_L` and `C_H f_R`. The exact
nonlinear residual of the sum contains both fields, hence is bounded
with its first derivatives by `C_H f_L f_R(f_L+f_R)`. Using only
the cube of the larger tail could lose the whole signal. The
[zero-data retarded estimate](AST-CUBIC-PAIR.md#3-a-finite-impulse-not-just-the-initial-derivative)
gives the same product bound for the actual difference and its
first derivatives. The flux errors are therefore bounded by
`C_H f_L f_R(f_L+f_R)²`. Their integrals are
`O_H(C [F_L(a)+F_R(a)]²)`: integrate with `2πr dr` and use
the exponential tails to bound `∫plane f_L f_R=O(C)`.

Let `ΔQ_+,ΔE_+` be changes since zero in the right half of the
actual solution. Uniformly on this fixed beat,

    (ΔQ_+,ΔE_+) = (C,B) [cos θ₀−cos(θ₀−δω t)]/δω
                    + O_H(C [F_L(a)+F_R(a)]²).

In particular at initial alignment the first half beat transfers
`2C/δω+o(C)` to the larger side. At initial opposition it transfers
the opposite amount. Even the initial curvature at alignment is
exactly `Q_+″(0)=δω C`, because the first time derivative of the
charge current uses only the specified data. At the full beat the
leading transfer is zero for **every** phase. The error is a bound,
not a nonzero secular rate. There is no limit here uniform as the
two frequencies approach each other.

### A spatial falsifier of the absorption interpretation

Move the dividing plane a fixed distance b to the right. Its normal
distances from the centers are `a+b,a−b`. The new charge coefficient
divided by C tends to `exp[(κ_R−κ_L)b]`, rather than one. Indeed
set the transverse radius to `√a z`. The two distances become
`a±b+z²/2+o(1)` at each fixed z, and the normal direction cosines
tend to one. After factoring out the original central exponential
and powers of a, the radial integrand is bounded by
`C_b z exp[−c min(z²,z)]` for large a by the distance formula.
Dominated convergence gives the stated ratio. The nonlinear
comparison above applies to this plane too.

Thus a layer of fixed thickness between two remote planes can
account for a leading change of charge. This is not an irreversible
transfer measurement at either core. For fixed H the right core
sees an incident left tail of order `exp(−κ_L D)/D`, while the
left core sees `exp(−κ_R D)/D`. Neither has the midpoint exponent.
The energetic preference of CS1 alone does not supply a one-way
growth mechanism. Analytic result after `2e84fdd`.
