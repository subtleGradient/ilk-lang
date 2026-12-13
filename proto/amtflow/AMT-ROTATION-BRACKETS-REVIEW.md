# Independent check of the moving rotation obstruction

## Freeze · AT102

Audit [AT102](AMT-ROTATION-BRACKETS.md) analytically on the smooth
[AT98](AMT-ROTATION-DEPOSIT.md) branch with the two force orders of
[AT101](AMT-ROTATION-OBLIQUE.md). Check the first integral through
potential zeros, the boosted leading slots, and the determinant in
ordinary lab time **before** singular rescaling. Compute the signed
coefficient at the origin directly from spatial components, including
both occurrences of the magnetic direction in the double bracket.
Test the zero fifth jet, reversed second force and a liftable control.
Fail the witness if unspecified higher Taylor data can cancel that
coefficient. Analytic falsifier only.

## Verdict · passes for the projected single pair

Reviewed AT102 blob `0cb64038350a`. With columns in the order
`d,b,[d,b],[b,[d,b]]`, rows `t,x,y,z`, bracket `[F,G]=FG−GF`
and `P=p e_z`, I get at spatial zero

    det_lab = (k/7)³ (−k/168)⁴ t⁵⁵ [p λ₅ g⁷/3 + O(t)],
    g = 2c₀/3,    c₀ = α/[10τ(m+1)].

Here g denotes the common value of C and C_y at the origin, not a
constitutive factor. The claim needs nonzero k and g, a regular
smooth forward launch, and fixed finite jets. No rank claim at t=0.

### What is being excluded

The [printed split](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
uses a Euclidean spatial derivative. Replacing it by projection onto
the actual moving rest space and requiring `d·(λ Dβ)=0` are hypotheses.
Orthogonality of the two potential gradients is unnecessary. For a
rest vector F, `F·Dβ=F(β)` with the full spacetime derivative on the
right. Thus `b=Dλ×Dβ≠0` forces `b(β)=0` and precludes an open zero
set of λ. Continuity extends `d(β)=0` across the remaining zeros.
For C¹ potentials, each smooth annihilating field preserves β along
its flow. Commuting two such flows around a small loop gives zero
change of β with displacement `±s²[F,G]+O(s³)`; differentiability
therefore suffices. Apply again with the bracket field. Full rank
even at one event forces the entire differential of β there to vanish,
contrary to the wedge. This tests a lift on a neighborhood, not the
ability to assign gradients at an isolated event.

### Lab calculation

The force derivative supplies `v=t A+t² P+O(t³)` because the initial
internal spatial stress rate vanishes and the momentum density has
no quadratic correction at launch. The fifth jet breaks planarity
nearby, so I do **not** transfer the planar subleading deposit from
AT101. Only `h=t⁵ C+O(t⁶)` is needed: the moving derivative adds
`A⊗A` to the Hessian in `S=dev(∇A+A⊗A)` and `C=c₀ tr(S²)`.
With `G=∇C`, the AT98 scalar and potential rows give `−kC` and
`−kG/6` at orders five and six. The electric rate then has coefficient
`kU=k(C A+G/6)` at order six. Its integrated curl yields `kH/56`
at order eight, `H=G×A`. The magnetic boost adds `k A×U/7=−kH/42`,
so the sum is `−kH/168`. The electric boost correction is higher
order. Converting these rest vectors to lab spatial components adds
only a relative order-two boost matrix correction.

Write `a=(k/7)t⁷`, `c=−(k/168)t⁸`. Before dividing any columns,
the product rule for `d=aX,b=cY` gives diagonal factors
`a,c,ac,ac²` relative to `X,Y,Z=[X,Y],W=[Y,Z]`: differentiating
the factors contributes only earlier columns. Thus the raw determinant
contains `a³c⁴`, power 53, exactly. Work at positive t. The spatial
parts of X,Y start with U,H; their time parts are v dotted into
their spatial parts. Hence time differentiation in either field
acts with an O(t) multiplier, and the leading spatial brackets are
`Z₀=[U,H]`, `W₀=[H,Z₀]`. Smooth Taylor remainders here include
the derivatives through the double bracket.

Replace the time row by `ω=dt−v·dx`, determinant cost one. For
spatial parts f,h of X,Y, direct differentiation gives

    ω(Z) = (v·f)(∂t v·h) − (v·h)(∂t v·f) + curl v·(f×h)
         = t² L + O(t³),    L=(A·U)(P·H)−(A·H)(P·U).

The curl is O(t³) because both prescribed orders are gradients.
The antisymmetric product of v and its time derivative starts at
order two with factor `2−1`, so no first corrections to f,h enter.
In `ω(W)=Yω(Z)−dω(Y,Z)`, use `Zᵗ=v·Z_space+ω(Z)`. This gives

    ω(W)/t² = H·∇L + 2(A·H)L − (A·H)L
              + (A·H)(P·Z₀) − (A·Z₀)(P·H) + O(t).

This agrees with AT102's M. In fact boundedness alone suffices here:
`det(U,H,Z₀)=0` at the test point. Expansion on the replaced row
leaves `+t² L det(U,H,W₀)` to leading order. In log time the row is
`ω/t`, explaining the single power there.

### Spatial check and controls

At zero `S=diag(1,1,−2)/3`; contracting its y derivative gives
`C_y=g`, with `C_x=C_z=0`. Thus `U=(g,g/6,0)`, `H=(0,0,−g)`
and `L=−p g²`. The new potential term has degree five, so only
its Hessian enters the cubic change of C:

    ΔC = λ₅ g (y z²/2 − y³/3) + O(|x_vec|⁴).

In particular U,H and their first derivatives at zero are unchanged.
At zero jet the fields depend only on y, H is vertical and U planar;
Z₀ is vertical and W₀ vanishes. Thus Z₀ stays vertical for every jet.
To quadratic order the horizontal changes are

    ΔH_x=ΔU_x=0,   ΔH_y=λ₅ g y z,   ΔU_y=λ₅ g (z²/2−y²)/6.

Consequently the change in `∂z Z₀_y` is
`(g/6) λ₅ g + g λ₅ g/6`, from differentiating `U·∇H_y`
and `−H·∇U_y` respectively. The x change is zero. Only `−g ∂z Z₀`
can change W₀ at the point, giving `W₀_y=−λ₅ g³/3`, `W₀_x=0`.
The spatial minor is `−λ₅ g⁵/3`, yielding the stated sign and power.

Reversing p reverses the leading determinant. Setting either p or λ₅
to zero kills this coefficient only; vanishing is not a lift theorem.
For an actual integrable control at constant rest, take `d=e_x`,
`λ=x`, `β=y`: the wedge is `e_z` even at x=0 and the rotation is
perpendicular to d. Joint observer changes preserve rank. The failed
lift concerns fixed measured slots and axis, independently of any
assigned rotation load; it does not exclude other spatial splits.
