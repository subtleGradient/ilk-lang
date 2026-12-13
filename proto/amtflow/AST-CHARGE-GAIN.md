# Does acoustic amplification survive in finite charged profiles?

## Freeze Q2

Use the [Q1 ground profiles](AST-CHARGE.md) at `M=g=1`, `λ=8`,
both material masses, `α=1/137`, fixed arbitrary finite `τ>0`.
Approach the lower frequency edge at fixed law, not fixed charge.
Predict that actual localized profiles support arbitrarily large
finite-time linear acoustic gain despite leakage. Derive core convergence
without assuming a flat top, test the [resonance inequality](AST-CHARGE-SOUND.md)
at the limiting amplitude, and transfer a compact perturbation by
finite propagation and continuous dependence. Distinguish a family
estimate from instability of any single profile. Analytic only.

## Result · no uniform gain bound over the finite family

For every gain factor N there is a **finite**, localized Q1 solution
and a smooth compact acoustic perturbation for which total linear
acoustic energy grows by more than N at some finite time. The excess
can be measured inside the core. This holds at fixed law for either
mass and each fixed finite positive shear time. The required profile,
perturbation and time may all depend on N. No positive asymptotic
growth rate for any one localized profile follows.

### The plateau is a limit, not an imposed patch

Use the radial decreasing solutions [constructed in Q1](AST-CHARGE.md).
Write `a=M²−ω²`, `a_c=3g²/(16λ)`, `F₀²=3g/(4λ)`. The effective
potential has the exact factorization

    W_a(F) = λ F²(F²−F₀²)²/6 − (a_c−a)F²/2.

The radial equation gives

    (F′²/2−W_a(F))′ = −2 F′²/r.

Regularity at the center and exponential decay imply `W_a(F(0))<0`
for a nonconstant solution. Therefore

    |F(0)²−F₀²| < √[3(a_c−a)/λ].

As `a↑a_c`, the central value tends to F₀, a stationary point of
`W_ac`. On **every fixed ball** the profiles converge to F₀ in C¹:
use `F′(r)=r⁻²∫₀ʳ t² W_a′(F(t))dt` and the uniform bound from Q1.
For example the running supremum of `|F−F₀|` through radius R is
at most `[|F(0)−F₀|+F₀(a_c−a)R²/6] exp(LR²/6)` with L a common
Lipschitz constant for `W_a′` on the bounded range, by Gronwall.
The same integral controls F′. This is not a uniform approximation
on balls growing arbitrarily fast with a. Charge and energy diverge
along this limit since the nonzero plateau fills every fixed ball.

### Growth for the same potential and the same causal margins

