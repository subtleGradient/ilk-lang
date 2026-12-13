# AT246 · independent audit of straight-tube residence

## Freeze

Review [AT246](AMT-NULL-TWO-TUBE.md), working-tree blob
`08c134e09c03204ee31eddc5780d37906d8b5253` at HEAD `d5fcf2e`.
Recompute the transverse trace and moving cutoff errors from
[AT236](AMT-NULL-TWO-VIRIAL.md). Test the localized symbol at both
characteristic speeds, at large temporal frequency and near the axis.
Track all losses through the detector restriction, axial tail and
ordered limits. Fail the stated estimate if either action requires
extra regularity, tightness, a speed-dependent final constant or
uncontrolled frequency leakage. Analytic audit only, in bath slices.

## Verdict · pass for both actions

The frozen blob is the version committed in `38cebd8`. For global
smooth, uniformly small solutions with positive finite conserved work
as in AT236, I get `p_R ≤ C(d + RK√d + H_K)` for every fixed `R,K>0`.
The constant is uniform over globally Lipschitz axial paths. The
finite-time estimates need the Lipschitz bound; convergence need not
be uniform over paths.

### Trace and boundary terms

For one pressure put `s=√(1−4a−2a²+2|g|²)`. Differentiation gives
`π=(1+a)/s−1`, `j=−g/s`. Completing the square gives the exact identity

    s(2ℓ−aπ−g₁j₁−2g_T·j_T) = |g_T|² + [a²−(s−1+a)²]/2.

Since `s−1+a=−a+O(|X|²)`, the bracket is cubic, not sign definite.
The quadratic Maxwell stress contributes `E₁²+b₁²`. Both the
[overlap](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates)
and [subtraction](AMT-NULL-TWO-SUBTRACTION.md#1-integrate-the-stationary-electric-work)
start at degree four; stress pairs their derivatives with perturbations.
Thus replacing E₁ by D₁ also costs at most fourth order in the square.
This proves `χ²|U|² ≤ χ Z_T + Cdχ e` for `0≤χ≤1`.

With `P` the transverse projector, the moment derivative outside
`∫χ Z_T` is exactly

    ∫ ∇χ · [T Pz − J − y′(Pz·m−B)].

There is no interior drift since `Py′=0`. For instantaneous shell work
`S`, the stress and momentum cost `C(1+v)S`. The other terms cost
`C(1+v)√(S𝓔)` by `‖ψ‖₂,shell ≤ CA‖ψ‖₆` in AT236's representative.
The same ball estimate bounds each endpoint by `CA𝓔`. Summing the
mean shell fractions gives at most one. Choose **one radius for the
entire interval** after averaging, so no derivative of the selected
radius occurs. This yields the stated `d+2^N A₀/T+(1+v)/√N` bound.

### Symbol and localization

Write `f=θ(t)χ_A(x−y(t))`, with the stated endpoint taper. For the
linear evolution and constraint operator L the product rule gives
`L(fW)=∑∂_j(fF_j)+G`: the flux corrections satisfy `|F|≤Cd|W|`
by local inversion, and G contains cutoff derivatives times W or F.
In units of `√(T𝓔)`, their respective L² bounds are `Cd` for `fF`
and `C[(1+v)/A₀+T^(−1/2)]` for G. The constraints have no F.
The identity holds distributionally for Lipschitz motion.

Suppress Fourier factors of i. In the orthonormal frame
`(n,u=η/ρ,w=n×u)`, `ρ=|η|>0`, the following combinations are residual
rows up to signs (`h=π/3`):

    ρg₁−ξg_u,  ρh−ωg_u,
    ρD_u+ξD₁,  ρb_u+ξb₁,
    ρD_w−ωb₁,  ρb_w+ωD₁.

For `|ω|≤3|k|` these recover every missing component at cost
`C(|k||U|+|L|)/ρ`, even on either characteristic cone. For larger
`|ω|`, weighting h by √3 makes the spatial evolution symbol symmetric
with norm at most `|k|` (sound blocks `|k|/√3`, curl block `|k|`).
The inverse costs at most `1/(|ω|−|k|)`. No cone separation is needed.
On the axis the estimate would fail for a pure axial sound wave;
that region must be treated by detector size.

### Detector and limits

Split `fW` first at `|ξ|>2K`, then split the remainder at `ρ=μ`.
For the high axial piece use `W−V` before convolution (squared cost
`Cd²`). At each time, the low axial part of V can enter this piece
only by shifts larger than K. Young's inequality bounds its normalized
norm by `C∫_{|s₁|>KA₀}|χ̂(s)|ds`; translation changes only phase.
The rest costs the finite-time V tail in squared norm. This argument
needs no temporal frequency control of the translating cutoff.

For `ρ<μ`, Cauchy–Schwarz in the Fourier disk costs `Cμ` in transverse
supremum norm at fixed time and axial position. Integrating over a
disk of radius R and then over the full axial line costs `CR²μ²`
in squared norm. On the remaining band `|k|²/ρ²≤1+4K²/μ²`; this
factor multiplies both the trace bound and `Cd²` from differentiated
fluxes, while G costs `C‖G‖²/μ²` in normalized units.

The detector sees W unchanged on the time plateau; discarded work
costs at most `2/T` in fraction. Take limsup in T with N and `A₀>R`
fixed, then N to infinity, then A₀ to infinity, keeping K and μ
positive and fixed throughout. The shell, endpoint, commutator and
leakage errors vanish, leaving `C[d+dK²/μ²+R²μ²+H_K]`.
Balancing with `μ²=K√d/R` is legitimate since positive work implies
`d>0`. In particular, along a family with residence bounded away
from zero, `d→0` and `RK√d→0`, the limsup tails have positive liminf. This is a
necessary bath-frequency cost, not a proof of trapping or escape.
