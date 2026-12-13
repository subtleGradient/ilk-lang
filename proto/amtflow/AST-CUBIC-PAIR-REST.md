# What if the prepared pair really has zero total momentum?

## Freeze CI5

The [CI3 audit](AST-CUBIC-PAIR-WORK-REVIEW.md) finds nonzero total
momentum at quadrature. Test a different preparation: keep the same
bath-slice field values, prescribe total charge twice the isolated
value and zero scalar momentum, minimize kinetic energy over rates.
Predict a distinct quadrature mismatch, with positive separation
force from the constrained energy and negative midpoint pressure.
Check charge flux, initial core drift and leading acceleration.
This is not a joint boost. Use the same flat relativistic law and
constructed branch as [CI1](AST-CUBIC-PAIR.md); no physical run.

## Result · both subleading signs reverse, the mismatch remains

At quadrature a preparation with zero total momentum has **inward**
initial pressure at the midpoint, but **outward** force inferred from
the separation derivative of its energy. The leading harmonic at
general phase survives. The local cores can drift together even with
zero total momentum because the intervening field also carries momentum.

### 1. Change the prepared rates, not the observer

Use the [CI3 notation](AST-CUBIC-PAIR-WORK.md) and real L² inner
product on complex fields. Put `u=L+exp(iθ)F`, `s=sin θ`, `c=cos θ`,
`x=x₁`, `B=⟨iu,u_x⟩=−2sS′`, `G=‖u_x‖₂²`, `G₀=‖F_x‖₂²>0`.
By transverse reflection both `iu,u_x` are orthogonal to the other
two translations. Also

    G=2G₀−2cS″,     N=‖u‖₂²=2N₀+2cS,       K=N−B²/G>0.

Indeed equality in Cauchy–Schwarz would require `u_x` a constant
real multiple of `iu`, incompatible with nonzero finite mass.
The unique least-norm rate h with `⟨iu,h⟩=2q₀` and `⟨∇u,h⟩=0`
is the rescaled orthogonal projection

    h=iΩu+b u_x,       Ω=2q₀/K,       b=−Ω B/G.

This changes physical Cauchy data. No velocity or signal-speed
interpretation of b is needed. Compared to the fixed-charge rate
`iω_D u`, the extra energy is strictly positive when B is nonzero:

    W_rest−W_fixed=(2q₀)² B²/(2 G K N).

Write `t=exp(−κD)` here only, not elapsed time. From the
[overlap identities](AST-CUBIC-PAIR-WORK-REVIEW.md#L54),
`B~4πs A² t` for fixed nonzero s, `G→2G₀`, `Ω−ω_D=O(t²)`.
The extra energy and its D and θ derivatives are `O(t²)`:
`S‴=O(t)` follows by differentiating the exact radial equation for S.
Thus the leading negative gradient in CI3 is unchanged. At quadrature
G and N are constant along the D path and `B′~−κB`, so

    −∂D W_rest ~ +(8π²κω² A⁴/G₀) t².

The [invariant mass comparison](AST-CUBIC-PAIR-WORK-REVIEW.md#invariant-mass-at-the-same-total-charge)
instead removes drift energy from the original four-momentum and
gives the opposite sign. Constrained minimization at fixed spatial
field is not that operation.

### 2. Direct stress and charge measurements

Use `a=D/2`, plane values f,d as in [CI1](AST-CUBIC-PAIR.md).
The initial charge current depends only on u and is unchanged.
Only time kinetic energy changes the normal pressure relative to CI3:

    ΔP′ = (Ω²−ω_D²)(1+c)∫f² + 2Ω b s ∫fd + b²(1−c)∫d².

The cross term has a definite negative sign for large D and `s≠0`.
At quadrature `b~−2πωs A²t/G₀`, `∫fd=πaF(a)²~2πA²t/D`;
the other two terms cost `O(t³/D)`. The original positive pressure
was only of order `t²/D³`. Hence at either quadrature

    P_right′(0) ~ −(8π²ω² A⁴/G₀) t²/D.

The ratio of the energy-inferred force to the measured pressure
is asymptotic to `−κD`. No exact matching is restored by setting
total momentum to zero. The charge rate remains of order `t/D`.

### 3. What moves locally?

For [CI2's right center](AST-CUBIC-PAIR-CORE.md) the initial drift
now has a larger term. In a fixed right window the added momentum
density is `−b Re(u_x* ∇u)` plus the frequency correction. On
dividing by t the distant field disappears, since its local size
is `O_R(t/D)`. Pairing with `∇(y₁w)` and then sending the window
radius to infinity therefore gives

    E_single X_R′(0)/t → 2πωs A².

The left core has the **same** leading drift. Together the added
core momenta cancel the original `−4πωs A²t` in the full integral.
The isolated center denominator is not shifted at first order by
the real translation derivative orthogonal to the imaginary rate.

For acceleration at the initial instant, `u_tt` depends only on u.
Thus the change to `p_t` is just `−∇Δ(|h|²/2)`, with Δ here denoting
the difference from the original rate, not a Laplacian. The pure
isolated frequency change is radial and integrates to zero against
the center test. All remaining changes are `O_R(t²+t²/D)` in the
tested first moment: the linear b term requires both profiles and
the squared b term costs `O_R(t²)`. Denominator derivative products
are `O_R(t²)` since the isolated unperturbed numerator and its
derivatives vanish. This is `o_R(t/D)` and leaves the CI2 leading
initial acceleration intact. At quadrature the leading acceleration
is zero; neither pressure sign determines the next local coefficient.

These comparisons test how the phase-dependent signal depends on
preparation. They do not extend [mechanical reachability](AST-CUBIC-PAIR-DRIVE.md)
to these adjusted rates. Analytic result after `d1f1adb`.
