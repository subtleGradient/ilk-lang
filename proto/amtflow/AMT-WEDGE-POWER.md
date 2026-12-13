# Can a common spacetime pair carry localized transverse slip?

## Freeze AT108

Test identification of [AT104's area](AMT-WEDGE-TRANSPORT.md)
with the closed asymmetric two-form including its temporal
slots. Derive when that is forced rather than assumed. For
perpendicular slip and rotation with orthogonal Clebsch gradients
check localized solenoidal slip, gradient zeros, proper time
advection, global charts, topology and moving observers. Test
the printed strictly spatial reading separately. Analytic only.

## Result · a single real potential would order all the slip lines

If the **whole** skew two-form is the area of the same pair,
both perpendicularities force the electric slot along a single
projected gradient. A globally smooth, spatially localized,
solenoidal slip then vanishes on an integrable rest slice
under the flux conditions below. This argument uses neither
the symmetric momentum law nor a specified dispersion relation.
It does not follow from the printed spatial wedge alone.

### 1. When the extension is forced

Normalize the measured skew form to spatial dual B and rest
temporal covector E (`E_i=F(u,e_i)`) using the fixed factors
of the [channel ledger](AMT-CHANNELS.md#L91). Thus E is
proportional to slip, with the overall convention chosen
together with B. Denote this measured form by K in this note.
If K is closed, B nonzero and `E·B=0`, then `i_B K=0`.
Consequently on [AT104's full-rank patch](AMT-WEDGE-TRANSPORT.md)
any projected pair producing B must give `dλ∧dβ=K`: the
extension is unique. Closure alone does not suffice, nor
does pointwise simplicity without closure. In particular a
constant rest axis has deficient transport rank. In that
case using the common spacetime pair is **an added hypothesis**.

### 2. A local restriction including degenerate gradients

For the common pair set `dot = u·∂`. Then exactly

    E=λ̇ Dβ−β̇ Dλ,       R=λ Dβ.

Impose `E·R=0` and `Dλ·Dβ=0` separately. Then
`λ λ̇ |Dβ|²=0`. On `Dβ≠0`, λ is advected: `λ̇=0`
where λ is nonzero, on the interior of the zero set by
constancy, and on its boundary by continuity. Where `Dβ=0`
the first term in E vanishes anyway. Hence everywhere

    E=−β̇ Dλ.

This includes critical points of λ without dividing by the
gradient or using the radius conversion. On every material
worldline segment with nonzero Dβ, an initially vanishing
λ stays zero. This is not an advection proof across an open
region where Dβ vanishes.

### 3. A global flux obstruction

Take an orthogonal rest slice with induced spatial measure
and assume a global smooth real λ and smooth real coefficient
`f=−β̇`. Assume `div_slice E=0` and either a compact slice
without boundary, vanishing normal flux at the boundary, or
all space with compact support or L¹ slip and standard cutoffs.
On noncompact slices require the cutoff flux error to vanish,
e.g. `R⁻¹∫_{R<|x|<2R}|E|→0` in Euclidean space. No finite
energy implication for that particular bound is assumed.

The field `|f| Dλ` is divergence free weakly. Indeed
`div(f Dλ)=D f·Dλ+f Δλ=0`; the weak chain rule for
absolute value gives the same equation with |f|, including
at its zeros. Test with a bounded function of λ having
strictly positive derivative, for example `arctan λ`,
times the exhausting cutoffs. The boundary error vanishes
since `||f| Dλ|=|E|`. Thus

    ∫ |f| |Dλ|²/(1+λ²)=0.

The weight is the exact derivative of a bounded test function,
not a change of state, constitutive coefficient or observable.
The integrand is nonnegative, forcing E zero. For a fixed
inertial bath with closed K this on every slice also forces
the spatial wedge to be time independent by the mixed closure
row. A fixed-bath **wave** of this class cannot carry nonzero
localized transverse slip. This proof does not need the
[constant-frame pressure argument](AMT-CHANNELS.md#c2--the-symmetric-current-cannot-carry-the-changing-load).

Under a joint boost carry the rest foliation and normal with
the field. For twisting u there may be no such spatial slice.
One different sufficient spacetime condition is
`div₄ E=0` for the spatial four-vector E on a time-periodic
cell with vanishing spatial flux error and periodic λ and f.
The same absolute-value argument integrates over the cell,
since `E(λ)=f |Dλ|²` even there. This condition is **not**
ordinary rest divergence: `div₄ E=div_rest E+E·D_u u`.
Nor is it automatic from a moving Maxwell equation. Without
the appropriate global divergence and boundary conditions,
only the local direction and advection statements follow.

### 4. Two controls on what was assumed

On a flat torus with fixed bath take λ an angular x coordinate
and β a local y coordinate plus t, with global differentials.
Then `F=dx∧(dy+dt)` has constant solenoidal `E=−dx`,
orthogonal gradients and locally `E·R=0`. The test function
of λ is not global; neither is this choice of R. Even the
basic gradient-flow obstruction must respect periods.

For a **strictly spatial** control in a fixed bath, let
`λ=x`, `β=y` on an open Euclidean box and take
`K=dx∧dy+dt∧dx`. The printed spatial wedge and both
perpendicularities hold, the rotation is locally `x dy`
and K is closed. But this particular pair has zero time
rates and does not produce the electric component. Temporal
data cannot be inferred from those printed spatial identities
alone. This local control is not a global wave. No claim
is made about existence with an atlas of changing charts,
an independent temporal potential, nonzero divergence or a
different reconstruction of the material axis. Analytic
deduction after `9d8c1b0`.
