# Can higher derivative work rescue the transverse light pair?

## Freeze AT172

Complete the [AT171](AMT-REACTION-TWIST.md) work test for
nonnegative nonzero finite polynomial outgoing symbols.
Keep the [AT170](AMT-REACTION-PRODUCTION.md) scalar blocks.
Test highest derivative weight, chiral lower terms, work
with no gradients, and the exceptional first-gradient
cancellation. Require compact profile witnesses and separate
finite-frequency restrictions. Analytic only.

## Result · higher derivative work fails; one no-gradient corner remains

Keep the launch and evolution assumptions of
[AT170](AMT-REACTION-PRODUCTION.md), including freely
preparable signed scalar data, but let the outgoing
quadratic work be any nonzero nonnegative integrated
constant-coefficient finite-jet form. The other nonlinear
work terms may still be arbitrary smooth finite jets.
The exclusion covers all positive derivative orders and
also gradient-free work without resonant scalar production.
It leaves one combination of hypotheses open.

### 1. Classify only the leading symbol

Eliminate time derivatives by the linear evolution in
the quadratic form (or use the quadratic part after
elimination). Average the conserved work over rotations
about n if necessary. A nonnegative nonzero form stays
nonzero under this average. Its variational operator on
the outgoing transverse plane is a self-adjoint polynomial
in `∂x` with scalar even coefficients and multiples of
J at odd orders, `J h=n×h`. This follows from commuting
with rotations and integration by parts. Its Hermitian
Fourier symbol is positive semidefinite at every real
frequency, as tested by cutting off long sinusoids with
either circular polarization. A highest odd term would
have eigenvalues of opposite signs at high frequency.
Thus the highest order is even, say `2N`, with term

    (−1)^N μ_N I ∂x^(2N),     μ_N>0.

Quadratic work between distinct transport speeds vanishes
as in [AT168](AMT-REACTION-BIDIRECTIONAL.md#3-why-the-other-modes-cannot-pay-at-this-order);
quadratic transverse–scalar terms vanish by rotation.
For `N=1` the entire symbol is exactly the handed class
of [AT171](AMT-REACTION-TWIST.md). The rest of this
argument uses a fixed, nonturning polarization h.

### 2. What survives the scalar plateau test

Use the notation `f=b s²+d s p+c p²`, `p=s_x` and
`l,m,M,G` of [AT170 §1](AMT-REACTION-PRODUCTION.md#1-coefficients-and-two-launch-identities).
For general outgoing work the reverse coupling projected
on h is still `s(lᵀ z+mᵀ z_x)`. Its **perpendicular**
component may also contribute to work through odd
derivative terms. On a constant scalar plateau each
such pairing integrates to zero because
`∫s ∂x^(2j+1)s=0`. The even terms give, for every s,

    l Σ_{j=0}^N μ_j ∫ |∂x^j s|²
       + M b ∫ s² + M c ∫ p² = 0.

For `N≥2`, dilation forces `l=0`, then `b=c=0`.
The remaining pressure forcing d vanishes in resonant
rows by the principal bound. On the slower blocks use
the compact local preparation `Z=−G⁻¹ d s²/2` of
[AT169](AMT-REACTION-COMPRESSION.md). There is no
constant return to account for in this case.

For `N=0`, `M c=0` and `M b=−μ₀ l`. Here a resonant
source b is not eliminated by the plateau identity alone.
One needs a separate argument for that endpoint.

### 3. The highest-weight test for `N≥2`

On the prepared profile the translated scalar rate has
no order-two term. Thus at quartic order the work test
is solely the outgoing quadratic variation paired with
the effective cubic vector rate. The longitudinal coupling
and its preparation have the same speed correction as
in AT169. In particular the h projection of that cubic
rate contains `C p³` with `3C≥1/a` by the node test.
At spatial derivative weight `2N+3` no other term can
contribute. Dilation therefore requires

    μ_N C ∫ (∂x^(2N)s) p³ dx = 0

for every smooth compact s, up to an overall sign.
Even the largest odd work coefficient has one derivative
too few. To see the integral is not identically zero,
put `m₀=2N≥4`. Its Euler derivative is

    ∂x^m₀(p³) − 3 ∂x[(∂x^m₀ s) p²].

The highest derivative cancels. The coefficient of
`∂x^m₀ s` is `6(m₀−1)p p_x` by the product rule;
no lower term can cancel it for arbitrary jets. Prescribe
these jets by a polynomial times a cutoff and vary by
a compact bump where the Euler derivative has fixed
nonzero sign. Either the original or a nearby varied
profile has nonzero integral. This contradicts the node
bound. At `m₀=2` the original integral is a boundary
term instead, explaining the need for the separate
first-gradient analysis.

### 4. No-gradient work and a resonant source

For `N=0` one need not prepare any scalar field. Launch
`z=v=0`, `u=s h` with an overall small amplitude. At
quartic order the direct outgoing work gives `μ₀ C∫s p³`
at weight three. However the cubic scalar variation
paired with `b s²+d s p` could also contribute. For the
strictly slower part use the [AT170 preparation](AMT-REACTION-PRODUCTION.md#2-a-preparation-with-a-return-outside-the-wave)
instead, leaving resonant production `b_res s²`. A
general cubic energy variation in these resonant entries
is not fixed by quadratic conservation.

In the absence of resonant production,
AT170 applies with `ν=0`: the only weight-three term
is `μ₀ C`, impossible. With resonant production and
no derivative work the above calculation leaves an
uncontrolled term: a cubic density containing a resonant
scalar times `u_x·u_xx` would give the integral
`∫s² p p_x=−∫s p³` in this pairing. This observation
alone neither conserves work on other data nor supplies
a physical law. In particular no-gradient quadratic work
cannot uniformly dominate the slip square for arbitrarily
short-wavelength outgoing data.

The test requires unrestricted compact profiles and
arbitrarily small amplitudes at each fixed scale. An
effective band-limited description with a restricted
preparation space is not ruled out by the symbol argument.
All statements refer to the exact cold coefficients in
the jointly transformed AT168 launch apparatus. Analytic
deduction after `eb08c48`.
