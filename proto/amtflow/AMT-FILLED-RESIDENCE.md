# Can a weak but arbitrarily broad filled texture keep even part of its work?

## Freeze AT289

For [AT287](AMT-FILLED-OVERLAP.md) assume smooth finite
relative work and uniformly small pointwise perturbations
only, no global derivative or radius smallness. Unlike
[AT236](AMT-NULL-TWO-VIRIAL.md), test persistent **partial**
retention by a sublinear radial multiplier. Require explicit
duration scaling, scalar correction and tail control without
an initial spatial moment. Test stationary and uniformly
translating sublight detectors; quantify dependence on
the observer. Analytic OURS comparison only.

## Result · partial retention has a duration bound

Fix `|v|<1` in bath units. For sufficiently weak
pointwise perturbations throughout a smooth interval,
the fraction of total relative work in `|x−x₀−vt|≤R`,
averaged over duration T at least R, satisfies

    mean fraction ≤ C_v √(R/T).

Thus even a small fixed fraction cannot persist for
arbitrarily many crossings. This applies to broad data
and arbitrarily large derivatives, conditional on smooth
weak evolution. It gives neither pointwise decay at every
late time nor a uniform estimate up to light speed.

### 1. Change the observer, including the background

Subtract the cold constant and linear action before
boosting. Write `ψ=(φ−t,χ)` using **bath** t, so the
filled covector is `dt+dψ₁` even in a new frame.
Let `X=(∂tψ,∇ψ,E,b)` in the bath. The subtracted
action is two free scalar waves plus Maxwell plus
a smooth remainder of fourth order. The relative work
e and spatial translation current are those of
[AT236 §1](AMT-NULL-TWO-VIRIAL.md#1-subtract-before-taking-the-moment)
with these two perturbation scalars and unshifted F.
In particular `|X|²/4≤e≤|X|²` on a sufficiently small
closed chart. Total work W is constant by that cutoff
argument, assuming locally bounded work in time.
Take W positive. Choose the L⁶ representatives of ψ
on bath slices as in [AT236 §2](AMT-NULL-TWO-VIRIAL.md#2-restore-the-acoustic-trace).

Boost to the detector frame `(τ,y)` about its center
line. Put `B=γ(1+|v|)`. With Y the derivative and
field slots in this frame, `B⁻¹|X|≤|Y|≤B|X|` by the
boost norms on one- and two-forms. The free action is
unchanged. Write the remainder as N in bath variables,
`K=1+sup‖D⁴N‖` on the chart. Its boosted derivative
is bounded by `KB⁴|Y|³/6`, its value by `KB⁴|Y|⁴/24`.
The transformed constant background is a parameter,
not a reset to detector rest.

### 2. Correct the radial momentum current

In detector coordinates use `a=ψ_τ, g=∇_yψ`,
`π=ℓ_a, j=ℓ_g` for the subtracted action ℓ.
Use `m,T` from AT236, so `∂τ m_l+∂k T_kl=0`.
With `r=|y|`, `s=(R²+r²)^(1/2)`, set

    w=s^(−1/2),     A=y w,     d=∂r(rw)=w(1−r²/(2s²)).

Sum scalar indices implicitly. Take the current

    J⁰=A·m−w ψ·π,
    J^k=A_l T_kl−w ψ·j_k−(∂k w)|ψ|²/2.

Using the scalar equations, its divergence is

    ∂k A_l T_kl − w(a·π+g:j)
      − ∂k w ψ·(j_k+g_k) − Δw |ψ|²/2.

At quadratic order the first two terms give
`d/2` times the squared scalar rates and radial
gradients, and `w−d/2` times squared tangential
gradients. The free Maxwell stress is its energy
times identity minus the two field outer products:
the radial slots have coefficient `w−d/2` and
tangential slots `d/2`. All coefficients are at
least `w/4`. Also

    −Δw = (w/s²)(3/2−5r²/(4s²)) ≥ w/(4s²).

For clarity the nonlinear stress error in Frobenius
norm is at most `4KB⁴|Y|⁴` by the displayed AT236
formula (each constitutive correction is a first
derivative of N). Using `|∇A|≤√3 w`, `|∇w|≤w/s`,
the total error is at most

    10 KB⁴ |Y|² w (|Y|²+|ψ|²/s²).

Thus it suffices to require the bath chart and
`160 K B⁶ sup|X|²≤1` for the divergence to dominate
`w(|Y|²+|ψ|²/s²)/16`. No bound on derivatives of
X or on the size of W enters this absorption.

### 3. Close on bath time slices, not infinite tilted slices

Use a smooth nonnegative radial cutoff equal to one
through `r=L`, zero beyond `2L`, derivative at most
`2/L`, with `L≥R`. Transform the current as a vector
back to the bath; spacetime volume is unchanged.
In detector components

    |J| ≤ C s^(1/2) (|Y|²+|ψ|²/s²)

by the same smallness and the current formula.
At fixed bath time `z=x−x₀−vt` satisfies
`|z|≤r≤γ|z|`. Hence Hardy on each bath slice gives
`∫ |ψ|²/s² dx ≤4∫ |∇_xψ|² dx≤16 W`.
The end fluxes each cost `C B³ √L W` including
the boost of J. The cutoff derivative paired in
detector coordinates costs `C B² W/√L` per bath
time by the same Hardy estimate on the annulus.
This handles the scalar correction even for tails
without finite first moment.

Choose `L=γ T`. In the moving bath ball `r≤γ R`,
so `w≥2^(−1/4)(γ R)^(−1/2)` and `|Y|²≥e/B²`.
Integrating the divergence gives the claimed bound
with `C_v=C B⁵ γ` for a universal C. For instance a
fraction at least h throughout requires
`T/R≤(C_v/h)²` when `T≥R`. The pointwise hypothesis
is essential to this proof. Neither accelerated tracking
nor strong concentration is decided. This is a failure
of sustained weak binding in the comparison, not an
AMT exclusion. Analytic deduction after `b12ba74`.
