# Can one material axis start the massive field without outrunning light?

## Freeze AT97

Reopen the explicit potential-current exception of
[AT46](AMT-ENTROPY-ONSET.md) for the [AT65](AMT-ROTATION-RECOIL.md)
massive comparison. With only n,u,B allow an arbitrary smooth
isotropic derivative-free term linear in the one-form. Require
zero homogeneous reference field and keep the original field
quadratic block at zero field throughout the near-rest material
domain. Check the reciprocal longitudinal principal symbol,
Gauss compatibility even where the source is nonzero, and a
control for cancellation by a conserved current. Identify what
must change for an active source. Analytic falsifier only.

## Result · no neutral algebraic axis source with the unchanged light block

In a connected open material neighbourhood of the reference,
causality on all compatible weak data forces this linear
coupling to vanish. Raising the order in compression or shear
only moves the failing symbol away from exact cold rest.
This is a necessary baseline-light test for **OURS**, not a
derivation of a missing current in the preprint.

### 1. Candidate and compatible probes

In the [AT65 action](AMT-ROTATION-RECOIL.md#1-covariant-completion-and-conjugate-variables)
add `N f(n,B) w`, with `w=R_μ u^μ` and N the same positive
energy conversion. Isotropy of one symmetric shape forbids
a rest spatial vector even with broken parity by the principal
half-turns of [AT46](AMT-ENTROPY-ONSET.md). Thus this is the
general stated term, with f a scalar invariant. The zero-field
reference requires `f(1,I)=0`. Varying R adds `f u` to j;
the total current, not this term separately, is divergence
free. The material equation must vary both f and u. The
entropy and shape conjugates acquire terms proportional to
w, so their proper production rates may need adjustment away
from the probe. Here assume algebraic proper rates and the
same advected principal kinematics as AT36. No claim about
continuation away from the probe requires a specified new
production law.

At an instantaneous rest event take `R=K=0` and arbitrary
near-reference n,B. This is not a homogeneous solution where
f is nonzero: Gauss requires `div d + w/g + f=0` in a fixed
lab frame at material rest. For example set u constant at
rest on the initial slice, prescribe spatially constant n,B
in a ball by the label map and natural metric, and take
`d=−f x/3` there with origin the probe. Choose spatial R
zero and b zero. Extend the small data smoothly by cutoffs
and solve `w=−g(div d+f)` and `E=g d` on the regular branch.
The spatial R rate is `E+∇w`. This supplies actual constrained
data without assuming that a nonzero uniform current coexists
with a zero field throughout an open region.

### 2. Longitudinal light test

Use a rest wave normal l of unit length and speed λ positive.
Let ξ be a material displacement amplitude with the common
phase derivative suppressed. Then

    v=−λ ξ,    δn=−n l·ξ,
    δB=(ξ⊗l)B+B(l⊗ξ)−(2/3)(l·ξ)B.

The natural metric and specific entropy have zero principal
perturbation on this nonzero-speed graph. For the longitudinal
one-form mode keep `δw=h`, `δr=−l h/λ`, `δE=δb=0`
at principal order. This is the scalar row of
[AT65 §2](AMT-ROTATION-RECOIL.md#2-the-longitudinal-mode-and-the-coupled-support-test):
the gradient part of R enters with the same principal order
as the velocity of the material. In particular the undifferentiated
mass term is **not** negligible in the divergence of j.

At this zero-field event the longitudinal diagonal of the
quadratic pencil is `N(1−λ⁻²)h²`. The mixed bilinear entry is

    N h [δf + f l·ξ].

Indeed `δu·δR=v·δr=h l·ξ` and the temporal axis normalization
has no linear velocity derivative. There is no electric or
magnetic mixed entry at zero field. The principal electric
Gauss condition `l·δd=0` therefore removes none of this
two-sector block; the source in Gauss itself is lower order.
Equivalently `div j=0` gives the row
`(1−λ⁻²)h+δf+f l·ξ=0` by inserting
`δj⁰=h+δf, δj_space=−δr+f v`. Spatial closure of R requires
its principal amplitude parallel to l, exactly as above.
The reciprocal row is the label variation of the same action.

At λ one a nonzero mixed entry makes the symmetric restriction
indefinite since the longitudinal diagonal is zero. With a
positive time kinetic block the pencil is positive for large
λ (equivalently rescale ξ by `1/λ` to use fixed velocity
amplitude). Continuity gives a constrained characteristic
above one. A failed kinetic test is itself inadmissible.
This is a front-speed failure, not the superluminal phase
speed of a free massive wave. The zero-field two-load target
is one; even the baseline bound fails.

### 3. Solve the cancellation identity

The expression `δf+f tr L` with `L=ξ⊗l` is linear in L,
so vanishing on all rank-one probes forces vanishing on all
matrices. For trace-free L this requires the B derivative to
annihilate every symmetric tangent C of `det B=1`: take
`L=C B⁻¹/2`, whose trace is zero and whose shape variation
is C. Thus f locally depends on n alone. Pure dilation then
requires `n f′=f`, giving `f=c n`. Reference neutrality
forces c zero, and connectedness propagates that conclusion.

As a sign control, coupling instead to the conserved label
current `c s u` with proper label density s cancels identically
in this graph since `δs=−s tr L`. It is not neutral at the
reference. The entropy current `n u` has the same principal
cancellation but is not generally conserved under relaxation.
Subtracting a constant from n to restore neutrality destroys
the cancellation. Allowing an independent specific entropy
argument would change the classification to `s C(ζ)`; its
neutrality at one ζ need not hold at other values. That is
an extra material distinction absent in the reduced n,B law.

An active neutral source therefore needs a changed hypothesis:
for example a compensating field quadratic response in strained
matter, additional material state, or derivative coupling.
The test compares proper rest variations and the baseline cone
in the same tetrad, transported together under boosts. It is
not an access theorem from a specific forcing history. Analytic
deduction after `673451f`.
