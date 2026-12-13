# Two transparent field probes still force a constant metric coefficient

**OURS · analytic extension of [unloaded rigidity](AST-UNLOADED.md).**
Changing the field energy can slow some light waves. It cannot slow the
two families of probes needed for the rigidity proof if the field enters
only through the two standard invariants of the same metric.

## Scope

Keep the open strain domain, spacelike labels, regular Gauss reduction,
positive reduced time matrix and independently admissible arbitrarily
weak backgrounds of the [linear test](AST-UNLOADED.md#1-what-must-vanish-after-gauss).
The physical cone is that of `m=η+ΨᵀC(h)Ψ`, `h=Ψη⁻¹Ψᵀ`. Replace the
Maxwell density by

    J L(h,X,Y),    J=√(−det m),
    X=F_ab F^ab/4,    Y=F_ab (*F)^ab/4,

where raising and duality use m. Assume smooth L with `−L_X>0` near
zero field. This includes strain-dependent normalization, a variable
axion, nonlinear cross terms and a conformal factor depending only on
h (absorb its volume and invariant weights into L). Any smooth independent
material energy is allowed subject to the kinetic assumptions. This
does not include a second optical tensor, independent metric modes,
derivatives of F, or an extra preferred-direction contraction with F.

## Why nonlinear corrections disappear in the required rows

At a fixed background use an m-orthonormal material frame. Set
`k=(−1,n)` with unit spatial n and `f=k∧a` with spatial `a⊥n`.
Keep the covectors fixed when taking derivatives. Denote an arbitrary
other potential variation by `g=k∧b`, including the scalar potential.

* If the background is a co-propagating null wave `F=k∧p` with
  `p⊥n` spatial, then `X_f=Y_f=0`: the first contraction uses
  `k²=k·p=k·a=0`, and the wedge repeats k.
* If the background is purely electric parallel to n, the probe's
  electric and magnetic vectors are both transverse. Again
  `X_f=Y_f=0`, even though background X need not vanish.
* For **either** background `X_fg=Y_fg=0` for all b. In X the
  contraction is proportional to `k²(a·b)−(k·a)(k·b)`; in Y the
  wedge repeats k. Thus the transverse field row against **every**
  potential variation is zero, including its Gauss entry.

Now let Z be any label variation `δΨ=z⊗k`. Differentiate the field
row *before* setting the contractions to zero:

    δ_Z[J(L_X X_f + L_Y Y_f)] = L_X δ_Z(J X_f).

All derivatives of the coefficients multiply zero. The remaining
`L_Y δ_Z(J Y_f)` vanishes because `J Y_f` is proportional to the
metric-independent density `F∧f`, at fixed covariant F and f. In
contrast one must retain the variation of the inverse metrics in
`J X_f`. Its value is precisely the Maxwell mixed row up to a nonzero
factor. Gauss elimination cannot alter this row because its pivot
coupling to f is zero.

## Consequence

The transverse diagonal is zero. A nonzero mixed entry makes the
corresponding two-dimensional determinant negative regardless of the
material speed. With the stated positive kinetic hypothesis the
[necessary cone test](AST-ONSET.md) fails. The two probes therefore
force `nᵀ S n=0` and `(I−nnᵀ) S n=0` for the spatial remainder
`S=Ψᵀ dC_h[δh] Ψ` in the m frame. The outer-label coordinate variation
is invisible as in the Maxwell calculation. The [all-normal symmetry
argument](AST-UNLOADED.md#3-rigidity-uses-the-same-derivative-in-every-direction)
then forces `dC_h=0`. At `C(I)=0` the cone stays flat on the connected
open component.

This does **not** force L to be linear or strain independent. Nor does
it prove the required field probes can be created by mechanical driving
from neutral rest. It identifies what an alternative must change:
the allowed probes, field contractions, independent dynamical state,
or the identification of the causal cone. A larger nonlinear coefficient
inside this same L cannot do it.

## Independent challenge

[Direct differentiation in baseline coordinates](AST-NONLINEAR-REVIEW.md)
reproduced these rows on 16 exact anisotropic cases. The coefficient
is the **loaded** `−L_X`, not its vacuum value. The scalar constraint
changed, including an axion response, but its elimination left the selected
rows unchanged. Tilting the background or reversing wave propagation
exposed corrections elsewhere. Those controls matter: dropping all
nonlinear terms throughout the symbol would give a false generalization.
