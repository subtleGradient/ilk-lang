# Does a translating return trap heated material? Independent review

**The telescope is valid.** It gives a linear lower bound on the
displacement of *every* parcel in the pattern frame, not just the
absence of a fixed point. No label-excess sign, optical-gradient
threshold or small-strain approximation is needed. The essential
qualifications are return of the transported spatial metric (or a
uniform distortion bound), far-rest control of the flow map, and
localization of something carried by the parcels.

This is an analytic check of the [AST-HEAT](AST-HEAT.md) moving-return
argument under the regular hypotheses of [AST-HEAT-RETURN](AST-HEAT-RETURN.md).
It does not use the proposed signed total virial.

## 1. What returns and what is advected?

Use the far-medium η frame, material coordinate velocity `w=u_sp/u⁰`,
and the lab-time flow `φ_t` starting at time zero. Assume a smooth
complete flow on full space for the slab, with invertible time maps
(smooth and subluminal suffices on each finite slab). Write
`τ_b x=x+b`, `b=vT≠0`, and

    F = τ_{−b} ∘ φ_T,        X(T,x+b)=X(0,x)

for each returning Eulerian quantity X. Here F is a map, not the
Maxwell two-form. For a repeated velocity history, `Fⁿx=φ_{nT}(x)−nb`
by translation covariance of the ODE. For the one-slab isometry proof
below even the abstract iterates suffice.

With positive mobility and heat denominator, integrated heat balance
under the stated no-loss hypotheses forces `A=0`, hence `Dγ=Dχ=0`.
This does **not** imply `Y=I` in a field. Put `P=∂_xψ` on a lab
slice, not in a succession of local rest axes. Compatibility gives

    ψ(t,φ_t x)=ψ(0,x),     P(t,φ_t x) D_xφ_t=P(0,x).

Here `D_x` is the spatial Jacobian. The components of γ in the same
label chart are constant along the flow. Thus for `G=PᵀγP`,

    φ_t* G(t)=G(0),      φ_t*χ(t)=χ(0).

G is positive definite: a spatial vector in the kernel of Ψ would
have to lie along timelike u. Also `√det G=|det P|=sΓ`, using
`det γ=1` and `h=P(I−wwᵀ)Pᵀ`. This is precisely the lab label measure,
not s alone. A covariant relabeling of γ cancels the Jacobians on P;
the labels themselves need not return.

Require `τ_b*G(T)=G(0)` and the corresponding scalar return for χ.
Then `F*G(0)=G(0)` and `χ₀∘F=χ₀`. Return of an energy image alone
does not supply these equalities. For the witness `c(χ)=χ`, returning
χ and the optical metric recover G wherever χ is positive. At χ zero,
`A=0` gives `Y=I` since `c=0`; in material rest `PᵀγP=s^(2/3)I`.
In the lab this is `G=s^(2/3)(I+u_sp u_spᵀ)`, so return of s and u
fills that part as well.

