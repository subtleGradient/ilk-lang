# What could arrest collapse? Signed support before any survivor is seen

2026-12-12 · [Work order](../../.tasks/task-shatter-support.md) · **OURS, UNRATIFIED.** Paper derivation plus quadrature, root and small-ODE checks: [script](shatter/collapse_support.py), [receipt](shatter/receipts/collapse-support.json) (tosh, 18 s, every number at two tolerances). Inputs: the [pressure budget](OPENING-SUPPORT.md), the [virial audit](REVIEW-REALITY.md), the [collapse control](COLLAPSE-LOCK.md), the [wall balance](SHATTER-CLOSURE.md), the [face traction](OPENING-TRACTION.md), and [Cavitation Mechanics](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L189) (CM) and [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L637) (NG) at `02617fb`. Units ρ₀ = c = 1, P_c = ½, G = μ_s = αK. No target radius, no wave action, no ħ.

**Blind.** For this note I read only the five notes above, CM and the task graph. I did not open MEET results, ENSEMBLE3, RECORD3, SRVOID-MODES or any other forward receipt or confirmation outcome. REVIEW-REALITY quotes a few earlier G35, SRVOID and SPALL numbers; no prediction below uses them. **§8 is frozen by the commit that adds this file.** A later change goes in a dated amendment under §8 and may not move a pass mark after a look.

## Result

- **Every static hold is an anisotropy integral.** Exact radial momentum balance holds about *any* point inside an empty cavity of *any* shape. It forces the shell-averaged anisotropy of the total momentum flux to integrate to the far load. Isotropic pressure and heat drop out identically. The identity was checked to 10⁻¹⁴ on an off-centre hole with surface tension and on an off-axis hollow tube.
- **The speed limit removes support; it does not supply it.** With ordinary inertia and |u| ≤ v_s, all motion together carries at most 2α ln(B/r_in) of the load: 3.4 % at B = 10 r_in. Stopping a collapsing swirl with conserved circulation needs wall swirl c, which is 11.7 v_s. Read as momentum balance, CM's compliance law needs either inertia ×1/α = 137, or a hoop-compressive stress difference 136 times the source's shear capacity.
- **The shear lock has the wrong sign or the wrong frequency.**
  - *Sign.* Steady swirl shear gives support −N₁ (2D) or −N₁ + N₂ (3D), which is ≤ 0 in every Gordon–Schowalter Maxwell fluid and in neo-Hookean and Mooney–Rivlin solids. It is an inward load that grows with De².
  - *Frequency.* A held cavity is a zero-frequency load. Maxwell storage vanishes at zero frequency, whatever the De of the wall's oscillation.
  - *The one positive route*, remembered hoop compression, has three costs. It needs R/a = 0.297 (3D) or 0.087 (2D). The wall then carries stress differences 128–133 times capacity and is past Biot's surface instability. Under Maxwell memory it creeps inward at d ln R/dt → −0.248/t_r.
- **Shape and ring-down.**
  - A cavity supported by a radial field with an equipotential wall is quadrupole-unstable for every surface tension γ ≥ 0 when P_c > 0.
  - Negative surface tension is unstable at every l ≥ 2.
  - Wall-localized supports ring down with ζ = (c/c_s)√(k/8) in 3D: 0.35–0.71 for k = 1–4, and more strongly in 2D. A long-lived breathing mode is not expected.

**No mechanism is shown to arrest collapse.** §8 freezes the measurable signatures that would tell the mechanisms apart in a forward or replayed state.

## 1. Exact balances across a moving wall

**Notation.**
- Π is the total compressive-positive momentum flux and g the conserved momentum density, with ∂_t g + ∇·Π = 0 off the wall. Π includes convection (canonical: pᵢ⊗vᵢ in a particle code), −σ for tensile-positive Cauchy stress σ, and fields. Missing channels are unknown, not zero ([rules](AGENTS.md)).
- The wall Σ moves with normal speed s. n points from the cavity into the medium, and κ is the sum of principal curvatures, positive for a convex cavity.

**Wall jump.** A pillbox across Σ gives

    (Π·n − s g)|medium − (Π·n − s g)|cavity = −f κ n − m_s (ds/dt) n.                          (1)

