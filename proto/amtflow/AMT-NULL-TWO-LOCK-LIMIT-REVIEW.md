# AT257 · independent audit of uniform tracking

## Freeze

Review [AT257](AMT-NULL-TWO-LOCK-LIMIT.md), draft blob
`51b8b81f41986c44e920207741c99b1820085e8b` against
[AT250](AMT-NULL-TWO-LOCK.md) at `e32d884`. Analytic only.
Require the stated whole-space relative L² estimate on fixed slow
intervals under exactly the stated spatial bounds. Reject if:

1. Reconstructing the full scaled equations leaves a missing order-one
   term, wrong sign, or derivative loss in the claimed remainder norms.
2. Acoustic inversion needs a low-frequency cutoff, prepared mean data,
   or a time estimate not implied by the equations.
3. Either fast primitive loses the required two spatial derivatives,
   or recomputing resonances changes the focusing coefficient.
4. Endpoint corrections or stability constants spoil the uniform
   order-ε bound. Test also the tempting premature mean substitution.

This checks a bath-coordinate estimate for a proposed law only.
Under [relativistic admission](../../.tasks/task-shatter-relativity.md)
no physical run, signal claim or extension through chart exit follows.

## Verdict · pass for the conditional estimate

The frozen text matches `27cce1c`. The key distinction is between
integrating a free acoustic contribution against a slowly varying
amplitude and integrating it against a rotating harmonic. Only the
first operation needs the spatial inverse.

### 1. Reconstruct the parent rows

Use `+` for χ, `−` for φ, `q` for rates, `s` for spatial currents,
and subscripts `m,d` for mean and **full** difference, respectively.
Set `U=D/ε²`, `V=b_G/ε²`. In the [AT229 action](AMT-NULL-TWO-CONE.md)
vary at fixed G for the clock rows: the extra currents are
`−h N_F r+N_p` for φ and `h N_F p` for χ, by differentiating
`F=G−h p∧r`. Thus no Maxwell current proportional to G alone enters
these canonical clock momenta. Using [lower-entry curl signs](AMT-NULL-PUMP.md),
the exact mass-unit equations in X,S are

    ε² J_S = −3Z/2 − div s_d/2,      ε³ Z_S = q_d,
    ε³ B_S = −div s_m,               ε³ L_S = ∇q_m,
    ε³ U_S = −curl H,                ε³ V_S = curl E_G.

Here `g_±=ε²(L±∇Z/2)`; differentiating the Z row propagates difference
compatibility. The curl rows preserve zero divergences, and L remains
curl-free. The lock sources cancel in the B row and their rate work
is `−3z z_t/2`, cancelling the potential energy derivative.

Write `O_k` for bounds in spatial Hᵏ. Smooth inversion near rest gives
bounded rates with `q_±−1=O₆(ε)`. The wedge is `O₆(ε²)` and
`D=E_G+O(F³)` since the overlap starts at degree four. More explicitly
the smooth field inverse vanishes at zero D, V and spatial gradients
for every nearby pair of rates; factoring those inputs gives
`F=O₆(ε²)`. Hence `H−b_G`, `E_G−D` and the extra clock currents are
`O₆(ε⁶)`. No bound on a time derivative of F is needed.

Invert the pressure momentum `q/√(3−2q²+2|g|²)` with
`δ_±=ε²B±εJ`. The result through cubic order is

    q_± = (1+δ_±) √[(3+2|g_±|²)/(1+2(1+δ_±)²)] + O₆(ε⁶)
        = 1 + δ_±/3 − δ_±²/3 + 7δ_±³/27 + O₆(ε⁴),
    s_± = −g_± + O₆(ε³).

All products use H⁶ algebra on deviations, with `∇Z` in H⁶.
Taking sums and differences gives

    ε² J_S = −3Z/2 + ε² ΔZ/2 + O₅(ε³),
    ε² Z_S = 2J/3 + ε²(14J³/27 − 4BJ/3) + O₆(ε³),
    ε B_S = div L + O₅(ε),
    3ε L_S = ∇(B−J²) + O₅(ε²).

Odd terms cancel in the mean rate, giving a stronger last remainder
than required. Rotation cancels the order-one oscillator exactly:
`A_S=e^(iθ)(ΔZ/2+2iBJ−7iJ³/9)+O₅(ε)`. Thus `A` is bounded in H⁶
and `A_S` in H⁵ despite the rapid individual rates.

### 2. Two integrations in time

Put `w=e^(iθ)`. Expanding the rotated right side before changing B
gives the following coefficients of `w^j` apart from the remainder:

    −2    −7i A³/72
     0     i ΔA/6 + i BA − 7i |A|²A/24
     2    −i ΔĀ/6 + i BĀ − 7i |A|²Ā/24
     4    −7i Ā³/72.

For each nonzero j and coefficient f, subtract the S derivative of
`ε² w^j f/(ij)`. What remains is `−ε² w^j f_S/(ij)`, bounded by
`Cε` in H³ since `ΔA_S` is bounded there and `B_S=O₅(ε⁻¹)`.
The primitive itself costs `O₃(ε²)`.

For the zero row write `∇(B−J²)=3ε L_S+εR`. The multiplier of
`∇P`, `P=Δ⁻¹ div`, is the orthogonal projection onto ξ for ξ nonzero.
Homogeneous Sobolev embedding therefore defines `PW` by completion in
L⁶ with `‖PW‖₆+‖∇PW‖_H¹ ≤ c‖W‖_H¹`. Since `B−J²` lies in H¹,
`P∇` returns it exactly; a nonzero spatial constant cannot belong
to L⁶. For fixed ε the L row bounds `L_S` in H⁵, enough to commute
P with the distributional time derivative. In particular

    ‖f PW‖_H² ≤ c ‖f‖_H³ ‖W‖_H¹.

Indeed put undifferentiated PW in L⁶ and the other factor in L³;
when PW is differentiated put its derivative in L² and the other
factor in L∞. This avoids any L² bound on PW itself, which would
fail for longitudinal inputs concentrated near zero frequency.
Consequently

    i BA = i J²A + ∂S(3iε A PL) + iε A PR − 3iε A_S PL

has an `O₂(ε)` bracket and `O₂(ε)` last two terms. The remaining
`i J²A` contributes `i|A|²A/2` and harmonics `i w⁻² A³/4`,
`i w² |A|²Ā/4`. The same primitive rule now costs only `O₃(ε²)`
even in the residual. The net cubic coefficient is `i(12−7)/24`.

**Negative control.** Replacing B by J² also in `i w² BĀ` would
add a false constant `i|A|²A/4`, yielding `11i/24`. Integrating
the missing acoustic derivative by parts there hits `w²` with
`2i/ε²`; the small-bracket argument no longer bounds that error.

### 3. Uniform endpoints

Let C sum all primitives and E all errors. Choose K independent of ε
with `‖C‖_H²+‖E‖₂≤Kε` uniformly. For `d=A−C−a`, retain the actual
cubic difference `|A|²A−|a|²a` and the extra forcing `iΔC/6+E`.
With R₀ bounding both sup norms, put `λ=5R₀²/8`. L² unitarity gives

    ‖d(S)‖₂ ≤ ‖A(0)−a(0)‖₂ + Kε
              + ∫₀ˢ [λ‖d‖₂ + (λ+7/6)Kε] ds.

Hence the desired supremum is at most
`Kε + exp(λS₀)[‖A(0)−a(0)‖₂ + Kε(1+(λ+7/6)S₀)]`.
Both endpoints count. This controls the scaled relative pair only;
neither long-time existence of a uniformly broad parent nor strong
convergence of its acoustic or gauge fields has been established.
