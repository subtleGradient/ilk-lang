# From motion to a tensor sample: what did the old state represent?

**Source reading · 2026-12-13.** In [PP §1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L126)
Binyamin starts with a gradient that cannot carry rotational shear. He adds
transverse slip and an internal turning motion. Differentiating **the latter**
gives oriented plane components. He then charges the **velocities** against
[the remaining pressure reserve](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L130-L157).
In [CM Step 2](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188)
offset fronts already slide in opposite directions. The gradient across
them gives curl; opposing pushes roll the element into circulation. Reading
that curl straight into a tensor would skip which velocity was differentiated.
Our translation starts at the choice of fields for a sample.

This follows the [prior-work row](WORK.md#L8) and [tensor guide](wiki/tensor.md).
The [channel receipt](../AMT-CHANNELS.md#L26-L47) used upstream `02617fb`;
the [current source index](README.md#editions-and-navigation) pins `b31ebfc`.
Below, **L6** is the standalone v6.1 text; **modular** means the
[v5.9 imports](../../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8-L29).
The [December import](UPSTREAM-b31ebfc.md) matters especially for the wall.

## Identify the motion before assigning a load

| Starting object and frame | What the author computes | What to carry into the old notation |
|---|---|---|
| [CM closed wave boundary](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L109-L135), radius `r`, period convention `t_obs=1/ω`, stationary wave balance | Scalar `Ω=1/t_obs`, `K=1/r`; `Ω/K` is characteristic speed. For the finite wave, phase goes along the wave at `c`, material excursion has amplitude speed `Ω ξ₀`, and rectified drift along propagation is `K ξ₀² Ω`. At inception these last two are `√α c` and `α c`. | These are three readings of a wave, not three additive loads. CM's `v₀=c` [mode label](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L203-L206) is not PP's background speed. |
| [CM elastic baseline and photon](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142-L167) | With `μ_s=2αP_c`, trapped material of inertia `ρτ` reaches `v_s` at shear cost `αP_c`. Isochoric photon motion has `ΔP_static=0` and dynamic shear inertia `αρτ`, hence propagation at `c`. | A propagation speed does not specify local slip amplitude or a static debit. Keep this `ρ_dyn` separate from PP §5 below. |
| [CM slip plane](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188) | `±u_x` across `z` gives the `y` curl component `∂z u_x−∂x u_z`. Material transport includes stretching, dilatation and a density–pressure gradient cross product. `Γ` integrates velocity around a loop. | The curl is a vector; the loop integral is a different measure. [CM spin](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L403-L410) and [Condensed spin](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3035-L3045) specifically use half the vorticity frequency for angular velocity in the gradient split. |
| [PP background](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L130-L148) | Expansion or gravitational loading first costs `ρτ v₀²/2`, leaving `P_ambient=P_c α_g²`. In [CLE’s radial example](../../../repos/asymmetric-tensor/Cosmological%20Lensing%20Effect/CLE%20Preprint.tex#L656-L674) weak-field timelike recession responds to the potential; a radial null ray has coordinate speed `c(1−v₀²/c²)`. | Neither the ray speed nor the recession profile is the slip of the local medium. |
| [PP spatial split](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L125) and [local costs](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L149-L155) | On the Euclidean spatial slice, longitudinal compression/translation `L=dh` costs `ρτ |L|²/2` against `P_c`; propagating transverse `V=v⊥` and internal `R=λ dβ` cost `ρτ (|V|²+|R|²)/2` against `αP_c`. | Our `q` is PP `α_s²=P_static/P_c` after both debits. `α` is the modulus ratio. [Condensed particle action](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3130-L3156) instead normalizes local loads to `P_ambient`, shear capacity `αP_ambient`, and calls the square root `α_k`. |

The [L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L534-L542)
and [modular Model](../../../repos/asymmetric-tensor/AsymmetricTensor/Model.lean#L452-L460)
`nested_ledger_compliance` both **take** the ambient subtraction and
`α_g²=1−v₀²/c²` and show the product identity. L6
[`alpha_s_clebsch_equation_of_state`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L796-L817)
also needs the three squared-speed identifications, perpendicular **gradients**
and nonzero `|dλ|²`. Only then does its wedge rewrite use
`|R|²=(λ/|dλ|)²(Ω_xy²+Ω_yz²+Ω_zx²)`. This does not say `V ⟂ R`.
[`energy_density_clebsch_channel_expansion`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1002-L1014)
assumes the static-pressure ledger and nonnegative sum of squares; it expands
`P_c−P_static`, not a flux through a face.

## Named fields, derived entries and constraints

1. **What is supplied?** `DynamicClebschFields` in
   [L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1194-L1218)
   and [modular FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L260-L285)
   bundles eight spacetime scalar fields (`α_s`, `α`, phase `h`, three slip
   components, `λ`, `β`) **and** conservation at every point. The homogeneous
   `vacuum_clebsch_witness` sets `α_s=1`, `α=0`, other fields zero. This
   witnesses inhabitation, not evolution with positive shear capacity.
   The record does not impose the separate pressure rewrite. Compare L6
   [`v_clebsch_field`, `Omega_clebsch_field`, `U_hat_dynamic`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1252-L1277):
   `dh` enters the velocity sum; the wedge uses two spacetime derivatives;
   the matrix takes supplied compliance, slip and the pair's derivatives.
   Naming a field does not establish independent initial data.
2. **What is observed in the rest frame?** [PP matrix](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164-L213)
   uses unit timelike metric velocity `u` with spatial components zero there,
   spatial slip and spatial rotation. For positive `q`, the lower diagonal is
   `−q,1/q,1/q,1/q`; `U₀ᵢ=−αVᵢ/c`, `Uᵢⱼ=−α t_p Ωᵢⱼ` off diagonal,
   `Ω_x=Ω_yz` cyclically. Compare `U_hat` in
   [L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L846-L864)
   and [modular MatrixAlgebra](../../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L214-L232).
   Given the frame, orientation and nonzero scales, our [sample reader](../AMT-CHANNELS.md#L49-L115)
   reads these products back. It does not read a unique `h,λ,β`, background,
   or separate longitudinal and rotational costs from one diagonal.
3. **What is invariant?** [PP dressing](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1022-L1031)
   shifts `h` and bare slip oppositely with the Clebsch pair neutral. L6
   [`u1_gauge_invariance`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6194-L6198)
   assumes the velocity sum and cancels the two shifts. Our periodic projection
   after removing `R`, supplied mean and boundary periods are additional choices.
   In particular this gauge argument does not identify two different directors.
4. **Which divergence?** `metric_divergence` differentiates the supplied
   first slot and sums, with no raising step ([L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1175-L1179),
   [modular](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L241-L246)).
   `covariant_conservation` uses the record witness; the Bernoulli and momentum
   theorems project to slot zero or `i≠0` ([L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1329-L1346),
   [modular](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L389-L406)).
   [PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L435)
   starts with covariant divergence of **upper** stress. L6
   [`flat_connection_divergence_limit`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4522-L4533)
   assumes all connection entries vanish at the point. These are different
   premises for reading a history.

## What the evolution passages support

**Momentum.** [PP §5](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L511)
begins shear-free with `α_g=1`, expands weakly, sets `ρ_dyn=P_dyn/c²`,
then uses dynamic-envelope continuity and partitions pressure and shear.
`kinematic_navier_stokes_clebsch_eq46` in
[L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1609-L1627)
and [modular FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L679-L697)
takes four product rules, continuity, flux conservation and both partitions.
It returns material acceleration **weighted** by `ρ_dyn/ρτ`, with ambient
and dynamic gradients, slip stress and wedge divergence. At zero dynamic
weight the statement cannot select acceleration by division. See the
[first-motion reading](FRONT-MOMENTUM.md).

**Waves.** [PP §13.1](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1849-L1874)
retains compression in the symmetric sector. In defect-free weak-load
vacuum, the **printed** pair is `∂t V/c²=t_p div Ω`,
`t_p ∂t Ω=−dV`. Using the [ordered lower entries](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L187-L203)
in the lower cycle instead gives `t_p ∂t Ω=+dV`. The [component check](TENSOR-INDUCTION.md)
finds the opposite momentum sign as well, with the printed divergence
convention. Both pairs yield the second-order wave at `c` for solenoidal slip.
Here `dV` drives a **time derivative**. `transverse_wave_propagation`
in [L6](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4709-L4712)
and [modular WavesForces](../../../repos/asymmetric-tensor/AsymmetricTensor/Applications/WavesForces.lean#L72-L75)
assumes the second-order equality and rescales it. Likewise [PP's vacuum equation](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L818-L843)
enters L6 [`unified_wave_propagation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2146-L2155)
as `h_vacuum`; additivity yields a zero **sum** of sector images.
For a [magnetized background](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1877-L1889)
PP instead contracts background rotation with slip rate, giving orthogonal
induction. At a [polarizing boundary](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1895-L1907)
it is projected slip squared that gives transmitted shear pressure.

**Rotation and surfaces.** In [reply #117 §§1–3](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
Binyamin assigns `h/M` to phase circulation, bounds material motion by
`v_s`, and distinguishes static compliance collapse from oscillatory
`De`. [NG 471–473](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L471-L473)
now gives `λ=Γ cosΘ/(4π), β=Φ` for the unit director, identifies its area
pullback with vorticity, and describes magnetic restoring rotation as
`curl v⊥`. A steady `1/r` swirl can have circulation around the core with
zero exterior curl; symmetric rate there is not the proposed drag law.
This is an explicit connection between the descriptions. The open step is
how the application's transverse velocity and antisymmetric half-gradient
map to the separately normalized PP slip and wedge in a time-dependent wave.

[NG 637–659](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637-L659)
uses displacement, velocity and electric potential on an existing exterior:
bulk equilibrium, solenoidal flow, harmonic potential, prescribed circulation
and charge, no penetration and zero **total** traction. The static deviatoric
term acts on wall displacement. Line 659 supplies what [reply §4](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
left provisional: `∇∥Φ_mot=(v×Ω)∥`, vanishing for alignment or the stated
static axisymmetry. [Desktop Laser1 119–122](../../../repos/asymmetric-tensor/Nuclear%20Geometry/Desktop%20Laser1.tex#L119-L122)
uses reduced currents from a frozen bank and corrected forecasts; those
moments are not a time history of the fields.

## Disposition of the three historical receipts

### [Channels](../../../.tasks/task-shatter-channels.md) → law, opening and contact

- [C1 and C2](../AMT-CHANNELS.md#L166-L245) used a fixed oriented plane,
  `V` and `R` along `dy`, and a particular raised flat current from
  [PP translation symmetry](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L986-L1009).
  The sign comparison depends on slot order, raising and the definition of
  divergence above. The frozen `q` inference adds fixed frame, constant
  parameters and exact solenoidal slip. Keep both as questions about that
  translation, not conclusions about every PP wave. The [connection follow-up](../AMT-CONNECTION.md)
  also chose compatibility conditions: [PP torsion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1795-L1817)
  uses a covariant wedge derivative and a far-core decay limit; L6
  [`clebsch_torsion_tensor`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L4605-L4606)
  defines a scaled partial derivative of the supplied pair's wedge.
- [C3](../AMT-CHANNELS.md#L246-L289) took a background-only approach to
  saturation. [PP stress](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L228-L246)
  and L6 [`hyperelastic_stress`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L972-L978)
  add an invariant-dependent multiple of `U` to `P_c(U−η)`; [modular FieldCalculus](../../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L53-L60)
  adds `χ(UηU−η)`. [PP's one-sided limit](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1313-L1317)
  has divergent spatial entries, collapsing temporal root and halted transport.
  Equating either limiting stress alone to NG total traction, or turning the
  limit into material deletion, adds a transition rule. A moving face's
  power, torque and gap-side data remain open.
- Preserve the [AC-W1 correction and AC-W2 comparison](../AMT-WAVE-CURRENT.md#L1-L29):
  perturbation and total energy tests differed by the background. Our
  [moving-face current](../AMT-CHANNELS.md#L116-L165), [JC-1](../AMT-JOINT-CURRENT.md)
  and reflecting surface choices are not implied by the ledger expansion.

### [State](../../../.tasks/task-shatter-state.md) → reconstruction and replay

[W3](../AMT-STATE.md#L44-L126) held `q,V,Ω,|L|,|R|` fixed with orthogonal
gradient pairs, nonzero `|dλ|` and prepared induction data. The same matrix
gave the same linear stress; our candidate face powers, couple and canonical
current distinguished lifts. [PP's Lorentz current](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1003-L1009)
combines orbital and spin terms. L6 [`noether_lorentz_spin_conservation`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2417-L2433)
assumes zero rotational residual and the divergence balance; it identifies
the `12` stress difference with twice `P_c A₁₂`. That does not select our
face powers. The special profile and transverse-surface uniqueness argument
are ours. Which lifts share director boundary values, periods and transport,
and which differences are observable, remains open. Neither adding every
potential to history nor setting unknown channels to zero follows.

### [Response](../../../.tasks/task-shatter-response.md) → material feedback and heat

[CM 1143–1151](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1143-L1151)
starts with an imposed gravitational or kinematic pressure gradient. Both
moduli scale with the remaining static pressure; with baseline inertia the
two speeds scale by `α_s`. [PP 1843–1846](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1843-L1846)
instead differentiates inverse compliance for restorative force. A reserve,
a stress and a modulus play different roles.

The [SC-1 identification](../SC1-DOMAIN.md) `q=p/P_c=s²` made mechanical
pressure the reserve. The [response freeze and exclusion](../SC1-RESPONSE.md#L1-L39)
compared cold E4's deformation-dependent value, E1's passive reading and
our reciprocal interaction. Its [smooth extension](../SC1-RESPONSE.md#L130-L163)
required independent plane data, unchanged free cone, positive kinetic form
and a local static minimum. Retain that scope; it does not decide constrained
director response. [H1](../AMT-STATE.md#L143-L171) distinguished equal-stress
parcels by retained heat under [our R1 relaxation](../SC1-RELAX.md).
L6 [`cattaneo_maxwell_fourier_crossover`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3740-L3750)
assumes positive compliance and effective `De`, the probe scaling and both
modulus functions. Equality at crossover does not identify R1's heat state.

**Open reading log.** Checked the linked CM, Condensed, PP, CLE, NG and
laser examples, L6 and modular declarations, [reply #117](https://github.com/lilalittle/asymmetric-tensor/issues/117#issuecomment-7656022835)
and the [wave](FRONT-WAVE.md), [slip](FRONT-SLIP.md) and [transport](IMPACT-TRANSPORT.md)
source trails. Search terms included `Clebsch`, `dressing`, `vorticity`,
`torsion`, `Lie derivative`, `Φ_mot`, `thermal`, `Cattaneo` and `spin`.
For reconciliation follow **director pullback / circulation periods** for
the lift, **induction / polarization / static depletion** for the distinction
between instantaneous shear measurement and photon reserve, and **surface
work / exchange current / relaxation** for moving interfaces and retained
energy. These remain translation questions under the [source hold](../../../.tasks/task-source-reset.md).
