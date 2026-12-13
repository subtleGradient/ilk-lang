# AT111 · Independent check of the weak-load pencil

## Analytic freeze

Target: [AT111](AMT-WEDGE-PENCIL.md), draft following [AT110](AMT-WEDGE-ACTION.md).
Test the two scalar Euler rows in the inertial bath frame, with regular
material recoil. Reconstruct the unscaled Hessian including first-derivative
terms, count powers in **both** mixed blocks, and check the symmetry
argument against the actual material variables. Compute the determinant
and kinetic rank; contrast above, at and below the proposed threshold.
Require a persistent nonreal root on compatible data at positive λ with
nonzero field variation. Reject the inference if an omitted principal
coupling survives under the hypotheses, a constraint removes the mode,
or only the singular limiting chart fails. Separate an open-domain
counterexample from reachability and from the exactly unloaded system.
Exact algebra and continuity only; no numerical tolerances, simulation
or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · the open-domain obstruction checks out

Reviewed draft blob `4619d4f2b559b0f8c1aa989b5450c0c9aa0c0196`.
The direct pair fails a necessary reality test at regular positive-λ
events arbitrarily close to cold rest. Two qualifications: the mixed
block needs more than isotropy at a point, and invertibility near the
tested frequency alone does not imply an invertible time kinetic block.
The latter check works for the specified propagating label rows.

### Count derivatives before taking the limit

Use fixed coordinates, `E_i=F_0i`, `B=(F_yz,F_zx,F_xy)`. Write
`p=dλ=ε(dx+T dt)`, `q=dβ=ε dy`, `λ=ε²`. For scalar amplitudes
`h,j` replace `(p,q)` by `(p+s h k,q+s j k)` at fixed field values.
The coefficient of `s²` in F is `h j k∧k=0`; R is affine in s.
Polarization gives the same cancellation between different amplitudes
at a common k. Thus even nonzero `L_F,L_R` give no additional
second-order scalar rows. The variation `h q` in R carries no
derivative. This derivative count is at **fixed ε**.

Define `P(h,j)=k∧[h dy−j(dx+T dt)]`, `Q(h,j)=j k`, and use
material label gradients as independent Hessian arguments M, with
compatible increment `N ξ=k⊗ξ`. Include the material dependence of
the tetrad and constitutive coefficients in L before differentiating.
For `H=L″` the raw field and upper mixed blocks are

    S = ε² Pᵀ H_FF P + ε³(Pᵀ H_FR Q + Qᵀ H_RF P) + ε⁴ Qᵀ H_RR Q,
    X = ε Pᵀ H_FM N + ε² Qᵀ H_RM N.

The lower block is `Xᵀ` for variational rows (transpose, no complex
conjugation). Congruence by `diag(ε⁻¹ I₂,I)` divides S by ε² and
**each** mixed block by ε. The full determinant gains ε⁻⁴, independent
of frequency. Bounded `H_RM` suffices; bounded `H_FM` alone does not.
For nonvariational additions both reduced off-diagonal blocks must
be checked separately under AT111's small-coupling hypothesis.

At `R=F=0` the two vectors dual to `L_F` are fixed by proper half-turns
about two principal axes of the one shape. Their fixed lines intersect
only at zero, for axial as well as polar vectors. This holds for **every**
nearby allowed material gradient, including tilted u, so differentiating
the zero tensor in fixed coordinates gives `H_FM N=0` there. By C²
continuity the scaled mixed blocks are `o(1)`, with no linear rate
assumed. Control: with an extra fixed axis U, `F_μν U^μ u^ν` has
zero field derivative at `u=U` but mixed variation `δE·δu` in that
frame. Even an isotropic common rest state then permits order-one mixing.

### Determinant, recoil and visibility

Take `k=n dz−ω dt`, `n>0`, and `(h,j)=(a,b)/ε`. Direct components give

    δE=(ω b,−ω a,n T b),    δB=(−n a,−n b,0).

The bilinear dot product vanishes identically, removing D from every
entry. Put `v²=C/A`. The limiting field determinant and its derivative
at the upper nonreal root are

    f=A²(ω²−n²v²)(ω²+n²(T²−v²)),
    ω₀=i n √(T²−v²),    f′(ω₀)=−2 A² n² T² ω₀.

For `0<T<v` both limiting pairs are real; equality gives a double
zero, with no simple-root conclusion there. At pure time (`n=0`)
the scaled field matrix is `Aω² I₂`. Before scaling the leading
field kinetic determinant is therefore `ε⁴(A²+o(1))`.

For [AT36](AMT-ENTROPY-CURRENT.md#4-front-and-release-controls)
the homogeneous rest parameter rows with algebraic sources give
`−ω δγ=−ω δζ=0` at principal order. In gradient variables the
sources carry no derivatives. The displacement determinant, up to
row signs, is `w_m³(ω²−n²c_T²)²(ω²−n²c_L²)` with positive enthalpy
`w_m` and real speeds. Hence both the time block and the material
pencil at ω₀ are nonsingular. More generally the root argument needs
only regular elimination on a small closed disk about ω₀ disjoint
from the real axis and other limiting zeros.

On that disk the inverse material block stays uniformly bounded.
Its Schur correction is `o(1)·O(1)·o(1)`; the reduced determinant
converges uniformly to f. On the boundary the error is eventually
less than `min |f|>0`, so exactly one zero persists by Rouché.
At the perturbed root the first diagonal entry tends to `−A n² T²`;
set `b=1`, giving `a=o(1)` and material amplitude `o(1)`.
In particular `δB_y=−n` survives. A point change of chart with
invertible Jacobian cannot remove this zero or its observable.

### Which data fail?

On the initial slice take `λ=ε²+ε x`, `β=ε y`, rates `(ε T,0)`,
identity labels and relaxed material at rest. Fixed smooth cutoffs
equal to one near the origin give small compact data if zeros are
allowed. For strict positivity locally use `|x|<ε/2`. At the event
`E=ε² T ŷ`, `B=ε² ẑ`, `r=ε³ ŷ`, so `E·B=0` but `E·r≠0`.
Exact gradients ensure curl compatibility; `F∧δF=0` follows from
the repeated p or q. No independent Gauss row or permanent spatial
orthogonality law is used. The simple nonreal root persists under
small jet perturbations at each fixed sufficiently small ε.

These are admissible initial jets for the stated local test, not
exact affine solutions of every nonlinear action. The argument
does not establish access from a cold drive, propagation of a
restricted gradient domain, or rank at the all-zero chart (there
both gradient maps vanish). It excludes neither independent field
evolution nor a changed principal law. No front or growth rate for
a physical medium follows from this mathematical failure.
