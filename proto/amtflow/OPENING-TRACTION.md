# Which stress reaches a newborn AMT face?

2026-12-12 · [Work order](../../.tasks/task-opening-traction.md) · Source audit at upstream `02617fb` (subtree `5edc9cd`). Paper calculation, **UNRATIFIED**. Follows [the opening review](OPENING-REVIEW.md).

**There is a source for zero total traction on an existing cavity. There is no identified map from the preprint's conserved current to that traction at birth.** In the unloaded, field-free limit, *Nuclear Geometry* gives zero at exhausted reserve. The *Asymmetric Tensor Preprint* gives a divergent coordinate momentum flux if its stated linear constitutive law continues to the face. Its nonlinear extension does not repair that limit for a fixed nonzero coefficient. These results test different identifications. Keep [O1](OPENING.md) as a conditional liquid benchmark.

## 1. What must cross the plane

Use x⁰ = ct, a plane x = X(t), s = X′, and the same normal +x on both sides. For a flat conservation law ∂_μ J^{μν} = 0, integration over the moving pillbox gives, without a surface store or impulse,

    [J^{xν} − (s/c) J^{0ν}] = 0.                         (1)

The **first** index is contracted. The normal momentum component is ν = x; ν = 0 checks energy and ν = y,z check shear. In the instantaneous material rest frame s = 0 for a material face. Empty of matter alone does not imply zero field flux. Zero on the liquid side follows only for zero opposite flux and no surface source. The two faces are separate tests.

For comparison, with tensile-positive spatial Cauchy stress σ, matter momentum flux relative to the face is ρv_i(v_x − s) − σ_ix. Convection cancels on a material face; the sign of pressure in the flux is opposite the sign in σ. If a field carries momentum density g_i and flux F_xi, add F_xi − s g_i **once**, not again if already included in the total current. A static field stress alone does not specify that moving-frame pair. The [Cavitation Mechanics convective tensor](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L422) is explicitly only ρ_τ u_i u_j.

## 2. The explicit free-surface source

[Nuclear Geometry, lines 637–654](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637) (NG) specifies ∇·σ_tot = 0, ∇·v = 0, ∇²Φ = 0 and v·n = 0, σ_tot n = 0 on existing surfaces. It uses spatial d³x and dA. Write

    D = ΔP_NG/P_c = −div ξ_τ + |v|²/(2c²),    p_NG = P_c √(1 − D),
    b = ∇Φ,    w = Ω,    M(z) = z⊗z − |z|² I/2,
    σ_tot = −p_NG I + 2μ_s ε_dev + ε_τ M(b) + μ_τ⁻¹ M(w).

Projecting the stated tensor, with t denoting the tangential vector part:

    σ_nn = −p_NG + 2μ_s ε_dev,nn
           + ε_τ(b_n² − |b_t|²)/2 + μ_τ⁻¹(w_n² − |w_t|²)/2,
    (σ n)_t = 2μ_s(ε_dev n)_t + ε_τ b_n b_t + μ_τ⁻¹ w_n w_t.

NG's printed scalar residual follows for b_t = 0 and w_n = 0. A spatially varying motional boundary potential need not be equipotential. Zero net charge alone does not set the local terms to zero. The quadratic field stress here is distinct from Maxwell **rheological** relaxation and from a skew matrix.

With these extra tractions absent, zero requires D = 1; unperturbed D = 0 gives −P_c. If one identifies 1 − D with q ≡ P_static/P_c = α_s², then p_NG = P_c√q, **not** P_c q. Even that identification is extra: NG's displacement and velocity drop differs from the [preprint's gravity, longitudinal and shear budget](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L251). At v = 0, D = 1 would require div ξ_τ = −1, not a small extensional strain. NG supplies neither a compressible transient momentum equation nor a density-to-D law. Sharing a zero is insufficient to share a release integral.

## 3. Which preprint tensor is conserved?

