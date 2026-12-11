# amtflow: governing equations, initial conditions and parameters

What the solver integrates and what it starts from. Every item is HIS (quoted with a source) or OURS (with the reason). The hypotheses, metrics and controls are in [PREREG.md](PREREG.md) (frozen), the data products in [REPORT-SHAPE.md](REPORT-SHAPE.md), the method and queue in [PLAN.md](PLAN.md).

Sources, upstream `repos/asymmetric-tensor` at `02617fb`:

| Tag | File |
|---|---|
| PP | `AsymmetricTensor/Asymmetric Tensor Preprint.tex` |
| CM | `Cavitation Mechanics/Cavitation Mechanics.tex` |
| NG | `Nuclear Geometry/Nuclear Geometry.tex` |
| CS | `Continuum Mechanics/Cheat Sheet - Condensed.tex` |
| M01 | `Nuclear Geometry/trefoil_01_part1_hadron_and_static_suite.py` |
| lean | `AsymmetricTensor/FieldCalculus.lean`, `AsymmetricTensor/Applications/MechanicsMass.lean` (the same theorem names are in the author draft `Asymmetric Tensor v6.1.lean`) |

## 1. The medium as he states it

**Kinematics.** The velocity is a Clebsch form, v = dh + v⊥ + λ dβ (PP l.105): dh the irrotational longitudinal part, v⊥ transverse shear, λ dβ the rotational part with vorticity Ω = dλ ∧ dβ (PP l.113; lean `relational_vorticity_wedge_identity`).

**Loads and compliance.** P_c = ½ρ_τc² is the yield pressure. Longitudinal motion loads P_dyn = ½ρ_τ|dh|²; shear and rotation load P_shear = ½ρ_τ(v⊥² + |λdβ|²), measured against Π_shear = αP_c. With no gravitational background (PP l.155):

    α_s² = P_static/P_c = 1 − |dh|²/c² − (v⊥² + r_Ω²Ω²)/(αc²),   r_Ω = λ/|dλ|

For a streamline CM l.199 writes the same as α_s = √(1 − Ma² − M_s²), Ma = u∥/c, M_s = u_mat/v_s, v_s = √α c = 0.08542c.

**The tensor.** Û = S + A (PP l.203): S₀₀ = −α_s², S_ii = 1/α_s², A₀ᵢ = −α v⊥ᵢ/c, A_ij = −α t_p Ω_ij. The diagonals are locked to the off-diagonals through α_s (PP l.216). Stress: T̂ = P_c(Û − η), with a hyperelastic term 2C₁(I₂ − 4)Û near saturation, I₂ = Û:Û (PP l.232, l.244; lean `constitutive_stress`, `hyperelastic_stress`). C₁ is not given a value.

**Equation of motion.** ∂_μT̂^μν = 0 (lean `navier_stokes_momentum_conservation`, `bernoulli_energy_conservation`). He reduces it twice, and the two differ:

- PP l.478, l.506 (lean `eulerian_momentum_pde_eq46`, `kinematic_navier_stokes_clebsch_eq46`):
  (ρ_dyn/ρ_τ) Dv/Dt = −∇𝒫_ambient − ∇𝒫_dyn + α(∇·𝕋⊥,kin − ν ∇·(dλ∧dβ)), with ρ_dyn = ½ρ_τv²/c² as the inertia and ν = μ/2ρ_τ unspecified.
- CM l.1031: the standard compressible Navier–Stokes equation with inertia ρ_τ,
  ρ_τ(∂_t u + u·∇u) = −∇P + η_eff∇²u + (ζ_eff + η_eff/3)∇(∇·u),  η_eff = α_s ρ_τ ν_visc,  ν_visc = ħ/2m = ½ c r_c, so that a resting particle sits at Re_c = c r_c/ν_visc = 2 (CM l.1042).

The Lean theorems are algebraic: they derive the material-derivative form from an assumed continuity equation and an assumed conservation identity. They do not fix a constitutive closure.

**Constitutive law.** Isotropic Navier–Cauchy solid with v_s² = μ_s/ρ_τ and c² = (K + 4μ_s/3)/ρ_τ, v_s²/c² = α, Poisson ratio ν_P = (1 − 2α)/(2(1 − α)) = 0.49632 (NG l.404–406; CM l.800 gives 0.496365 from a different formula). Stress relaxes by Maxwell's law (CM l.829):

    σ + t_r ∂σ/∂t = 2μ_s t_r ∂ε/∂t,   t_r = η/μ_s = r_e/c,   r_e = αħc/M_e = 2.81794 fm

