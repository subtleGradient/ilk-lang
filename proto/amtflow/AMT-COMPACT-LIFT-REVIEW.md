# Does a compact transverse wave need an exact rotational rate?

## Independent analytic freeze · 2026-12-13 · OURS

Audit [AT7](AMT-COMPACT-LIFT.md) at `96682f6` in its fixed bath
tetrad and scaled coordinates. Check both matched signs, integration
and local compatibility, compact support versus causal support, and
whether chart freedom or a degenerate history defeats necessity.
Try to sharpen the shell constant and time growth; challenge any
linear bound by allowing advance preparation outside the wave cone.
Require exact identities or inequalities, including zero modes.
Check [source scope](RELATIVITY.md) under the [admission
gate](../../.tasks/task-shatter-relativity.md). No candidate law,
physical run or numerical tolerance.

## Verdict

**AT7 passes. Its shell bound substantially understates the cost for
a Clebsch lift.** With nonzero wave data, any such lift maintaining T
to sufficiently late time t must satisfy, for data-dependent `c₀>0`,

    ‖r(t)‖_{L²(A_t)} ≥ c₀ t,
    ∫₀ᵗ ‖∇χ(s)‖₂ ds ≥ c₁ t^(3/2).

If r itself respects the release cone, the second bound improves to
`c₂ t²`. Thus even a uniform L² bound on rotational velocity precludes
global continuation. These are necessary conditions on leading
coefficients, not an assertion of existence, sharpness, or a uniform
finite-amplitude expansion to infinite time.

## Signs and controls

