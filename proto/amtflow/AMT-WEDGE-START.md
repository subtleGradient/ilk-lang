# Can exact induction start perpendicular slip from a cold spatial wedge?

## Freeze AT109

Drop the common temporal potential, Clebsch chart and gradient
orthogonality from [AT108](AMT-WEDGE-POWER.md). Keep the
spatial curl relation, slip perpendicular to rotation,
solenoidal slip and exact induction of either paired sign.
Test the least-norm spatial lift from zero wedge even with
arbitrary mechanical driving. Include integrable accelerating
rest slices with variable lapse and evolving metric; distinguish
topology, twisting planes and a quantitative defect test.
No projection as evolution. Analytic only.

## Result · no cold onset even for the strictly spatial lift

From a zero initial spatial wedge, exact induction, solenoidal
slip and slip perpendicular to rotation cannot generate either
measured skew slot under the conditions below. This needs no
second wave equation and so cannot be repaired by changing
only the force in that equation. It allows an arbitrary
gradient in the rotational velocity and never identifies
the slip with the temporal derivative of a Clebsch pair.

### 1. A fixed Euclidean slice first

Use the dimensionless [PP split and sign comparison](AMT-CHANNELS.md#c1--first-order-orientation).
Write r,e for the rotation and slip one-forms, b for the
spatial two-form. Test

    b=dₓ r,       ∂t b=σ dₓ e,       σ=±1,
    div e=0,      e·r=0.

Assume smooth spatial L² data with r differentiable in L²
on all three-space. Let A be the component of r perpendicular
in L² to all curl-free one-forms. This is determined by b.
Here `r_t−σ e` is curl free, and e is perpendicular to
every L² curl-free field by the Fourier divergence and curl
symbols (the point of zero frequency has measure zero).
Thus `A_t=σ e` and

    d/dt ‖A‖₂² = 2σ ∫ A·e = 2σ ∫ r·e = 0.

In particular `b(0)=0` forces A zero, and hence b and e
zero throughout. Even integral perpendicularity suffices.
Conversely any exact solenoidal induction from zero must
pay the signed amount `∫₀ᵀ∫r·e=σ ‖A(T)‖₂²/2`.
This is a necessary identity on solutions, not a rule for
solving instantaneously for r. The [AT49 packet](AMT-ROTATION-INERTIA.md#2-dilation-and-the-least-possible-lift)
with transverse lift growing from zero necessarily fails this
perpendicularity even with any other square-integrable lift.

### 2. Changing proper geometry and clocks

For hypersurface-orthogonal u, transport spatial coordinates
with the material normals. Write the baseline spacetime
line element `−N² dt²+γ_ij dxⁱ dxʲ`, N positive lapse, no
shift. This is the same flat relativistic geometry in adapted
coordinates; the estimate also holds for such a prescribed
curved background. In the moving extension take e to be the
rest temporal slot up to the paired sign. Closure of the
two-form `b+σ dt∧(N e)` requires

    ∂t b=σ dₓ(N e).

Here b is a two-form, **not** a vector whose changing spatial
dual could be differentiated as a constant map. Use
`div_γ e♯=0` and `γ⁻¹(e,r)=0` on each rest slice.
On a finite interval assume uniformly comparable positive
metric and lapse, bounded rates in the estimate below,
and C¹ dependence of the norm coefficients in L∞. Assume
the same C¹ L² regularity for r and L² continuity for e.

In fixed spatial coordinates let Z be the closed subspace
of distributionally closed L² one-forms. It is time independent.
Require `∫γ⁻¹(e,z) dvol_γ=0` for every z in Z. This follows
on all Euclidean coordinate space by applying the flat Fourier
argument to the divergence-free vector density
`√detγ γⁱʲ e_j`; uniform comparability gives L². On a closed
spatial manifold the possible harmonic component must also
be checked. For compact domains boundary terms require
independent conditions.

Minimize the weighted quadratic form

    W_t(v,w)=∫ γ⁻¹(v,w) dvol_γ/N,       I(t)=min_{z∈Z} W_t(r−z,r−z).

Write `A=r−z_*` for the minimizer's residual. Differentiability
follows from the normal equation `W_t(z_*,z)=W_t(r,z)` on
the fixed Hilbert space Z: its uniformly coercive bounded
operator has a C¹ inverse by differentiating the inverse
identity. Then `W_t(A,∂t z_*)=0`. Also `∂t r−σ N e∈Z`.
The exact first variation is

    I′= Ẇ_t(A,A)+2σ ∫ γ⁻¹(e,r) dvol_γ.

The dot on W differentiates the weight only. The factor
`1/N` is essential to cancel the local clock in induction
before integrating against the closed part of r. Explicitly
`|Ẇ_t(A,A)|≤C(t) I` with

    C=‖(1/2)tr(γ⁻¹ γ_t)−∂t log N‖∞
      + ‖γ^(−1/2) γ_t γ^(−1/2)‖_{op,∞}.

Thus perpendicularity and Gronwall again give I zero from
zero b. Now `N e∈Z`; testing the unweighted slip condition
with `z=N e` gives `∫ N |e|²_γ=0`. This accounts for
expansion, shear and acceleration of the foliation without
an assumed small velocity. The required slicing is a real
restriction: a twisting congruence lacks such planes.

### 3. Quantitative escapes

Allow a defect `∂t b=σ dₓ(N e)+dₓ j` and denote the
unweighted spatial pairing by parentheses. For any L² lift
j of the induction defect the exact identity becomes

    I′=Ẇ_t(A,A)+2σ[(e,r)−(e,z_*)]+2W_t(A,j).

Consequently with `K(t)=∫₀ᵗ C(s) ds`,

    exp(−K(T)) I(T)−I(0)
      ≤ 2∫₀ᵀ exp(−K) [ |(e,r)|+|(e,z_*)|+√I ‖j‖_W ] dt.

For example if only induction fails and `I(0)=0`, the
sharper bound `exp(−K(T)/2)√I(T)≤∫₀ᵀ exp(−K/2) ‖j‖_W dt`
follows by integrating on each open positive interval of I
from its zero endpoint. No regularizing denominator is needed.
On a torus constant nonzero e with r zero already shows why
solenoidal slip without checking periods cannot imply e zero.

This test is independent of the [AT108 common pair](AMT-WEDGE-POWER.md),
and does not require that r itself vanish if b does. A hidden
curl-free rotational load may remain. It does not apply to
perpendicularity to **vorticity** instead of velocity, to
uncontrolled boundary flux, or to an independent change in
the identification of the two-form. It is an obstruction
to a conjunction of assumptions, not a prohibition of particle
formation by the continuum. Analytic deduction after `6cafbcf`.
