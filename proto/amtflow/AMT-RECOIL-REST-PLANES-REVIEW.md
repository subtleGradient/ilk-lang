# Independent audit of AT154 · critical cold support

## Freeze

Audit [AT154](AMT-RECOIL-REST-PLANES.md) analytically. Recheck the
[AT152](AMT-RECOIL-REFLECTION.md) endpoint without temporal coercivity,
isolation and testing of arbitrary touching caps, two-sided invariance
for rough closed sets, twist and leaf claims, and the forward bound
including continuation, equality and slab endpoints. Seek counterexamples
to stronger readings. No evolution or physical admission.

## Verdict · passes for the relative closed support

Reviewed blob `31aa719bd581ee0fb6e5ddd1dbe642fb0e5c6da2`. The
conormal restriction, flow invariance, twist obstruction and unlimited
future bound follow. On a finite slab there is a second possible exit,
quantified below. Neither conclusion transports the value of the load.

### Touching cap

In the [weak reduction](AMT-RECOIL-REFLECTION-REVIEW.md#weak-reduction)
the only normalization is by `1+h₀=2`. The skew Hessian cancellation
precedes the separate Maxwell test; differentiating its projection
costs `O(w²)|dψ|` for locally Lipschitz u. Put `H=|b|²`, `E=|e|²`.
The temporal entry is now `−Z+H+E=(H+3E)/2`, the spatial entry
`D+D²/(2q)+Z`. Paying for the mixed term with
`Hτ²/4+4E|z|²` leaves at least

    Hτ²/4 + ((1−9a/2)D + H/2)|z|².

Locally `w² ≤ C(D+H)` by bounded boosts and `E≤aD`, with
`1−9a/2>0` for the stated slip budget. Thus a *fixed* nonzero
spatial projection stays sufficient on a small patch by continuity.
Pure D with a temporal test shows why this cannot be uniform over
all normals.

Shrink about the contact X by homothety of ratio strictly between
zero and one. Strict convexity puts the entire smaller closed ball
except X inside the original open ball. Choose it small enough that
even a slight enlargement stays in the weak-estimate patch. Fix
its center Y **before** choosing the cap: the radial covector at X
has merely been scaled, so `Q[p−Y]≥c w²` near X for some fixed
`c>0`. Compactness excludes K elsewhere in the enlarged ball for
sufficiently small enlargement. No uniqueness of the original contact
or lower bound on contact area is needed.

For `F=L²−|p−Y|²>0`, the Hessian of `F₊^k` divided by `2kF^(k−2)`
is `2(k−1)(p−Y)⊗(p−Y)−F I`; the gradient in those units has norm
`F|p−Y|`. For integer `k≥3` smooth approximation is valid in C².
The weak estimate would give

    [2(k−1)c−C(L²+L³)] ∫_{F>0} F^(k−2) w² ≤ 0.

X is interior after enlargement, so the integral is positive by
support and continuity. Taking k large rules out that projection.
The resulting statement is that the coordinate radial **covector**
is proportional to `u♭`, not that the Euclidean radius vector is u.

### From exterior normals to twist

Localize to nested compact balls inside the domain. For a curve
near its starting point in K the outer ball contains all nearest
points, so relative closedness suffices. Freeze any minimizer y
when taking a forward difference of squared distance. The linear
term is `2(x−y)·(V(x)−V(y))` by the cap result, also valid at
distance zero. Squared distance is locally absolutely continuous,
so its a.e. derivative bound by `2 Lip(V) d²` suffices. Restart
locally along the curve. Reversing V gives the inverse map, hence
invariance of K, its complement and their common boundary.

For smooth fields, `((Φ_s^V)_*W)(X)=W(X)−s[V,W](X)+O(s²)`.
If `θ∧dθ≠0`, choose horizontal V,W with `dθ(V,W)≠0`.
The pushed field is transverse for small nonzero s and its flow
preserves the boundary by conjugation. Together with three independent
horizontal flows this gives a full-rank four-parameter map into the
boundary, impossible since the boundary of a closed set has empty
interior. In an integrable patch the three flows already give open
orbits within each leaf; a connected leaf cannot split into disjoint
open orbits. Twist must vanish **at** boundary points; vanishing there
alone does not give a foliation nearby.

### Forward bound and the other exit

Write `r=|x|`, `V=V_*`, with light speed one in the cone bath.
Along the fixed outward rest direction `(v·n,n)` let T be path
time. Then `g(s)=R+T(s)−r−s` is nonnegative by invariance and
`g′≤−(1−V)`. Thus the maximal forward parameter S satisfies

    0 < S ≤ (R+t−r)/(1−V).

T has a limit by its Lipschitz bound, and the spatial endpoint is
finite. An interior limit permits continuation. On `t>0` the only
exit is therefore `T(S)=0`, giving `S≤R−r` and `t≤VS`.
This also excludes any support for `V=0` or `R=0`. On `0<t<B`
the same proof gives the disjunction

    t ≤ V(R−r)    or    B−t ≤ V(R+B−r).

The second follows from `T(S)=B` and `S≤R+B−r`. It makes the
needed future margin explicit without reversing the physical law.

Equality in the first bound is possible for the geometry alone.
Take `0<V<1`, `R>0` and a smooth radial f equal to `V(R−r)`
outside `r<R/2`, flattening to a constant near zero with
`−V≤f′≤0` (integrate a smooth slope cutoff inward). Set `v=∇f`.
Then `K={0<t≤f(r)}` in the positive-time domain is saturated
because `t−f` is constant along rest paths. It lies within the cone
and attains equality on the outer part of its top surface. This
tests sharpness of the path argument only; it supplies no solution
of the recoil equations.
