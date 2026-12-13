# Independent audit of thermal pressure (AT35)

## Analytic freeze

Target: [AT35](AMT-MEMORY-PRESSURE.md), draft blob `eecaee0` on
`8e7d2b0`, with the [AT34 drive](AMT-MEMORY-HEAT.md) and
[R1 geometry](SC1-RELAX.md). Exact identities on smooth positive
states in flat η, both stated masses, positive finite τ. No numerical
tolerances, campaigns or [physical admission](../../.tasks/task-shatter-relativity.md).

1. Recover the thermal stress and projected balance by independent
   variation. Reconcile signed bath work with proper production in
   moving label volume. Test missing pressure and missing clock factors.
2. Bound the full linear rest flux in every direction, including
   stationary modes and relaxation. Locate the sonic boundary and
   test a compression beyond it. Separate material and optical claims.
3. Reconstruct radial stretch and density from the spacetime label
   map. Check exact reuse of the shot, strict heating versus a null
   shot, holding power and the first free derivative.
4. Check compact reachability against slice charge, exhibit the
   exterior of a deficit map and compare equal spatial force density
   with force per label. Reject any sign inference that changes the
   probe or compares unequal pressures.

An inconsistent identity fails its item; missing continuation or
additional channels stay unresolved beyond the proved domain.

## Verdict after `9d4514a`

**Pass for the stated material model**, reading “fixed spatial force”
as force per unit bath volume at common rest. The exact reset needs
support. The hotter, faster accelerating *isobaric* state is a different
preparation, with a label deficit. Neither is evidence of a freely
propagating nonlinear solution for arbitrarily long times.

### 1. Work: the two histories need different actuators

At fixed entropy, `s p_s=2p` gives `p=A s²`, and `(e/s)_s=p/s²`
gives `e/s=B+A s`. These are two free functions; fixing either one
is a choice. For one label of proper volume `V=1/s`, the new thermal
energy is `θ/V`. Its negative volume derivative at fixed θ is
`H=s²θ`, giving added energy H, pressure H and inertia `2H`.
In particular the lab energy addition is `(2Γ²−1)H`, not H in flight.

With `Θ=∂·u`, memory contributes `−μ tr(Y dev Y)/(2τ)=−Q`
at fixed deformation. The thermal current contributes
`DH+2HΘ=s²Dθ=Q` to the negative u contraction of its divergence.
Omitting its pressure leaves the spurious residual `−HΘ`.
Equivalently `D(sθ)=Q/s−sθΘ` per label. For entropy per label ζ
the temperature is `s θ′(ζ)` and `∂·(sζu)=Q/(s θ′)` where positive.

Thus for prescribed motion `f=∂·T` has `f⁰=v·f_space`.
Integrate the time component after subtracting the uniform exterior.
There is no boundary flux deviation. At both endpoints the spatial
map is identity at rest, with relaxed shape. Writing dN for label count,

    W35 = ∫ dt d³x v·f_space = ∫ dN θ(T)
        = ∫ dN dt Q/(Γ s²) = ∫ dt d³x Q/s,
    W34 = ∫ dN dt Q/(Γ s)  = ∫ dt d³x Q.

Here `dN=Γs d³x` on each moving bath slice and proper time advances
by `dt/Γ`. Q agrees along the two prescribed histories. Their work
difference weights Q by `1/s−1`, with no general sign from positivity
alone. Dropping the clock conversion would insert an extra Γ. The
endpoint identity concerns signed work, including any recovery.

### 2. Acoustic support: linear, about uniform relaxed rest

Use `P=δp=(2p/s)δs+s²δθ`, `K=2p`, `w=ms+K`. This change from
`(δs,δθ)` is invertible. Since Q is quadratic, `δθ_t=0`; it is
the isobaric combination `P=0` that can sit quietly with zero
stress perturbation and velocity. A θ bump at fixed s drives momentum.
The rate of trace-free strain gives
`σ_t=2μ dev sym ∇v−σ/τ`. Pair with `σ/(2μ)`, continuity
`P_t=−K div v` with `P/K`, and momentum with v. For any `a>0`,

    U = (w|v|² + P²/K + σ:σ/(2μ) + a δθ²)/2,
    U_t + div(P v−σ v) = −σ:σ/(2μτ).

