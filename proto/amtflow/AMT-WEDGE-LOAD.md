# Does the measured load fix the rotational velocity on a moving leaf?

## Freeze AT105

On a patch passing [AT104](AMT-WEDGE-TRANSPORT.md) with unique
F, assume all contributions to the printed q except the
rotational speed are resolved. Test reconstruction of the
velocity one-form from the changing projected metric along
the kernel leaves of F. Check sign, integrability, zero and
rank degeneracies, the orthogonal-gradient condition and
positive and negative examples. Do not infer Cauchy evolution
from spacetime recovery. Analytic only.

## Result · the velocity can be unique where the radius rewrite fails

The same area form can often have many primitives. But if
the material axis samples three independent projected metrics
on one kernel leaf, a known rotational speed fixes at most one
regular nonzero Clebsch velocity on the patch. That much metric
variation also **rules out** a pair of orthogonal gradients.
Thus this reconstruction uses the original speed in the
[PP budget](AMT-CHANNELS.md#L77), not its special radius formula.

### 1. What the measurements supply

Take the smooth closed nonzero rank-two F obtained from
[AT104](AMT-WEDGE-TRANSPORT.md) with its fixed normalization.
Use the same consistent units for F and the velocity primitive.
The squared rotation to match in physical speed units is

    m=α[c²(1−q)−v₀²−|L|²]−|V|².

Here L is the longitudinal channel and V is the measured
slip, not AT104's auxiliary vector. A negative value fails.
Unknown terms in this expression are not set to zero; for
instance unknown L gives only an upper bound from `|L|²≥0`.
Assume m known and positive for the regular reconstruction.

Use local quotient coordinates `y¹,y²` with
`F=f(y) dy¹∧dy²`, f nonzero. The other two coordinates
range along leaves tangent to `ker F`. Such coordinates exist
by the construction in AT104. Any pair yielding F has both
differentials annihilating the kernel, so λ,β are functions
only of y. In particular its spacetime primitive must be

    A=λ dβ=A_i(y) dyⁱ,           dA=F.

Its projected spatial part is the candidate rotational
velocity. With `P=η⁻¹+u⊗u` in signature `−+++` define

    Gⁱʲ=P(dyⁱ,dyʲ),          m=Gⁱʲ A_i A_j.

G is positive definite: the projected wedge is nonzero,
so the two projected coordinate covectors are independent.
Unlike A, G can vary along a leaf. This is a spatial norm
in the instantaneous material frame, not the Minkowski norm
of the potential.

### 2. Recover and check the primitive

At three points of each leaf solve the linear measurement
equations `G:Q=m` for the three entries of a symmetric
two-by-two matrix Q (the off-diagonal coefficient is `2G¹²`).
Require independence on an open patch; the sample points
may be chosen on three transverse sections locally. Equivalently
one may use G and two derivative rows along the leaf **if**
these three rows are independent, with the same derivatives
of m. [The review](AMT-WEDGE-LOAD-REVIEW.md) shows that
sample rank need not give derivative rank at a chosen point.
This works because Q
is constant in the leaf coordinates. Require the resulting
Q to satisfy **all** measurements there and to be positive
semidefinite of rank one. Its local smooth square root
`Q=A⊗A` is unique up to a sign on each connected patch.
Choose the sign only if `dA=F` holds. Since F is nonzero
both signs cannot work. This is an exterior derivative test,
not a pointwise sign convention.

These conditions are sufficient for the local velocity
problem: on the two-dimensional quotient straighten the
kernel line of nonvanishing A, choosing a transverse coordinate
β. Then `A=λ dβ` and `dλ∧dβ=dA=F`. Reparametrizing β and
inversely rescaling λ does not alter A. The test is invariant
under quotient coordinate changes, which apply the same
invertible basis change at all points of the leaf. Separate
slip or material-velocity identities must still be checked.

If m vanishes, positive definiteness enforces A zero there,
and m must vanish on the whole local leaf. The sign procedure
and the line straightening do not certify a smooth chart
through such zeros. For a regular pair a zero of A requires
`λ=0` with `dλ,dβ` independent: in particular the zero set
on the quotient is a regular curve, not an isolated point.
At deficient measurement rank one must retain the unsolved
equations; rank deficiency alone does not prove ambiguity.

### 3. Independent geometry check

If the two projected gradients are perpendicular, then on
the same leaf

    G : sym(dλ⊗dβ)=0

in quotient components. This fixed symmetric matrix is nonzero
since the covectors are independent. Thus the measured G's
span dimension at most two. No full-rank case of §2 admits
the [orthogonal radius conversion](AMT-CHANNELS.md#L83),
regardless of m. This is an obstruction to that stronger
condition, not to the original wedge.

### 4. Controls

Use the full-rank AT104 control with `F=dx∧dy`,
`u=Γ(∂t+z ∂x+z² ∂y)` on a small patch. Its quotient
coordinates are x,y. Then

    G=I+Γ² (z,z²)⊗(z,z²).

The matrices along any open z interval span all three
dimensions: multiplying a putative zero contraction by
`1−z²−z⁴` gives coefficients `tr Q,−Q₂₂,2Q₁₂,−Q₁₁`
at powers `0,2,3,4`. Take x positive and `m=x² G²²`
(superscript 22 denotes the yy entry). The reconstructed
primitive is `x dy`, not `−x dy`. The load `m=G²²`
instead gives the plausible dyad `dy⊗dy`, but both candidate
primitives are closed, failing `dA=F`. One may work on
small patches and rescale F, A and the corresponding m
consistently to keep the budget regular.

For a contrasting lower-rank measurement with **given** F,
let `u=∂t`, `F=dx∧dy`, `m=x²+c²` for nonzero constant c.
Both `A=x dy±c dx` have the correct derivative and speed,
and each has a local pair on `x>0` via
`λ=x, β=y±c log x`. Their projected rotations differ.
Here AT104 need not determine F uniquely; the ambiguity
persists even after F is supplied.

This use of multiple events or tangential jets is not a claim
that one time slice determines the tensor's future. The
recovered quantities need not be stored alongside sufficient
tensor history. All examples are kinematic controls on a
specified rest projection, not physical launches. Analytic
deduction after `fbcf865`.
