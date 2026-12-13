# Independent check of the reflected Maxwell test

## Freeze · AT152 review

Audit [AT152](AMT-RECOIL-REFLECTION.md) at Git blob
`4467d218752957fc7f4cf67f1ffdde0bab70f0a3`. Reject any use of a
reflected skew cancellation, unbounded derivative cost, wrong temporal
sign, or loss of coercivity for aligned magnetic data. Check the weak
connection reduction, ball enlargement with fixed local constants,
boundary logic and critical coefficient. Analytic only.

## Verdict · passes for a subcritical regular cold edge

The two tests give a positive quadratic form in every spacetime
direction. The result propagates a **joint open zero** of D and A
through a connected open region. It requires neither a preferred
exterior velocity nor uniform estimates over that entire region.

### Weak reduction

For the [four completions and lifts of torsion](AMT-RECOIL-EDGE.md#1-equations-and-hypotheses),
the implicit connection correction has norm at most `C|A|` on a
small patch. Absorb it there: `Γ=O(1)` since `∂A` is bounded and
`∂S=O(√D+D|∂u|)`. Thus `T−∂^♯A=O(D+|A|)` and cyclic covariant
closure costs at most `C|A|` in ordinary closure. This argument
does not assume the skew derivative tends to zero.

In the [invariant expansion](AMT-RECOIL-SWITCH.md#2-put-only-derivative-controlled-errors-in-the-force),
`D+Z` has size `O(w²)` and derivative `O(w)`. Multiplying it by
`h−h₀` or `U−η` costs `O(w³)` with derivative `O(w²)`; a change
of current lift has the same orders by multiplying `O(D)` by J.
Here the switch uses a locally Lipschitz tetrad (a smooth local
boost as a function of u suffices). All derivatives are weak; no
derivative of the algebraic connection is taken.

Conservation is now equality of locally bounded functions a.e.
Initially `ΓJ=O(w)`, enough to infer `div A^♯=O(w)`. Lower its
free index to recover the leading torsion trace. Hence the LC
trace plus either multiple of that trace is `O(w)`, and the trace
times J costs `O(w²)`. The other contraction contributes
`(∂^ν A_ij) A^ij/2=+∂^ν Z` modulo `O(w²)`. This **adds** to
`h₀∂^ν Z`, leaving exactly `Zη` after division. Independently,
the product rule for `M^μν=A^μλ A^ν_λ−Zη^μν` leaves only A times
its divergence or cyclic defect, both products `O(w²)`.

### Why the energy row works

With `P=−u♭⊗u` acting on covectors, the tests are `dψ` on the
normalized current and `2P dψ` on Maxwell alone. A skew `01`
entry against `2P` would leave an uncancelled mixed Hessian term.
The actual first test kills it exactly. The second is admissible
by compactly supported smooth approximation in `W¹,¹` against
bounded M and divergence. Differentiating P costs at most
`C w² |dψ|`; there is no derivative of a chosen spatial triad
in this test.

Write `E=|e|²`, `H=|b|²`. With signature `−+++`, the temporal
coefficient is `βD−Z+2M⁰⁰=βD−(H−E)/2+(H+E)`. The spatial
coefficient is `(D/q+h₀D)/(1+h₀)+Z`. The mixed term is
`2τ M⁰ⁱ z_i`, not twice that: only the second argument was
projected. With [either skew convention](AMT-RECOIL-SLAB.md)
its magnitude is at most `2√(EH)|τ||z|`. Reserving `Hτ²/4`
and `4E|z|²` pays for this by a square. The remaining spatial
load coefficient is at least `1−9a/2>0` for the stated α.
Pure magnetic data give exactly `H(τ²+|z|²)/2`, even along b.
Bounded boosts and their inverses transfer both bounds since
`w²` is comparable to `D+H`. This tests a scalar identity;
the positive form is not the physical energy current.

### Local continuation and limits

Set `s=R²−|X|²`. Dividing the test Hessian by `2k s^(k−2)`
inside the ball gives `2(k−1)X⊗X−sI`; the corresponding gradient
has length `s|X|`. The inner ball contributes zero. With lower
and upper matrix constants c,C and error constant F, choose

    k > 1 + (4CR² + FR³)/(2cr²),    k ≥ 3.

The remaining integral has strictly positive weight times `w²`
throughout the open annulus and must vanish. Continuity removes
the a.e. qualification. The cutoff is C² across the outer sphere,
so smoothing inside the patch gives no surface term.

At a limit point p of open cold points that is not already one,
continuity puts p on the boundary of the joint zero set. Choose
`B(p,ρ)` inside a single estimate patch and a cold center within
`ρ/4`. Radius `R=ρ/2` reaches past p; any smaller positive cold
radius r suffices. The exponent may depend on r. This proves
relative closedness without crossing an uncontrolled interior.

At `h₀=1`, `A=0`, the temporal coefficient vanishes identically
and M is zero. This defeats this coercivity proof, not the separate
[compact exterior argument](AMT-RECOIL-SWITCH.md). A zero time
slice alone, a singular frame, and an edge bearing an extra force
measure are outside this deduction. No physical evolution or
propagation speed follows from the coordinate balls.