so the medium is an elastic solid at De = r_e/r > 1 (inside 2.82 fm) and a liquid outside (NG l.316). Nuclear-scale values: μ_s = 108.04 MeV/fm³, P_c = μ_s/α = 14 805.4 MeV/fm³ (NG l.632), so ρ_τ = 2P_c/c² = 29 610.8 MeV fm⁻³ c⁻².

**Cavitation.** The medium cavitates where α_s → 0: for a stationary vortex, where the material shear speed reaches v_s (CM l.199–200; lean `topological_phase_lock_cavitation`). The cavity is evacuated and carries no mass; the rest mass is exterior added mass, half of it strain energy (NG l.472, l.744). On the cavity wall: v·n = 0, zero traction σ·n = 0, wall speed |u_wall| ≤ v_s (NG l.472, l.651). The effective viscosity falls with compliance, ν_eff = α_s ν_visc (CM l.1031), and the local wave speed is α_s c (NG l.1587).

**The nucleon as a free-boundary problem** (NG l.630–655): toroidal cavities in the trefoil class; in the exterior ∇·σ_tot = 0, ∇·v = 0, ∇²Φ = 0, with ∮_{C∥} v·dl = h/M_a and charge flux Q_a; σ_tot = −P_c√(1 − ΔP/P_c) I + 2μ_s ε_dev + T_EM, ΔP = −P_c∇·ξ + ½(P_c/c²)|v|². This is a static problem. He gives no time-dependent version of it.

## 2. What we integrate: the model levels

Solver units: the box has side 2π, density 1. Physical units: fm, c = 1, fm/c. The factor is ℓ = L_box/2π fm per solver length, and velocities are in c. Default L_box = 4.0 fm (OURS: 2.5 knot diameters between periodic images; PREREG §7.2 tests 6.0 fm).

All levels solve, for a solenoidal u in a periodic box,

    ∂_t u + u·∇u = −∇p + ∇·(2ν_eff S) + ∇·τ_e,   ∇·u = 0

| Level | ν_eff | τ_e | Provenance |
|---|---|---|---|
| M0 | constant, ν = Γ/Re_Γ, Re_Γ ∈ {500, 2000} | 0 | `OURS: his Re of 4π leaves no dynamics to compare; the standard vortex-knot regime shows what the geometry alone does` |
| M1 | ν_visc = ħ/2M_a: 0.105010 (n), 0.105154 (p) fm·c; Re_Γ = 4π under A1 | 0 | `tex CM l.1042` |
| M1b | α c r_e = 0.020564 fm·c; Re_Γ = 64.2 under A1 | 0 | `tex CM l.829` (the Newtonian limit of his Maxwell law) |
| M2a | α_s ν_visc, α_s² = max(0, 1 − |u|²/v_s²): all solenoidal velocity counts as material shear | 0 | `tex CM l.199, l.1031`; `OURS: u_mat = |u|` |
| M2b | α_s ν_visc, α_s² = max(0, 1 − (1 − χ)|u|²/c² − χ|u|²/v_s²), χ = ω²/(ω² + ω_c²), ω_c = 0.05 ω_max(0): shear load only where there is vorticity | 0 | `tex PP l.155, CM l.1031`; `OURS: χ stands for his r_Ω²Ω², which needs Clebsch potentials the solver does not carry` |
| M3 | as M2b, with solvent part β ν_eff, β = 0.1 | upper-convected Maxwell: τ_e + t_r τ_e^∇ = 2 μ_s t_r S, t_r = r_e/c = 2.81794 fm/c, μ_s = v_s² (density 1), τ_e(0) = 0 | `tex CM l.829, NG l.406`; `numerics: β keeps the explicit scheme stable (Oldroyd-B)`; `OURS: the medium starts unstressed` |

Notes for the builder:

- ν_eff varies in space at M2–M3. Treat the mean ν̄ exactly (integrating factor) and the remainder ∇·(2(ν_eff − ν̄)S) explicitly, in the dealiased pseudo-spectral way. A floor ν_eff ≥ 1e-3 ν_visc is `numerics`; report the volume where the floor is active.
- At M0–M1 the fields α_s² (both readings) are computed and recorded but do not act on the flow.
- Not integrated tonight, each a gap (REPORT-SHAPE §8.2): compressibility (finite c), the cavity as a free boundary with zero traction, the electromagnetic sector and charge, the hyperelastic C₁ term, the ρ_dyn inertia of PP l.506.