Write `ė=−σ curl b`, `ḃ=σ curl e`, `σ=±1`. For `e=V(x) ŷ`,
`b=B(x) ẑ` these give `ė_y=σ B_x`, `ḃ_z=σ V_x`, confirming the
[matrix (+) versus printed (−) distinction](AMT-CHANNELS.md#c1--first-order-orientation).
The flux for the half-sum of squares is `−σ e×b`. One sign flip
alone would give `∂tt e=−Δe` on transverse fields.

Since `curl r=b` on all of space, `ṙ=σ e+∇χ`. Maintaining T gives

    e·∇χ = σ (r·curl b − |e|²).

Integration kills the left side by compactness and solenoidality
of e; curl is formally **self-adjoint**, with no boundary term
because b is compact. Hence both squared norms equal W throughout.
The same left cancellation holds with weights constant along e,
but moving curl across a weight on the right would add a gradient
term. In the disjoint-tori control, `∇β=cos θ θ̂/ρ` on the second
support, perpendicular to `∇g`, and the first torus gives integral
`−σ 2πρ |f|` per orbit. On the second, the integral of `r·curl b`
is strictly positive, so even the stagnation test fails somewhere.
This disproves sufficiency of the integrated test at one slice.

For `g=∇χ`, T gives `|∂t |r||≤|g|` a.e. along fixed spatial
lines, including the zero set by absolute continuity. The shell
argument needs **initial r** compact too. If g vanishes throughout,
`|r|` stays fixed, so the free wave's escape forces W zero as
claimed. Even without T's Clebsch companion `r·b=0`, AT7's
`√W₁` can be replaced by `√(W₁/2)` for `t>2R`: apply
[free equipartition](AMT-RECOIL-PULSE.md#2-exact-equipartition-after-one-radius)
to the curl pair. The disjoint-shell sum uses Minkowski in ℓ²,
not an assumption that preparation times are disjoint.

## Stronger test: localize curl to outgoing radiation

Here the extra fact is `r·b=0`, automatic from `r=l ∇β` and
`b=∇l×∇β`, even without G. Use `ρ=|x|`, `ω=x/ρ`, `q=ρ−t`.
In `A_t` the free solution has the expansions

    e=E(q,ω)/ρ+O(ρ⁻²),    b=B(q,ω)/ρ+O(ρ⁻²).

For clarity, each scalar wave with initial value u and rate v is
`∂t S_t u + S_t v`, where `S_t` integrates over `|y−x|=t` with
factor `1/(4πt)`. For large t the only contributing sheet is
`y=z+(q+t−√(t²−|z|²))ω`, `z⊥ω`, `|z|≤R`. Its area factor is
`t/√(t²−|z|²)`. Taylor expansion on this fixed disk gives the
leading plane integral at `y=z+qω` divided by `4πt`; the remainder
is `t⁻²` times a smooth function of `1/t,q,ω` in local frames.
At fixed x the time derivative includes `−∂q`. This also justifies
the differentiated expansions and replacement of t by ρ in the
denominator. Only the free pair is extended for this calculation.

The divergences give `ω·E=ω·B=0` and induction gives
`B=−σ ω×E`, integrating in q with zero exterior values.
Since `∫|b|²=W>0` and the shell volume element is `ρ² dq dω`,
`∫|B|² dq dω=W`. Choose a fixed smooth nonnegative nonzero
cutoff φ supported inside an open patch where `|B|` is bounded
below. On that patch the two rescaled vectors `ρe,ρb` span
the tangent plane up to errors `O(1/ρ)`. Perpendicularity to
both therefore forces

    |r−(r·ω)ω| ≤ C |r|/ρ.

Now test `curl r=b` against `φ(q,ω)b`. The leading curl of the
test field is **tangential**:

    curl(φ b) = ω×∂q(φ B)/ρ + O(ρ⁻²).

The cutoff's radial derivative is included; its angular derivatives
cost another inverse radius. Thus for all sufficiently large t,

    0 < ½∫φ |B|² dq dω ≤ ∫φ |b|² dx
      = ∫r·curl(φ b) dx ≤ C ∫_{A_t} |r|/ρ² dx
      ≤ (C′/t) ‖r(t)‖_{L²(A_t)}.

This requires no derivative bound on r and avoids dividing by
fields at radiation zeros. In particular uniform decay of r in
sup norm on the shell is also impossible.

Take times `t_j` spaced by `3R` in `[t/2,t]` for large t. At
each shell, r starts at zero, so

    c₀ t_j ≤ ∫₀^{t_j} ‖g(s)‖_{L²(A_{t_j})} ds.

Taking the ℓ² norm and moving it inside the integral gives the
`t^(3/2)` bound. If `supp r(s) ⊂ {|x|≤s+R}`, each lower limit
can instead be `t_j−2R` by continuity. These intervals are
disjoint, so ordinary summation gives `t²`. Compactness on each
slice alone does not justify that last step.

## Scope of the obstruction

At upstream `02617fb`, [PP 103–124](../../repos/asymmetric-tensor/Asymmetric%20Tensor%20Preprint.tex#L103)
defines the rotational one-form and wedge. T is a strong reading
of “orthogonal conjugate components,” distinct from G and from
[slip perpendicular to vorticity](../../repos/asymmetric-tensor/Asymmetric%20Tensor%20Preprint.tex#L365).
[Printed induction](../../repos/asymmetric-tensor/Asymmetric%20Tensor%20Preprint.tex#L1859)
fixes a wedge rate, not g. Relabeling while preserving r leaves g
unchanged. With waves absent, AT7's `f(t)∇β` has `g=f′∇β` and
changes the [velocity load](../../repos/asymmetric-tensor/Asymmetric%20Tensor%20Preprint.tex#L151)
at rate proportional to `2ff′|∇β|²`; compare at common nonzero f.
It violates the nonzero multiplier-gradient premise of
[Lean 9b](../../repos/asymmetric-tensor/Asymmetric%20Tensor%20v6.1.lean#L806)
where loaded. This control establishes neither regular-chart
nonuniqueness nor a free source of physical energy. The bounds
require no radius rewrite, torque law or heat interpretation.
They do not force g nonzero on every slice or supply its causal
evolution.