For the frozen constants `F₀=√(3/32)`, `ω₀=√(125/128)`.
The uniform limit solves the field equation at frequency ω₀. Use
the [full harmonic elimination](AST-CHARGE-SOUND.md#a-sufficient-band-with-no-rotating-wave-truncation)
with `Ω=ω₀/2`, `b=4/411`, `L_* = 1+bΩ²/(τ⁻²+Ω²)`,
`k=Ω√[(m+1)/L_*]`, `h=F₀/2`. At trial rate `u₀=Ω/20` its bounds give

    B = 9L_*−1−b−F₀ > 7.67,
    |D₁(u₀)| + h²/B
       ≤ b/2 + (1+b)(2/20+1/400) + b/40 + h²/B
       < 0.113 < h.

Thus a real plane mode has rate `u>ω₀/40`, changing sign up to
growth each pump period `P=2π/ω₀`. This is a lower bound for the
**limiting uniform problem**. Throughout the finite profiles
`|F|<1/√8`, so the material front speed is strictly below one,
including at the larger limiting amplitude than the earlier example.

### Compact data and escape

Take the real longitudinal mode in the uniform problem. Its density
increment q is the negative divergence of a periodic displacement
since `k≠0`. Use the compatible velocity and traceless shear stress.
At time zero multiply displacement, velocity and stress by a smooth
cutoff equal to one on radius `2T`, zero beyond `3T`, with derivative
bounded by a fixed constant divided by T. Recompute q from the cut
displacement. These data conserve label number to first order, and
can be realized by a small compact material diffeomorphism with
independent trace-free natural metric increment chosen for the stated
stress. This is a perturbation test of an existing cycle, not birth
from zero memory. Field perturbations and first-order heat are zero.

Take `T=nP` large. The energy initially is at most `C T³`. Inside
radius T at T the uniform-coefficient-in-space solution still equals
the plane mode by finite propagation. The acoustic energy there is at
least `c T³ exp(2uT)` for a fixed `c>0`: the periodic initial energy
density has positive spatial mean and the temporal phase has returned
up to sign. Choose n first, with enough slack to exceed N.

Now fix those data and that **finite** T. In the actual localized
equations the coefficient `K_a=1+F_a(x)cos(ωt)` converges in C¹ on
the whole causal box `|x|≤4T, 0≤t≤T` to `K₀=1+F₀ cos(ω₀t)`.
The difference acoustic equation has zero initial data and extra
momentum source `−∇[(K_a−K₀)q_uniform]`, using the compact-data
uniform solution. Its time-integrated L² norm tends to zero. The
[acoustic energy identity](AST-CHARGE-SOUND.md#where-the-work-comes-from)
with this source gives convergence in energy by Cauchy–Schwarz and
Gronwall, since K stays uniformly positive and its time derivative
bounded. The initial energies converge too. Thus some finite profile
still exceeds N. No artificial reflection, periodic box or assumption
about sound returning from the outer tail enters the argument.

### The gain draws down internal charge

There is a second diagnostic for this specific law. For a smooth
perturbed evolution on a fixed finite time interval with no drive,
let `δ=εq+O(ε²)` and start the fields unperturbed. The exact
[charge balance](AST-CHARGE.md#why-this-is-not-a-protected-species)
gives the coefficient at order ε² of the integrated charge change:

    ΔQ₂ = ∫₀ᵀ∫ ψ_background q²/2.

Since `∂t K_a=−ω ψ_background`, integration over full space gives

    −ω ΔQ₂ = E_ac(T)−E_ac(0) + ∫₀ᵀ∫ σ:σ/(2ατ).

In particular the amplified compact perturbations **remove** charge
at second order for positive ω. The energy on the right includes the
escaping sound through full-space integration, plus irreversible heat.
This is an exact coefficient conditional on smooth dependence and
integrable variations, not a finite-amplitude depletion estimate.
Nonlinear saturation, exact capture and single-profile stability
remain unresolved. Analytic result after `ef00811`.

## Does this also affect the scalar minimizers?

**Yes across large charges**, not necessarily at the specific witness
charge. This deduction uses the [independent fixed-charge result](AST-CHARGE-REVIEW.md)
after Q2. Write `I(q)` for minimum scalar energy at positive charge q
(here q is not the acoustic density increment), `ω₀=√(M²−a_c)`.
For profiles u with `N=∫|u|²` the reduced energy satisfies

    J_q(u) ≥ ω₀² N/2 + q²/(2N) ≥ ω₀ q.

Conversely take amplitude F₀ on a ball of volume `q/(ω₀F₀²)` with a
smooth fixed-width fall to zero outside. Since `V(F₀)=ω₀²F₀²/2`,
the excess over `ω₀ q` is at most `O(q^(2/3))` from the surface layer,
including the change in N. Hence `I(q)/q→ω₀`. All sufficiently large
charges bind and have a radial minimizer by the review. For any such
minimizer put `ω=q/N`. Then

    0 ≤ (ω−ω₀)²/(2ω) ≤ I(q)/q−ω₀ → 0.

Thus `ω→ω₀`, so `a→a_c`. The Q2 center estimate and transfer used only
the radial equation, bounds and this limit. They apply also to these
radial minimizing profiles. Scalar orbital stability and large acoustic
gain can occur for the very same background without identifying Q1's
original constrained-gradient profile with a minimizer.
