# Does the distributed state select a cavity spacing?

2026-12-12 · [Work order](../../.tasks/task-opening-localization.md) · TeX and Lean at upstream `02617fb`, subtree `5edc9cd`. Paper audit, OURS.

**No candidate found here merits a strict fresh-seed experiment.** The
printed fourth-order operator suppresses short scales. A separate potential
can select a **radius given a confining load**. The Maxwell law gives a
**relaxation crossover**. None supplies an evolution that concentrates the
[distributed empty length](OPENING-DISTRIBUTED.md) into new interfaces.
These conclusions concern that transition, not the stability of an existing
particle.

## What needs to grow?

Write perturbations as exp(st + ikx), with physical wavelength 2π/|k|.
For the mass-coordinate equations use exp(st + iqm) instead. In a uniform
rest state x = v m, so q = kv. Linearizing v_t = u_m, u_t = −P_m gives

    s² = P′(v) q² .

The liquid has P′ < 0. Strictly inside the proposed plateau v > b, both
roots vanish. In fact for a coasting patch, including affine expansion,
δu is constant on each label and δh(t) = δh(0) + iq t δu(0) while the
patch stays released. This is algebraic sensitivity to velocity gradients,
not a fastest wavelength. At v = b there is no two-sided linearization.
The finite released band and its edges are not a homogeneous steady state.

A claim of intrinsic linear selection needs a growing mode in the relevant
variable and a finite preferred k independent of box, seed spectrum and
mesh. A nonlinear nucleation rule could work without such a mode, but must
say when, where and at what energy cost empty length concentrates. A radius,
threshold or high-frequency cutoff alone answers neither question.

## 1. Biharmonic sign: no competing Fourier terms

[Cavitation Mechanics (CM), 236–251](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L236)
prints L = Δ − r_n²Δ² on Φ. With its ordinary spatial Laplacian:

    Δ → −k²,     Δ² → k⁴,     L → −k²(1 + r_n² k²).
    −∫ Φ LΦ dx = ∫ (|∇Φ|² + r_n² |ΔΦ|²) dx .

The identity assumes real Φ, constant radius and vanishing boundary terms.
At |k| = 1/r_n the two contributions **add**, giving −2/r_n², not zero.
The unsigned ratio is useful for estimating a crossover. Relative to
Poisson inversion the static source response is multiplied by
1/(1+r_n²k²), as also used for an existing tube in
[Nuclear Geometry, 578](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L578).
There is no time derivative here. A growth curve proportional to
`+k² − r_n²k⁴` changes a relative sign, invents dynamics and needs a
coefficient with units of area/time. It is not an instability of L.

Three independent checks on the proposed lock:

1. Both terms have units Φ/length². This fixes a **dimension**, not
   r_n = r_c α⁻ⁿ or n. [CM 399–401](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L399)
   uses m_particle c r_c = ℏ; the α powers cancel for every n.
   [CM 1135–40](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1135)
   illustrates the ladder using an electron. The empty length per mass
   specifies neither a particle mass nor a circulation branch. Setting the
   displaced volume equal to the spherical hole to solve for mass would
   impose an extra equality on the [two distinct volumes in CM 337–350](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L337).
2. Even accepting the separate scalar potential −a/R² + b/R⁴ with a,b > 0,
   its minimum satisfies R² = 2b/a. At R² = b/a the potential **crosses
   zero** with nonzero slope. CM 242's b/a = r_n² does not put the minimum
   at r_n. Substituting reciprocal radius for a spatial derivative is not
   a variation with respect to the field.
3. [CM 252–275](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L252)
   does give ℏcαⁿ/(4πR⁴) by differentiating a **closed wave's** energy
   with respect to spherical volume. Units are pressure. The R⁻² force
   and R⁻⁴ pressure are the same load divided by area, not opposing
   terms. The n = 0 bag pressure there already contains m_particle⁴.
   The fixed-mass balloon radius r_c,0/α_s diverges at exhausted ambient
   reserve; it cannot set a finite birth scale there.

## 2. Curvature potential: a genuine conditional scale

[CM 361–389](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L361)
separately gives, for K = 1/R between 0 and 1/l_p,

    V = ℏc (K² − K₀²)²/(16π),    K₀⁴ = 8π² P_ext/(ℏc).

The square expands correctly. Its quartic-to-quadratic magnitude ratio
of coefficients is 1/(2K₀²), not 1/K₀². ℏc has units J·m, so V is
J/m³. With |φ|² = ℏc K²/(4π), |φ|² is force and |∇φ|² is also pressure.
For independently specified positive P_ext and an interior minimum,
R_eq = (ℏc/(8π²P_ext))^(1/4) does **not** require fitting a mass. It
assumes the spherical pressure balance and the assigned wave action.
The balance fixes a minimum, not the overall energy normalization.

K is a field **amplitude** here, not the Fourier k of perturbations to it.
V″(0) = −ℏc K₀²/(4π) is negative for positive load; V″(K₀) is positive.
At P_ext = 0 the quadratic drive disappears. Equating the confining load
to local plateau pressure would give only K₀ = 0. Using a nonzero remote
load instead requires a rule transmitting it to each nascent object.
Neither identification follows from complementarity.

