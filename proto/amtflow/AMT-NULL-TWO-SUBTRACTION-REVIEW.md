# Independent audit of the two-clock subtraction

## Freeze · AT235 · 2026-12-13

Review [AT235](AMT-NULL-TWO-SUBTRACTION.md), working blob
`d11eb16235ce99aaa320ec18dd9b6bd845ddd159` seen before this freeze.
Analytic review of OURS under [relativistic admission](../../.tasks/task-shatter-relativity.md)
and the [source distinctions](RELATIVITY.md). No simulation or physical
admission: source shear, relaxation, rotation and phase response remain open.

* Eliminate the longitudinal electric variable at fixed conjugate flux.
  Test sign, normalization, covariance and uniqueness by varying the clocks.
* Rebuild a uniform Hessian bound including aligned clocks. Require positive
  time and negative space blocks and exclusion of faster characteristics
  at the loaded cone including null contacts. Check currents, stress and
  the order and support of changes to the detached detector.
* Derive the biased speeds and signed slope without assuming a separated
  pair at zero bias. Test both bias signs, common mode, coincident rates,
  zero coupling and zero flux. Require an observable derivative and a
  controlled crossing-time estimate on the actual constrained curve.

Reject an identity on a counterexample; mark a missing bound unresolved.
Use exact local identities or explicit remainder bounds, no continuation
through a singularity. Transform apparatus and state together.

## Verdict · pass within the stated chart

The frozen blob is the version in `a700361`. Zero displacement restores
the independent pressure equations. At unit rates **either sign of
nonzero bias splits the sound speeds**, and reversing the bias reverses
the steepening slope. The loaded cone and detached cubic signal survive.
These are distinct experiments; breaking on a prepared infinite plane
does not predict breaking from the compact release.

### 1. Flux and subtraction