The [preprint (PP), lines 164–184](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L164) uses η = diag(−1,1,1,1) for the velocity projector. With q > 0, in its comoving chart

    Û = S + A,    S = diag(−q,1/q,1/q,1/q),    Aᵀ = −A.

[PP 228–263](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L228) calls T̂ = P_c(Û − η) **both** asymmetric Cauchy stress and deviation from the flat baseline, then introduces a boundary extension below. The [condensed sheet 4139–4144](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L4139) separately gives unhatted T = σ + ρu⊗u for the coarse-grained symmetric defect. The latter does not equate NG σ_tot with T̂ or prescribe an extra convective term to add to T̂.

- [PP 423–458](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L423) states ∇_μ T̂^{μν} = 0, then takes a weak, flat, far-field limit. [Translation current, PP 986–1000](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L986) gives ∂_μ T̂^{μν} = P_c ∂_μ Û^{μν} = 0 for the linear, constant-background expression. The nonlinear term would contribute its own derivative.
- The weak expansion gives T̂^{0i}/c = 2ρ_dyn v_i and T̂^{ji} = P_total δ_ji + 2ρ_dyn v_j v_i − τ^{ji}, with ρ_dyn = ρ_τ |v|²/(2c²). Equation (1) at s = v_x leaves P_total δ_xi − τ^{xi}. The halves in the [acceleration equation, PP 476–502](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L476) come after division and assumed continuity. P_total there is a load (expanded dynamic pressure, then ambient plus dynamic), not the remaining static reserve. Neither ρ_dyn nor that small-velocity series provides O1's finite liquid inertia at exhaustion.
- **Exact linear projection:** [PP 669](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L669) raises with η for the contraction; [PP 1839–1846](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1839) explicitly prints the **upper** spatial pressure P_c(1/q − 1). Indeed with η raising, S^{μν} = η^{μν}/q + (1/q − q)u^μu^ν. For N = (−s/c,1,0,0) with N·u = 0, the u⊗u contribution drops out exactly. Thus

      N_μ T̂^{μν} = P_c[(1/q − 1)N^ν + N_μ A^{μν}].

  In the rest frame the normal flux is P_c(1/q − 1). Skew A has zero double-normal contraction, but can carry energy and tangential flux through A^{x0}, A^{xt}. Its loads can also enter q. The [electromagnetic action, PP 701](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L701) does not identify a separate NG stress to append to this conserved current. Even with fields absent, the normal term diverges as q ↓ 0. This is a constitutive limit, not proof a field-free AMT solution reaches it: in the shear-free flat velocity specialization q = 1 − |v|²/c², setting the load velocity to zero gives q = 1.

**Reference check.** [PP 269–275](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L269) separately defines Σ_vac = −P_c η and uses coordinate area 4πl_p². Unperturbed medium has T̂ = 0 but background normal stress −P_c. That medium is not O1's absent material. A common constant offset cancels from a flat jump; adding a finite background on only one side changes the imposed load and cannot cancel 1/q. No gap-side AMT state or matching rule for Σ_vac was found. In the curved law even ∇η = 0 cannot be presumed for the S connection.

## 4. Does the boundary extension or measure remove the pole?