**Far-state check.** Uniform `w→0` on the slab gives
`F(x)=x−b+o(1)` since a trajectory starting at x stays within T of x.
Convergence for each time, with the subluminal bound, also suffices by
dominated convergence along any escaping sequence. Separately assume
`λI≤G(0)≤ΛI` with `0<λ≤Λ<∞`. Full relaxed far rest plus smooth
regularity on compact sets suffices. Velocity decay alone does not
bound strain. For instance, if `s→1`, `u→(1,0)`, and material-rest
field energy `W→0`, the [equilibrium axes](AST-HEAT-RETURN.md#field-bound-in-an-arbitrary-lab)
give `μ|y_i−y_j|≤2W`. Unit product gives `y_i→1`, then `G→I`.
Alternatively cold convergence of the full rest energy with `s→1`
controls the nonnegative shear and field contributions directly.

## 2. Quantifiers in the telescope

Let d be distance for `G(0)`, so `√λ |x−y|≤d(x,y)≤√Λ |x−y|`.
F is a surjective isometry. Fix **any** p and positive integer n.
Set `B_n=d(p,Fⁿp)`; assume no bound on this sequence. For this fixed
n only, composition gives `Fⁿx=x−nb+o(1)` at spatial infinity.
Along `x_j=x₀+jnb`, `ε_j=d(Fⁿx_j,x_{j−1})→0`. Hence

    d(p,x_j) = d(Fⁿp,Fⁿx_j) ≤ B_n + d(p,x_{j−1}) + ε_j.

Sum, divide by j and take `j→∞`. The error has zero Cesàro mean;
the lower Euclidean comparison gives

    d(p,Fⁿp) ≥ √λ n|b|,       |Fⁿp−p| ≥ √(λ/Λ) n|b|.

There is no interchange of large n and large radius, no need for
summable errors and no need to choose p from the heat support. A
geodesic minimizing the distance need not stay near infinity. The proof
uses global distance comparisons, not asymptotic straightness of rays.

In fact `Fⁿp/n→−b`: the lower bound forces escape, so each successive
increment tends to `−b`. Thus every parcel has zero mean **lab**
displacement per period in the large-n limit, when the actual history
repeats. The assertion is not that parcels are motionless.

## 3. Localization and the finite-measure variant

* If `χ₀→0` at infinity, a parcel with `χ₀(p)>0` stays in a bounded
  superlevel set under F, a contradiction. **Compact support is not
  required.** This works even for infinite integrated heat once the
  transport step is justified.
* If `∫sΓχ₀ dx<∞`, `χ₀ dvol_G` is a finite invariant measure. No
  nonzero such measure exists: for each bounded ball, the displacement
  estimate makes its images under sufficiently spaced iterates pairwise
  disjoint. Finite mass forces zero measure on the ball, hence everywhere.
  Equivalently use Poincaré recurrence on a positive-measure bounded set;
  recurrence of a specified point must not be assumed. Smoothness and
  `sΓ>0` upgrade almost-everywhere vanishing to pointwise vanishing.
  A single bounded material orbit is already excluded, even if it has
  zero measure.

There is also a way to justify zero production **before** using G, with
no global heat integral. The map F preserves `sΓ dx` by label continuity
and return of `sΓ`, whether or not γ is advected yet. Nonnegative
production and scalar return give `χ₀(Fx)≥χ₀(x)`. For each positive
rational threshold, suppose `{χ₀>threshold}` has finite label measure.
It is contained in its inverse image of equal measure, so the difference
is null. Taking all thresholds gives equality almost everywhere, then
everywhere by continuity. Monotonicity along the entire slab now forces
`Dχ=0`, and the reciprocal rate gives `A=0`. This covers both decay
and integrability. A wake not included in the returning thermal state
can invalidate this step.

## 4. Distortion, shear and the limits of the argument

An independent stronger version needs no exact G return. Suppose
the velocity history repeats up to b and the material maps on all
strobe slices have a common Euclidean Lipschitz bound L. This follows
from transport when `G(0)≤ΛI` and `G(nT)≥λI` uniformly, since
`φ_{nT}*G(nT)=G(0)`. It does **not** follow just from a finite
one-period derivative bound.

For fixed p and `ε>0` start a comparison trajectory at
`x_n=p−ε n b`. Outside a fixed ball, each F step advances at least
`|b|/2` in direction `−b`. For large n the whole comparison orbit
therefore stays at distance at least `ε n|b|−|p|` from the origin.
Its n increments are uniformly `−b+o(1)`. Thus

    |Fⁿp−(p−nb)|/n ≤ (L+1) ε |b| + o(1).

Taking n large first and then ε small proves the same drift. More
generally a bounded superlevel patch of any advected scalar, a material
species patch or a marked parcel cannot stay trapped in a bounded
region of the translating frame. A pattern replenished by different
parcels is not automatically a transported quantity.

**Adversarial controls.** Volume preservation by itself is too weak.
In moving coordinates take the lab velocity
`w=∇×[f(y)(v×y)/2]`, `y=x−vt`, with a smooth cutoff f equal to one
on a ball and zero outside a larger one. For small nonzero v this
is smooth, subluminal, divergence free and zero far away. Inside,
`w=v`, so a compact scalar moves with the pattern forever. This is a
kinematic counterexample to using only advected heat and volume; it
cannot transport a uniformly controlled returning G. A shear map
`(x,y,z)↦(x+g(y),y,z)` likewise preserves volume while its iterates
grow a derivative `n g′`; it illustrates the missing distortion bound,
not a localized far-rest solution. Conversely an oscillatory shear
with identity strobe is compatible with the kinematic argument when
`b=0`. Neither stationarity nor arbitrary time-dependent strain is
excluded by the telescope alone. A uniform far stream changes the
asymptotic step to `w∞T−b`; use the **relative** shift.

## 5. Consequence for the field

Under the moving hypotheses χ vanishes, so `c=0` and m is flat.
The source-free Maxwell field then has no nonzero finite-energy
translation-periodic return on ℝ³. For example, in spatial Fourier
space its two time branches away from zero have phases `±|k|T`.
Return requires `k·b±|k|T∈2πℤ`, a countable union of measure-zero
sets, even at a luminal pattern speed. An L² field cannot live on
them or at `k=0`. This step needs field return, not just return of
its intensity. With the [field-free recurrence hypotheses](SC1-RECURRENCE.md#2-irreversible-heat-implies-shear-free-motion)
the remaining mechanical motion is also excluded. There is no inference
here about transient trapping, local-only returns, nonreturning entropy
or the remaining lab-periodic case `b=0`.
