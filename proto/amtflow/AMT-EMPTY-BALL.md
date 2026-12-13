# Does the flat current allow even a short pulse with a cold exterior?

## Freeze AT3

Extend the [fixed-frame harmonic test](AMT-TANGENT-CLOSURE.md)
to arbitrary moving u at finite amplitude. Test the double divergence
of the raised flat translation current against a spacetime ball with
an empty center. Predict exclusion of a nontrivial load adjacent to
an open unloaded patch for locally bounded boosts and q bounded away
from zero. Require distributional validity, explicit failure cases,
no use of a physical Euclidean time or a smooth-front assumption.

## Result · the obstruction is local in spacetime

On any connected open source-free spacetime region with the stated
bounds, either `q=1` almost everywhere or **every open ball contains
positive load on a set of positive measure**. In particular an
isolated compact disturbance of positive energy cannot obey this
flat current conservation law even for a short interval with a cold
exterior. This extends the [linear load obstruction](AMT-TANGENT-CLOSURE.md#3-first-nonzero-order-two-different-obstructions)
without expansion in amplitude. Unlike [the global trace budget](AMT-CONE-TRACE.md)
it uses local bounds on the loaded states.

### 1. Eliminate the skew without discarding its equations of motion

Use the same [raised deviation current](AMT-CHANNELS.md#force-energy-and-moving-faces)
and η as in AT2, with `c=1`. Assume locally integrable J with
`∂_μ J^{μν}=0` distributionally, no separate interface current.
For every compact smooth scalar test φ,

    ∫ S^{μν} ∂_μ∂_ν φ d⁴x = 0,
    S = sym J = (e+p)u⊗u + p η,
    e=P_c(1−q),    p=e/q,    0<q≤1.

The skew vanishes against the symmetric Hessian, even for jumps
and arbitrarily varying u. This necessary condition uses both
conservation equations together. It does not enforce the rest of
the tensor dynamics. The subtracted background is constant.

In each local rest tetrad S has contravariant entries `(e,p,p,p)`
on its diagonal. As a quadratic form on **covectors** it is strictly
positive for every nonzero covector when loaded, including those
timelike or null under η. On any compact coordinate ball assume
`q≥q₀>0`, `u⁰≤G` almost everywhere where loaded. For the ordinary
coordinate norm of covector ξ,

    a e |ξ|² ≤ S(ξ,ξ) ≤ b e |ξ|²,
    a=(2G)⁻²,    b=(2G)²/q₀.

Indeed a boost and its inverse have largest Euclidean singular value
`γ(1+|v|)≤2G`. No rest axis is needed on the unloaded set where
S vanishes. The auxiliary norm constructs compact test functions;
the physical metric is still Lorentzian. The bounds remain local
under any finite joint boost.

### 2. Enlarge a ball of zero load

Let `X` be the coordinate difference from a center with `e=0`
almost everywhere for `|X|<r`, `r>0`. Choose any larger radius R
whose closed ball is still in the region. Take

    φ=(R²−|X|²)_+^k,     k an integer ≥3.

This C² test follows by compact smooth approximation in C². The
positive part specifies the support of a test function, not a
modification of the physical state. Inside the ball, with
`d=R²−|X|²`, ordinary differentiation gives

    S:Hess φ = 2k d^(k−2) [2(k−1)S(X,X)−d tr_coord S].

Here X in the contraction denotes the covector of coordinate
components of the radial displacement, and `tr_coord` sums all
four diagonal entries with plus signs. For `r≤|X|<R` the bracket
is at least `e[2(k−1)a r²−4b R²]`. Choose k making this strictly
positive wherever loaded. In the inner ball S already vanishes.
The integral must be zero, so the whole larger ball is unloaded.
The set of centers with an unloaded neighbourhood is open and
relatively closed: near any interior limit point take a nearby
such center and enlarge its ball past that point. Connectedness
finishes the proof.

### 3. Controls, scope and the next choice

* Constant positive load and constant u with zero skew obey the
  flat balance; they have no empty open ball. The theorem does not
  require nontrivial states to be spatially constant.
* A causal compact release has an open cold exterior in the
  post-drive slab. If the initial energy trace is positive, energy
  conservation and finite support contradict zero energy there.
  A shock obeying the very same distributional conservation law
  cannot help. A zero-load open patch also has zero slip and
  rotational velocity by the positive PP ledger; a regular
  Clebsch wedge vanishes there by spatial differentiation.
* A null dust pulse `J=f(x−t,y,z) k⊗k`, `k=(1,1,0,0)`, with
  smooth nonnegative compact profile obeys conservation and has
  a cold exterior. It fails the lower covector bound. Thus it
  is the pressure and inertia structure, not causality alone,
  that drives this exclusion. No conclusion follows here for
  unbounded boosts approaching a front, q approaching zero, or
  a preloaded background without an empty patch.
* More generally, if `∂_μ J^{μν}=f^ν` and `|f|≤L e` locally,
  the right side of the Hessian identity is `−∫f·∂φ`. Its
  absolute integrand is bounded by `2k d^(k−2) e L R³`.
  Increasing k absorbs it. A bounded connection acting only on
  S, or a bounded torsion-free covariant conservation law for
  the **same deviation** with a smooth positive volume density
  ω **preserved by the connection** (`Γ^μ_{μλ}=∂λ log ω`,
  absorb ω into J), therefore need not rescue the
  pulse. In the latter case the connection on the free index
  contracts only S. [Independent review](AMT-EMPTY-BALL-REVIEW.md#connection-stress-test)
  shows why torsion freedom alone does not suffice. This does
  **not** cover general PP torsion:
  a connection acting on skew can exceed this relative bound.
  Nor does it cover a change of raising rule or recoil from
  a nonconserved background without checking the resulting terms.

Thus the next tensor-only question is which stress or connection
terms change the positive Hessian test. Adding an independent
field is not the logical consequence of a failed choice of current.
Analytic deduction after `12cadb1`.