**Hyperelastic branch.** Test the diagonal field-free matrix at positive q before taking any limit. With η raising, I₂ = q² + 3/q². [PP 235–246](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L235) and [Lean v6.1](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L976) add 2C₁(I₂ − 4)Û, hence an extra normal 2C₁(q² + 3/q² − 4)/q, leading 6C₁/q³. The [modular entry point](../../repos/asymmetric-tensor/AsymmetricTensor.lean#L8) instead imports [FieldCalculus 52–60](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L52), whose correction χ(ÛηÛ − η) gives χ(1/q² − 1). These are inequivalent. Neither fixed nonzero coefficient gives zero traction at exhaustion. A branch that stops short of q = 0 would change the opening criterion.

**Geometry.** The [connection, PP 1779–1786](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L1779) uses inverse S on the subcritical domain. The [mixed gauge observable, PP 2295](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2295) also uses inverse S. Neither instruction overrides PP's explicit upper spatial stress. To test the alternative consistently, take S as measuring rods and clocks in the diagonal chart. From [PP 184](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L184) and the [proper ruler and clock](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1315):

    dτ = √q dt,    dA_proper = dy dz/q,    √|det S| = 1/q,
    n^μ = √q δ_x^μ,    n_μ = δ^x_μ/√q,
    dΣ_μ = n_μ c dτ dA_proper = δ^x_μ c dt dy dz/q.

For the **same lower** linear T̂_xx = H = P_c(1/q − 1), S raising gives mixed qH, upper q²H. Although q²H → 0, the unit-normal reading n^μ T̂_μν n^ν = qH → P_c. The x-coordinate momentum flux per c dt dy dz is q²H/q = qH, also nonzero. The proper normal impulse per coordinate patch and time scales as qH/√q. These are different observables. With PP's η-raised H and an S-directed surface element the coordinate flux would instead be H/q. No vanishing physical traction follows from the upper component alone.

For a torsion-free S connection the smooth equation reads

    ∂_μ(√|S| T̂^{μν}) = −√|S| Γ^ν_{μλ} T̂^{μλ}.

With contortion there are additional connection terms. Even the displayed right side cannot simply be discarded across a singular layer: for example Γˣ_xx = −∂_x q/(2q) in the diagonal chart. A regular pillbox argument needs a common geometry, traces and vanishing integrated source, or a specified surface balance. PP's far-field reduction is not that argument. No S geometry on the empty side is prescribed. In particular one cannot deduce a finite compensating impulse from the divergence alone.

**Lean scope.** [FieldCalculus 241–280](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L241) sums partial derivatives of the supplied entries and requires conservation in `DynamicClebschFields`; the witness is homogeneous. [Lines 389–459](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L389) extract that hypothesis and separately show η raising flips the mixed sign but preserves spatial entries. The raw divergence hypothesis alone need not imply the raised one for time-dependent slip. [Noether 1123](../../repos/asymmetric-tensor/AsymmetricTensor/FieldCalculus.lean#L1123) reuses the hypothesis. [Geometry 804–851](../../repos/asymmetric-tensor/AsymmetricTensor/Applications/Geometry.lean#L804) defines the full divergence and proves reductions under flatness or vanishing gradients and torsion. None supplies a distributional boundary theorem. Lean division at zero is not a one-sided trace.

## 5. Reference stiffness versus a release law

[Cavitation Mechanics 142–156](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142) gives incremental Hooke stress K₀ tr ε I + 2μ₀ ε′ about the reference, K₀ = 2P_c = ρ_τ c², μ₀ = αK₀. Its displayed Navier–Cauchy equation gives longitudinal modulus K₀ + 4μ₀/3 for constrained uniaxial motion, K₀ for bulk response alone. [Maxwell relaxation](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L951) requires a stress history; setting tangential velocity to zero does not unload normal deviatoric strain.

[Lines 1142–1152](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1142) explicitly include **kinematic** as well as gravitational depletion: K_local = qK₀, μ_local = qμ₀, c_local = √q c using **reference** inertia ρ_τ. This is stronger than the balloon example alone. It neither replaces the fixed P_c in T̂ nor defines the transported density. If one additionally sets K_local = ρ dP_static/dρ, then P_static = P_c(ρ/ρ_τ)². If instead dP_static/dρ = c_local² with that fixed reference inertia, then P_static = P_c exp[2(ρ/ρ_τ − 1)]. Neither gives O1's positive-density zero. The logarithmic and linear trials use reference modulus or reference speed throughout. A law for p_NG would require its own derivative.

## Smallest question for Binyamin

> For a planar material face at rest against an empty gap, after shear and fields unload, what **absolute normal momentum flux per unit proper area and proper time** should we match as a function of q = P_static/P_c? In particular, does NG's free-surface pressure replace the preprint's T̂ contribution there?

One scalar law with its reference would settle this necessary check. A zero limit would permit the traction part of O1; it would still leave the density law and the decision to split open.
