# CS4 independent review: can radiation empty the local basin?

## Analytic freeze · 2026-12-12

Review [CS4](AST-CUBIC-SUBEDGE.md) at `17e4d2a`. Fix the bounded
[C3 law](AST-CUBIC.md), `M,g,λ>0`, `μ²=M²−3g²/(16λ)>0`, flat η,
`c=1`, R³, relaxed full resting bath at unit density. Test the exact
isolated scalar flow in `X=H¹×L²`. No campaigns or
[physical admission](../../.tasks/task-shatter-relativity.md).

Try to defeat compactness at **fixed** subedge charge by splitting
off diffuse charge or a critical bubble, to cross the gradient cut
by rearrangement, and to escape dynamically by changing the initial
rate or exhausting local existence time. Require a uniform interval
near b, no radial restriction, and distinguish fixed-charge local
minimality from stability with unrestricted scalar perturbations.

## Verdict after `a552a9b` · pass with a scope clarification

For some `d>0`, every `b−d<q<b` has a nonempty, orbitally stable
set of localized fixed-charge local minima with `Mq<K(q)<Mb`.
The set is compact modulo translations. **These are not unconstrained
energy minima:** replacing `h=iωu` by `(1−ε)h` lowers energy at once.
“Full energy space” means all scalar perturbations in X, not the
material variables. The following checks use the notation and
[threshold alternative](AST-CUBIC-SPECIES-REVIEW.md#1-a-barrier-and-the-complete-threshold-alternative)
of CS1; G below denotes its profile projection.

### 1. A fixed tube does not suffice; the remainder has a price

Fix `B>Mb` and its cut a. The trial at a threshold profile gives
`Mq≤K(q)≤Mb+(q²−b²)/(2N(F))`. Consequently, given any `ρ>0`,
there exist `d,τ>0` such that `b−d<q<b`, `A≥a`, `J_q≤K(q)+τ`
imply `dist_H¹(u,G)<ρ`. Otherwise take both tolerances tending to
zero and project rates to `iqu/N`: the threshold alternative excludes
vanishing by the cut and forces convergence modulo translations.
This is a joint limit, not compactness at a fixed q.

To choose ρ **before** d, put `m=min_G √N`. The threshold identity
`Mb=b²/N+A/3` and `A>4a` give `b/m²<M`. Choose

    0<ρ<min(√a, m−√(b/M)),     g S³ ρ²<1.

For a fixed-q minimizing sequence translate the nearby G profiles
to converge to F. Extract `u_j ⇀ U` with a.e. convergence and
`N_j→n`. Hilbert splitting about F gives

    ‖U−F‖²_H¹ + limsup ‖u_j−U‖²_H¹ ≤ ρ².

Thus `A(U)>a`, `n≥N(U)≥(m−ρ)²` and `q/N(U)≤Ω=b/(m−ρ)²<M`.
Writing `r_j=u_j−U`, the full-charge kinetic difference is exactly
`−q²(N_j−N(U))/(2N_j N(U))`. Quadratic and Brezis–Lieb splitting
(also for the critical sixth power), dropping the positive sextic
remainder and using `‖r‖₄⁴≤S³√(NA) A`, now give

    J_q(u_j)−J_q(U) ≥ A(r_j)/4 + (M²−Ω²) N(r_j)/2 + o(1).

The left limit is nonpositive by admissibility of U. This excludes
both gradient concentration at negligible N and mass loss at negligible
gradient, including nonradial satellites. No strict subadditivity on
the free line is available or needed.

### 2. Direct repair for the rearrangement concern

Shrink d so `K<B` and `K−Mq<a/4`. A minimizer has `A≥a`, hence
by completing the rate square,

    g‖u‖₄⁴/4 ≥ A/2 − (K−Mq) > a/4.

Any equimeasurable modulus with `A′≤a` would instead satisfy
`g‖u‖₄⁴/4 ≤ g S³√(N A′) A′/4 ≤ a/4` since `N≤2B/μ²`.
Thus neither taking modulus nor decreasing rearrangement can cross
the cut. This replaces the second threshold limit in CS4 §3.
Both operations preserve minimality. The modulus solves the profile
equation with `ω=q/N<M`; fixed-charge spatial dilation gives
`ω²N=A/3+2∫V>μ²N`, justifying the root and decay bounds in the
[elliptic argument](AST-CHARGE.md#existence-without-assuming-a-numerical-profile).
Strict positivity and equality of the gradient costs force constant
phase. Thus momentum vanishes and K is the bath-subtracted rest
energy. Equality to Mq would attain the impossible global minimum
below b. Comparing minimizers at two charges bounds the K increment
between `(q₂²−q₁²)/(2N₂)` and `(q₂²−q₁²)/(2N₁)` for `q₂>q₁`.
The uniform N bounds therefore give a continuous increasing mass
interval ending at Mb, not a lowest stable mass.

### 3. Off-charge escape and finite lifespan

Fix one such q. For data approaching the minimizing pairs, boundedness
and polynomial continuity give `E→K(q), Q→q`. Initially `A>a`
uniformly by the tube margin. Conservation and the CS1 barrier forbid
`A=a` throughout either lifespan because `E<B, E−MQ<a/4`. At any
sequence of times in those lifespans,

    Q²/(2B) ≤ N ≤ 2B/μ²,
    E−K(q) = J_q(u)−K(q) + ‖h−iQu/N‖₂²/2 + (Q²−q²)/(2N).

Only the last term can be negative and it tends uniformly to zero.
The first two therefore vanish. Section 1 recovers strong convergence
modulo translations, including rates by projection. This rules out
any fixed positive escape distance even if the times approach a
finite endpoint. To exclude that endpoint, trap first in the
[critical restart tube](AST-CHARGE-REVIEW.md#L137): compactness
modulo translations makes the free `L⁵_t L¹⁰_x` norm uniformly small
on short intervals, and Strichartz bounds the tube error. The quintic
difference costs the fourth power of that small norm, the cubic and
linear differences cost `O(T)` on bounded X balls. A common positive
restart time follows in the strong local solution class.

The proof gives stability of the entire set, not convergence, stability
of each individual orbit, or formation from rest. Compression can
[exchange charge](AST-CUBIC.md#L116); the conserved scalar barrier
then ceases to follow. No lower endpoint or coupled survival claim
is established.