CM 366 prints a spatial Lagrangian `|∇φ|² − V`, with no time term.
It is not a positive gradient **energy** plus V as written. Even the
positive-cost interpretation would give quadratic energy proportional to
`(k² − μ²)|δφ_k|²` about φ = 0, lowest at k = 0. The local quartic is
fourth order in amplitude, not a k⁴ penalty. No equation identifies φ with
conserved empty volume, supplies a time law for it, or converts its phase
into a material gap. No temporal growth rate follows from this potential.

## 3. Strain-gradient dynamics in the preprint

[Asymmetric Tensor Preprint (PP), 757–814](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L757)
does contain a spacetime action. For its single diagonal component with
fixed r_c and zero source perturbation, variation of line 796 gives

    □(1 − r_c²□) δS = 0,    □ → −s²/c² − k²,
    s² = −c²k²   or   s² = −c²(k² + 1/r_c²).

These free roots are oscillatory for nonzero k; this is not a proof of
positive energy or stability of coupled matter. In particular □² includes
time derivatives. Replacing it by Δ² while retaining time in □ changes the
equation. [PP 825–829](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L825)
instead writes a sourced second-order wave relation. Neither supplies a
linearized matter source for h. The Poisson reduction is static, shear-free
and weak-field; PP 814 uses the Schwarzschild radius of a given mass.
Exhaustion is outside that reduction (see the [traction audit](OPENING-TRACTION.md)).

In the [modular Lean entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8),
[MatrixAlgebra 421–477](../../repos/asymmetric-tensor/AsymmetricTensor/MatrixAlgebra.lean#L421)
checks units and transfers the source equation **assuming** `h_variation`
and operator identities on real values. [v6.1, 2083–2139](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L2083)
has the same limitation. These are not proofs of a spectrum, a new
boundary condition or a gradient energy for empty length.

## 4. Maxwell time: damping, not growth

[CM 826–831](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L826)
and [948–962](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L948)
give t_r = η/μ_s = αℏ/(m_e c²) = r_e/c. The time has correct units but
uses an electron scale. Taking that as an independent material input still
does not select a growing mode. For an unloaded uniform medium, combine
the stated linear shear law with transverse momentum balance:

    ρ_τ u_t = σ_x,     σ_t + σ/t_r = μ_s u_x,
    s = −1/(2t_r) ± √(1/(4t_r²) − v_s² k²),    v_s² = μ_s/ρ_τ.

For positive coefficients Re s ≤ 0. Multiplying the equations by u and
σ/μ_s gives energy density ρ_τ u²/2 + σ²/(2μ_s), flux −uσ and loss
σ²/(μ_s t_r). The transition to damped oscillations at |k| = 1/(2v_s t_r)
has wavelength **4πv_s t_r**, not a fragmentation spacing. This shear
calculation is not a normal-mode law for the exhausted mixture.

CM 956–961 sets Ω_crit = c/r_e and K_crit = 1/r_e. Thus if Ω = v_n K,
De = (v_n/c) K r_e; cancellation to K r_e works only for v_n = c.
With that carrier specified, De = 1 marks equal storage and loss, not a
change of growth sign. [CM 886–902](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L886)
already assigns three lobes before obtaining r_e/3 and invoking pinch-off.
[Lean's geometric Deborah identity](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L610)
is a different strain ratio using t_p and vorticity, not this relaxation
equation or a justification for substituting Planck time.

## 5. Surface cost and other apparent triggers

- [Lean Model 114–119](../../repos/asymmetric-tensor/AsymmetricTensor/Model.lean#L114)
  defines the dimension of surface tension (J/m² = N/m), not its value.
  [PP 1688–90](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1688)
  calls galactic plane stress surface tension; setting σ_zz = 0 does not
  integrate pressure through a thickness. [Nuclear Geometry 646–654](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L646)
  balances stresses on an existing surface without a separate curvature
  traction. No interfacial work law for creating two faces follows.
- The [condensed sheet 3808–3819](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3808)
  specifies a shear cross-section and yield energy proportional to 1/√A,
  not an additive cost proportional to new area. Its derivative with
  respect to that A is negative. A positive area cost alone would penalize
  extra planar cuts, not choose their separation or fund the first one.
- [CM 631–636](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L631)
  presupposes a stream tube. For constant flow its unforced path operator
  has `(s+iku_mat)² = 0`, a convected double root. [CM 1044–50](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1044)
  gives a divergent Reynolds ratio as viscosity vanishes, not a growth
  spectrum. The Lean “sausage instability” in [FutureTargets 729–735](../../repos/asymmetric-tensor/AsymmetricTensor/FutureTargets.lean#L729)
  and [v6.1, 6150–6156](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L6150)
  rearranges a pressure budget with zero dynamic load (different shear
  weights). Neither statement contains space or time.

**Decision: no fresh seeds.** The most useful missing statement is an
evolution or nucleation law valid at exhaustion that couples an identified
field to empty length and normal momentum, with its energy source and
coefficients specified before a particle, tube or hole exists. Without it,
a seeded spacing could measure the initial spectrum, imposed geometry or
discretization. The strict stop remains in force.
