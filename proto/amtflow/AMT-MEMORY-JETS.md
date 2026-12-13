# Can spatial tensor derivatives recover the missing signed shear?

## Freeze AT30

In the [AT29 return](AMT-MEMORY-CENTER.md) identify the PP metric
axis with the material velocity and assume the positive load controls
that velocity. Test whether a finite spatial jet of the symmetric
tensor history on the central worldline suffices for exact R1 recall.
Require a reconstruction at zero load including degeneracies, sharp
derivative order and a conditioning test under sign reversal. Distinguish
the proposed bridge from a law for the velocity, and history from
a terminal slice. Analytic only.

## Result · the third spatial derivative is sufficient and sometimes necessary

There is a constructive way to recover the signed mechanical response
from the symmetric entries alone. It needs an additional identification
of the metric axis with transport. The inverse loses precision near
unloading even in exact, smooth compatible families.

### 1. What the tensor must encode

In the [time-oriented bath convention](AMT-FRAME-RECOVERY.md#1-exact-inverse-and-image-test)
write `M=sym U`, `u=Γ(1,v)`, `Γ=(1−|v|²)^(−1/2)`, and

    q=det(η⁻¹M)^(−1/2),     D=1−q,     g=1/q−q,
    M₀ᵢ=−g Γ² v_i.

Assume smooth data, `0<q≤1`, a known stationary central trajectory
`v(t,0)=0`, and **OURS**: v is the material velocity in these bath
coordinates, with `D≥κ |v|²` locally for a fixed κ positive. For
example, adding the bath identification `v=L+V+R` to the velocity
ledger gives `κ=1/(1+2α)` by weighted Cauchy–Schwarz in common
light units. This is not automatic for vectors defined in different
frames. Only the inequality is needed. The bath, derivatives and
trajectory must be transformed together; on a boosted data set
use the original bath tetrad directions, not a different simultaneous
slice. This tests the information in an assumed history, not the
cone or dynamics producing it.

### 2. Exact inversion including zero curvature

At each time let `J=∇v` with `J n=∂ₙv` at the center. If `D>0`,
then `J n=−∂ₙ M₀·/g` there, since Γ is one and v vanishes.
If `D=0`, it is a spatial minimum. Put `H=∇²D` and
`h=nᵀHn`. Differentiating along any unit direction n gives

    h ≥ 2κ |J n|²,       ∂ₙ³ M₀· = −6 h J n.

Indeed `g=2D+O(D²)`, `D(sn)=h s²/2+O(s³)`, and
`Γ²v(sn)=s J n+O(s²)`. The dot in `M₀·` denotes its three
spatial entries. Divide only when h is strictly positive; for
`h=0` the inequality proves `J n=0`. Three basis directions
suffice even if H is singular. No division at a zero, tolerance
or regularization is involved. If the axis can move on an open
unloaded patch, the inequality fails and this last conclusion
is unavailable.

Along the central label integrate `F_t=J F`, `F(0)=I` in the
initial material coordinates. Then `s=1/det F`, `C=s^(2/3) FᵀF`
there exactly, since the trajectory is at rest in the bath.
The [proper R1 rates](SC1-RELAX.md#2-state-and-algebraic-rates)
with zero initial memory and heat now reconstruct γ and χ, hence
the entire stress including the orientation. This uses no separate
archive of gradients, stress or the frame. It requires the history,
not merely these derivatives at release. The same method does
not assert that a single displacement represents γ as a metric.

### 3. Sharpness and loss of conditioning

On the [AT29 motions](AMT-MEMORY-CENTER.md) use a particular
algebraic reader `L=v`, `V=R=0`, zero background, `q=1−|v|²`
and the material axis. This uses the potential bath velocity,
not a derivation of the PP split on moving orthogonal slices.
Near the center `v=g_drive′(t) S x` exactly, with
`S=diag(a,−a,0)` or its negative. The skew part is zero, and
the diagonal time and spatial blocks of M are even under reversal.
The mixed entries are odd but start at cubic spatial order.
Thus the two histories, including all time derivatives of spatial
jets through order two, coincide at the origin. Their traction
contrasts are opposite and nonzero. The terminal tensor fields
even coincide everywhere during the returned rest interval.

For fixed drive the sup difference of third jets over the history
is of order `a³`, while the stress difference is of order a by
the nonzero derivative in AT29. No uniform pairwise Hölder bound
of exponent greater than `1/3` holds there. For the zero-load
inversion itself there is a matching estimate on bounded jets:
write `X=J n`, `Y=J̃ n`, and let δ bound differences of h and
`h X` between the two records. With `|X|,|Y|≤K`, choose the
larger h as the coefficient of `X−Y`. Then

    max(h,h̃) |X−Y| ≤ (1+K) δ,
    max(h,h̃) ≥ 2κ max(|X|²,|Y|²) ≥ κ |X−Y|²/2.

The resulting cube-root bound transfers to the finite-time stress
on compact regular state ranges by the ODE difference estimate
(bounded derivatives of the right sides and Gronwall). The input
δ is controlled by the spatial jet discrepancy there by the smooth
determinant formula. This bound compares histories remaining at
zero central load; it is not a noise model for differentiating
discrete samples or for matching loaded to unloaded events.

In particular a missing pointwise direction need not be added as
a fundamental state. The price here is a material-axis assumption
and signed information in third derivatives of the recorded field.
No new source of work, pressure law or launch capability follows.
Analytic deduction after `405cbc2`.