For a unit n the squared dual norm pairing the pressure and stress
variables with v in the normal flux is

    K v_n² + 2μ |dev sym(v⊗n)|²
      = (K+4μ/3)v_n² + μ |v_perp|².

These orthogonal coefficients divided by w are the longitudinal
and transverse squared principal speeds; unpaired modes have zero
speed. Cauchy and `2xy≤x²+y²` bound the absolute flux by `c_L U`.
Integration on shrinking balls proves dependence inside the linear
rest cone. Label displacement follows by time integration of v;
its gradient and the strain mismatch recover linear memory locally
given compatible initial data. No elliptic reconstruction is needed.

`1−c_L²=s(m−4αs/3)/w`. For `α=1/137` both masses pass on
`0<s≤1` for finite θ; the margin tends to zero as θ grows at fixed
s. At `s*=3m/(4α)` the front is luminal and at `2s*` superluminal
if extrapolated there. The latter is an algebraic control, not a
reachability claim. Joint Lorentz transformations carry this cone
with u in η. This proves neither a PP light law nor a support bound
through the distorted pulses.

### 3. Return and release

Inverting `R(t,r)` gives radial label derivatives `−R_t/R_r`
in time and `1/R_r` in physical radius. The angular singular values
are `r/R`. Thus the radial entry of the spacetime gradient Gram
matrix is `(1−R_t²)/R_r²`, giving rest stretch `Γ R_r` and
`s=1/[Γ R_r(R/r)²]`. The shot uses that C and `D=Γ∂t|label`.
Changing thermal storage alters neither one nor the metric ODE.
Consequently the [checked AT34 shot](AMT-MEMORY-HEAT-REVIEW.md)
still resets γ exactly. Reshooting on zero *total* radial excess
would include θ and lose this implication.

At a first-pulse maximum with nonzero profile slope, the unequal
stretches at zero velocity exclude `C=I`. Vanishing integrated
production would require `Y=I` throughout by positivity and unit
determinant, hence constant γ and `C=I` throughout. Thus θ is
positive somewhere and compact; the null shot stays cold. Holding
requires `f_space=∇θ` at zero power. Once removed, `T⁰ⁱ_t=w vⁱ_t`
at isotropic rest gives `A=v_t=−∇θ/(m+1+2θ)`, nonzero somewhere.

One further local check on “pressure wave”: for a smooth right
continuation, `s_t=θ_t=θ_tt=0` at release (Q and its first derivative
vanish). Differentiating `∂t(Γs)+div(Γs v)=0` with `Γ_tt=|A|²`
gives `p_tt/(2p)=−div A−|A|²` there. Its spatial integral is
`−∫|A|² d³x<0`. Pressure must start changing; this does not
determine how much energy escapes.

### 4. Equal pressure is not equal density

Stationary memory requires `C=γ` by the determinant constraint.
Then isotropic momentum balance and the cold exterior give
`p=1/2`, hence `s=(1+2θ)^(−1/2)`. A regular orientation-preserving
map equal to identity outside a ball maps that ball onto itself.
On this rest slice `s` is the inverse-map Jacobian, so `∫(s−1)=0`.
Nonnegative θ forces equality pointwise. A compactly supported
change in density alone does **not** imply that map condition.

Indeed the proposed radial inverse map has `L²L′=s r²`, with
`L/r→s(0)^(1/3)` and smooth even extension for smooth radial data.
Outside the spot `L³=r³−D₀`, where `D₀=3∫(1−s)r² dr>0`.
The tail `L−r∼−D₀/(3r²)` carries precisely the missing volume
`4πD₀/3`; setting γ to C relaxes the shape even in this tail.

For equal nonzero force density the hot/cold acceleration ratios
are `(m+1)/(ms+1)>1` here and `(m+1)/(m+1+χ)<1` in R1.
For equal force **per label**, multiply the first ratio by s:
`s(m+1)/(ms+1)<1`. Likewise the held reset has `s=1` but elevated
pressure and inertia, so it cannot serve as the isobaric probe.
The sign reversal requires both the specified forcing convention
and the matched pressure.
