# Does the longitudinal degree of freedom admit an infinite periodic spectrum?

## Freeze AT89

In the stationary-clock case of [AT88](AMT-ROTATION-RETURN.md)
retain the temporal component and p. Test the coupled spatial
Fourier equations including all drift terms and constraint
signs against [AT87](AMT-ROTATION-SPECTRUM.md). Determine the
remaining harmonic range, the static and one-dimensional
polarization controls and any pointwise top-frequency restrictions.
No campaign.

## Result · the extra polarization cannot hide frequencies above the gap

The full periodic problem still has only finitely many harmonics
under the one-slice regularity assumption below. A purely
longitudinal oscillation cannot supply a nonzero top harmonic.
What remains is a mixed finite-frequency problem with a
pointwise cancellation between the two contributions to axis
momentum.

### 1. Keep the temporal component in the wave operator

Use the [AT88](AMT-ROTATION-RETURN.md) unforced stationary-return
conclusion: the material is at rest, n one, B identity, and
g stationary. Write `w=−g p` for the temporal component of
the one-form. With `l=log g`, the lab equations read

    E=r_t−∇w=g d,     b=curl r,        div(E/g)=−w/g,
    w_t=g div(g r),   E_t=−g curl(g b)−g²r.

In particular neither `div r=0` nor `∇g·r=0` can be assumed.
Differentiate `r_t=E+∇w`. The spatial operator divided by g²
is

    −curl curl r − ∇l×curl r + ∇(div r+∇l·r)
      +2∇l (div r+∇l·r) − r.

Cancellation of the derivative of the divergence and the
transpose-gradient term leaves

    r_tt/g²=Δr+(∇l·∇)r+(Hess l)r−r+2 g⁻² w_t ∇l.

For the scalar use `w_tt=g div[g(E+∇w)]` with the electric
divergence. This gives the opposite drift,

    w_tt/g²=Δw−∇l·∇w−w+2∇l·r_t.

Both equations reduce at g one to the same unit-mass wave.
They are necessary equations; arbitrary solutions of those
four second-order rows need not satisfy the original constraints.

### 2. Above-gap test and endpoints

For Fourier coefficients `(Z,W)` of `(r,w)` with time factor
`exp(iωt)`, put `Y=√g Z`, `s=W/√g`. The transformed system
with `λ=ω²−1` is

    (−Δ−λ) [Y] = [ Hess l + V₊ I      2iω g⁻¹∇l      ] [Y]
            [s]   [ 2iω g⁻¹(∇l)ᵀ       V₋             ] [s],

    V_±=ω²(g⁻²−1) ∓ Δl/2 − |∇l|²/4.

This matrix need not be Hermitian; the off-diagonal entries
are imaginary with the same sign. The [AT87 estimate](AMT-ROTATION-SPECTRUM.md#3-why-the-scalar-absence-estimate-applies)
uses no self-adjointness of the matrix, only the scalar
Laplacian estimate applied to each real component followed
by absorption. Require bounded spatial second derivatives
of r,d,b,p on one slice. Then the [same cutoff estimate](AMT-ROTATION-SPECTRUM.md#1-a-potential-estimate-from-one-slice)
gives L² and bounded entries for each fixed ω, including the
new `∇l` terms. The unknowns are square integrable by finite
energy and locally smooth. With eight real rows the same
finite-sum argument and [independent cutoff check](AMT-ROTATION-SPECTRUM-REVIEW.md)
exclude every `|ω|>1`.

At frequency zero use the original equations. The static scalar
obeys `div(∇W/g)=W/g`, and the vector obeys
`curl(g curl Z)=−g Z`. Testing with cutoff squares times the
conjugate unknowns gives zero as the radius grows by the L²
bound and `2/3<g≤1`. E,d,p,b have no independent static
parts since g is stationary. Thus for period T the only possible
positive harmonics are `ω=2πj/T` with `1≤j≤T/(2π)`.
The endpoint one has not been discarded. No uniformity of the
above-gap estimates in j or distance to threshold is needed.

### 3. Top-frequency restrictions without a phase choice

At the largest remaining positive frequency let
`e=iω Z−∇W`, `b₊=curl Z`. The second harmonic of the
stationary energy and axis response requires

    Z·Z+b₊·b₊+(e·e+W²)/g²=0,
    e×b₊+W Z=0.

All products here are complex bilinear. In the second equality
the coefficient `1/g−g` can vanish only at cold zero fields,
where the equality already holds. Lower harmonics cannot
contribute. Wherever W is nonzero one obtains

    Z·e=Z·b₊=0,      Z·∇W=iω Z·Z.

For example if the top spatial mode is curl free then
`W Z=0` everywhere. An open set W nonzero would have Z
identically zero and hence `iω W=g div(g Z)=0` there.
Thus W vanishes identically, and the two divergence identities
give `div Z=0`. A square-integrable curl-free and divergence-free
Z is zero. This rules out a pure gradient mode at the top,
including spherical radial oscillations. It does **not** remove
the longitudinal contribution when the transverse curl is
also present.

The reduction uses the specified material-rest clock and
spatial slices; changing observer transforms both. It is not
a construction of a localized cycle or a physical admission.
Analytic deduction after `94607c4`.
