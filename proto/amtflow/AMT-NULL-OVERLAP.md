# Can null waves leave pressure intact while overlap slows every ray?

## Freeze AT174

Test the [CM photon distinction](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167)
against the [AT61 principal-direction obstruction](AMT-DIRECTION-NULL.md).
OURS: use a preferred bath and one closed skew two-form,
test a nonnegative analytic deficit vanishing on all null
fields, and try a reciprocal action using a quadratic
invariant numerator divided by an affine bath-energy factor.
Require explicit weak-domain hyperbolicity, both signs and
polarizations including Gauss, loaded ray cone, null and
collision controls, work, momentum and torque accounting.
Identify every change to PP and distinguish prescribed
data from dynamical overlap. Analytic only.

## Result · an explicit causal overlap law, with a bath momentum cost

A single nonlinear two-form can carry exact undepleted
null pulses and dynamically produce positive depletion
when two such pulses meet. All characteristic rays fit
the proposed reciprocal metric on an explicit open
domain. The comparison changes both the load rule and
the momentum equation. In particular its conserved
momentum is **not** the energy flux in the loaded region.
It is not an admitted material law.

### 1. What is changed

Use the dimensionless [matrix convention](AMT-WAVE-CURRENT.md#scope-and-conventions)
with inertial bath speed of light one. The motivation is
[CM's zero static photon depletion](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L167),
not a deduction that every null field is a photon.
Unlike [PP's instantaneous ledger](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149),
do not charge the squared slip and rotation speeds on
this branch. A smooth nonnegative deficit vanishing on
the full null set has zero quadratic Taylor term at zero:
its positive semidefinite Hessian kills every null field
direction, and these span all six entries by taking sums
and differences of opposite traveling fields. The cubic
term then vanishes by sign. Quartic onset is the first
available smooth order.

**OURS:** use bath electric and magnetic entries E,b of
one closed two-form. Define

    W=(|E|²+|b|²)/2,    X=(I,J)=((|E|²−|b|²)/2,E·b),
    R=|X|²=W²−|E×b|²,     t=1−W,
    L=I+R/t,               W<1/16.

Here t denotes the constitutive denominator only; use a
dot for the bath time derivative. The unit coefficients
specify a comparison in these normalized entries, not
measured nonlinear moduli. Stop at the tested domain.
Set

    A=1+2I/t,     B=2J/t,     C=R/t²,
    q²=(A−C)/(A+C),        S=diag(−q,1/q,1/q,1/q).

Take the positive root. This q is the ratio of the two
isotropic response coefficients below, expressed as a
speed. It is an upper cone, not a claim that each
polarization fills the cone. The feedback is constitutive:

    D=L_E=(A+C)E+B b,       H=−L_b=(A−C)b−B E,
    Ḋ=−curl H,              ḃ=curl E,       div D=div b=0.

These are the Euler equations and ordinary closure.
The same overlap term that changes q enters both efforts
and their derivatives. It is not a postprocessed pressure
applied to a free wave. Only the independent constrained
state is needed; the efforts, q and work are reconstructed.
Gauss is on D, **not** generally on E. No single spatial
Clebsch pair or free velocity identification is supplied.

### 2. One Hessian identity gives regularity and the loaded cone

For any straight field variation `(e,h)` the exact identity is

    L″=(A+C)|e|²−(A−C)|h|²+2B e·h
         + (2/t) |δX + X δW/t|².

It follows by differentiating the quotient twice. In the
stated range `A≥1−2/15`, `0≤C≤1/225`. The electric
block is strictly positive. For magnetic variations alone,
`|δX|≤√(2W)|h|`, `|δW|≤√(2W)|h|`, `|X|≤W`.
Thus

    −L_bb ≥ [1−2/15−1/225−4W/t³] I₃ > I₃/2.

Consequently E is locally recoverable from D,b and the
partial Legendre energy `U=D·E−L` has positive Hessian:
its quadratic form is
`|δD−L_Eb h|²_(L_EE)⁻¹ − hᵀ L_bb h`.
The curl pair in D,b is symmetric hyperbolic after
multiplication by this Hessian (the spatial curl blocks
are skew matrices with opposite signs off diagonal).
Gauss propagates by divergence. The electric map is
also injective on each fixed-b ball by strict convexity.

For unit normal n and nonzero signed characteristic
speed v, closure gives `h=−n×e/v` and the other row
gives `v δD=n×δH`. Both Gauss conditions follow.
In particular `e·h=0` and `e·δD−h·δH=0`, the latter
being exactly L″. Hence

    0 ≥ [(A+C)−(A−C)/v²] |e|².

Here e cannot vanish on a nonzero-speed eigenvector.
Both signs and both polarizations therefore satisfy
`|v|≤q`, without discarding a longitudinal electric
increment. Zero speeds also fit. The symmetric system
has the corresponding directional energy inequalities
for its principal matrices in every direction; the
dual propagation cone lies inside the radius-q ball.
Equivalently a differentiable group ray contracts with
every unit normal to a Rayleigh quotient of that normal's
principal matrix. The estimate is not based on phase
speed in one selected direction.

At R positive, `q<1` strictly. In contrast replacing
the denominator by a constant removes C; the
[AT61 common direction](AMT-DIRECTION-NULL.md#2-the-direction-can-be-found-without-a-special-field-frame)
then admits unslowed probes. The fixed bath dependence
is doing real work. Covariantly W is the ordinary Maxwell
energy measured by that bath unit vector; a joint boost
transforms it, the two-form, S and the detector together.

### 3. Work, momentum and the missing reaction

The Legendre identity `dU=E·dD+H·db` gives conservation
with flux `F=−E×H`. In fact

    U−(A−C)W=R/t+C(2W+I)≥0,     |F|≤(A−C)W≤U.

The translation momentum and spatial stress are

    P=−D×b,    T_ij=(L+b·H)δ_ij−D_i E_j−b_i H_j.

The curl equations and both divergences give
`Ṗ_j+∂i T_ij=0` since `d(L+b·H)=D·dE+b·dH`.
The B dyads cancel, so T is symmetric and spatial
orbital angular momentum is conserved. But

    P−F=−2C E×b.

Thus spatial torque balance does not supply symmetric
spacetime translation stress. With the bath held fixed
the ordinary boost current has a source. A dynamical
axis with compensating work and momentum, or a justified
alternative translation law, is still required. No
torsion divergence of the original deviation was used.

### 4. Overlap is reached, not merely assigned

At `I=J=0` the efforts are exactly E,b, and `q=1`.
Any free solution remaining null is therefore exact.
For example take linearly polarized packets traveling
in opposite x directions with

    E_y=f(x−time)+g(x+time),   b_z=−f(x−time)+g(x+time).

This formula is a **free comparison**. For disjoint
supports it solves the nonlinear system. Choose smooth
compact f,g positive just inside their facing edges,
initially on the left and right with edges touching at
zero and flat there. Initial Gauss holds. For the free
continuation `I=2fg`, `J=0` where they overlap at
arbitrarily small positive times. If the actual smooth
history remained everywhere null over any such interval,
it would solve the free pair and coincide with this
comparison by uniqueness, a contradiction. Thus positive
depletion occurs on every sufficiently short post-contact
interval. This does not assume the free sum after contact.

For a finite three-dimensional detector realization,
take spatial vector potentials for the displayed initial
D and b on a ball (integrate the transverse profiles in
x), multiply by a smooth cutoff equal to one on that
ball, then curl. Both constrained data are compact.
Scale the profiles together sufficiently small for the
local electric inverse and strict domain throughout.
Smooth symmetric hyperbolic local existence and the
unit outer cone isolate a smaller detector diamond from
the cutoff. If R vanished there, free uniqueness in that
diamond gives the same contradiction. The taper need
not itself be null. One may start slightly before contact
by the local backward history, which agrees with the
disjoint free profiles inside the corresponding diamond.

This is a prepared collision control. It establishes
neither a mechanical source from the uniform bath nor
trapping, a species, or global smooth continuation.
Analytic deduction after `10f4c31`.
