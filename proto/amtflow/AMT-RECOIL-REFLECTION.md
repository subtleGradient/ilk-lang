# Can separate Maxwell testing remove the resting-exterior hypothesis?

## Freeze AT152

Use [AT151](AMT-RECOIL-SWITCH.md) near any cold patch with
a regular moving material frame and subcritical cold h.
Test the Maxwell identity independently against a spatially
reflected gradient in the material tetrad. Seek coercivity
in every spacetime normal, including magnetic alignment,
and a local empty-open-set result with bounded relative
errors rather than little-o. Check exact connection terms,
variable reflection, weaker regularity and the critical
coefficient. Analytic only.

## Result · one open cold patch forces the connected region cold

For the four [AT150 connection readings](AMT-RECOIL-EDGE.md)
and a subcritical [AT151 cold coefficient](AMT-RECOIL-SWITCH.md)
`0≤h₀<1`, the resting-exterior assumption is unnecessary.
Neither a bounded support ball nor an amplitude expansion
is needed. On a connected open spacetime region with the
regularity below, if D and A vanish on a nonempty open
subset, they vanish everywhere. It suffices that the
equations hold locally near the boundary of the cold set.

### 1. Bounds needed at the boundary

Use the notation of [AT151](AMT-RECOIL-SWITCH.md#1-scope-of-the-source-reading).
Take D,A,u locally Lipschitz, `0≤D=1−q<1`, u a unit
timelike axis with locally bounded components, and
`|e|²≤aD`, `a=α³`. Require almost everywhere locally
near cold data

    |∂D|≤C√D,        |dA|≤C w,        w=√D+|A|.

The first holds for nonnegative C² D by the local Taylor
bound, or a sum of squared Lipschitz velocity entries.
Ordinary closure or connection-cyclic closure as in AT151
suffices for the second. Require conservation distributionally
with the stated algebraic connection almost everywhere.
Allow the same raising choices and smooth switch as AT151.
All bounds are local on compact neighbourhoods. In particular
the axis need not be at rest, but an arbitrarily assigned
discontinuous frame at a cold edge is not being admitted.

For clarity, repeat the estimates with big-O instead of
little-o. Near D=A=0 the connection solve is invertible
with bounded inverse since its implicit correction has
operator norm `O(|A|)`. Thus `Γ=O(1)`, `∂S=O(w)` and
`T^r_ij=∂^r A_ij+O(w)`. Put `Z=A:A/4` with η raising.
The normalized current is

    J=B+A^♯+h₀(D+Z)η+E,       E=O(w³),    ∂E=O(w²).

These are the [AT151 product estimates](AMT-RECOIL-SWITCH.md#2-put-only-derivative-controlled-errors-in-the-force)
with `∂A=O(1)` and `∂D=O(w)`; no derivative of √D
is needed. Conservation first gives `div A^♯=O(w)`,
then `T^μ_μλ=O(w)` so `Γ^μ_μλ=O(w)`. The other
contraction is `∂^ν Z+O(w²)` as before. Consequently
there are **two** independent divergence estimates:

    div (Q₀+A^♯/(1+h₀))=O(w²),    div M=O(w²),
    Q₀=(B+h₀Dη)/(1+h₀)+Zη.

Here M is the ordinary Maxwell stress of A. Its estimate
uses `|A|(|div A^♯|+|dA|)=O(w²)`. These are ordinary
coordinate divergences on the first index. The locally
Lipschitz product rule justifies the identities without
assuming classical second derivatives of A.

### 2. Use the Maxwell energy row twice

Test the first divergence against the gradient of a compact
scalar ψ. Its skew term cancels. Test the second against
`L dψ`, where in the material rest tetrad the map L sends
`(τ,z)` to `(2τ,0)`. Equivalently `Lξ=−2u♭ ξ(u)`,
the identity plus spatial reflection on covectors. This is
a choice of test, not an added physical current. Differentiating
L costs `O(|∂u||M|)=O(w²)`. Thus for a symmetric matrix
Q specified by its quadratic form we have

    Q[ξ]=Q₀[ξ]+M(ξ,Lξ),
    |∫ Q:∂²ψ| ≤ C ∫ w² |∂ψ|.

In particular it would be incorrect to reflect the test
on the skew current itself: antisymmetry would no longer
cancel against the differentiated test.

Let `β=(1−h₀)/(1+h₀)>0`, and write `m_M` for Maxwell's
mixed vector. In the material rest tetrad

    Q[(τ,z)] = (βD+3|e|²/2+|b|²/2) τ²
                +2τ m_M·z
                +[D+(D/q−D)/(1+h₀)+Z] |z|².

Here `Z=(|b|²−|e|²)/2`. The cross term has magnitude
at most `|b|²τ²/4+4|e|²|z|²`. Hence

    Q[(τ,z)] ≥ (βD+|b|²/4) τ²
                 +[(1−9a/2)D+|b|²/2] |z|².

The positive magnetic coefficient is now present in
**all** directions, including a spatial normal parallel
to b. Bounded local boosts and the slip budget imply on
a sufficiently small cold neighbourhood, in ordinary
coordinate matrix order,

    c w² I₄ ≤ Q ≤ C w² I₄

for some strictly positive c and finite C. This is a
multiplier estimate, not ellipticity of the physical
evolution operator.

### 3. Enlarge an arbitrary open cold ball

On such a neighbourhood take concentric coordinate balls
of radii `0<r<R` with the larger closure inside, and D,A
zero throughout the inner ball. Use the [AT3 test](AMT-EMPTY-BALL.md#2-enlarge-a-ball-of-zero-load)
`ψ=(R²−|X|²)₊^k` for displacement X from the center and
integer `k≥3`. On the intervening annulus, after removing
the positive factor `2k(R²−|X|²)^(k−2)`, the Hessian
contraction is at least

    w² [2(k−1)c r²−4 C R²].

The error from §2 costs at most `C′ w² R³` in those
same units. Taking k sufficiently large forces the larger
ball cold. These C² tests follow by smooth approximation.
The set of points with a cold neighbourhood is open. At
any interior limit point continuity gives D=A=0, hence
a neighbourhood with the required estimates. A sufficiently
nearby cold center can be enlarged past that point, proving
relative closedness. Connectedness finishes the result.

### 4. Interpretation and endpoint

At `h₀=1` the test loses temporal D control at a pure
load with A zero; no Maxwell multiplier can change that
slot there. The compact resting-exterior result of AT151
is different. At `h₀<1` the local theorem applies even
when the cold frame moves, provided it extends regularly.
The use of coordinate balls is only for testing a scalar
identity. A joint Lorentz boost transports u, the reflection
and the full data; local norm equivalence persists. No
acoustic or optical speed was replaced by the coordinate
norm. The result does not cover a singular connection,
an additional stress or drive at the edge, a nonzero
background load everywhere, or a closure defect larger
than the stated bound. Analytic deduction after `2293e2f`.