Use the [longitudinal entries](AMT-NULL-TWO-STEEP.md#1-exact-zero-flux-mechanics).
Axial symmetry eliminates transverse sources, and longitudinal boosts
leave the parallel electric field unchanged. Gauss and the curl equation
give `D_x=D_t=0`. Put `t=1−E²/2`. The entire unshifted electric action
and its first derivatives simplify to

    H=E²/2+n(E)=1/t−1,
    H′=E/t²,    H″=(1+3E²/2)/t³,    H‴=6E(1+E²/2)/t⁴.

Thus `H′(E)=D+hJ=x` has a regular odd inverse `e(x)` on the central
branch. With `H*` the Legendre dual there, the electric part of `L−DE`
before subtraction is `h²J²/2−H*(x)`. Hence `V(x)=x²/2−H*(x)` and

    V′=x−e,    V″=1−1/H″,    V‴=H‴/(H″)³

at `E=e(x)`. In particular `V″` lies in `[0,1)` and vanishes only at
zero; `V‴` has the sign of x off zero. Integrating `x−e=x³+O(x⁵)`
gives the normalized quartic leading term. Subtracting `V(hJ)` leaves
`V(x)−V(hJ)−DhJ−D²/2`. The linear term is a constant times the
Jacobian divergence `∂t(φχ_x)−∂x(φχ_t)`.

At zero D, any residual `S(J)` contributes `a₁² S″` to the second
spatial-gradient diagonal for χ. Since `a₁≠0`, identical Euler rows
force `S″=0` throughout the tested interval. Evenness and normalization
remove both integration constants. In the φ tetrad `2I(K)=|K_E|²`,
and every small such magnitude is realized longitudinally by rotation.
Even analyticity therefore gives the invariant extension in this class,
without determining general clock interactions or values outside the chart.

### 2. Response and cone

Write `U=V(hj)`, `j²=2I(K)`. In the [AT229 stress convention](AMT-NULL-TWO-CONE-REVIEW.md#1-signed-variation-and-work)
the changes are `Δj_l=−U_l` for `l=p,r` and
`ΔT^μ_ν=−U δ^μ_ν+Σ U_l^μ l_ν`. The latter is symmetric after raising
the second index since U depends only on clock inner products. Closure
cancels the product-rule terms against `∂ν U`; the remaining divergences
cancel by the **modified** shift equations in the total stress. No gauge
effort changes, so both gauge constraints and gradient compatibility persist.

Here is a direct bound avoiding a singular estimate on the second
derivative of j. At the event fix the φ tetrad, write `K=(j d,0)`
with unit electric d for `j>0`, `δK=(b,m)`, `b∥=d·b`, `b⊥=b−d b∥`.
Twice differentiating the invariant gives

    δ²U = h² V″(hj) b∥²
        + [h V′(hj)/j] (|b⊥|²−|m|²)
        + h V′(hj) d·δ²K_E.

Both quadratic coefficients lie in `[0,h²]` by the inverse formula
and averaging V″ from zero. At alignment the Hessian vanishes by
quartic order. In Euclidean component norms `|p|,|r|≤1.1` on
[AT229's domain](AMT-NULL-TWO-CONE.md#1-action-and-accounting).
For `L_c²=|δp|²+|δr|²`, Cauchy gives `|δK|²≤2.42 L_c²`,
`|2δp∧δr|≤L_c²`, `j≤1.21`. Thus `|δ²U|≤3.63 h² L_c²`.
The [time and negative space margins](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables)
retain at least `0.78−3.63/128²` and `0.18−3.63/128²`. The partial
Legendre transform still symmetrizes the evolution.

On a compatible plane with either sign of `|v|>q`, both clock variations
are parallel, so the last term vanishes. For squared rate norm `Z²`,
`L_c²=(1+v⁻²)Z²≤(1+256/255)Z²`. The cost is below `5h² Z²`.
In the [loaded plane inequality](AMT-NULL-TWO-CONE.md#3-uniform-estimate-at-the-loaded-light-boundary)
the retained clock coefficient is therefore at least

    0.95−5.01/225−[9(2.5+18/225)+5]/128² > 0.92.

The other terms remain `0.4[e_L²+(1−v⁻²)₊|e_T|²]+C|e|²/4`
for electric variation e and `C=R/(1−W)²`. If C vanishes, `q=1`
and the transverse weight is strictly positive outside the cone;
no strict gap at contact is required. A nonzero-speed eigenvector
satisfies compatibility and would annihilate this plane form. Hence
all directional eigenvalues are in `[−q,q]`, including stationary modes.
The symmetric energy flux in each direction is bounded by q times
energy by the Rayleigh quotient, giving local support containment.
The tetrad and apparatus transform with the fields, not at fixed lab D
under an oblique change of observer.

### 3. Detached detector

In `G=F+hK` variables the new term is independent of G and starts at
degree four in departures from aligned rest. Initial flat slices give
`K=0` even with disturbed χ rate. Thus `G₁=G₂=0`, the linear χ sound u
is unchanged, and the cubic gauge polarization remains
`h³|∇u|²∇u` including its longitudinal Gauss part. In fact the quartic
part of `N(−hK,p)` is `h⁴j⁴/4` since K is simple and purely electric
in this tetrad. It cancels the quartic subtraction at G zero. This
cancels a clock source, **not** the derivative with respect to G.
No cubic clock source reaches outside primary sound; the homogeneous
linear acoustic propagator preserves that cone at each such order.

Consequently [AT230's finite detector](AMT-NULL-TWO-EMISSION.md#3-exact-finite-detector-and-work)
has the same signed electric coefficient and positive outgoing relative
work coefficient. On its fixed patch Taylor's field remainder is bounded
by `|δ|⁴ sup|∂δ⁴ F|/24` over intermediate amplitudes, finite by the
retained smooth symmetric estimate with spare derivatives. Clock
deviations there are fourth order or higher, so the subtracted currents
cannot change the sixth-order relative flux (error `O_detector(|δ|⁷)`).
No uniform late-time estimate follows.

### 4. Biased crossing at coincident rates

Set `a₁=a₂=1`, `g₁=g₂=0`. The constrained pressure Hessians on
`(δa,δg)=(−λu,u)` each give `3λ²−1` per squared component.
The residual adds `A(u₂−u₁)²`, `A=h²V″(D)`. Thus the common
branch stays at `c=1/√3`; identical clocks along that wave keep
`J=0` and the isolated exceptional speed. The outgoing difference
branch has `3λ²=1−2A>0`, simple for `hD≠0`.

Differentiate the contracted pencil with `u=(−1,1)` at this point,
using `w=g₂` along the eigenvector curve. Derivatives of u drop out
by the kernel equation. At fixed λ the two pressures sum to an even
function on the straight tangent line and `J=2w` there exactly.
The third differential is therefore `8h³V‴(D)`; the speed derivative
of the contraction is `12λ`. With `E=e(D)` this gives

    dλ/dw = −4 h³ E (1+E²/2) (1−E²/2)⁵ / [λ (1+3E²/2)³].

This is evaluated at w zero, with sign `−sign(hD)` and leading term
`−4h³D/c` for fixed h. Also `E_w=2h/H″` and `(q²)_w=−E³ E_w`
since `R=E⁴/4` in this sector. Both are nonzero under bias.
At `D=0` the whole reduced interaction vanishes; at `h=0` only a
constant remains. Neither double root warrants simple-root division.

For each fixed nonzero small D, smoothness of the simple eigenpair
gives a local integral curve. The characteristic map for `w=ε f`
has Jacobian `1+t ε λ′(ε f) f′`. For a nonconstant smooth compact
bump and `ε>0`, put `M=max(−λ′(0) f′)>0`. Then

    |1/T_break−ε M| ≤ ε² sup_curve |λ″| ‖f f′‖∞.

The maximum switches flanks on bias reversal. For small enough ε the
first zero has nonzero profile derivative, so both the clock gradient
variable and actual optical load develop unbounded spatial derivatives
while their values stay in the chart. Stop there. Neither the curve size
nor the error constant was assumed uniform in the closing gap.
