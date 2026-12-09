# Knot dynamics: results

**UNRATIFIED, OURS** (2026-12-09). The model is [SPEC.md](SPEC.md) and the code is [`dyn.py`](dyn.py).

> **Draft 2 (read first).** Binyamin rejected the relaxed ⁴He. The audit (SPEC §9, `receipts/equil.json`, `receipts/he4_ansatz.json`) finds:
>
> - **None of his placements except ²H is an equilibrium of his own Module 02 V under his own contact rule**, for any reading: free knots or his rigid blocks, frictionless or meshing contacts. The unbalanced forces are 40–470 MeV/fm and the torques 15–360 MeV, with only 0–3 touching station pairs to react.
> - His ⁴He is the optimum of V inside his 4-parameter C₂ᵥ ansatz, which fixes the spin axes (tex l.850, M02 l.224–241). Even there it is unconverged (Nelder–Mead stopped at maxiter 120, gradient ≈ 20 MeV per unit), with u_z on its clip bound. Converging it moves 0.007 fm. In the full space the spin axes carry 20–70 MeV of tilting torque.
> - The only tether-free mechanics in which ⁴He stays put is motion inside his ansatz. Its modes are ħω = 248, 428 and 506 MeV, all stable (SPEC §10).
> - Sections 2–6 below were computed under draft 1: the Pauli stand-in κ = 1 at the relaxed minima. They describe his V **without** his constraints. They are not his nuclei. Everything ran on tosh's GTX 1080 (torch 2.7.1+cu126) except where noted. Receipts are in `receipts/`. Default settings: Pauli stand-in κ = 1, wall K_W = 2000 MeV/fm², spin `sync`.

## Verdict, short

