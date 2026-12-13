# Does the full Hessian give a second-order one-clock emitter?

## Freeze AT222

Beyond [AT221](AMT-NULL-DERIVATIVE-BOOST.md), allow any
smooth local dependence on the symmetric clock Hessian,
clock gradient and closed gauge field in flat spacetime.
At F zero require cancellation of third clock derivatives
in the gauge equation off shell. Classify the coefficient
linear in F, including orientation, nonpolynomial
functions and possible boundary terms. Check whether
there is actual activation. Distinguish a manifest
order assumption from degeneracy after constraints.
Analytic only.

## Result · the only allowed linear source is a boundary

For a single scalar clock in flat four-dimensional
spacetime, a smooth Lorentz-covariant action of
`p=dφ, S=∂∂φ, F=dA` with the stated order property
cannot start a zero field. The Hessian dependence
need not be analytic, small, or restricted to the
[AT221 acceleration combination](AMT-NULL-DERIVATIVE-BOOST.md).
The argument needs only the gauge equation at zero
field; it does not require a second-order scalar
equation.

### 1. A differential identity on Hessian space

Write the linear variation at F zero as the four-form
`δF∧B(p,S)`. This includes the Hodge dual if the
original contraction used a metric pairing. The
gauge equation on a zero-field history is `dB=0`.
Work on an open neighborhood of timelike p and
symmetric S around S zero, with the metric and
orientation as the only background tensors.

The third derivative of φ at an event is freely
specifiable as a symmetric rank-three tensor off
shell. In particular take that variation to be
`k⊗k⊗k` for any real covector k, not just a
characteristic one. Its coefficient must vanish:

    k∧D_S B[k⊗k]=0.

This means that the two-form derivative is divisible
by k in the exterior algebra. Differentiate in S
twice more and use symmetry of the derivatives. Then

    D_S³ B[k⊗k,l⊗l,m⊗m]

is divisible by each of k,l,m. For independent
covectors a two-form cannot have three such factors:
in a basis starting with k,l,m each nonzero component
would have to contain all three. Continuity gives
zero for all triples, and symmetric rank-one tensors
span the Hessian space by polarization. Thus the
third differential vanishes. On each connected
fiber B is a polynomial of degree at most two in S.
This is a consequence of derivative order, not a
truncation of a material law.

### 2. The quadratic coefficient has nowhere to live

For independent k,l the same divisibility gives

    D_S² B[k⊗k,l⊗l]=a(k,l) k∧l.

The left side is a polynomial of bidegree (2,2)
independent of S. The quotient is bilinear: for
each component `i,j` the polynomial on the left
vanishes when the minor `k_i l_j−k_j l_i` vanishes.
Alternatively compare the 12 and 34 components
by cross multiplication; their two minors use
disjoint variables and are coprime polynomials.
Each minor must divide its corresponding component,
and the common quotient has bidegree (1,1).
The identities extend from independent pairs by
polynomial continuity. Symmetry of the differential
requires `a(l,k)=−a(k,l)`.

Hence a is an antisymmetric bilinear form on
covectors built only from p and the background
tensors. In the p rest frame both its time-space
and spatial dual slots would be vectors invariant
under every proper rotation. Both vanish. This
excludes the quadratic term even allowing orientation.

### 3. The linear coefficient is exact

Apply rotations in the same frame. The only vector
in a symmetric Hessian is its mixed time-space slot.
By [AT216's decomposition](AMT-NULL-DERIVATIVE-RESIDUAL.md#1-the-linear-source-space)
the possible two-forms linear in S are

    B=b(Y) dY∧p + c(Y) ⋆(dY∧p),    Y=−p².

There is no constant two-form by the same rotation
argument. For `S=k⊗k`, dY is `−2(p·k)k`.
The first term obeys the required wedge identity.
The second fails: take k with nonzero time and one
nonzero spatial component in the p rest frame. The
dual occupies the two complementary spatial directions,
so wedging by k does not kill it. Thus c is zero.
With `H′=b`, B is `d(H(Y)p)` and `F∧B` is exact.
In particular the lower-derivative part of dB also
vanishes, not merely its principal symbol.

### 4. Scope for mechanical emission

The smooth zero-field branch solves the gauge
equation for every clock history; the boundary term
also supplies no scalar recoil. Higher powers of F
do not change either statement at identically zero F.
If the remaining scalar evolution exists and the
coupled initial problem is unique with these data,
zero skew stays zero. Instability of nonzero seeds
is a different question. This is an exact covariant
identity, not a slow-flow approximation.

The result assumes dependence on A through F with
no derivatives of F and no extra spacetime tensors.
It does not cover higher-order equations that close
only by degeneracy, independent curvature or torsion,
additional material directions, singular birth or an
explicit current outside this action. In particular
the conclusion is not a rejection of PP itself.
Analytic deduction after `726129a`.