## 3. Parameters

| Symbol | Value | Source |
|---|---|---|
| ħc | 197.3269804 MeV·fm | NG l.150, l.632 |
| M_n, M_p, M_e | 939.56542052, 938.27208816, 0.51099895 MeV | NG l.150 (the five inputs); M01 l.36–41 |
| α | 1/137.035999084 | M01 l.39 |
| v_s | √α c = 0.0854245c | CM l.199; NG l.472 |
| r_c,a = ħc/M_a | 0.210019 (n), 0.210309 (p) fm | NG l.316 |
| r_t,a = ħc/(√3 M_a) | 0.121255 (n), 0.121422 (p) fm | NG l.306 |
| Γ_a = h/M_a | 1.319591 (n), 1.321410 (p) fm·c | NG l.469 |
| L_n = r_t,n/0.014954337 | 8.108334 fm (neutron at self-contact) | NG l.296, l.312 |
| L_p = (M_n/M_p)L_n | 8.119511 fm | NG l.312 |
| (R₀,u, a_u) | (3/5, 2/5) | NG l.191 |
| b_u | √2/3 (n), √2/6 (p, vacuum), √2/3 (p, in medium) | NG l.191, l.222, l.738 |
| ℓ_u(b_u) | 11.487086 (n), 9.986754 (p) | NG Table l.361 |
| scale s_a = L_a/ℓ_u | 0.705865 (n), 0.813028 (p), 0.706838 (p in medium) fm | derived |
| r_e, t_r | 2.817940 fm, 2.817940 fm/c | NG l.316; CM l.829 |
| τ0 | R_max(n)²/Γ_n = 0.377576 fm/c | PREREG §3 |
| t_p | 1.6163e-20 fm/c (Planck time, l_p/c) | PP l.177 |
| Tw_rib, Lk_rib | n: −0.0995, −4.0; p: +0.1447, −3.5 | CM l.996 |
| η̄ (ovalization) | n +0.0787, p −0.1000 (closure); ±√α at leading order | NG l.546, l.657 |

## 4. The nucleon's flow: three readings

His texts describe the tube's flow in ways that are not one flow. Each is run as a declared reading.

**Centre line** (all readings; NG l.181): in the frame (û₀, v̂₀, d̂₁₁₁) of NG l.159–163,

    r̃(φ) = (R₀ + a cos 3φ) ρ̂_c(2φ) + b sin 3φ d̂₁₁₁,  φ ∈ [0, 2π),  ρ̂_c(2φ) = sin 2φ û₀ − cos 2φ v̂₀

and r(φ) = s_a r̃(φ). The knot axis is d̂₁₁₁. The three lobe apices are at φ = 0, 2π/3, 4π/3 (ρ = R_max, w = 0), the three throats at φ = π/3, π, 5π/3 (ρ = 0.2 s_a), the three crossings at φ = π/6, π/2, 5π/6 against φ + π.

**R1, vortex tube.** Vorticity along the unit tangent T, circulation Γ around the core:

    ω(x) = Γ ∮ ζ_σ(x − r(s)) T(s) ds,   ζ_σ(d) = (πσ²)^(−3/2) exp(−|d|²/σ²)

