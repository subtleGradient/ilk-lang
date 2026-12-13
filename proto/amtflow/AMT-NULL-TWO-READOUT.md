# Can a new optical identification carry the missing common sound?

## Freeze AT242

Keep [AT229 dynamics](AMT-NULL-TWO-CONE.md) and test
any smooth local algebraic covariant two-form and
isotropic optical metric determined by the two gradients
and F, with no extra tensors. Require the metric cone
to contain all physical signals and lie in the baseline
cone. Check whether the [AT240 ambiguity](AMT-NULL-TWO-INVISIBLE.md)
survives, including what conformal freedom costs and
whether the [AT241 scalar](AMT-NULL-TWO-ENERGY-INVERSE.md)
can be replaced by a Lorentz scalar. Analytic only.

## Result · cone shape cannot encode common sound; a conformal scale can

In this comparison, keeping a one-parameter metric
whose unit-speed value is always the baseline loses
a mechanical mode. This is forced by actual signals
even if the load is reassigned. A second, independent
metric normalization can instead carry the missing
information without changing light speed. Its physical
meaning is **not** supplied by this construction.

### 1. An exact saturation set

At every weak state with F zero the physical principal
system has both baseline Maxwell polarizations. To
see this use the [G variables](AMT-NULL-TWO-ESCAPE.md#1-canonical-chart-and-nonlinear-estimates):

    L=P(−p²)+P(−r²)+I(G)+N(G−h p∧r,p).

Even if G is nonzero, the argument of N is zero.
All first and second derivatives of the N term
vanish there by fourth-order vanishing in F. The
principal Hessian therefore splits. At constant
gradients this is an exact linearization with freely
propagating transverse Maxwell packets and unchanged
clock perturbations. The algebraic change in the
closed fields is invertible on compatible perturbations;
in particular `δF=δG` for these modes. Compact
divergence-free data can be built from curls equal
to a chosen plane profile over any finite domain
of dependence by cutting off its initial potentials.
Thus this is a front test, not just a phase speed.
Every such constant background solves the bulk
equations. An algebraic readout on that open chart
has the same value at the corresponding point of
a variable history.

Containing these fronts and lying inside the baseline
cone forces exact coincidence of cones at F zero.
In particular any one-factor rest metric of the
form `diag(−q,1/q,1/q,1/q)` has `q=1` there, in
whatever timelike frame is assigned. Its tensor is
then η. More generally a symmetric Lorentz metric
with this cone is proportional to η: evaluate on
`(1,n)` for all unit n, subtract the test at −n
to kill the mixed entries and polarize the spatial
quadratic form. The cone leaves **only** a positive
conformal multiplier undetermined.

On the common histories `p=r,F=0`, every algebraic
covariant two-form built from those arguments, the
metric and orientation is zero. In the p rest frame
both slots would be rotation-invariant vectors.
Hence without independent conformal freedom the
entire common branch has the same tensor as rest,
including all spacetime derivatives of that tensor.
This holds even for arbitrarily long observations of
an isolated smooth common packet. Its nonzero work
is real in the comparison by the [positive Hamiltonian](AMT-NULL-TWO-CONE.md#2-regular-first-order-variables).

The [AT240 preparations](AMT-NULL-TWO-INVISIBLE.md)
therefore still agree before interaction for **any**
such algebraic skew reassignment and fixed unit-cone
normalization. They still have distinct later physical
F and invariant R. If these are required observables,
no rule based solely on that early tensor movie can
predict them. This does not say that every arbitrary
replacement tensor itself differs later: even a
readout discarding F entirely would satisfy the early
equality. With F retained the later discrepancy is
explicit. A missing mode cannot be repaired by a
different algebraic wedge coefficient.

### 2. A Lorentz scalar suffices if normalization is independent

For the [AT241 estimate](AMT-NULL-TWO-ENERGY-INVERSE.md)
one need not use the apparatus energy. For example
take the dimensionless signed scalar

    S=3(−p²−r²−2)/2.

At coincident rest `dS=3(dp₀+dr₀)` exactly. Thus
all frozen rows in AT241 are identical, including
the one obtained from the measured scalar rate.
The new coefficient matrix for that row is the
gradient of S, smooth with constant second derivative.
The L² and homogeneous negative-norm remainder
estimates apply unchanged with its own derivative
bound and the same evolution matrices. In particular
`F,S` and their rates determine both gradients on
the stated weak whole-slice domain. S is not an
additional dynamical field; it reports a combination
of the two existing clock rates and spatial gradients.

As an explicit OURS encoding, take the original
metric g with the AT229 cone and define

    g₁=|det(η⁻¹g)|^(−1/4) g,        g₂=exp(S) g₁.

The determinant is taken on the four-dimensional
mixed tensor. Then `S=log|det(η⁻¹g₂)|/4`, including
at unit optical speed. The rate follows by the
usual trace derivative. Neither normalization changes
any characteristic cone. This encoding proves an
information statement only. It is not a derivation
of how rods, proper clocks or the mechanical action
couple to g₂, and no such passive reassignment passes
the [relativistic admission gate](../../.tasks/task-shatter-relativity.md).
If the metric is interpreted literally, a common
patch now changes proper intervals by `exp(S/2)`
relative to η while light still has speed one.
That extra prediction needs independent dynamics
and evidence. The one-factor reciprocal metric has
no such independent scale.

All comparisons transform the state, observer and
slice together. The speed ceiling, absence of extra
tensors and fixed action are essential. This is not
a classification of Binyamin's equations or of
derivative readouts. Analytic deduction after `8a55d93`.