1. **What follows from his equations.** The spin rate (ħω_s = T_rot = 81.68 MeV, so I₃ω_s = ħ/2 for the neutron), the moments of inertia, the restoring potential (Module 02's V, reproduced exactly) and the synchronous-spin assumption are all his. On that potential, every light nucleus we tried has well-defined small oscillations: real frequencies, and no gyroscopic instability. The lowest of these are **gear twists**, in which touching knots counter-turn about their own axes and mostly roll at the contacts. Gear lock survives noise up to about 1–4 MeV, and the knots stay bound far beyond that.
2. **What does not hold up.** His own placements are **not equilibria** of his V once every knot is free. ²H is (exactly). ³H and ³He are close, but only with our Pauli stand-in. ⁴He, ⁶Li, ⁷Li, ⁸Be and ¹²C relax 0.5–0.85 fm and 55–125° away, to shapes 25–70 % lower in V, and ⁴He loses its 90°/180° disphenoid. Without the Pauli stand-in, even ³He collapses into a coaxial spin-parallel stack.
3. **The classical picture is not self-consistent.** The vibration quanta are ħω ≈ 30–1400 MeV, so the zero-point sum ½Σħω is 4–5 times |V|. Module 02 is "pre-quantum … zero kinetic ZPE" (M02 header). Any classical animation of it is therefore a caricature: the real motion in his framework is the quantum problem of Modules 03 and 04.
4. **What is artistic.** The wall stiffness, the gear friction, the Langevin bath, the kick sizes, the tether ("hold his shape"), the display speeds, the Pauli κ, and the reading of the gyrostat (S along e3, potential = his τ average).

## 1. The paper on motion

See SPEC §1 for the table with line numbers. In short:

- He calls a nucleus "a dynamic, self-organizing hydrodynamic assembly of spinning cavitated rotors" (tex l.701), each "a rigid gyroscope" (l.472) with spin ħ/2 and Γ = h/M (l.469–470).
- Rotors "align into open skew-bevel notches scaled by the trefoil rotor constant T_rot = ħ²/(2I_z) = 81.68 MeV" (l.707). Module 01 §6 spins both knots of a pair synchronously and optimises one relative phase.
- The wall speed is bounded by v_s = √α c (l.472).
- Spins precess on the magic-angle cone (l.703, a quantum statement).
- The paper has **no** equation of motion, no contact boundary condition (slip or no slip), no damping and no assembly temperature. The pocket zero-point bath, 2.42 MeV (l.1611), is the nearest thing to a temperature.

The inconsistencies we found:

- **Wall speed.** Rigid spin at ω_s gives ω_s·R_max = 0.29c for the neutron and 0.34c for the proton. His pipe speed (l.475) is 0.309c, and the filament swirl Γ/(2π r_t) is 1.7c. All of these exceed his bound v_s = 0.085c (l.472).
- **Spin ħ/2 versus synchronous spin.** I₃ = 238.5 MeV fm² for the neutron and 329.9 for the vacuum proton (b_u = √2/6), 38 % more. So equal ħ/2 spins cannot be synchronous. With the in-medium proton (l.738) the two agree to 0.3 %.

## 2. Checks

| Check | Result |
|---|---|
| Analytic F and τ (SPEC 3.2–3.5) against torch autograd, ⁴He perturbed by 0.05 fm and 0.3 rad and pushed 7 % into the wall | F agrees to 5e-13 MeV/fm (out of 1367). τ agrees to 1.7e-6 MeV (out of 1026, 1.6e-9 relative). Finite differences side with autograd: there is a tiny unexplained difference in the C_FB spin-axis torque, irrelevant at these sizes. Without the C_FB term (²H, plus tether) τ agrees to 2e-13. `receipts/forces*.json` |
| V with κ = 0 and no wall, against zoo.py's exact energy at his ⁴He | −594.218725912633 against −594.218725912633 (1e-13). zoo.py itself equals his `eval_assembly` to 2e-12 (zoo fidelity) |
| T_rot recomputed from Module 00's rule | 81.683 MeV (paper: 81.68) |
| NVE energy (start T = 1 MeV, then γ = 0, 100 fm/c) | Second order in h, total L and P conserved. Max \|ΔH\| for ²H–⁴He: 1e-4 to 3e-3 MeV at h = 0.01, 5e-4 to 1.1e-2 at h = 0.02, 3e-3 to 6e-2 at h = 0.05. At h = 0.02: ⁶Li 0.012, ⁷Li 0.37, ⁸Be 0.13 and ¹²C 0.65 MeV (≤ 2e-4 of \|H\|). `receipts/energy-light.json`, `energy-heavy.json` |
| Gyroscopic stability | The largest real part of any gyroscopic eigenvalue is 3e-14 (round-off) for every nuclide |

**Recommended browser step:** h = 0.02 fm/c for A ≤ 6, 0.01 for larger A. The stiffest mode, ħω ≈ 1400 MeV in ¹²C, has a period of 0.9 fm/c.

## 3. His placements under free dynamics (quench = nearest minimum by gradient flow)

| Nucleus (★ variant) | V at his placement (MeV) | V at the nearest minimum | rms shift (fm) | largest turn | largest spin-axis change | min gap / (r_ti + r_tj) |
|---|---|---|---|---|---|---|
| ²H (`m02-d`) | −269.9 | −269.9 | 0.000 | 0° | 0° | 1.58 |
| ³H | −392.0 | −401.3 | 0.052 | 19° | 16° | 1.44 |
| ³He | −396.8 | −404.7 | 0.045 | 29° | 14° | 1.47 |
| ⁴He | −594.2 | −817.3 | 0.617 | 123° | 120° | 1.34 |
| ⁶Li (α + d) | −1017.7 | −1508.2 | 0.537 | 101° | 99° | 1.30 |
| ⁷Li (α + t) | −1191.9 | −1896.5 | 0.752 | 112° | 79° | 1.06 |
| ⁸Be | −1387.1 | −2402.0 | 0.847 | 77° | 63° | 0.88 (wall active) |
| ¹²C | −2347.5 | −3883.2 | 0.745 | 119° | 101° | 0.83 (wall active) |

With κ = 0 (his bare V; `receipts/modes-kappa0.json`), every nucleus with A ≥ 3 moves far:

- ³H moves to V −478 MeV (turn 88°) and ³He to −744 (turn 116°), into coaxial spin-parallel stacks. ³He's spins become all parallel and coaxial, 0.5–0.7 fm apart.
- ⁴He drops from −594 to −1003 MeV (turn 127°).
- ⁶Li goes from −1203 to −1811 MeV, ⁷Li from −1440 to −2379, ⁸Be from −1817 to −2926 and ¹²C from −2793 to −5580. The turns are 56–155°.

With κ = 2, ³H and ³He land within 5–8° of his angles, and ⁴He becomes two antiparallel coaxial deuterons (p–n 2°/176°), not his disphenoid. **No κ we tried keeps ⁴He's 90° p–n angles.** His placements come from optimising a few block parameters under his hard contact rule (M02 l.258–306). In the full space of free centres and frames they are not stationary points of V.

## 4. Normal modes (at the κ = 1 minima; `receipts/modes.json`)

| Nucleus | Lowest rigid ħω (MeV) and type | Gear index (rolling) | Gyroscopic precession branch (lowest non-zero ħω, MeV) | ½Σħω / \|V\| |
|---|---|---|---|---|
| ²H | 137: relative twist about the common axis (counter-rotation) | 0.04 (sliding: coaxial knots slide past each other) | 74 | 4.9 |
| ³H | 68: gear twist | 0.69 | 17 | 5.0 |
| ³He | 60: gear twist | 0.73 | 10 | 5.0 |
| ⁴He | 34: mixed twist/translation | 0.29 | 26 | 4.4 |
| ⁶Li | 32: twist | 0.53 | 7.8 | 4.2 |
| ⁷Li | 52: gear twist | 0.61 | 7.3 | 4.4 |
| ⁸Be | ~0: α–α separation, flat (2 tiny negative eigenvalues ≈ −1 MeV: the quench stopped at its 2000 fm/c cap) | – | 3.7 | 4.6 |
| ¹²C | 79: twist | 0.57 | 2.0 | 4.3 |

- **Gear-like modes exist and are the softest twisting motions.** In ³H, ³He and ⁷Li the lowest mode is about 90 % rotation about the knots' own axes, with a no-slip index of 0.6–0.7: the touching surfaces mostly roll on each other. Across touching pairs the rotation is mixed, partly counter and partly co, as expected for three or more mutually touching gears, which cannot all counter-rotate.
- **Breathing modes are stiff:** ħω ≈ 280–600 MeV, set by G_B's regularised 1/d⁴ at the tube radius scale.
- **The spin makes everything wobble slowly.** Switching the gyroscopic spin on (S = I₃ω_s) turns the tilt modes into a slow precession branch, ħω ≈ 2–74 MeV, which falls with A. On screen, this is the visible motion: spin axes circling. Gyroscopic coupling never destabilises a mode.

## 5. Kicks (T = 0, knot 0 twisted by 0.05 c/fm or pushed at 0.05c; `receipts/kick.json`)

| Nucleus | Twist kick: time for the touching neighbours to get 10 % of the kicked knot's peak KE (fm/c) | Last knot reached | Twist-rate correlation with the kicked knot, touching neighbours: no friction → with OURS gear friction | Push: neighbours reached |
|---|---|---|---|---|
| 2H | 2.0–2.0 | 2.0 | -1.00…-1.00 → +0.53…+0.53 | 0.5–0.5 fm/c |
| 3H | 2.0–3.0 | 3.0 | -0.13…+0.17 → +0.72…+0.78 | 0.5–1.0 fm/c |
| 3He | 1.5–1.5 | 1.5 | -0.22…+0.24 → +0.68…+0.70 | 0.5–1.0 fm/c |
| 4He | 1.0–2.0 | 2.5 | -0.75…+0.01 → +0.47…+0.58 | 0.5–1.5 fm/c |
| 6Li | 1.0–3.5 | 3.5 | -0.13…+0.47 → +0.21…+0.45 | 1.0–1.5 fm/c |
| 7Li | 1.0–9.0 | 9.0 | +0.16…+0.57 → +0.43…+0.64 | 0.5–1.5 fm/c |
| 8Be | 0.5–2.0 | 2.5 | +0.07…+0.52 → +0.14…+0.82 | 0.5–1.5 fm/c |
| 12C | 0.5–6.5 | 11.5 | -0.02…+0.35 → +0.19…+0.54 | 0.5–4.0 fm/c |

- **A kick propagates.** A twist or a push on one knot reaches its touching neighbours within 0.5–3 fm/c, a fifth of a spin period or less. It reaches the far side of ¹²C within about 12 fm/c. Without friction the energy then spreads over all knots in about 50 fm/c (`ke_share_end`). This is the conservative V doing the work.
- **But not as counter-rotating gears.** Without friction, the neighbours' own-axis turning rates are weakly and mixed correlated with the kicked knot's. ²H's −1.00 is just the relative-twist oscillation exchanging angular momentum. The OURS gear friction (γ_gear = 200) makes them **co-turn** (+0.2 to +0.8), like a clutch rather than meshing gears. The contacts are skew (spin axes at 60–120°), so a no-slip contact couples twist to tilt, and touching knots do not counter-rotate cleanly.
- The ²H receipt is a check: the push sends all kinetic energy into the relative motion, and angular momentum is exchanged exactly.

## 6. Noise sweep (64 seeds per T, 200 fm/c, γ = 0.05 c/fm; `receipts/melt.json`; ¹²C was stopped when draft 2 superseded κ = 1)

| Nucleus | Touching pairs | Gear-phase spread at T = 0.1 / 1 / 2.42 MeV (°) | C₃ lock order at 0.1 / 1 / 2.42 | T where lock < 0.5 (MeV) | T where > 50 % of pairs slipped a tooth | Fraction unbound in 200 fm/c at 8 / 16 MeV |
|---|---|---|---|---|---|---|
| 2H | 1 | 2 / 6 / 11 | 0.99 / 0.95 / 0.85 | 4.6 | 5.1 | 0.00 / 0.00 |
| 3H | 3 | 10 / 45 / 77 | 0.82 / 0.34 / 0.25 | 0.48 | 0.54 | 0.00 / 0.23 |
| 3He | 3 | 9 / 73 / 72 | 0.84 / 0.33 / 0.24 | 0.42 | 0.56 | 0.00 / 0.17 |
| 4He | 3 | 2 / 7 / 11 | 0.99 / 0.94 / 0.85 | 4.3 | 5 | 0.00 / 0.02 |
| 6Li | 10 | 6 / 26 / 59 | 0.94 / 0.50 / 0.24 | 1 | 1.2 | 0.00 / 0.00 |
| 7Li | 13 | 7 / 21 / 51 | 0.90 / 0.55 / 0.28 | 1.2 | 1.4 | 0.00 / 0.00 |
| 8Be | 18 | 5 / 23 / 49 | 0.95 / 0.55 / 0.28 | 1.2 | 1.6 | 0.00 / 0.00 |

- **Gear phases lock, then slip, long before anything unbinds.** Gear phase is the relative turn of touching knots about their own axes, measured with the C₃ order ⟨cos 3Δψ⟩ over the second half of each run.
  - ²H and the relaxed ⁴He are locked to within ~10° up to about 2.4 MeV (his pocket-bath temperature), and lose lock near 4–5 MeV.
  - ³H, ³He, ⁶Li and ⁷Li have soft gear-twist modes (60–70 MeV and below), so their knots slip teeth already at 0.4–1.4 MeV.
- **Unbinding needs ≥ 16 MeV** (some ³H and ³He in 200 fm/c). That is because Module 02's V is 100× deeper than the measured binding (²H: −270 MeV against −2.2). These temperatures measure his static V, not nuclear physics.
- **Noise finds lower minima.** ³He's radius of gyration *shrinks* with temperature (0.80 → 0.64 fm at 1–4 MeV): the noise carries it over into the deeper compact basin that the κ = 1 quench did not reach.
- **Answer to "do they rotate in lockstep?"** At low noise, yes. Every knot spins synchronously (the drawn ω_s), and the slow relative phases stay locked to within a few degrees (²H, ⁴He) or ~10° (A = 3, 6, 7) at 0.1 MeV. Under noise of 0.5–2 MeV, the three-knot and lithium systems slip teeth, while ²H and ⁴He stay locked.

## 7. Flow-derived colour

See SPEC §8.

- **Where σ comes from.** σ_ϑ, the sign of the surface vorticity current, is **hard-coded per kind** in his code: `sgn_pol = +1.0` for the proton and `−1.0` for the neutron (M01 l.599–603, l.2241–2245; `kap_n0 = −(π/2√3) W_B`, l.2441). The tex never derives it (l.531–543). A hue built on σ·κ·(B·ẑ) is therefore **the kind label in disguise**. It is the one that makes protons warm and neutrons cool. SPEC §8 now keeps it only as an option, "his magnetic sign".
- **What the flow alone gives.** Protons and neutrons have **identical** core flow sense, flux Φ₀, circulation sense and chirality (l.314, l.348–354, l.469). The flow-only defaults (SPEC 8.3) therefore look the same for both:
  - the inward/outward radial flow T·ρ̂ gives three bands of each per turn in both kinds;
  - the twist handedness is the same;
  - the stripe sense is the same.
- **The only flow-geometric difference is b_u.** In the code's vacuum geometry the proton's throats twist harder (τ −9.0 against −5.5) and bend harder (κ 4.24 against 1.30). The in-medium proton (l.738) removes even that.
- **Verdict.** In his theory as written, the p/n difference is not in the flow. It is in per-kind boundary conditions: Q (l.511), σ_ϑ (M01 l.599–603) and the ovalization sign (l.546).

## 8. Questions for Binyamin

1. **Equation of motion.** Is the nucleus meant as rigid gyroscopes with synchronous spin (l.701–707), and is Module 02's τ-averaged V meant as the potential for the slow motion (centres, spin axes, relative gear phases)? If not, what is?
2. **Stability of the shapes.** With every knot free, ⁴He's 90°/180° disphenoid, and the ★ shapes of ⁶Li–¹²C, are not minima of Module 02's V: they relax to coaxial stacks, even with a Pauli stand-in. Is the disphenoid meant as a classical equilibrium at all, or only as the quantum ground state of Modules 03/04 (l.842–869)? If it is classical, which force holds it?
3. **Contact boundary condition.** When two tubes touch, is it no-slip (rolling gears), free slip, or only the synchronous meshing of l.707? Is there dissipation (the Deborah G'', l.345)?
4. **Spin magnitude.** With the vacuum proton, ħ/2 spins cannot be synchronous (I₃,p = 1.38 I₃,n). Should the dynamics use the in-medium proton (l.738), where the two agree to 0.3 %?
5. **Wall speed.** l.472 bounds |u_wall| ≤ √α c, but the synchronous spin gives 0.29–0.34c and Γ = h/M on a filament of radius r_t gives 1.7c. Which speed is bounded, and what sets the spin rate if not T_rot/ħ?
6. **Zero-point motion.** The classical vibration quanta of V (½Σħω ≈ 4–5 |V|) dwarf the binding. Is any classical motion picture meaningful, or should an animation show the quantum spread instead (for example, Module 04's Correlated Gaussians)?
7. **What makes a proton a proton, in the flow?** σ_ϑ (the sign of the surface vorticity current) is an input per kind in Module 01 (`sgn_pol = ±1`, l.599–603). Q is a constitutive boundary condition (l.511), and so is the ovalization sign (l.546). Inside a nucleus both kinds share b_u = √2/3 (l.738), so their flows are then identical. Can any of these signs be derived from the flow, so that a picture can tell p from n without a label?
8. **Temperature.** Is the pocket zero-point bath, k_B T = E_ZP/2π = 2.42 MeV (l.1611), the noise the knots should feel?
