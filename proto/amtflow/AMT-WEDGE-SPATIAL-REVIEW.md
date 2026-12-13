# AT118 · independent spatial wedge audit

## Analytic freeze

Review [AT118](AMT-WEDGE-SPATIAL.md) (working blob `18880a4e2d3f`)
against [PP 103–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
and [C1](AMT-CHANNELS.md#c1--first-order-orientation). Exact identities
only. Reject the example for a signed curl, divergence, induction,
perpendicularity or wedge residual. Reconstruct the obstruction from
spatial line transport; require a nonzero determinant invariant in
rank under all regular relabelings and a rank-deficient control.
Check compact-data causality including initial time derivatives,
field units, amplitude scaling and the zero-prefactor case of the
radius identity. Restrict conclusions to bounded receivers and the
linear free system. Mathematical falsifier only under
[relativistic admission](../../.tasks/task-shatter-relativity.md).

## Verdict · passes for the stated receiver

The frozen text is `40e5dc4`. The obstruction already follows from
the spatial field alone. The free equations supply a history reaching
it, without requiring a particular temporal extension of the labels.

### Signs and normalization

Use coordinates `(ct_phys,x_phys)/ℓ`, `ℓ=c t_p`, and dimensionless
`E=V/c`, `B=t_p (Ω_yz,Ω_zx,Ω_xy)`. Thus the speed-valued magnetic
variable of C1 is `cB`. One lift of the displayed labels is
`λ=c a, β=ℓ b`, so `R/c=a∇b` with dimensionless gradients.

Write `S=[[p,q],[q,−p]]`, `u=px+qy`, `v=qx−py`. Then
`E=(−v,u,0)`, `B=(u,v,1)`. The divergences are `−q+q` and `p−p`;
the dot product is `−vu+uv`. Using `∂z=−∂s` on the profiles gives

    curl E = (u′,v′,p−p) = ∂t B,
    curl B = (v′,−u′,q−q) = −∂t E.

The free energy density `(|E|²+|B|²)/2=1/2+u²+v²` has flux
`−E×B=(−u,−v,u²+v²)`, consistent with travel toward positive z.
Negating E gives the printed paired signs; the mixed coefficient
of the unchanged closed form then represents **minus** that slip.
Indeed `d(MX)=M(dX+(u,v)ᵀds)` and `det M=1` by zero trace, so
the wedge is `(dx+u ds)∧(dy+v ds)`. Its spatial `yz,zx,xy`
coefficients are exactly `u,v,1`.

### Independent line calculation

Fix time. In coordinates `(X,s)` any candidate label f obeys
`f_s=(SX)·∇_X f` since `B·∇f=0`. Along the axis its z derivative
vanishes. Its transverse gradient g there satisfies `g′=Sg`:
differentiate the transport equation, or for C¹ labels transport
values by `X′=−SX` and differentiate the resulting linear flow map.
Thus the two gradient columns obey the same fundamental matrix F
with `F(0)=I`. Their initial columns must be independent since
the axial wedge is one.

Orthogonality on an interval would annihilate `H=FᵀF` and both
derivatives at zero by the same functional `K ↦ g₁(0)ᵀK g₂(0)`.
This functional is nonzero: its value on the symmetric sum of the
two outer products is positive. For `S=k[[1,s],[s,−1]]` the rows
of `(H,H′,H″)` in `11,12,22` order at zero are

    1     0      1
    2k    0     −2k
    4k²   2k     4k²

with determinant `8k²`. No incoming deformation enters. Changing
labels acts by invertible congruence constant on each line; changing
line parameter multiplies the determinant by the cube of the local
parameter derivative. Using the smooth explicit labels and derivatives
along `−B·∇` therefore extends nonvanishing to nearby events. With
the off-diagonal profile removed, F stays diagonal and the axial
test loses rank; that alone would not prove a chart off axis.
Before the pulse `a=x,b=y` gives an actual orthogonal control.

Multiplying both fields by ε>0 and both labels by √ε multiplies
the explicit Gram determinant of the three rows at fixed s by ε³.
At ε=0 regularity fails. With the three wedge components counted once,

    |R|² − λ²|Ω|²/|Dλ|² = λ²(Dλ·Dβ)²/|Dλ|² .

There can be equality at a single point, notably on `λ=0`.
Since nonzero wedge requires `Dλ≠0`, the complement of that zero
set is dense. Equality throughout a neighbourhood would force
orthogonality there by continuity, which the determinant excludes.

### Locality

Take a ball strictly containing the union of the receiver's past
cone sections on the chosen earlier slice. Cutting off separate
vector potentials and curling preserves both initial constraints.
Agreement on the open ball fixes both time derivatives by the
signed curls. Divergences propagate because divergence kills curl;
the double curl then gives the unit wave equation for each component.
Wave uniqueness in the cones supplies the entire receiver history.
The extension guarantees neither perpendicularity in the cutoff
shell nor an initially orthogonal chart on the full domain of
dependence. The axial background is already present. This establishes
local chart failure, not generation from rest or a solution of the
[loaded current](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load).
