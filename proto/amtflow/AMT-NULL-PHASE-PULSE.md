# Does a sound pulse returning to the same phase still amplify?

## Freeze AT200

Replace [AT199's step](AMT-NULL-PHASE-FRONT.md) by
a smooth compact phase pulse. Keep both propagators
and the cancellation of the ordered integral at zero
jump. Resolve whether there is a slower growing branch,
including the nonconstant part of the magnetic amplitude,
the sign of the first surviving coefficient, tail scales
and an observable error bound. Analytic only.

## Result · returning to the same exterior slows but does not cancel growth

Let `χ=t+X(x−ct)` with smooth compact real X,
`|X′|≤1/32`, `c=1/√3`, and keep the aligned clocks
and zero background field of [AT199](AMT-NULL-PHASE-FRONT.md).
Set `F₀=f(X)`, `m=F₀′`, `D=1−c²`, with F₀ nonzero
and `0<a≤1/4`. Both asymptotic phases are now the
same. There is a longitudinally decaying linear mode
at all sufficiently small positive transverse k with
growth rate

    λ=k^(3/2) r₀ + O(k²),
    r₀² = [∫ (F₀²−F₀⁴/(2D)) ds] / (36 c² √D).

In particular the leading coefficient is positive
for every such pulse. The negative fourth-power term
is feedback from the nonconstant magnetic amplitude.

### 1. Resolve the singular constant component

Use the [two exact inverses](AMT-NULL-PHASE-FRONT.md#2-both-inverses-in-the-front-frame)
on a closed bounded interval I containing the pulse.
Neither inverse requires m positive. Write `k=ε²`,
`λ=r ε³` with r near a fixed positive value. In
`C(I)` the magnetic equation is `A=T A` with

    (T A)(s)=(Cε/ε) ∫_{u<z} m(u)m(z) A(z)
               exp[−ε αε(z−u)−ε² βε |s−u|−ε³ c r(s−u)/D] du dz,
    Cε=1/(6c r √(D+ε² r²)),     αε=(1+3ε² r²)/(6c r),
    βε=√(D+ε² r²)/D.

Here Cε denotes a coefficient indexed by ε, not a
product. Write `C=1/(6c r √D)`, `α=1/(6c r)`.
The pole is the constant-output operator
`(C/ε) ∫ w(z) A(z) dz` with `w=m F₀=(F₀²/2)′`.
It kills the constant input but not general inputs.
Discarding it because its sole eigenvalue is zero
would miss a term of leading order.

Fix a point `s₀∈I` and let Π send a function to its
constant value there. Normalize `ΠA=1`. The operator
`(1−Π)T` is analytic and `O(ε)` in norm since the
only s dependence starts at order two inside the
exponential. All expansions are in operator norm:
the triangle is bounded, m integrable and r bounded
away from zero. Thus the nonconstant equation has the
unique solution `A=[Id−(1−Π)T]⁻¹ 1`. Its expansion is

    A(s)=1+ε C/√D ∫ (|s−u|−|s₀−u|) w(u) du + O(ε²).

Indeed the integral of m over `z>u` is `−F₀(u)`.
The sign change is important for the return to the
constant equation.

### 2. The scalar equation and its sign

The remaining condition `1=(T A)(s₀)` is analytic
after cancellation of the pole by `∫w=0`. Its two
terms at order zero are

    −C α ∫_{u<z} (z−u)m(u)m(z) du dz
    + (C²/√D) ∫∫ |s−u| w(s) w(u) ds du.

For compact primitives B the identity
`∫∫ |s−u| B′(s) B′(u) ds du=−2∫ B²`
follows by integrating twice. Apply it first to F₀
with the half triangle and then to `F₀²/2` on the
whole square. The right hand side becomes

    C α ∫ F₀² − C²/(2√D) ∫ F₀⁴ = r₀²/r².

Since `F₀²≤1/16<2D`, the positive root r₀ is simple.
The analytic implicit function theorem gives a real
positive branch for small positive ε. For example,
on `[r₀/2,2r₀]` and a sufficiently small closed ε
interval where the nonconstant inverse has norm at
most two, let M bound the absolute ε derivative of
the analytically extended scalar right hand side.
The mean value theorem gives the observable bound
`|λ−k^(3/2)r₀|≤4 r₀ M k²` on this branch. The
constant depends on the pulse; the estimate is not
uniform in vanishing pulse size.

### 3. What is localized

Reconstruction by the two full-line inverses gives
smooth fields and preserves the constrained polarization.
For small k the magnetic amplitude `|b_x|=k|A|`
on I is at least `k/2` in this normalization before
the common growing factor (complex amplitude, or peak
over transverse phase). Outside I the electromagnetic
decay exponents on the two sides are
`(√(λ²+D k²)±cλ)/D=k/√D+O(k^(3/2))`.
The acoustic tail is zero ahead and has trailing
exponent `(k²+3λ²)/(6cλ)=√k/(6c r₀)+O(k)` when
present. These are not a fixed material radius.

The exact relativistic background, causal cone and
perturbation work exchange are those of AT199. The
finite longitudinal pulse has no net phase jump; its
energy is still extensive in transverse area. Nothing
here proves mechanical excitation, a detached object
or nonlinear trapping. Analytic deduction after `93b8891`.
