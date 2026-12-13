# Can the wave share the material's density-dependent modulus?

**OURS · necessary condition, frozen for independent challenge.** Test
the [common-state repair](LAW-COMMON.md) in the quadratic two-form
realization of [G1](LAW-GRADIENT.md). This is not an exclusion of all
internal displacements. In local material axes take

    ℒ = −e_material + (I(s) E² − K(s) B²)/2.

Assume smooth positive coefficients, `I(1)=K(1)=k>0`, no additional
couplings, and independent small field data. E and B use the dynamical
material velocity. Require positive kinetic form and causal propagation
on a two-sided neighbourhood of rest, including the homogeneous
electric backgrounds below. A constant field is a local symbol test,
not a proposed launch.

**First test: no background field.** The transverse speed squared is
`K/I`. Hence `I−K≥0` on both sides of 1 and vanishes at 1. In particular
`I′(1)=K′(1)=b`. Making I climb faster than K at rest simply moves the
violation from compression to rarefaction.

**Second test: nonzero transverse electric field at s=1.** Write the
interaction as `−K F:F/4 + (I−K) E²/2`. The second term has zero value
and zero first coefficient derivative at this density. Its Hessian
contributes only to the material block, even when varying the frame.
Take `F_0y=E₀≠0`, no magnetic field, a longitudinal label perturbation
`δψ¹=ξ(t,x)` of identity labels and `δA_y=w(t,x)`. Then `δs=ξ_x`
and the mixed quadratic term is `b E₀ ξ_x w_t`. Gauss imposes no
longitudinal field correction: the perturbed displacement is along y
and depends only on x. The magnetic perturbation is a curl.

At unit phase speed, on the two amplitudes the action principal form is

    [ M(1,E₀)    −b E₀ ]
    [ −b E₀         0  ].

The unknown diagonal entry includes the material stiffness, inertia
and field corrections. The determinant is `−b² E₀²` regardless of it.
For `b≠0` there is a negative direction. The symmetric physical pencil
is positive at sufficiently large speed by kinetic positivity, so a
real characteristic lies above one. This is the same mixed-mode
mechanism as G1, now exactly at rest density. Higher derivatives of
I cannot fix a negative determinant here.

**Consequence:** both first slopes must vanish. The shared choice
`K=αs²` has `b=2α` and fails for *every* smooth choice of inertia
under these assumptions. Matching only the rest modulus and using
quadratic strain corrections, as G1 does, escapes this necessary
test. It does not demonstrate a complete law. Anisotropic couplings,
nonlinear field energy changing the null diagonal at order `E₀²`,
or constraints removing the mixed direction require their own tests.

**Challenge before scoring:** independently differentiate the covariant
action including frame variation and Gauss reduction; test both signs
of the background, unequal slopes, equal nonzero slopes with different
curvatures, zero slopes, both material masses and the zero-field limit.
Require exact determinant and kinetic signs for the stated controls.
