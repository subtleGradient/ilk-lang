# Can the opposite lifts separate on a torus?

**Obstruction before ambiguity.** At zero mean slip, a periodic slice
with zero wedge and nonzero slip has **no** induction jet preserving
velocity orthogonality. This holds even with unrestricted harmonic rates.
For the straight layers below, even a mean slip cannot rescue nonuniform
slip. Neither result proves a unique load law on the remaining slices.

## Analytic freeze · 2026-12-13 · OURS

Use the [lift review's source readings and coefficient test](AMT-LIFT-RATE-REVIEW.md)
and [cold scaling](AMT-TANGENT-CLOSURE.md) in the supplied inertial
Minkowski rest frame on a flat spatial `2π` torus. Smooth periodic fields,
fixed spatial scales, signed first coefficients, other velocity channels
initially zero:

    r=l ∇β,   b=curl r,   div e=0,   ė=−p curl b,   ḃ=h curl e,
    G: ∇l·∇β=0,   T: e·r=0,   α³ ṡ₂=2(e·ė+r·ṙ).

Require G and T through first time derivative. Compare identical tensor
and split only after **each** lift admits a jet. Seek disjoint load rates
or a necessary compatibility test excluding the proposed lifts. Challenge
with arbitrary closed corrections, nonzero means, angular versus real β,
critical points, zero induction, uniform slip and a balanced nonzero wedge.
Exact identities only. Under the [source distinctions](RELATIVITY.md) and
[admission gate](../../.tasks/task-shatter-relativity.md) this is a
kinematic falsifier. No feedback, physical energy exchange, preparation,
signal support or campaign is inferred.

## The missing zero mode

Write brackets for volume averages, `E=⟨e⟩`, `R=⟨r⟩`. Induction fixes
every transverse nonzero Fourier mode of ṙ. The remaining nonzero modes
are gradients, so for periodic real φ

    ṙ = h(e−E) + ∇φ + Ṙ.

This is a necessary representation, not permission to choose Ṙ freely
in a Clebsch lift. For angular β, `dβ=k·dx+dψ` with integer winding k
and periodic real ψ; smooth evolution fixes k, so β̇ is single-valued.
Real periodic β has k zero. Neither fixes the mean of `l dβ` in general
even under G: let `∂x ψ` be two disjoint smooth bumps of opposite
equal integral in x, with l taking different constant values on their
supports and changing only in the gaps (take `k=0` or `k=ŷ`). For a
closed r the coordinate periods are `2π Rᵢ`; for nonclosed r loop
integrals can depend on the representative. Even initially exact r
does not by itself prescribe Ṙ.

Average differentiated T. Periodic curl is self-adjoint and the gradient
term pairs to zero with solenoidal slip. Thus

    0 = ⟨ė·r+e·ṙ⟩ = −p⟨|b|²⟩ + h⟨|e−E|²⟩ + E·Ṙ.             (1)

In particular, setting the harmonic part of `ṙ−h e` to zero means
`Ṙ=h E`, **not** `Ṙ=0`. At `E=0` neither choice nor any other harmonic
correction matters. For nonzero h and `b=0`, (1) then forces `e=0`.
Both opposite lifts can stay stationary, so their load-rate sets overlap.
The same conclusion of overlap holds for uniform slip at zero wedge
or for `h=0` there. No radius division or even G was needed.

If slip has zero mean initially, it stays so under the pair since
`⟨ė⟩=0`. For `ph>0`, (1) then requires equal weighted squares
`h⟨|e|²⟩=p⟨|b|²⟩` at every time. Their sum is constant by the pair
and integration by parts, so each must be constant separately. In
particular `⟨b·curl e⟩=0` is another necessary test for an interval.

## Nonzero mean: straight layers still fail

Take `l=±m` constant, `m>0`, `∇β=g(x) x̂`, with g nonzero on a dense
set. This covers `β=x` angular and `β=sin x` real with exact initial r.
T and continuity give `eₓ=0` everywhere. Put `a=l̇`. Induction requires

    h curl e = ∇a × (g x̂),
    h ∂x(e_y,e_z) = −g (∂y a,∂z a),    ∂y e_z−∂z e_y=0     (h≠0).

Take transverse divergence: `g Δ_yz a=0` since `div e=0`. On each
transverse torus with `g≠0`, integration against a gives zero transverse
gradient. Hence induction vanishes everywhere, including the critical
planes, and curl-free solenoidal e is constant. Differentiated G also
requires `g ∂x a=0`, leaving only constant a. This argument already
blocks nonuniform slip without using that last restriction.

For example `e=(D+sin x) ŷ`, `D≠0`, passes initial G,T and (1) would
allow `Ṙ_y=−h/(2D)`. The layer test forbids the jet. Conversely for
`e=D ŷ`, `l(t)=±m+t C` with fixed β solves the pair and both constraints.
It gives `α³ ṡ₂=±2m C g²`: many rates, but a common zero. For the angle
`Ṙ=C x̂`; for the sine `Ṙ=0` for **every** C. Thus prescribing harmonic
data alone does not generally determine the power, even with zero
rotational periods throughout.

## Check that balance is not sufficient

For `ph>0` take `l=cos y`, either β above, and

    b=g sin y ẑ,     e=√(p/h) g sin z ŷ.

These satisfy initial G,T, both divergences, `e·b=0`, zero means and
(1) by equal sine squares. Yet at `z=0` slip vanishes, so no ṙ can
cancel `ė·r=−p g² cos²y` in differentiated T where this is nonzero.
One may take `x=0, y=π/4`, away from either gradient degeneracy.

The [open-box slope](AMT-LIFT-RATE-REVIEW.md#repair-on-an-open-box)
does not face the periodic integration identity. Here the general
nonzero-mean case with free harmonic rates and curved layers, and
disjoint rates on compatible nonzero-wedge slices, remain open.