Here f is the surface stress (the surface energy γ for a fluid; for a solid f ≠ γ in general, Shuttleworth) and m_s is any skin mass per area. On a material wall (s = u_n) the matter part reduces to −σ·n. If the "cavity" holds mass or field, its own Π and g enter (1). The 2D cut-off void was mostly pressure-free medium ([SHATTER-CLOSURE §4](SHATTER-CLOSURE.md#4-telling-de-triggered-opening-from-pressure-clipping)); such a region must be measured, not assumed empty.

**Radial impulse identity, any shape.** Pick a centre O inside the cavity. Let ⟨·⟩ be the mean over the sphere |x − O| = r, with Π and g extended by zero into an empty cavity, and let J(B) = ∫₀^B ⟨g_r⟩ dr. Project the conservation law on e_r, use ∂_j(e_r)_i = (δ_ij − e_i e_j)/r, and integrate in r. Then

    dJ/dt = S(B) − ⟨Π_rr⟩(B) − Σ_f,        S(B) = ∫₀^B ⟨tr_t Π − (d−1) Π_rr⟩ dr/r,                (2)
    Σ_f = (1/ω_d) ∮ over the wall inside the ball of f κ (n·e_r) r^(1−d) dA      (= f(d−1)/R for a centred sphere).

tr_t is the trace over the d−1 tangential directions and ω_d the total solid angle. (2) is exact for any shape, any connectivity and any interior O. The jump (1) is what makes the zero extension exact. A skin adds its m_s term to Σ_f. In 2D, (2) is [REVIEW-REALITY's shell balance](REVIEW-REALITY.md#one-cheap-decision-measure-signed-support-across-the-whole-sheath). For a collapsing incompressible sphere, J = ρRṘ and S = −ρṘ²/2, so (2) is Rayleigh's equation.

**Virial, any shape.** Dot the conservation law with x − O and integrate over the medium inside a sphere S_B that lies wholly in medium. The Minkowski identity ∮ κ (x·n) dA = (d−1)A then gives

    d/dt ∫(x−O)·g dV = ∫ tr(Π − P∞I) dV − d P∞ V_cav − (d−1) f A − M_B,
    M_B = ∮_{S_B} (x−O)·(Π − P∞I)·n dA.                                                          (3)

**Exergy.** For a barotropic bath with reference pressure P∞ and enthalpy h∞, let ψ = ρe(ρ) − ρ∞e∞ − h∞(ρ − ρ∞). ψ ≥ 0 because ρe is convex with slope h. Energy and mass conservation together with (1) give

    dH/dt = −F_rad(B) − D,
    H = ∫ (½ρ|u|² + ψ + W_el + u_field) dV + γA + P∞ V_cav,                                     (4)
    F_rad(B) = ∮_{S_B} [(½ρ|u|² + ρe + p − h∞ρ) u − σ′·u + field flux]·n dA,

where D ≥ 0 is heat (for the renewal model of COLLAPSE-LOCK, D = W/τ). At the wall, the bath term is ∮ (p_wall − P∞) u_n dA = −d(γA)/dt − P∞ dV_cav/dt. Referencing to P∞ makes F_rad vanish in a quiet bath, so only energy actually radiated (or arriving) through B is counted.

**Checks** (receipt section A):
- **Off-centre hole, 2D.** A Lamé field with surface tension, valid for any 2D material, with O displaced by 0.4a and 0.8a, at B = 1.5–10a, including shells that cut the hole. The residuals of (2) and (3) are ≤ 2.2×10⁻¹⁵.
- **Hollow tube, 3D.** Off-axis spherical shells through a straight hollow irrotational tube with wall swirl c. The residual of (2) is ≤ 1.2×10⁻¹⁴.
- **Centred tube.** S(∞) = ρu_w² ∫₁^∞ arccosh(x)/x³ dx = ρu_w²/2 = P_c, so the cylindrical balance and the spherical identity agree.

## 2. Sign and capacity of every channel

The density in (2) is bounded by the principal spread Δ_Π = Π_max − Π_min: |tr_tΠ − (d−1)Π_rr| ≤ (d−1)Δ_Π. Hence, for any shape,

    S(B) ≤ (d−1) · sup Δ_Π · ln(B/r_in),      r_in = distance from O to the nearest wall point.     (5)

Choose O at the centre of the largest inscribed ball.

| Channel | Density in (2) | Trace in (3) | Capacity |
|---|---|---|---|
| Pressure, isotropic heat, isotropic fluctuations | **0** exactly | d(p − P∞) | none: cannot hold any empty cavity |
| Tangential motion, coherent or fluctuating | +g_t·u_t | + | Γρ₀v_max² if g = Γρ₀u |
| Radial streaming, outgoing longitudinal waves | −(d−1) g_r u_r | + | costs support |
| Deviatoric stress σ′ | d σ′_rr = Σ_t(σ_rr − σ_tt) | **0** | (d−1)·2τ_y, with τ_y = k_Y αP_c: k_Y = 1 if Π_shear is the capacity, 2 if μ_s is |
| Field of NG's Maxwell form σ_f = ε(b⊗b − ½\|b\|²I) | ε[(d−1)b_r² − \|b_t\|²] | (d−2)·½ε\|b\|² | radial fields support, tangential fields pinch |
| Surface stress f | −fκ, through Σ_f | −(d−1)fA | f > 0 costs; f < 0 supports |
| Skin mass m_s | −m_s ds/dt | through g | transient only |

Consequences, for any medium law:
- **A static empty cavity needs anisotropy.** About *every* interior point, the anisotropy integral must equal the far load.
- **Deviatoric stress has zero trace.** Its support must appear in the outer moment: M_B tends to a nonzero constant and the load is carried to infinity. A permanent solid can do this, as rock holds a tunnel. In a medium that relaxes, it is not self-binding.
- **2D fields and the 2D 1/r vortex keep M_B ≠ 0.** The field trace is zero in d = 2 and the vortex energy diverges logarithmically. A 2D hold is never localized in the sense of (3), so use (2) there.
- **A localized 3D hold needs moving or field energy.** With M_B → 0 and pressure only depleting, (3) needs ∫(ρ|u|² + u_field) dV ≥ 3P∞V_cav + 2fA. At |u| ≤ v_s and Γ = 1, that is a moving sheath of at least 205.6 V_cav.

## 3. Four regimes from three balances

| | Impulse (2) | Virial (3) | Energy (4) | Dipole, l = 1 |
|---|---|---|---|---|
| **Equilibrium** | dJ/dt = 0 and S(B) = ⟨Π_rr⟩(B) + Σ_f on a plateau of B | left side 0 | dH/dt = 0, F_rad = 0 | total momentum 0 |
| **Translation** | holds in the comoving frame; the lab frame sees a dipole in ⟨g_r⟩ | left side = U·P, constant | H constant in the comoving frame | P constant, no net force through S_B |
| **Oscillation** | J periodic, mean dJ/dt = 0, mean S = mean load | mean 0 | H decays at mean F_rad + D, at the rate ζ of §4 | 0 |
| **Transient reversal** | J changes sign once; S exceeds the load late in the collapse | — | H falls by a large fraction in one turn | 0 |

- **Rest-to-rest turn.** Integrate (2) between two instants with J = 0 (any incompressible near field at rest has J = 0). Then ∫(S − ⟨Π_rr⟩ − Σ_f) dt = 0. Support that merely reaches the load at the turn is too late; it must overshoot. This generalizes COLLAPSE-LOCK's "equality is too late" to any geometry and channel. Between rest states, (4) gives ΔW_store + γΔA = P∞(V₀ − V₁) − E_rad − E_heat.
- **Translation adds no support.** A Galilean boost leaves the shell-averaged far flux ρU⊗U isotropic. A law that reads absolute speed, such as Base B's α_s ([SHATTER-CLOSURE §2](SHATTER-CLOSURE.md#2-what-the-code-does-axiom-by-axiom)), would change its support under a boost, and that change is measurable.
- **Inertia imitates a hold only briefly.** Since |J| ≤ Γρ₀v_max(B − r_in), without a resolved plateau the load exhausts J within T ≤ 2Γρ₀v_max(B − r_in)/(⟨Π_rr⟩ − S_max). With v_max = v_s and Γ = 1 that is 3.2 r_in/c at B = 10 r_in and 36 r_in/c at B = 100 r_in.

## 4. Mechanisms

For each mechanism below: a dimensionless measured signature, a test for whether it is resolved (§8, U-rules), what would invalidate it, and the response to an l = 0 displacement δR < 0 or δR > 0 (perturbation map in §8). k ≡ −d ln S/d ln R at the hold, instantaneous and at fixed conserved quantities. The [displacement table](#displacement-responses) summarizes.

**M0. Inertia only (Rayleigh null).**
- *Signature:* S/⟨Π_rr⟩ ≤ 0 (radial streaming only), and dJ/dt ≈ −⟨Π_rr⟩.
- *Displacement:* no equilibrium exists. Inward continues inward; outward decelerates and recollapses without rebound.
- *Invalidated by* any resolved positive channel.

**M1. Tangential motion with ordinary inertia, including coherent swirl.**
- *Signature:* f_conv = ∫⟨g_t·u_t⟩ dr/r ÷ ⟨Π_rr⟩(B), with the inertia ratio Γ_meas = ⟨g_t·u_t⟩/⟨ρ₀|u_t|²⟩.
- *Bound:* f_conv ≤ 2Γ(v_max/c)² ln(B/r_in). That is 1.46 %, 3.36 % and 6.72 % at B/r_in = e, 10 and 100 for v_max = v_s, and 2, 4.6 and 9.2 for v_max = c.
- *With conserved circulation and no cap:* k = 2 (2D, incompressible: S = ρΓ²/(8π²R²)), restoring for both signs. Arrest needs u_w = c incompressible, 1.139c for the K law (SHATTER-CLOSURE).
- *Once the wall swirl reaches a cap v_s:* the swirl part saturates, so it gives k = 0 and does not restore δR < 0. Circulation cannot be conserved below R = Γ/(2πv_s). The angular momentum must leave through shear stress σ_rθ, which spins up the exterior and adds no support.
- *Shape:* the circular hollow vortex has real Kelvin frequencies (Kelvin 1880), so its shape modes are neutral. A ring obeys the bound with r_in = core radius; (2) was checked on a straight tube.
- *Invalidated by:* Γ ≠ 1, a cap on a different velocity channel (the [OPENING-SUPPORT caveat](OPENING-SUPPORT.md#a-size-independent-pressure-budget)), or stresses or fields doing the work.

**M2. A speed limit enforced by diverging inertia** (g = Γ(u)ρ₀u).
- *Required inertia:* Γ ≥ c²/(2v_lim² ln(B/r_in)). For v_lim = v_s that is 68.5, 29.8 and 14.9 at B/r_in = e, 10 and 100.
- *Radially* the same law does not turn a collapse: COLLAPSE-LOCK's speed-only control reaches 0.001 R₀ without turning.
- *Tangentially,* with angular momentum per rest inertia conserved, S ∝ 1/R, so k = 1. That restores for both signs only if Γ really diverges and angular momentum is conserved.
- *Signature:* Γ_meas ≫ 1 near the wall, with canonical momentum per velocity measured independently of the stress.
- *Invalidated by:* a cap enforced by clipping. That carries no momentum and gives no support ([no-fudge](AGENTS.md)).

**M3. Remembered hoop compression** (elastic memory, the "shear lock").
- *Signature:* f_dev = ∫d⟨σ′_rr⟩ dr/r ÷ ⟨Π_rr⟩, and an outer-moment fraction f_M = −M_B/(dP∞V_cav) that stays nonzero.
- *Static hold* (receipt B): incompressible neo-Hookean with G = αK, relaxed at radius a.

  | | a/R | R/a | wall stretch, radial / hoop | wall principal difference | k | f_M |
  |---|---|---|---|---|---|---|
  | **3D** | 3.3673 | 0.2970 | 11.34 / 0.297 | 1.875 P_c: 128× capacity (64× if k_Y = 2) | 3.851 | 0.7235 |
  | **2D** | 11.539 | 0.0867 | 11.54 / 0.087 | 1.943 P_c: 133× (67×) | 1.958 | → 1.93 |

  f_M matches its closed form 2(d−1)G(λᵈ − 1)/(dP_c).
- *Maxwell memory* (COLLAPSE-LOCK's finite-strain renewal at constant load, receipt C): there is no plateau.
  - Quasi-static creep starts at d ln R/dt = −0.2597/t_r and tends to −0.24817/t_r, the root u of 1/(1+4u) + 4/(1+u) = 5 + 2P_c/G.
  - ln R falls by 2.50 in 10 t_r.
  - The rate tends to −1/(4t_r) as G/P_c → 0. The instantaneous stiffness rises from 3.85 to 4.03.
- *Displacement:* restoring at once for both signs (k ≈ 3.9). With memory, creep resumes inward, so beyond t_r both signs end inward.
- *Shape:* the wall hoop stretch, 0.297 (3D) and 0.087 (2D), is far below 0.544, the plane-strain surface-instability stretch of a neo-Hookean half-space (Biot 1963). The equibiaxial threshold was not computed. Prediction: short-wavelength creasing of the wall before any smooth hold.
- *Invalidated by:* a stiffer or strain-hardening law, compressibility, yield, or a permanent solid with no relaxation.

**M3′. Circumferential shear in a swirling sheath** (the Weissenberg sign).
- *Why it is inward:* steady circular flow is viscometric. Its support density is σ_rr − σ_θθ = −N₁ in 2D and −N₁ + N₂ on a 3D equator.
  - For the Gordon–Schowalter Maxwell family with slip a ∈ [−1, 1], N₁ = 2G·Wi²/(1 + (1−a²)Wi²) ≥ 0 and N₂ = −(1−a)N₁/2, so the support −N₁(3−a)/2 is ≤ 0.
  - In solids, the universal relation N₁ = k σ_xy > 0 gives −μk² (neo-Hookean) and −(2C₁ + 4C₂)k² in 3D (Mooney–Rivlin).
  - Receipt E matches every closed form at a = ±1, ±½, 0 and Wi or k = 0.3, 1, 3.
- *Signature:* f_shear, the deviatoric support in steady-swirl regions without radial strain memory. Predicted ≤ 0, growing like De².
- *Displacement:* δR < 0 raises the shear rate u/R and the inward load, so it destabilizes. δR > 0 relieves it.
- *Invalidated by:* a material with N₁ < 0 or N₂ > N₁. Such a material would be anomalous, and it is exactly what the compliance reading needs (§5).

**M3″. Rectified breathing memory.**
- *Mean support:* oscillatory radial strain about zero mean gives, at second order, a mean support density 3aG·De²ε₀²/(1+De²). It was verified to within 4×10⁻⁴ relative at ε₀ = 0.02, an O(ε₀²) remainder.
- *Sign:* equal to sign(a): positive for upper-convected, zero for corotational, negative for lower-convected.
- *Shell integral:* S_rect/P_c = aα ε_rr(R)²·De²/(1+De²) ≤ 4α(δR/R)². That is under 3 % for any breathing with δR < R; full support needs δR/R ≥ 1/(2√α) = 5.85.

**M4. A radial field with conserved flux.**
- *Signature:* f_field = ∫ε⟨(d−1)b_r² − |b_t|²⟩ dr/r ÷ ⟨Π_rr⟩.
  - In 3D, (3) also needs field energy ≥ 3P∞V_cav if pressure only depletes ([REVIEW-REALITY](REVIEW-REALITY.md#a-stationary-obstruction-independent-of-shape)).
  - In 2D the field trace is zero, so M_B ≠ 0.
- *Displacement:* k = 4 in 3D (S ∝ R⁻⁴, the scaling of CM's curvature pressure) and k = 2 in 2D, restoring for both signs.
- *Shape, equipotential wall:* at fixed volume the quadrupole energy is (R²/2)|a₂|²[4γ − Q²/(16π²R³)] = −(4π/5)P_c R³ε² < 0 for every γ ≥ 0. The stabilization from surface tension cancels exactly against the extra charge needed to carry its load.
  - Spheroids (receipt G): ΔE < 0 both prolate and oblate. The ratio to the prediction is 0.990–1.010 at |q−1| = 0.01 for γ/(P_cR) = 0, ½ and 2.
  - More generally, the ball has the least capacity at fixed volume (Pólya–Szegő). Any support that falls as capacity grows therefore has the sphere as a saddle.
- *Prediction:* l = 2 grows for both signs of deformation.
- *Invalidated by:* frozen (non-equipotential) surface charge, another field law, or field inside the cavity.

**M5. Negative surface stress.**
- *Displacement:* f < 0 gives S = |f|(d−1)/R, so k = 1, radially restoring.
- *Shape:* the ball has the least area at fixed volume, so −|γ|A is largest there and every l ≥ 2 grows. The Rayleigh bracket (l−1)(l+2)γ is negative.

**M6. Trapped tangential waves.**
- *Sign:* only tangentially polarized trapped energy supports. Outgoing longitudinal radiation costs −(d−1)ρu_r² and also loads B. The support decays with the trap's leak time.
- *Test, not assumption:* if a trapped mode carries the load, its E/ω is an adiabatic invariant under slow change.
- *Shape:* a mode whose frequency rises as the cavity shrinks and is least for the ball at fixed volume would be shape-stable. An interior Dirichlet mode is one (Faber–Krahn), but an empty cavity has no interior carrier. Wall-guided modes need their own analysis.

**M7. Overpressure, compression and the "incompressible lock".**
- *Not a mechanism:* isotropic stress cancels in (2).
- *CM's lock (iii)* ([l.266](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L266)), K_eff → ∞, transmits P_c to the wall unchanged. Its one effect is to remove the radiation that damps breathing (ζ ∝ c/c_s → 0).
- An overpressured sheath counts only through the anisotropy that confines it.

### Breathing ring-down of a wall-localized support

Take linear acoustics outside the wall, with long-wave speed c_s and wall stiffness K′ = kP_c. Matching an outgoing monopole gives z h₀(z) = κ h₁(z) in 3D and z H₀(z) = κ H₁(z) in 2D, with z = ωR/c_s and κ = (k/2)(c/c_s)². In 3D this is exactly z² + iκz − κ = 0, a damped oscillator with ζ = √κ/2 = (c/c_s)√(k/8). Receipt F, at c_s = c:

| k | 3D ζ | 3D amplitude ratio per period | 2D ζ_eff | 2D amplitude ratio per period |
|---|---|---|---|---|
| 1 | 0.354 | 0.093 | 0.648 | 0.005 |
| 2 | 0.500 | 0.027 | 0.789 | 3×10⁻⁴ |
| 3.85 (M3) | 0.694 | 0.002 | 0.940 | < 10⁻⁶ |
| 4 | 0.707 | 0.002 | 0.948 | < 10⁻⁶ |

At c_s = 1.19c, ζ is 1.19 times smaller in 3D and 0.59–0.87 in 2D. Distributed sheaths and elastic exteriors are not wall-localized, so for them these values are estimates. An incompressible exterior does not radiate.

## 5. The speed-limit hypothesis

The claim: a material speed ceiling u = v_s at the wall ([CM l.201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L201), [l.264](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L264)) opens or holds a cavity.

1. **It caps the channel it relies on.** At fixed inertia, a ceiling on u caps convection at 2α ln(B/r_in) (M1). With nothing else, P_c needs B/r_in ≥ e^68.5.
2. **It forbids the one classical arrest of a collapsing swirl.** Conserved circulation stops the collapse only at u_w = c.
3. **CM's compliance law is not radial balance.** The [compliance](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L189) P_static = P_c − ρ_τu²/(2α) depletes 1/α times more than ordinary steady balance of an irrotational vortex, ρ_τu²/2. Matching it needs one of:
   - (a) momentum g_θ = ρu/α, that is Γ = 137;
   - (b) an added hoop-compressive stress difference (1/α − 1)ρu², which at the wall is 1.985 P_c, 136 times capacity (68× at k_Y = 2), and of the sign opposite to Poynting and Weissenberg (M3′);
   - (c) P_static not being the normal stress the wall feels. Then the wall still sees the ordinary flux and §1 applies unchanged.

   *Measure* A_θ ≡ ⟨tr_tΠ − (d−1)Π_rr⟩/⟨ρ₀|u_t|²⟩ in the shells r_in–1.5 r_in. It is about 1/α under (a) or (b) and about 1 otherwise. Under (a), Γ_meas ≈ 1/α; under (b), the deviator carries the excess with N₁ < 0.

   *Prediction:* in any code that depletes pressure by the compliance law while keeping inertia ρ_τ, the wall sees a radial imbalance ∂_r p/(ρu_θ²/r) ≈ 1/α, and the sheath accelerates inward.
4. **A radial ceiling through diverging inertia does not turn a collapse** (COLLAPSE-LOCK speed-only control).

**Verdict:** only one form of the speed limit supplies support: diverging tangential inertia (M2), with Γ ≥ 15–69 for B ≤ 100 r_in. Measure Γ before invoking it.

## 6. The shear-lock hypothesis

The claim: past De = t_r c/R > 1 the medium responds as a Hookean solid (G′ ≈ μ_s), so the wall cannot flow inward ([CM l.636](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L636), [l.820–831](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L820)).

1. **Frequency.** A held cavity is a constant load. Maxwell storage [G′ = μ_s De²/(1+De²)](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L962) tends to 0 as ω → 0, whatever the De of an oscillation. The linear mean response to an oscillation about zero strain is zero.
2. **Sign.** Steady swirl shear gives inward support (M3′). Breathing rectification takes its sign from the objective rate, sign(a), and stays below 4α(δR/R)² (M3″).
3. **Magnitude.** Positive elastic support needs remembered hoop compression to R/a = 0.297 in 3D, at stress differences 128 times capacity (M3). At the source's capacity, the deviatoric channel needs ln(B/r_in) ≥ 17–69 (§2, (5)).
4. **Time.** With memory the hold creeps inward at about 0.25/t_r (M3). COLLAPSE-LOCK's turns occur at P_el/P_c = 3×10⁴–5×10⁵.
5. **The ratchet.** CM's ["compression blocked / expansion sheds"](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L574) assumes an action ħ. Without an action it exerts no force. §8 P9 tests the adiabatic invariant if a carrier mode is found.

**Verdict:** at zero frequency the lock contributes nothing. Under steady swirl it adds inward load. Remembered compression supports only at stresses far beyond capacity, and only for a few t_r.

## 7. Nonspherical geometry: what survives

| Result | Sphere or circle | Any shape |
|---|---|---|
| Impulse identity (2) | exact | exact about any interior O (zero extension plus Σ_f) |
| Virial (3), exergy (4) | exact | exact, including tori and several cavities |
| Pressure gives no support | yes | yes, about every interior O |
| Bound (5), and M1, M2, M3 capacities | ln(B/R) | ln(B/r_in) about the chosen O; a ring uses its core radius |
| Rayleigh time, COLLAPSE-LOCK model, neo-Hookean hold, creep, ζ | spherical or radial ansatz | not shown; shape modes radiate as multipoles |
| M4, M5 shape stability | — | l = 2 unstable (M4, equipotential); all l ≥ 2 unstable (M5) |
| M3 wall | — | past Biot's surface-instability stretch |

## 8. Frozen predictions and pass marks

These apply to any candidate state, forward or replayed, measured under the [MEET contract](../../.tasks/task-shatter-meet.md). Fractions are of the **measured** outer load ⟨Π_rr⟩(B), never of the EOS P_c. R_eq = (d V_cav/ω_d)^(1/d) is measured, not targeted.

- **Quiet zone.** An outer radius B is usable only if |⟨Π_rr⟩(B) − Π∞|/Π∞ ≤ 0.05 and |∫F_rad dt| over the window is ≤ 0.05 Π∞V_cav, where Π∞ is the plateau measured farther out. Net incoming energy at B over the window means the box is feeding the cavity, which is not self-binding.
- **U1, budget closure.** The window mean of |dJ/dt − S + ⟨Π_rr⟩ + Σ_f| must be ≤ 0.05⟨Π_rr⟩ at two resolutions. Otherwise **budget unresolved**, and no mechanism may be attributed.
- **U2, channel resolution.** A channel fraction is resolved when two resolutions and two quiet outer radii (B and 2B) agree within max(0.02, 0.2|f|). A channel "carries" the load at ≥ 0.5, "contributes" at ≥ 0.1 and is "absent" below 0.05.
- **Window.** T_w ≥ max(20 R_eq/c_s, 3 t_r); drop the t_r term if the medium has no memory.
- **Perturbation.**
  - Radial (l = 0): the incompressible map rᵈ → rᵈ + ((1+ε)ᵈ − 1)R_eqᵈ, carrying circulation, flux and memory with the material, at ε = ±0.02 and ±0.05. The response is the sign of dJ/dt within the first R_eq/c_s. The response is linear if the two amplitudes give k within 20 %.
  - Shape (l = 2): a volume-preserving spheroidal map with q = 1 ± 0.03.

**Predictions.**
- **P1, classification.** Equilibrium only if U1 passes with |mean dJ/dt| ≤ 0.05⟨Π_rr⟩, S has a plateau over [B, 2B], |d ln R_eq/dt|·T_w ≤ 0.05, and both signs of ε restore. Otherwise classify as oscillation, translation or transient by §3. A cavity outliving T (§3) without a resolved plateau is *budget unresolved*, not a survivor.
- **P2, convective cap.** f_conv ≤ 2Γ_meas(v_max/c)² ln(B/r_in) plus the U2 uncertainty. An excess means momentum is not conserved (a fudge) or inertia is misidentified.
- **P3, compliance.** If swirl at |u_t| ≤ v_s carries ≥ 0.5 of the load, then A_θ ≥ 0.5/α. A_θ ≤ 2 refutes the compliance reading for that run.
- **P4, shear sign.** f_shear ≤ 0 within the U2 uncertainty in steady-swirl regions.
- **P5, memory creep** (3D, G = αK, Maxwell). If f_dev carries ≥ 0.5, then d ln R_eq/dt · t_r lies in [−0.5, −0.12] after 1 t_r (model −0.248). |d ln R_eq/dt|·t_r < 0.05 sustained over 3 t_r falsifies the renewal reading.
- **P6, breathing.** ζ_meas lies in [0.5, 2] × ζ_pred(k_meas, c_s,meas), with ζ_pred from the 3D formula or the 2D Hankel root of §4. ζ_meas < 0.5 ζ_pred means the support is not wall-localized or the radiation is blocked; report which.
- **P7, translation.** |k_l=1| ≤ 0.05 k_l=0. A larger l = 1 stiffness means external anchoring: the box, a pinned mesh or a preferred frame.
- **P8, displacement signs.** As in the table below. A sign opposite to the table for the mechanism that U2 says carries the load falsifies that attribution.
- **P9, trapped mode.** If f_wave ≥ 0.1, E/ω changes by ≤ 10 % under a slow 5 % volume change; otherwise it is not an adiabatic trapped mode.
- **P10, outer moment.**
  - **Local** if f_M(2B) ≤ 0.7 f_M(B) or |f_M| < 0.05.
  - **Transmitted** if 0.9 ≤ f_M(2B)/f_M(B) ≤ 1.1 and |f_M| ≥ 0.1.
  - A 3D self-bound candidate must be local. A 2D hold is always transmitted.

### Displacement responses

| Mechanism | δR < 0 | δR > 0 | l = 2 |
|---|---|---|---|
| M0 inertia | inward | inward after deceleration | — |
| M1 swirl, conserved Γ, below any cap | outward (k = 2) | inward | neutral (Kelvin) |
| M1 swirl at the speed cap | not restoring (k_conv = 0) | inward | — |
| M2 diverging inertia | outward (k = 1) | inward | not derived |
| M3 permanent elastic memory | outward (k ≈ 3.9) | inward | wall creases |
| M3 Maxwell memory | outward, then inward creep | inward | wall creases |
| M3′ swirl shear | inward (more load) | outward (relief) | — |
| M4 radial field | outward (k = 4 in 3D, 2 in 2D) | inward | grows, both signs |
| M5 negative surface stress | outward (k = 1) | inward | grows, all l ≥ 2 |
| M7 pressure only | inward | inward | — |

## 9. What this does not show

- **No forward state was examined.** No mechanism is claimed to occur.
- **The balances assume a conserved g.** (2)–(4) need a flat conservation law. The AMT current and the traction at a face are unresolved ([OPENING-TRACTION](OPENING-TRACTION.md)). If the source's T̂ is the conserved current, Π must be built from it and the channel split of §2 redone for its skew part.
- **Model-specific numbers.** ζ assumes linear acoustics outside a wall-localized stiffness. The M3, M4 and creep numbers come from specific laws: neo-Hookean, renewal Maxwell and Coulomb-like. Biot's threshold is for a half-space.
- **Inertia is open.** AMT's material inertia might be ρ_τ, w/c² or ρ_τ/α. The bounds carry Γ explicitly for that reason.

## Reproduction

From the repository root (gold dispatches only):

    tools/ilk-remote --lane amt-support55 --no-merge --fetch proto/amtflow/shatter/receipts/collapse-support.json tosh -- \
      bash -c 'cd proto/amtflow/shatter && OPENBLAS_NUM_THREADS=1 nice -n 15 ilk-python collapse_support.py > receipts/collapse-support.json'

Sections A–G of the receipt correspond to §1 checks, M3 hold, M3 creep, §2/§5 bounds, M3′/M3″, the ring-down table and M4 shape. Each carries its two-tolerance spread.
