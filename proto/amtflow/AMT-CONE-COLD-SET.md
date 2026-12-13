# Can loaded and cold regions coexist in one regular flat PP domain?

## Freeze AT272

Use the [AT271](AMT-CONE-ROTATING.md) derivatives
to test a logarithmic minimum principle including
the lower-order geometric terms and unbounded
pressure. Include positive-measure cold sets,
extension through launch, connectedness and the
distinction between spatial, spacetime and trace
zeros. Check which hypotheses obstruct compact
causal disturbances. Analytic only.

## Result · a regular flat PP disturbance cannot have a cold exterior

On a connected open spacetime domain assume the
[flat PP symmetric deviation current](AMT-CONE-TRACE.md#1-hypotheses-and-the-mixed-slot-cancellation)
has zero distributional double divergence, a smooth
unit timelike material extension locally through
zeros and locally square-integrable rest pressure.
Then either the deviation energy vanishes almost
everywhere, or it is positive almost everywhere.
In the latter case even the Sobolev trace of the
rest energy cannot vanish on a positive-area part
of an interior smooth hypersurface.

In particular these hypotheses rule out a nonzero
compact causal pulse on an otherwise cold connected
slab, **without** assuming a moving front, a q
margin, a uniform global boost bound or a lifetime
extending to infinity. This is an obstruction to
the proposed whole flat current, not a positive
prediction of instantaneous action.

### 1. A logarithmic test with bounded dual flux

Use [AT271](AMT-CONE-ROTATING.md) in a material
box, `P_c=1`, `e=1−q`, `p=e/q`. The principal
fluxes are `e_s` and `A Xp`, both in local L².
Move `d e_s+c p_s` into divergence form by the
product rule. Thus for compactly supported H¹
tests φ the equation gives

    ∫ [e_s φ_s + A Xp·Xφ]
        = ∫ [L φ_s + M·Xφ + N φ],
    |L|+|M|+|N| ≤ C(e+p)

on compact subboxes. Signs are absorbed in the
smooth coefficients of the linear forms. The
extension from smooth tests follows by density;
no time derivative of p is paired pointwise.

Let χ be a compact smooth cutoff, `0<δ<1`, and
test with `φ=χ²/(e+δ)`. This is an auxiliary
family of H¹ tests, with δ sent to zero, not a
change to the state, measurement or pressure.
By `Xe=q² Xp` the positive quadratic term after
rearrangement controls

    B²=∫ χ² [|e_s|²+q² |Xp|²]/(e+δ)²

up to a fixed ellipticity constant. Time cutoff
terms are at most `C B`. Spatial cutoff terms
are at most `C B ‖1/q‖₂`, by extracting
`χ q |Xp|/(e+δ)` from the product. The lower
flux terms differentiating the denominator cost
at most `C B ‖(e+p)/(e+δ)‖₂` since `|Xe|≤q|Xp|`.
All remaining terms cost `C‖(e+p)/(e+δ)‖₁`.
These norms are over the fixed compact box, and

    (e+p)/(e+δ) ≤ 1+1/q,       1/q=1+p.

Thus B is bounded independently of δ. In the
full coordinate frame, on every smaller ball,

    ‖∇_{s,Y} log(e+δ)‖₂ ≤ C.

Neither the cutoff estimate nor the conclusion
uses an upper bound on p.

### 2. Pass from gradients to the zero set

On any such ball with positive loaded volume
there is a subset of positive volume with `e≥a`
for some a positive. There the logarithms are
uniformly bounded. Poincaré's inequality applied
after subtracting the ball mean bounds the means
too: compare the mean with the average on that
subset by Cauchy–Schwarz. Thus the logarithms
are uniformly H¹ on the ball. Fatou excludes
positive volume with e zero there, and weak
compactness yields `log e∈H¹` locally there.
Overlapping balls propagate the alternative on
the connected domain since each open overlap
has positive volume. Coordinate changes on compact
subboxes preserve these statements.

On a smaller smooth hypersurface patch the H¹
trace inequality likewise bounds the L² traces
of `log(e+δ)` uniformly. For fixed δ the trace
is `log(Tr e+δ)` by Lipschitz composition on
`0≤e≤1`. Fatou again excludes a positive-area
zero trace. These arguments concern actual
Sobolev traces, not arbitrary values assigned
on a spacetime null set. They do not exclude
isolated zeros.

### 3. Launch and the physical boundary of the result

An open cold exterior on any positive-duration
subslab already gives the zero branch. Even
without assuming exterior support propagation,
a cold launch ball with zero initial momentum
divergence permits the [AT270 zero extension](AMT-CONE-STEKLOV.md#1-scalar-equation-through-launch)
in a smaller cylinder. With the moment and axis
hypotheses **through** that patch, the extended
domain has open cold volume in its added past.
The conclusion propagates through the connected
interior where the same regularity holds. An
initial energy trace alone is not the pair of
boundary conditions used for that extension.
First-order weak conservation provides the usual
slice statements by testing the energy against
spatial functions and using the integrable flux.

The proof cancels arbitrary antisymmetric current
under the scalar test; it does not show that the
skew field vanishes by itself. Nor does it give
a smooth material extension at unloaded points
where the tensor may not select one. A singular
axis, failure of the pressure moment, an additional
surface current, or a connection modifying the
double divergence changes the question. The
pressure moment uses a rest scalar and the open
domain and launch apparatus transform together.
Analytic deduction after `63cdf1f`.
