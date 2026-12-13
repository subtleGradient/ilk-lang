# Can a turning detector follow work missed by straight tracks?

## Freeze AT290

In the [AT289](AMT-FILLED-RESIDENCE.md) comparison test
all absolutely continuous bath tracks with uniform
speed bound V below one, including tracks chosen after
seeing the solution. Seek a decaying mean fraction
uniform in trajectory, explicit speed dependence and
no acceleration or derivative smallness. Account for
time derivatives of the scalar correction and cutoff.
Do not assume independent segments have independent
work budgets. Analytic only.

## Result · even a track selected after the fact cannot keep a fixed share

For the same smooth finite-work comparison use the bath
chart and K of [AT289 §1](AMT-FILLED-RESIDENCE.md#1-change-the-observer-including-the-background).
Write `h=1−V>0`, `α=h/32`. For `T≥R` and
`K sup|X|²≤h/256` the mean fraction is bounded by

    (C/h) (R/T)^α

uniformly over all the stated tracks. The constant C
is universal. This sacrifices the faster straight-track
bound to handle arbitrary turns. It says nothing uniform
at the light-speed endpoint.

### Translate the weight, not the observer

Use the bath translation current and scalar correction
of [AT289 §2](AMT-FILLED-RESIDENCE.md#2-correct-the-radial-momentum-current)
with `y=x−z(t)`, `r=|y|`, `s=√(R²+r²)`, `w=s^(−α)`,
`A=y w`. There is no change of frame. The exact extra
terms in the divergence at almost every time are

    A_t·m − w_t ψ·π.

Only first derivatives of the track occur. The spatial
Jacobian of A has eigenvalues w tangentially and
`d=w(1−αr²/s²)` radially. Thus `|A_t|≤Vw`,
`|w_t|≤αw/s` and

    −Δw = α(w/s²)(3−(2+α)r²/s²) ≥ α(1−α)w/s².

Put `U=|X|`, `P=|ψ|/s`. The stationary quadratic
terms contribute at least
`w[(1−α)U²/2+α(1−α)P²/2]` by the same radial
and tangential split. Free momentum has magnitude at
most `U²/2` by the product bound on scalar rates times
gradients and on the Poynting vector. The free time
correction costs at most `α w PU`. Using
`PU≤2U²+P²/8`, this leaves at least

    w[(h/2−5α/2)U² + α(3/8−α/2)P²].

For the nonlinear errors retain the α in both weight
derivatives. With `|DN|≤KU³/6`, `|N|≤KU⁴/24`,
the stress error is bounded by `4KU⁴`, momentum error
by `KU⁴/3`. Contracting against `∇A,A_t` and including
the scalar trace correction costs at most `9wKU⁴`.
The two differentiated scalar weights cost together
at most `αw K U³ P/3`. Thus the total loss is at most
`10 w K U²(U²+αP²)`. Under the stated threshold
the divergence dominates `w(h U²+α P²)/4`.

### One budget for the entire track

Cut off at `r=T` through `2T` as in
[AT289 §3](AMT-FILLED-RESIDENCE.md#3-close-on-bath-time-slices-not-infinite-tilted-slices).
Both spatial and time cutoff derivatives are at most
`2/T`. The current is bounded by
`C s^(1−α)(U²+P²)`. Hardy centered at z(t) bounds
the spatial integral of `P²` by `16 W` at every t.
Thus the two end terms and the entire integrated cutoff
error together cost `C T^(1−α) W`. The Lipschitz
weights admit the divergence identity by weak product
rule on this bounded spacetime region. In the detector
`w≥2^(−α/2) R^(−α)` and `U²≥e`. Division by TW
now gives the claim. In particular taking the supremum
over admissible tracks **after** averaging preserves
the estimate; independently teleporting the center
at every time does not follow. No bound is asserted
after loss of smoothness or exit from the weak chart.
Analytic deduction after `f82ffbc`.