A straight tube then has ω(ρ) = Γ/(πσ²) exp(−ρ²/σ²), peak swirl 0.6382 Γ/(2πσ) at ρ = 1.1209σ. σ = r_t,a. Discretise with at least 720 puffs per knot (the core's `blobs` column; convert σ to its width convention).

- `tex NG l.469` for Γ; `tex NG l.306` for the radius.
- `OURS: Gaussian core`. He has an evacuated cavity with a rigidly rotating shaft (CM l.787); a smooth core is what a spectral solver can hold. Sensitivity grid: σ/r_t ∈ {0.75, 1, 1.5}.
- The neutron starts with its throat strands exactly 2r_t apart (self-contact is how he fixes L_n, NG l.312). The proton has 13.42 % clearance. Under R1 the neutron's Gaussian cores therefore overlap at the throat at t = 0. This is his geometry, not a setup error, and it is the first suspect for any p–n difference: swaps `X_b`, `X_b_R` and `X_scale` exist to isolate it.

**R2, swirling jet** (his Clebsch shaft, CM l.787–795: u = ∇h + λ∇β, ∇h = v_s ŝ, λ = ½Ω_core ρ², β = φ − τ_neck s, helicity density v_sΩ_core > 0). R1 plus:

- an axial stream u_ax(x) = U_ax ∮ g_σ(x − r(s)) T(s) ds made solenoidal by projection, with g_σ normalised so a straight tube has u_ax(ρ) = U_ax exp(−ρ²/σ²). U_ax = v_s (`tex CM l.787`; flux Φ₀ = πσ²U_ax, constant along the tube as NG l.345 requires).
- **amended by [A-004](PREREG-AMENDMENTS.md): the ring has 12 strands of Γ/14, not 6 of Γ/7.** As first written:
- a ribbon twist: the core is a bundle of 7 filaments (one central, six at radius σ/√2, each Γ/7, puff width chosen by the builder so the bundle's mean profile matches the single Gaussian to 5 %), the six winding about the centre line with total linking Lk_rib = −4.0 (n) or −3.5 (p) (`tex CM l.996`; `OURS: the bundle`). The half-integer closes because the six are two-fold symmetric.
- Check: H(0) = Γ²·Lk_rib + (axial term) within 3 %.

**R3, jet loop.** The axial stream alone, no swirl, with ∮_{C∥} u·dl = Γ along the loop: U_ax = Γ/L = 0.1627c under A1 (`tex NG l.646`).

**Amplitudes.**

- A1: Γ = h/M (`tex NG l.469`). A line vortex's swirl at ρ = r_t is then √3 c (1.10c at the peak of the Gaussian core), above c and 13 to 20 times his wall bound.
- A2: wall speed v_s, Γ = 2π r_t v_s = 0.065082 fm·c (`tex NG l.472`); for R3, U_ax = v_s.
- At M0, R1 under A2 is the A1 flow in scaled units and is not run. R2 differs: the axial-to-swirl ratio is 0.049 under A1 and about 1 under A2, so R2 and R3 run both amplitudes at every level ([amendment A-002](PREREG-AMENDMENTS.md)).

**Swaps that need a structured core.** The default `n` and `p` are his leading order: one circular Gaussian core, no internal twist. Two swaps of PREREG §7.3 need more, and use the 7-filament bundle of R2 without the axial stream:

- `X_tw`: bundle with Lk_rib = −4.0 or −3.5. Four runs: each kind with its own value (`n.bundle`, `p.bundle`) and with the other's. The comparison is bundle against bundle, so only the twist changes.
- `X_oval`: the six outer filaments placed on an ellipse with semi-axes (σ/√2)e^{η̄} along the normal N and (σ/√2)e^{−η̄} along the binormal B (`tex NG l.541`), η̄ = +0.0787 or −0.1000. Four runs, as for the twist. His apex shift δ_apex,p = +0.0457 fm (NG l.657) comes from the charge traction and is left out.

**What does not enter the flow.** Charge Q is a boundary condition of the exterior potential (NG l.511). The sign σ_ϑ of the surface vorticity current is an input per kind (`sgn_pol = ±1`, M01 l.599–603). Neither is in the velocity field. The swap `X_sgn` maps σ_ϑ onto the sense of the swirl relative to the axial stream under R2 (`OURS: the only place a per-kind sign can live in a flow`).

**In vacuum and in medium.** The free proton relaxes to b_u = √2/6; inside a nucleus both kinds have b_u = √2/3, scaled by their Compton lengths (NG l.738). `p` is the vacuum proton. `p_med` is the in-medium one, run alone in vacuum as the negative control: it differs from `n` by 0.14 % in mass only.

## 5. Lobes, quarks and the lobe combinations

In his picture a baryon is one closed tube with three lobes; a quark is one lobe, an open horseshoe that cannot close alone (CS l.3461, l.3492–3496; CM l.597). Each lobe has a third of the mass and flares to r_c,q = 3r_c,n = 0.630 fm (CS l.4651). Lobe kinds: u, charge +2/3, lobe-normal cosine +2/3 to the rotation axis; d, charge −1/3, cosine −1/3 (CM l.975–992; CS l.3494–3495). Proton = uud = the b_u = √2/6 trefoil; neutron = udd = the b_u = √2/3 trefoil (CS l.3500–3501). One lobe makes a lepton, two a meson, three a baryon (CM l.1050; NG l.381). A lobe pulled out to 0.95 fm snaps off as a pion (CS l.4665–4678).

He gives a shape for the whole knot per species, and none per lobe. So the combinations beyond n and p need a rule of ours. The queue:

| # | Id | What | Geometry | Provenance |
|---|---|---|---|---|
| 1 | `n` | neutron, udd | trefoil, b = √2/3, s = 0.705865 fm | HIS |
| 2 | `p` | proton, uud, vacuum | trefoil, b = √2/6, s = 0.813028 fm | HIS |
| 3 | `p_med` | proton in medium | trefoil, b = √2/3, s = 0.706838 fm, M_p | HIS (NG l.738) |
| 4 | `ddd` | three d lobes (Δ⁻ analogue) | trefoil, b = √2/2, L = L_n | `OURS: b linear in the number of u lobes, b = (3 − N_u)√2/6, fixed by n and p` |
| 5 | `uuu` | three u lobes (Δ⁺⁺ analogue) | the same rule gives b = 0, where the strands meet at the crossings; run at b = 0.05 and at b = 0 | OURS, the same rule |
| 6 | `b_rope`, `b_gk`, `b_eb`, `b_quad`, `b_obl` | his landmark pitches | b = 0.1856, 0.3581, 0.3631, 0.5099, 0.7424, L = L_n | HIS values (NG l.298), run as a sweep |
| 7 | `uud_lobe` | two flat u lobes, one d lobe | per-lobe pitch (0, 0, √2/2) | `OURS: per-lobe rule below` |
| 8 | `udd_lobe` | one u lobe, two d lobes | per-lobe pitch (0, √2/2, √2/2) | OURS |
| 9 | `n_tilt±`, `p_tilt±` | his single-lobe tilt, C₃ → C₁ | w = b sin 3φ ± 0.1 b sin φ | HIS perturbation (NG l.457) |
| 10 | `n_lag±`, `p_lag±` | his phase lag, D₃ → C₃ | w = b sin(3φ ± 15°) | HIS perturbation (NG l.458) |
| 11 | `pi8` | two lobes of opposite sense, the meson | r = (sin t, ½ sin 2t, ¼ cos 3t), L = ⅔L_n = 5.4055 fm | HIS curve (NG l.384); Γ and σ of the neutron (`OURS: equal Γ isolates the shape`) |
| 12 | `ring1`, `ring3` | one lobe; the unknot | circle, L = L_n/3 and L = L_n | lepton analogue; sizes OURS |
| 13 | `tref_x1` | trefoil shape, one crossing flipped: an unknot | w = b sin 3φ · (1 − 2[(1 + cos(2φ − π/3))/2]⁴), b = √2/3 | OURS topology control |
| 14 | `n_bar`, `p_bar` | mirror images | x → −x, vorticity as a pseudovector | HIS (antimatter as inversion, PP §10.6) |
| 15 | `t25` | five lobes | (2,5) torus knot, ρ = R₀ + a cos 5φ, w = b sin 5φ, b = √2/3, L = 5L_n/3 | OURS, stretch |
| 16 | `ki_ref` | literature trefoil | the CFD core's Kleckner–Irvine benchmark | not his; anchor |

Per-lobe rule (rows 7–8): w(φ) = b(φ) sin 3φ with b(φ) = Σ_k b_k (1 + 2 cos(φ − 2πk/3))/3. The weights sum to one, equal 1 at their own apex and 0 at the others. With b_u-lobe = 0 and b_d-lobe = √2/2 the lobe mean reproduces his two species. `uud_lobe` is not his proton: his is C₃-symmetric. Lobe permutations are rotations of one another, so there are four combinations.

**The set judged by H1b** (PREREG §6), fixed here before any run: `ddd`, `uuu` at b = 0.05, `uud_lobe`, `udd_lobe`, `pi8`, the five landmark pitches, and `t25` if it runs. That is 10 or 11 combinations, so "two thirds" is 7 (or 8). Not counted, but reported beside them: `uuu` at b = 0 (its strands intersect by construction), the tilt and lag variants (they are perturbed nucleons), and the controls of rows 12–14 and 16.

Unless a row says otherwise: Γ = Γ_n, σ = r_t,n, reading and amplitude as the stratum. Rows 4–13 are also scaled so that L = L_n.

His closure rule for the combinations (Σcos² = 1 and Σcos = 1, CM l.975–992) is met only by uud; PREREG §6 scores the ordering it implies.

## 6. Cavitation in the runs

- Recorded at every level: α_s² in both readings (M2a, M2b), V_cav = vol{α_s² ≤ α} (his glass-transition value, NG l.705), the cavitated set's connectivity, min α_s².
- Acting at M2–M3 only, through ν_eff = α_s ν_visc. The cavity is not evacuated and carries no free surface.
- Numbers to expect under R1 and A1, to be measured and reported: with M2a the flow exceeds v_s out to Γ/(2πv_s) = r_c/√α = 2.459 fm, so the whole box interior is inviscid and only the far field is viscous (the 4 fm box is then too small; M2a runs use 6 fm). With M2b the core is cavitated and the exterior exceeds c inside r_c = 0.210 fm.
- "Cavitation keeps Q = 1 knots from unwinding" is a result of [clebsch.ilk](../clebsch.ilk/spec.ilk) for a different energy (the Lagrangian ¼(Û:Û − 4) on a Clebsch sphere field). It is not assumed here. The `t_cav` event tests whether loss of the cavitated tube precedes loss of the knot.

## 7. Energies and his stated numbers

Density for energies: ρ_τ = 29 610.8 MeV fm⁻³ c⁻² (`tex NG l.632`). Reported, never matched: the flow's kinetic energy against M_a c²/2 (NG l.472, l.744); wall speed against v_s; pipe speed 0.3091c (NG l.475); angular impulse against ħ/2 = M Γ/4π (NG l.470); anapole ratio 1.3088 (NG l.401); E_circ(n)/E_circ(p) = 1.7503 at fixed spin (CM l.994).

## 8. His gaps and contradictions, as questions

1. **Which flow is the nucleon?** A vortex around the tube with Γ = h/M (NG l.469), a stream along the tube at v_s (CM l.787, CS l.4651), or circulation h/M along the loop C∥ (NG l.646)? They are three different velocity fields (R1, R2, R3).
2. **Which circulation is material?** CS Table 1 separates a phase wake c·r_c/r (Γ = h/M) from a material wake v_s·r_c/r (Γ = √α h/M). Does the medium move at Γ = h/M, where the swirl at r_t is √3 c, or at the material value? And is the wall at r_c (CS Table 1) or at r_t = r_c/√3 (NG l.306)?
3. **Which viscosity?** ħ/2M (CM l.1042, Re_c = 2), α c r_e from Maxwell's law (CM l.829), or the unspecified ν of PP l.506? They differ by a factor of 5 and more.
4. **Which inertia?** ρ_τ (CM l.1031) or ρ_dyn = ½ρ_τv²/c² (PP l.506)?
5. **Is there a time-dependent free-boundary problem?** NG l.647–655 is static (∇·σ = 0). What moves the cavity wall?
6. **What is a u lobe and a d lobe geometrically?** He gives cosines (+2/3, −1/3) and whole-knot pitches. Is there a per-lobe shape? Is uud really C₃-symmetric?
7. **Lobe senses.** NG l.354 has all three lobes turning the same way (j∥ > 0 everywhere); CS l.3461 counts the baryon spin as ½ħ(+1 + 1 − 1). Which?
8. **Linking number.** NG l.354 gives Lk = −6 for both kinds; CM l.996 gives −4.0 and −3.5 and makes the half-twist the difference between n and p. Which ribbon?
9. **Lengths.** NG has L_p = 8.1195, L_n = 8.1083 fm; CM l.999 uses L_p = 7.3809, L_n = 7.3707 fm. The pitches are √2/3, √2/6 in NG and 2/3, 1/3 in CM l.994.
10. **Neutron lifetime.** 880.5 s (CM l.1023) or T½ = 641.7 s, τ = 925.8 s (Module 06 output l.90)?
11. **Poisson ratio.** (1 − 2α)/(2(1 − α)) = 0.496325 (NG l.406) or (3 − 2α)/(6 + 2α) = 0.496365 (CM l.800)?
12. **Wall speed.** The bound v_s (NG l.472) is broken by his own pipe speed 0.3091c (NG l.475, which he uses to argue the mass is outside), by Γ/L = 0.163c, and by any swirl with Γ = h/M. Which speed does the bound apply to?
13. **Hyperelastic coefficient.** C₁ (PP l.244) has no value.
14. **Where the proton differs in the flow.** With the in-medium shape both kinds are the same curve. Is the free proton's stability meant to come from its shape, from Q, or from the half-twist?

Where sources disagree we follow NG for geometry (it is the one his Modules compute from) and CM for the dynamics (the only place a closed equation of motion with numbers appears), and run the alternatives as declared grids where they are cheap.
