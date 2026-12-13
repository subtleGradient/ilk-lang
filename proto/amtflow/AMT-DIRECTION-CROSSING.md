# Can two mechanically emitted waves violate slip–vorticity orthogonality?

## Freeze AT59

Use two initially disjoint copies of [the AT57 force](AMT-DIRECTION-EMISSION.md)
with freely chosen relative placement and orientation. Test the
spacetime pseudoscalar of the actual field at a separated collision
event. Require a signed finite-energy witness, control of mixed
source terms, smooth generic perturbations, and a source audit
distinguishing the PP determinant hypothesis from a universal law.
No seeded skew data, physical launch or particle claim.

## Result · compact mechanical drives can produce either invariant sign

Two separated launch regions suffice. A rotation and translation
of the second force makes the electric and magnetic entries of the
combined wave parallel or antiparallel at leading order at a later
collision. Neither a different observer nor a choice of Clebsch
potential can make the resulting two-form simple. This tests an
extra proposed orthogonality constraint, not the validity of a
determinant formula on its stated domain.

### 1. Select an event by the outgoing energy identity

Use the [AT57](AMT-DIRECTION-EMISSION.md) fourth-order solution
from one source in a ball of radius R, active inside `(0,T)`.
Denote its post-drive vacuum entries by E,b, with
`W=(|E|²+|b|²)/2`, `F=−E×b`, `ℰ=∫W>0`. At each finite
time they have compact support. The free momentum equation has
stress `W I−E⊗E−b⊗b` of trace W. Therefore

    ∫ x·F(t) dx = t ℰ + constant       (t>T).

On the support `t−T−R≤|x|≤t+R` at late times. Hence for every
sufficiently large t there is a point p with W positive and
`l·F>W/2`, `l=p/|p|`; otherwise the integral would be at most
`(t+R)ℰ/2`. Choose t large enough for mechanical separation and
`|p|>2R` as well. At this event both E and b are nonzero and
their common plane has normal `ν=F/|F|` with `l·ν>1/2`.

### 2. Two copies, no mixed fourth-order source

Write `e=E/|E|`, `d=b/|b|` just for the two unit directions.
For each sign σ choose Q the proper half-turn around the axis
`(e+σd)/|e+σd|`. This maps `e→σd`, `d→σe`, and `ν→−ν`.
Take the second force potential to be the first one composed
with the inverse rigid motion of `x↦p+Q(x−p)` at every time.
The second launch center is `p−Qp`, at distance at least
`2|p·ν|>|p|` from the original center. Thus the two radius-R
launch balls are disjoint; p is equally far from each.

The complete **linear material histories** used in constructing
the AT57 force are supported in their respective launch balls,
including the reference and memory changes. They vanish after T.
Consequently the quartic polarization of the sum is exactly the
sum of the two polarizations: every mixed product vanishes.
The free coefficient solution adds by linearity of the forced
curl equations. Nonlinear superposition of full solutions is
neither assumed nor needed. At the common event the total entries
at fourth order are

    E_total=|E|(e+σd),      b_total=|b|(d+σe),
    E_total·b_total=σ |E| |b| |e+σd|² ≠ 0.

Both drives are still compact gradient forces, so there is zero
total spatial impulse and zero torque about any origin. The
choices of t,p,Q are made on the coefficient problem first.
For that fixed experiment the [finite-time expansion](AMT-DIRECTION-EMISSION.md#4-what-holds-for-the-coupled-solution)
gives the displayed product times `ε⁸` with error `O(|ε|⁹)` in
the actual field. For all sufficiently small nonzero ε the sign
persists on a neighbourhood of the event. The observation is
outside both mechanical coefficient cones through fourth order.
This is an overlap signal, not evidence of nonlinear wave binding.

### 3. What no observer change can fix

With `K_i0=E_i`, `K_ij=−ε_ijk b_k` and oriented bath volume,
`K∧K=2(E·b) dt∧dx∧dy∧dz`. Its nonvanishing is independent
of the tetrad and in fact of the choice of nonsingular metric.
In particular K cannot be one spacetime wedge of two gradients
there. This does **not** prevent the purely spatial b from having
a local Clebsch lift. In the PP rest normalization with symmetric
diagonal `(-q,1/q,1/q,1/q)`, expansion of the spatial minor and
electric cofactors gives

    det U=−(1−|E|²)/q²−|b|²+(E·b)².

For instance rotate b to the third axis: the parallel electric
cofactor is `1/q²+|b|²`, while transverse cofactors are `1/q²`.
The omitted square is positive at this collision, first of order
`ε¹⁶` for direct identification with K. The invariant itself
detects the violation eight orders earlier.

[PP 365](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L365)
and [PP 1299](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1299)
evaluate that determinant for orthogonal slip and vorticity.
The [Lean gradient hypothesis](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433)
instead concerns the two spatial Clebsch gradients, not the
electric vector and spatial wedge dual. Neither calculation
establishes universal propagation of `E·b=0`. Requiring it as
part of an identification would reject this drive or this law;
without that extra requirement the determinant needs its full
expression. The [velocity sum](AMT-DIRECTION-GENERIC.md) is
another independent test.

### 4. Perturbing the collision

Fix either witness event and the union of its two launch cylinders.
On smooth potential profiles supported there the leading dot product
at the event is a continuous homogeneous polynomial of degree
eight by the same fixed-interval estimates. Along any line parallel
to the two-copy witness it has a nonzero top coefficient. Its
nonzero set is open dense; each such line has at most eight zeros.
The two signed examples separately have open neighbourhoods with
their respective signs. This is a profile-space statement, not
a probability assigned to a random physical launch. Analytic
deduction after `729d91f`.
