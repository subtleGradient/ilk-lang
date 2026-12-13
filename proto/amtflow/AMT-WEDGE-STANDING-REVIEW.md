# Does a zero initial wedge protect the orthogonal chart?

## Independent analytic freeze

Audit [AT119](AMT-WEDGE-STANDING.md) (draft blob `1fc667c` seen
before freezing). Require exact identities on a flat bath slice:

1. Recover the spatial test from the inverse flow differential.
   Check the signed rank at the proposed point, amplitude scaling,
   and a control with an orthogonal pair.
2. Reconstruct both curls, divergence constraints, perpendicularity,
   initial data, dispersion and signed energy balance.
3. Exhibit local potentials directly. Check velocity and wedge through
   every time node, separating smoothness from rank and radius division.
4. Test the cutoff, observer and onset claims against the actual domain
   of dependence and [admission limits](../../.tasks/task-shatter-relativity.md).

Any mismatch blocks the corresponding inference. No numerical tolerance,
simulation, material prediction or campaign admission.

## Verdict · passes as a linear counterexample

Zero initial rotational velocity and area, even with `E·B=0` for
all time, do not ensure an orthogonal spatial pair later. The failure
is local on a fixed open patch at every nonzero magnetic amplitude.
It says nothing about evolution from zero slip as well.

### Inverse flow check

Let F be the differential of the spatial B-flow at line parameter u,
`F(0)=I`, `F′=D F`. First integrals have gradients transported by
`F⁻ᵀ`. Thus their dot product uses the initial gradients and the form
`M=F⁻¹ F⁻ᵀ`. Writing `S=D+Dᵀ`, differentiation gives

    M′ = −F⁻¹ S F⁻ᵀ
    M″ = F⁻¹ [D S + S Dᵀ − (B·∇)S] F⁻ᵀ.

Restrict **after** differentiating to the initial normal plane.
If these two derivatives and M span its symmetric forms, no independent
p,q can annihilate them all: `pqᵀ+qpᵀ` itself contracts to
`|p|²|q|²+(p·q)²>0`. Rank loss alone gives no converse. For example
`B=(0,0,f(x))`, f positive, has only the identity row on restriction
and admits `a=∫f(x)dx, b=y` locally.

At the [specified point](AMT-WEDGE-STANDING.md#3-evaluate-without-any-choice-of-potentials)
`e=−(1,√5,0)/√6`, `l=(√5,−1,0)/√6`. The horizontal Hessian
`diag(−1,1)/2` gives `a=1/3, b=√5/6`. For `B_*`, the mixed
entries of S vanish throughout since `∂z B_X=−∇_X B_z`.
In fixed axes `S_le=−2cb`, `D_ke=−sg`, `S_kk=−2cφ=0`
at the point. Hence in columns `(ll,kk,lk)` the three rows at u=0 are

    (1,       1, 0)
    (−2ca,    0, 0)
    (⋆,       ⋆, 2csbg).

Their determinant is `4c²sabg=√5/6`. For `h B_*` it is
`h³√5/6`. Continuity for the unit profile in a smooth local normal
frame suffices; no lower bound uniform as h tends to zero is needed.

### Standing mode and signed exchange

Writing `s=sin z, c=cos z` gives

    U   = (2s sin y, −s sin x, 0)
    B_* = (c sin x, 2c sin y, −sφ).

The first curl has axial entry `−sφ` and horizontal entries
`c(sin x,2 sin y)`; curling again gives `(4s sin y,−2s sin x,0)`.
Both divergences and `U·B_*` vanish. With `h″=−2h`,
`h(0)=0, h′(0)=ε`, this gives `B_t=curl E, E_t=−curl B`
and `r_t=E` in the [matrix convention](AMT-CHANNELS.md#c1--first-order-orientation).
Reversing E for the opposite curl convention also changes `r_t` to
`−E` in that notation.

The density `w=(|E|²+|B|²)/2` obeys `w_t=div(E×B)`, so the outward
energy flux is **−E×B**. The box means of `|U|², |B_*|²` are
`5/4, 5/2`; hence `mean(w)=5(h′²+2h²)/8=5ε²/8`. Each Fourier mode
has one horizontal unit wave number and one vertical unit wave number,
so `ω²=|k|²=2`. This is a free exchange of initially supplied energy.

### Explicit ordinary lift

On `0<x,y,z<π` take

    β = 2 log tan(x/2) − log tan(y/2)
    λ = h sin z sin x sin y.

Since `∇β=(2/sin x,−1/sin y,0)`, `λ∇β=r` exactly. Its curl is
`∇λ×∇β=B`; also `λ_t∇β=E`. No division by h occurs. At
`t=nπ/√2` the spatial pair has rank one, not two: `∇λ=0` while
`∇β≠0`. Smooth continuation is not continuation of a regular
[radius quotient](AMT-LIFT-RATE-REVIEW.md#what-the-sources-constrain).
At other times the rank test excludes even a fresh orthogonal pair
for B alone. This local chart makes no periodic global potential claim.

### Detector and scope

For a bounded detector through finite T, choose a smooth compact χ
equal to one on a neighbourhood of its backward footprint at zero.
`ε curl(χ B_*/2)` is solenoidal and agrees there with `εU`.
Zero initial B and `r=0` are global. Both free fields satisfy the
unit-speed wave equation by the propagated divergence constraints;
their initial time derivatives also match on the footprint by the
curls. Integrating E vertically recovers r in the same dependence
region. No perpendicularity claim follows in the cutoff shell.

The torus gives global perpendicularity, not finite total energy on
its infinite cover. A joint observer change carries the bath slice
and detector, not a new choice of simultaneity on a fixed torus.
The example does not enforce `E·r=0` (`E·r=h′h|U|²`), supply
material feedback, or verify a loaded signal cone. It tests only the
extra gradient orthogonality behind the radius rewrite.
