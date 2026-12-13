# Does orthogonality determine the PP load rate?

**No on the velocity ledger, even imposing both conditions through time.**
The [periodic proof](AMT-TANGENT-CLOSURE.md#3-first-nonzero-order-two-different-obstructions)
needs a qualification about which lifts it compares. A different, local
example forces incompatible rates. On a regular transverse patch the
answer changes: given the split, the rotation can be recovered and its
rate has at most one scalar constant of freedom per connected patch.
Nonuniqueness of allowed rates there does **not** rule out a selection law.

## Analytic freeze · 2026-12-13 · OURS

Test the [cold tangent](AMT-TANGENT-CLOSURE.md#1-which-variables-can-vary)
in its supplied inertial Minkowski rest frame, same scaled coordinates
and spatial dual. Below `e,r,b` denote first signed-amplitude coefficients,
`r=l ∇β`, `b=curl r`, `div e=0`. Set the other velocity channels initially
zero. Test the lossless pair

    ė = −p curl b,     ḃ = h curl e,     α³ ṡ₂ = 2(e·ė + r·ṙ).

Require smooth lifts, fixed spatial scales, and test separately
`G: ∇l·∇β=0` and `T: e·r=0`, including their time derivatives.
Falsifier for universal deterministic closure: identical whole slices
and split, each admitting induction, with **disjoint** possible load
rates. Challenge by arbitrary curl-free changes of rate, zero induction,
uniform slip, and exclusion of singular radius charts. Use exact identities
only. Under the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md) this tests
kinematic compatibility, not a material law, conserved exchange, physical
signal support or preparation from rest. No run.

## What the sources constrain

Checked the [pinned subtree](AMT-CHANNELS.md#source-and-assumption-ledger)
(`02617fb`, Git tree `7b8736a85ba4f2066972d6a08726605353ce18c8`).
[PP 103–124](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L103)
calls the velocity components orthogonal and gives G explicitly for
the wedge norm. Take T seriously as a strong pointwise reading.
[Lean v6.1 theorem 9b](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L806)
requires G **and** nonzero `∇l` for the radius rewrite; it does not
require T for that equality. Neither spatiality relative to u
([Lean 642](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L642))
nor [PP 365's slip–vorticity condition](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
`e·b=0` is T. Use [PP 151](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L151)
directly at zero gradient. [PP 1859–62](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1859)
specifies a wedge rate; either [sign convention](AMT-CHANNELS.md#c1--first-order-orientation)
works below.

The original constant-offset torus pair passes G even during induction:
`β=y` angular, `l=±m+t h sin x` at first jet. Its single-valued
replacement fails G already initially (`2m cos(2y) cos y` up to sign).
Both fail T wherever the two velocities are nonzero. In fact G and
`b=0` force `∇l=0` wherever `∇β≠0`; at a critical point
of β approached by such points both gradients vanish by continuity,
forcing `ḃ=0` there. Thus simply replacing the angle by a sine with
constant multiplier cannot carry the proposed induction.

## Repair on an open box

Take `1<x<2`, bounded y,z, `m>0`, and at time zero

    e=x ŷ,     β=x,     l±=±m,     r±=±m x̂,     b=0.

Both potentials are single-valued, the rotational forms exact, and
`α³s₂=x²+m²`. Multiplying velocities by ε gives identical full PP
slices with positive q for sufficiently small ε. In fact

    l±(t)=±m−h t y,     β=x,     e=x ŷ,     b=h t ẑ

solves the coefficient pair for either p, preserving G, T and `e·b=0`.
This checks separate realizability beyond just a formal jet.

For **any** admissible rates, `ė=0` and differentiated T give `ṙ_y=0`
on the box. Hence the z induction equation says `−∂y ṙ_x=h` for
each lift. Equal load rates would require `ṙ_x⁺+ṙ_x⁻=0`, whereas

    α³ ∂y(ṡ₂⁺−ṡ₂⁻) = −4mh.

No exact correction can change this slope. Even a common unspecified
ė would give opposite `ṙ_y` by T, so the summed argument still works.
For `h=0` or uniform e the stationary lifts pass. The obstruction uses
T as a maintained constraint, not just initial perpendicularity.
It excludes a common slice rule on this domain without distinguishing
boundary data. The affine fields are not periodic; this does not prove
the joint G,T claim for globally periodic or decaying preparations.

## Regular chart: reconstruct first, then count rates

Require G and T throughout, `e×b≠0`, known `M=|r|>0` from the separate
budget, and a smooth lift on a connected patch. Since `r·b=0`,

    n=(e×b)/|e×b|,     r=σ M n,     σ=±1.

Continuity fixes a constant sign and `curl(M n)=σ b` picks at most
one. Failure of both signs rejects the data. This is a necessary test,
not existence. The box at `b=0` cannot use it. With G and `∇l≠0`,
`b=0` actually forces `r=0`, excluding that box altogether.

Compare two rates with common `ė,ḃ` at the reconstructed r. Differentiating
both perpendicularities forces `δṙ=a r`. Curl equality gives
`∇a×r=−a b`. Also G implies

    r×b/M² = ∇ log|l|.

Subtract the time derivatives of this identity. The numerator variation
is a times the numerator and the denominator variation twice that
fraction, so `−a ∇ log|l|` must itself be a gradient. Taking curl
yields `∇a×∇l=0`. Thus `∇(a l)` is parallel to `∇l`. But
`curl(a l ∇β)=0` makes it parallel to `∇β` too. G and nonzero b
force `∇(a l)=0`. In either fixed normalization of l this gives

    δṙ=C ∇β,     α³ δṡ₂=2C l |∇β|².

Conversely adding a spatial constant C to `l̇` realizes that freedom
at first jet. One specified rotational power at one point fixes it
given existence. If M and its rate were both supplied, differentiating
`σ M n` would already settle the question; a slice budget supplies only M.

For a sharp check replace the box multiplier by
`l=m−B y+t(C−h y)` with constant `B≠0`, restricting the box and time
so l and `B+h t` stay nonzero. Now `b=(B+h t)ẑ`, the same e works,
and every C preserves the constraints and wave pair. This is one
initial lift with many possible rates, unlike the disjoint-rate pair.
The regular conclusion needs a regular **coefficient** chart; it does
not settle parallel e,b, vanishing channels, an unknown split, or
global matching across degeneracies.
