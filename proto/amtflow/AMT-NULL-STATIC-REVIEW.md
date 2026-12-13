# Independent stationary audit · AT185

## Freeze

Review [AT185](AMT-NULL-STATIC.md) (draft blob `ae2c0e3`) against
[AT181](AMT-NULL-PUMP.md) at `97fce6b`. Reconstruct the stationary
equations from compact variations, check signed exchange and spatial
trace independently, and test the cutoff argument on unrestricted
square-integrable tails. Require a strictly positive bulk bound on the
entire claimed domain with exact boosts. Check the free-field signs,
mixed electric term and common clock separately. A missing source,
uncontrolled surface term or unproved sign blocks the deduction, not
evidence of a solution. Exact analysis only; no physical admission.

## Verdict · pass

The exclusion holds for every finite κ with smooth global clocks and
closed field on flat all-space, stationary in the exterior rest frame,
unit exterior rates and `g_i,E,b ∈ L²`. Compatibility gives
`∇∂tφ_i=∂t g_i=0`, hence `φ_i=t+ψ_i`. The proof needs only
`|g_i|²≤1/10` and `0≤W≤1/16`, including equality for the algebraic
estimates. The open AT181 bounds and its extra relative-speed condition
are sufficient: for `a=2,3` the latter reads
`(1−g₁·g_a)/√(Y₁Y_a) ≤ 4/√15`. Dropping it here does not extend the
evolution cone certificate. A joint boost transports the bath and
stationarity generator together; relative drift is a different problem.

### Signed reduction

Use AT185 notation and put `p=∇X`, `q=∇Y`, `h=Σψ_i/3`, `m=∇h`.
With AT181 orientation, direct expansion gives

    J⁰=m·(p×q),    J_sp=−p×q,
    S_i=b·(g_j−g_k)−E·(g_j×g_k)      (cyclic),
    Σ S_i=−E·(p×q)=E·J_sp.

Thus the gauge power cancels the common clock power. Momentum cancels
by contracting the identically zero five-form `F∧dφ∧dχ∧dσ` before
taking components. No topological stress is needed.

Replace the target coefficient `φ dχ∧dσ` by `−X d(t+h)∧dY` on
the ansatz (use the mean of the full clocks before restriction).
Both derivatives are `dφ∧dχ∧dσ`; the difference is exact on the real
clock target. With closed F this preserves compact variations locally,
without evaluating a boundary action at infinity. Now every temporal
effort is stationary, so a compact temporal test contributes its
integral and its derivative integrates to zero. In the static gauge
`E=∇A₀`, `b=−curl A` the two interaction densities are

    T₃=κ X b·q,        T₄=κ X E·(m×q).

Indeed `div(X m×q)=−J⁰` and `curl(X q)=−J_sp`, giving
`div L_E=κJ⁰`, `curl L_b=κJ_sp`. The common variation contributes
`κ div(X q×E)=κ E·(p×q)` to the divergence, opposite to `κΣ S_i`.
These signs check the representative against the original sources.

Scaling `A,A₀`, all profiles, then their mean alone gives respectively
zero integrals of

    B+T₃,   V+T₄,   U+2T₃+3T₄,   N+T₄.

The unscaled time derivative in the mean clock is essential. Eliminating
gives `U−2B−3V` and `N−V` under the integral. Independently pull back
by a spatial dilation: spatial covectors `g_i,E` have weight one,
the spatial two-form b weight two, the volume Jacobian weight minus
three. Both pump densities have weight three. Reversing the variation
sign gives `3L−U−V−2B` with constant pressure subtracted. For free
Maxwell this is `(|E|²+|b|²)/2`; the leading clock trace is `−G²/2`.

### Tails

On ℝ³ the gradient potentials admit L⁶ representatives modulo constants
by homogeneous Sobolev embedding. For b the transverse inverse curl
with the above minus sign gives `‖∇A‖₂=‖b‖₂` by Plancherel. Clock
shifts preserve the equations. The boost bound below makes every state
entry L² and bounded, hence L³. Metric efforts in the spatial tests
vanish at rest and are L². Pump efforts of differentiated variables
are L² by `L⁶·L³` times bounded factors; the explicit X variation
is paired as `L⁶·L²·L³` times bounded factors. On `r<|x|<2r` each
cutoff error is bounded by a constant times the L⁶ potential tail
times the L² effort tail since `‖∇χ_r‖₃=O(1)`. Localize the pullback
with generator `χ_r x`: the pump is a spatial density even for this
map, and the remaining stress deviation is quadratic at rest, hence
L¹. Its annular error vanishes since `|x||∇χ_r|=O(1)`. No first
moment, pointwise decay rate or cutoff of a nonstationary primitive
is required.

### Independent lower bound

Combine the eliminated integrands with weights `1,−6` and the trace
with `−3` to get `Q=−9L+4U+6V+4B−6N`. For the
[matched pressure](AMT-NULL-EXCEPTIONAL.md), `d=√(1+2|g|²)`,
`ΔP=(1−d)/2`, `P_g=−g/d`. The diagonal coefficient minus `1/2`
is `(d−1)(8−d)/(2d(1+d))≥0`. Since `1−1/d≤1/10`, the common
term is bounded below by `18|m|²−(3√3/5)|m|G≥−3G²/200`.
This gives `97G²/200`.

Write `t₀=1−W`, `C=R/t₀²`. On field variables the operator is
four times total Euler scaling plus twice electric scaling. Thus
`I=(|E|²−|b|²)/2` yields `(3|E|²+|b|²)/2`, and the quotient yields

    7R/t₀ + 4(I|E|²+J²)/t₀
    + C [8W + 2E·W_E + 2(g₁−g₂−g₃)·W_g₁],

where J here is the field pseudoscalar. The second term is at least
`−4|E|²/15` since `|I|≤W` and `W/t₀≤1/15`.

For `v=−g₁`, `s=|v|≤1/√10`, the inverse boost applied to the
[Maxwell energy](AMT-NULL-CLOCK.md) gives
`W_bath≤γ²(1+s)²W≤2W` by the momentum and spatial stress bounds
in the axis frame. In the forward boost the pure electric quadratic
is nonnegative, but the cross term can be negative. Hence
`2E·W_E≥−4γ²s W_bath≥−80W/(9√10)>−3W` for W positive.
The hyperboloid line element is
`γ²|δv|²+γ⁴(v·δv)²≤γ⁴|δv|²`. Differentiating `M(u,u)` in its
rest tetrad therefore costs at most `2Wγ²|δv|`. Using the **combined**
axis coefficient gives a loss at most `120W/(9√10)`. Together the
losses are `≤200W/(9√10)<8W` for W positive, and zero at W zero.
Thus even the square bracket is nonnegative.

Consequently `Q≥97G²/200+37|E|²/30+|b|²/2`. Its zero integral
forces the rest gradients and zero field everywhere by smoothness.
This excludes stationary textures under the stated hypotheses; it
does not establish decay or rule out oscillations.
