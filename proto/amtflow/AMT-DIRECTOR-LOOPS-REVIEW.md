# Independent audit of the weighted circulation test

## Freeze · AT294

Target: [AT294](AMT-DIRECTOR-LOOPS.md), working blob
`f46e447dc0c28d4ff0ce8e63f204943328265972`.
Check both inequalities independently, including strictness without
uniform slack, the cost sign, compact support, exact curvature after
smoothing and the endpoint function class. Try to close a saturating
torus path and test the claimed supremum. Check the pressure normalization,
chart freedom, topology and observer assumptions. Analytic only; no
evolution or [physical admission](../../.tasks/task-shatter-relativity.md).

## Verdict · pass for unrestricted spatial primitives

The supremum is the smooth infimum. Strict feasibility requires a
uniform gap in the **loop ratios**, even if none is required of the
candidate at infinity. The torus example separates this from strict
inequality on each individual loop. It actually has a smooth minimizer;
it does not demonstrate failure of smooth attainment.

### Lower bound and strictness by mixing two lifts

On ℝ³ take any smooth primitive B by contraction to a point. In the
exterior of a ball enclosing the curvature, B is closed and the exterior
retracts to a sphere, so `B=dh` there. With χ zero on a collar of the
ball and one far out, `A=B−d(χh)` is compact. The derivative must act
on the product. Stokes now gives the same flux for every spanning
chain and bounds each ratio by `sup |R|/b` for any smooth primitive R.

Suppose `|R|<b` everywhere. On a ball containing supp A let
`δ=min(1−|R|/b)>0`, `K=max |A|/b`. The primitive
`(1−t)R+tA` has utilization at most `1−δ+t(δ+K)` inside and
`1−t` outside. Taking `0<t<δ/(δ+K)` proves `m<1` directly.
This argument needs neither decay of R nor a maximizing path.

### Upper bound and endpoint

For the directed cost `m b ds−A`, closing by any fixed return bounds
all outgoing costs below by minus the return cost. Appending a segment
to near-minimizers in both directions traps the potential increment
between `−∫A ± m∫b ds` along that segment. Bounded coefficients give
global Lipschitz continuity. At differentiability points the directional
inequalities for every unit vector give `|dψ+A|≤mb`, with a plus sign.
If m vanishes, all small disk fluxes vanish, hence Ω vanishes and the
zero field suffices.

For m positive, outside H the median construction preserves the
gradient bound: on each straight segment lying there, all three
branches are `m b_out`-Lipschitz by the segment estimate and the
radial slope bound. Taking min and max preserves that constant.
Splitting a line at the sphere gives a global Lipschitz bound since
the traces match. The potential is zero beyond `H+M/(m b_out)`.
Thus the weak gradient has no surface term, and `d²ψ=0` distributionally.

For a nonnegative unit mollifier η of radius ε, the smooth field is

    A + d(η*ψ) = η*(A+dψ) + A − η*A.

It is compact, hence square integrable, with derivative exactly Ω.
The excess utilization is bounded by
`ε(m Lip(b)+Lip(A))/b_min`. Sending ε to zero proves sharpness;
choosing excess below `1−m` proves sufficiency. The weak field itself
achieves essential peak m: a smaller bound would give the same smoothing
contradiction to Stokes. No restriction of an almost-everywhere bound
to an individual curve is needed. General smooth attainment is open
**in this argument**.

### Saturation without a closed orbit

Orient a putative equality loop for positive flux and use arclength.
Then `1−A(γ′)` is nonnegative with zero integral. Continuity forces
the image onto the torus, and equality in Cauchy–Schwarz fixes the
tangent almost everywhere. Lift the angles to ℝ²: the net displacement
is `s(1,√2)` with s strictly positive, impossible in `2πℤ²`.
Conversely a segment of length T closed by a chord of length at most
the torus diameter D has ratio at least `(T−D)/(T+D)` for `T>D`.
The compact A attains one. This checks general exact curvature, not
realizability by a director.

### Scope of the ledger

Multiplying the [direct pressure balance](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149)
by `αc²` gives `αc²q=b²−|R|²` under [AT293's proposed charge](AMT-DIRECTOR-CAP.md#1-what-is-being-identified).
Zero b precludes strict positivity. Changing a chart while compensating
its gradient leaves R fixed; varying R by a gradient can change the
load. Bare Clebsch restrictions are not enforced. Nonzero closed-surface
flux obstructs exactness; nonbounding loops need period data if those
circulations are fixed. Neither issue arises on this slice.

A joint boost transports the rest metric, loops, forms and observer
together, preserving both integrals. This supplies no rule for changing
the observer alone, selecting a phase in time or balancing its work.
