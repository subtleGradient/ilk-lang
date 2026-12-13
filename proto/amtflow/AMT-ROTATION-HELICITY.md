# Can separate simple slips create a wedge with no single-pair lift?

## Freeze AT67

Start [AT64](AMT-ROTATION-MASS.md) from two disjoint compact
solenoidal slip packets, each nonhelical, zero wedge and zero
rotation. Test the spatial [helicity condition](AMT-TOPOLOGY.md)
after free overlap for both massive and massless dispersion.
Require a nonzero integral, not just a nonzero local density,
with a controlled nonlinear transfer and explicit observer and
chart scope. Distinguish prescribed slip from mechanical onset.

## Result · the collision can rule out every smooth single-pair lift

For either dispersion there are two separated slip profiles whose
free evolution develops a magnetic wedge of nonzero integrated
helicity. Neither packet has that helicity individually. The result
holds in the nonlinear fixed-bath comparison for sufficiently small
amplitude, even allowing an entirely different rotational potential
at readout. It is stronger than a failure of `r·b=0` for the
particular canonical choice.

### 1. A compact family and a test over translations

Use the supplied inertial rest slices, in [AT64 units](AMT-ROTATION-MASS.md).
Take a nonnegative nonzero smooth radial bump ψ supported inside
a ball of radius R. With an oriented orthonormal triple A,B,n,
put `f=curl(ψ A)`, `h=curl(ψ B)`. Initially set

    d=ε[f(x)+h(x−z)],      r=b=0,      p=0.

The translation z will satisfy `|z|>2R`. Both packets are
solenoidal. Each is azimuthal about its own axis; its curl is
meridional, and the potential `ψ A` or `ψ B` is perpendicular
to its own curl. Thus both ordinary and inverse-curl helicities
of the initial slip vanish, including cross terms by disjoint
support. The initial rotational pair can be trivial. This is
a constructed velocity diagnostic, not a claim that generic
forcing from rest creates these data.

Let U solve `U_tt=ΔU−μ²U`, `U(0)=0`, `U_t(0)=ψ`. Use μ one
for the cold tangent of AT64 and zero for [the free curl pair](AMT-ROTATION-INERTIA.md).
At order ε the rotational potential is

    r₁=F(x)+G(x−z),     F=curl(U A),     G=curl(U B).

The massless sign reversal negates both terms and leaves helicity
unchanged. At each time F and G individually still have zero
helicity by radial symmetry. Curl is self-adjoint on compact
data, so the total coefficient is

    ∫ r₁·curl r₁ dx = 2 C(z),   C(z)=∫ F(x)·curl G(x−z) dx.

At fixed time t, C is smooth and supported in `|z|≤2(R+t)`
by finite propagation. The question is whether it vanishes on
all translations outside the *initial* overlap ball.

### 2. A signed separation witness without a far-field approximation

Choose any fixed `t>R`. For real `s>μ` set
`M_±(t)=∫ exp(±s n·x) U(t,x) dx`. Twice integrating by parts
in the wave equation gives exactly

    M_±(t)= [sinh(t√(s²−μ²))/√(s²−μ²)] ∫ exp(±s n·x) ψ(x) dx.

Both initial integrals are at least `∫ψ>0` by radial symmetry.
Now integrate C over translations with the positive weight
`exp(s n·z)`. Substituting `y=x−z` factors this integral into
the dot product of two vector moments. Integration by parts
replaces curl by `−s n×` on the positive weight and `+s n×`
on the negative weight. Since `n×A=B` and `n×(n×B)=−B`,

    ∫ exp(s n·z) C(z) dz = s³ M_+(t) M_−(t) > 0.

This grows at least as a positive constant times `s exp(2ts)`
for sufficiently large s. If C were nonpositive outside `|z|≤2R`,
the integral would be at most `exp(2Rs) ‖C‖₁`. Contradiction.
Hence a nonempty open set of initially disjoint translations
has strictly positive C. Negating the second slip gives strictly
negative C at the same translation. The proof is separate for
each μ; no common translation for both is required. The exponential
weight is only a compact-support identity, not a physical growing
mode or a numerical extrapolation.

### 3. Exact obstruction and scope

Fix one such t and z before taking ε small. The positive symmetric
system of AT64 has smooth evolution to that fixed time for small
data by the finite-interval energy estimate about rest. The
linear solution times ε has residual `O(|ε|³)` because the first
nonlinear terms are cubic, including those differentiated once
in space. The symmetric difference estimate with sufficiently
many smooth derivatives gives the same error in L² for r and b.
Thus the actual integrated helicity is

    ∫ r·b dx = 2 ε² C(z)+O(|ε|⁴).

For the massless linear pair this identity has no error term.
Support is compact and energy finite. For any smooth alternative
potential r′ with the same curl, `∫(r′−r)·curl r=0` by integration
by parts against compact r. But a single-pair velocity
`r′=λ grad β` has `r′·curl r′=0` wherever defined. Smooth
overlapping charts agreeing on the physical velocity have the
same property, including by continuity at regular chart limits.
The nonzero integral contradicts [that necessary lift condition](AMT-TOPOLOGY.md#two-global-constraints-the-tensor-does-not-have).
It cannot be repaired by changing a gradient, adding a smooth
curl-free circulation, or choosing a different scale load.

The integral is on the specified bath slice, transported along
with the bath in a joint boost. It is not an observer-independent
spacetime pseudoscalar or a conserved linking number here. The
argument assumes a global regular velocity and the spatial
curl relation; it does not address a rotating nonintegrable
rest distribution, singular defects, multiple independent pairs
or a different evolution enforcing the lift from the outset.
If tangency fails before overlap that is already a rejection of
the proposed identification, not a license to continue it.
Analytic deduction after `2941914`.
