# Does a smooth rotating axis permit oscillatory PP arrivals?

## Freeze AT271

Extend [AT270](AMT-CONE-STEKLOV.md) to a smooth
timelike material axis without any foliation by
rest spaces. Retain local L² pressure through
launch. Test a comoving clock, the mixed pressure
flux commutator and a closed bound down to zero
averaging length. Check whether the weak equation
forces more than just a right trace. Analytic only.

## Result · the scale is locally H¹ even with rotation

Assume the [AT270](AMT-CONE-STEKLOV.md) local
distributional double divergence, `p∈L²_loc` and
a smooth unit timelike extension of the material
axis on load. No orthogonal foliation is needed.
Then `e=1−q` in stress units `P_c=1` belongs to
local spacetime H¹, and all three rest derivatives
of p belong to local L². In particular the
[AT269 material-line obstruction](AMT-CONE-MATERIAL.md)
applies even when the rest planes twist immediately
after contact. This statement is local, including
across a cold launch with the stated traces and
smooth axis extension.

### 1. Keep the mixed pressure flux

Use smooth material flow coordinates `(s,Y)` with
`∂s=u` proper time, and let

    X_i=∂i+b_i ∂s,     b_i=η(∂i,u),     A_ij=(η(X_i,X_j))⁻¹_ij,

where A denotes the inverse of the spatial Gram
matrix. The X are orthogonal to u. Their commutators
need not vanish. Write `Div_X V=∂i V_i+∂s(b_i V_i)`
with summed spatial indices. In coordinate volume
the exact scalar equation takes the form

    e_ss + Div_X V + d e_s + c p_s + Div_X W + D e+F p=0,
    V=A Xp,     W=B e+C p.                                (1)

Indeed the two principal contravariant tensors are
`∂s⊗∂s` and `Σ A_ij X_i⊗X_j`. Expand the weak
covariant Hessian formula with the volume Jacobian,
divide by that smooth positive Jacobian and collect
all first-order terms in the frame `∂s,X_i`.
Writing horizontal terms in divergence form costs
only smooth zeroth-order terms. Throughout use
compact interior boxes, A uniformly positive and
all coefficients smooth. No bound on an unknown
time derivative of p is assumed.

### 2. First obtain the crude spatial derivative bound

Use the forward average and spatial mollification
of [AT270 §2](AMT-CONE-STEKLOV.md#2-a-preliminary-bound-to-handle-variable-coefficients).
The same estimate `‖∇_Y p_h‖₂≤C/h` holds locally.
Here are the extra terms before removal of spatial
mollification. Expand the principal pressure flux
in ordinary coordinates as

    div_Y(A∇p + A b p_s) + ∂s(bᵀ A∇p + bᵀ A b p_s).

For any smooth coefficient L, `(L p_s)_h` is
bounded by `C/h` in L² by integration by parts
in the averaging variable, as is its spatial
mollification. The averaged mollified `L∇p` equals
`L(s+h)∇p_{h,δ}` plus the error of AT270 (2).
Thus testing by `χ² p_{h,δ}` costs at most

    C (h⁻¹ + X_δ(h)) [h⁻¹ + h⁻¹ ∫₀ʰ r X_δ(r) dr]

besides the coercive spatial term, with
`X_δ(h)=‖χ∇p_{h,δ}‖₂`. This uses the crude
`C/h` time derivative bound also on the test.
Spatial cutoff derivatives cost only the same
bound since they occur with one factor χ. Young's
inequality gives precisely the preliminary inequality
of AT270; taking the small-H supremum there and
removing δ proves the claim.

### 3. The temporal commutator needs a second estimate

In the remainder of the proof work without spatial
mollification, on a smaller box. Denote
`X⁺=∇_Y+b(s+h)∂s`, and use the subscript h
for forward averaging of entire products. Then

    V_h=A(s+h) X⁺ p_h + O_L²(1).

For the horizontal coordinate derivative use
`h⁻¹∫₀ʰ r‖∇p_r‖₂ dr≤C`; for the time derivative
integrate by parts at the endpoints, the difference
of the coefficients being `O(h)`. In the outer
divergence the temporal flux is **not** simply
`b(s+h)·V_h`. With `U=V+W` it differs by

    R_h=(b·U)_h−b(s+h)·U_h
       =−h⁻¹∫₀ʰ r b_s(s+r)·U_r dr.

This identity holds distributionally by integration
by parts in r, since `r U_r` is the integral of
a distribution translated over length r and tends
to zero in distributions. The preliminary estimates
make the right side locally L². With
`Z(h)=‖χ X⁺ p_h‖₂`, we have

    ‖χ R_h‖₂ ≤ (C/h) ∫₀ʰ r [1+Z(r)] dr.

Test (1) after averaging with `χ² p_h`. The principal
positive terms are `‖χ∂s e_h‖₂²` from the exact
endpoint inequality of AT270 and at least `c₀ Z(h)²`
from A. The horizontal flux errors and cutoff
terms cost `C(1+Z(h))`. As before the lower
time terms cost `C(1+‖χ∂s e_h‖₂)` by integration
of `c p_h ∂s p_h`. The remaining error is
`∫ R_h ∂s(χ² p_h)`, bounded in magnitude by
`C ‖χ R_h‖₂/h`. This gives

    ‖χ∂s e_h‖₂² + Z(h)² ≤ C + C h⁻² ∫₀ʰ r Z(r) dr.      (2)

The crude `Z(r)≤C/r` alone would lose a power.
Instead let `G(h)=∫₀ʰ r Z(r) dr`. It is finite,
nondecreasing and vanishes at zero. By (2),
`G′≤C h+C√G`. Integrating up to h gives
`G(h)≤C h²+C h√G(h)`, hence `√G(h)≤C′ h`.
Substitution in (2) closes both estimates uniformly.

### 4. The actual weak derivatives

Weak limits give `∂s e` and `Xp` in L²: the
shifted test coefficients converge smoothly and
`p_h→p` in L². For each smooth nonzero X_i,
straighten it locally; the one-dimensional chain
rule on almost every line yields `X_i e=q² X_i p`
since `e=p/(1+p)` has bounded derivative on
nonnegative arguments. Then `∂i e=X_i e−b_i∂s e`
is also locally L². These are properties of the
weak history, not assumptions of smooth pressure.
Nothing here controls `∂s p` in L² or establishes
the required pressure moment from energy alone.
The result is invariant under joint chart and
apparatus transformations. Analytic deduction
after `a06d2ca`.
