# Ledger of the cavity wall

Started 2026-12-11, UNRATIFIED. Part 1: what he says, checked line by line against his files at upstream `02617fb`. Part 2: every departure from his maths, with the reason. Part 3: questions for him and the default we take. It extends and corrects [CAVITY-PLAN.md](CAVITY-PLAN.md) §1 and §6.

Sources: CM (Cavitation Mechanics), NG (Nuclear Geometry), PP (Preprint), CS (Cheat Sheet). Status: **HIS**; **HIS-R** (his words, our reading); **OURS**; **SILENT**; **CONTRA** (he says two things).

## 1. What he says

| Id | Subject | His words or formula | Where | Status |
|---|---|---|---|---|
| H1 | inside: empty | "A hollow cavitation core … contains zero internal matter"; "the evacuated cavity interior carries zero intrinsic mass"; "ρ_core = 0" | CM l.300; NG l.472; CS l.2343 | CONTRA with H2 |
| H2 | inside: a stream | "a cavitated stream moving at u_mat = v_s"; a "stream tube … carrying fluid of density ρ_τ at velocity u_mat(s)"; a standing wave ψ ∝ j₀(kr) regular at the centre. But he rejects carrying the rest mass by "literal fluid advection inside the hollow … pipe" | CM l.226, l.631, l.584–587; NG l.472–477 | CONTRA with H1 |
| H3 | the medium cavitates at | M_s = u_mat/v_s = 1 for a vortex at rest; α_s = √(1 − Ma² − M_s²) | CM l.198–201; PP l.155; CS l.1765, l.2531 | HIS |
| H4 | past that point | "stabilizing the defect before crossing into an imaginary state": M_s > 1 does not occur | CS l.2535 | HIS |
| H5 | swirl outside | **material** u_φ = v_s r_c/r, and at the same time **phase** v_φ = u_φ/√α = c r_c/r; "conserved phase circulation" Γ = 2πr_c c | CM l.559–563; CS l.2759–2762 | HIS: two speeds of one motion, not two claims |
| H6 | circulation h/M | Γ = ∮(λ∇β)·dl = h/M, yet λ∇β is the material rotation his α_s bounds by v_s; ∮v·dl = h/M along the tube | NG l.469, l.646; PP l.151–155 | CONTRA with H5: as a material flow it is 11.7 v_s at r_c |
| H7 | is the swirl a flow? | "the physical medium itself oscillates across transverse displacement amplitude ξ₀", net drift αc; elsewhere a steady circulation | CM l.124–133; CS l.2948 | CONTRA |
| H8 | wall, normal | u·n = 0 at the wall | CM l.228; NG l.649 | HIS |
| H9 | wall, stress | σ_tot·n = 0 | NG l.651 | HIS; CONTRA in spirit with H10 |
| H10 | wall, contact | the wall "remains in continuous mechanical contact with the surrounding 3D elastic metric", and turning it "twists the exterior strain lines"; the knot is "a rigid gyroscope rotating in space and shearing the surrounding continuum at \|u_wall\| ≤ v_s" | NG l.470, l.472 | HIS. A wall that shears the medium feels a torque |
| H11 | the swirl cannot change | "infinite resistance to additional vorticity at the cavitation boundary, particles evaluate as rigid gyroscopes. They cannot be spun up or slowed down through classical interaction" | CS l.2310 | HIS; a claim rung 0b tests |
| H12 | how α_s enters motion | Dv/Dt = −∇Φ_env + (α_s/ρ_τ) ΣF_surface, that is ρ_eff = ρ_τ/α_s, infinite at r_c | CS l.2701–2704, l.2528–2539 | HIS |
| H13 | how α_s enters viscosity | η_eff = α_s ρ_τ ν_visc, ν_visc = ħ/2m: falls to 0 at the wall | CM l.1030, l.1039 | CONTRA with H14 |
| H14 | the same | "shear-thickening … the viscosity diverges to a maximum" as v_mat → v_s; De → ∞ as α → 0 | CS l.2412, l.3189 | CONTRA with H13 |
| H15 | how α_s enters moduli | K_local = α_s² K₀, c_local = α_s c; with his μ_s = αK_bulk this gives μ_s,local = α_s² μ_s | CM l.273, l.162 | HIS for K; HIS-R for μ_s |
| H16 | at the limit | "the internal structure yields. The metric cavitates" | PP l.1082 | HIS, no law |
| H17 | pressure budget | P_c = P_static + P_dyn + P_shear/α, so P_static = 0 at u_mat = v_s | CM l.193 | HIS. CONTRA with his own momentum balance: swirl at v_s holds ½ρ_τv_s² = αP_c, not P_c, against ambient pressure |
| H18 | what holds the wall | outward P_curv = ħc/(4πR⁴) against P_out = 2πP_p, balanced at r_c; P_p = m⁴c⁵/8π²ħ³ is built from the particle's mass | CM l.230–232, l.259–265 | HIS; m is put in, not found |
| H19 | the same, unspun | P_in = 0: collapse in 0.915 R₀√(ρ_τ/P_c) against ambient P_c | CM l.223; CS l.2901 | HIS; the curvature pressure of H18 is left out here |
| H20 | medium | Maxwell: σ + t_r ∂σ/∂t = 2μ_s t_r ∂ε/∂t, t_r = r_e/c; solid for r < r_e | CM l.828, l.951–956; NG l.316 | HIS |
| H21 | loss at the nucleon's frequency | G″/G′ = 1/De, De_p = 13.4 | CM l.962, l.965 | HIS. It caps the Q of any shear-borne mode at c/r_c near 13.4 |
| H22 | μ_s against P_c | μ_s = ρ_τv_s² = 2αP_c (P_c = ½ρ_τc²); elsewhere P_c = μ_s/α | CM l.154–155; NG l.632 | CONTRA by a factor 2 |
| H23 | α_s around a particle | √(1 − r_c/r) from the potential; √(1 − (r_c/r)²) from his own swirl H5 in H3 | CS l.2734; CM l.198 with l.561 | CONTRA |
| H24 | no radiation at | j₀(kR) = 0 (leptons); one Neumann lobe alone "has an open Keller-Miksis radiation valve … and cannot exist in isolation" | CM l.590–612 | HIS, shown for a wave **inside** R |
| H25 | unknotted loops | "eventually relax", said of the muon; the electron, also unknotted, is its relaxed end state | CM l.946, l.965 | HIS |
| H26 | healing | no rate law for α_s recovering; α_s is a function of the local state, so it heals at once when the load drops | — | SILENT; HIS-R |
| H28 | inertia of a wave | a propagating transverse wave couples "to dynamic shear inertia ρ_dyn = αρ_τ" and travels at c = √(μ_s/ρ_dyn); medium "trapped in a closed circulation loop" has inertia ρ_τ and speed v_s | CM l.167 | HIS. For a wave circling a cavity he does not say which applies |
| H29 | the wave's frequency | Ω = c/r_c with K = 1/r_c; but the electron's root is kR = π at R = r_c, so Ω = πc/r_c | CM l.117, l.584–596 | CONTRA by a factor π |
| H30 | turning without winding up | "returning the tethered exterior metric to its identity configuration requires a 4π spinor double-wrap" (strain lines attached to a turning wall untangle every two turns) | NG l.470; CS l.3329 | HIS. Real in 3D (the belt trick); no axisymmetric run can contain it |
| H31 | a defect with built-in mismatch | at cavitation "the continuous strain field becomes incompatible (Inc Û ≠ 0)", "a phase defect" | PP l.518, l.376 | HIS. The solid-mechanics version is a dislocation: a static twist that topology protects |
| H32 | relaxation by place, not by time | De(r) = r_e/r and the storage fraction r_e²/(d² + r_e²) are applied to **static** fields: solid inside r_e for ever | NG l.316, l.738; CM l.831 | CONTRA with H20, whose equation relaxes any static stress in t_r everywhere |
| H33 | rest mass as strain | half the rest energy is exterior strain-field energy | NG l.744, l.472 | HIS. Under H20 as an equation this energy would be gone in about t_r |
| H34 | potential on the wall | Φ\|wall = V₀ + Φ_mot; Φ_mot is not defined anywhere | NG l.650 | SILENT |
| H27 | tube radius | r_c for a particle; r_t = r_c/√3 for the trefoil's tube | CM l.262; NG l.306 | HIS |

### Corrections to the plan

| Plan §1 said | His text |
|---|---|
| Zero traction, so "the wall drags nothing"; a bonded wall is only a control | He also has the wall in contact and shearing the medium (H10). Both are his. An empty cavity has no inertia, so a wall that is merely bonded still has no torque to give: by Newton's third law it is the free wall. Only a wall **driven** at fixed speed differs, and it needs a source of work. Rung 0b runs it |
| v_s against c is a contradiction of speeds | He states both at once, for the material and for the phase (H5). The contradiction is only in reading Γ = h/M as a material flow (H6) |
| "Kelvin with P_c, wall at c" is one of his two amplitudes | It is ours (HIS-R): it breaks his own bound H3–H4 by 11.7 times |
| η throttled by α_s | He also says the opposite (H14) |
| α_s enters through three laws | He has two more: α_s times the acceleration (H12) and K ∝ α_s² (H15) |
| the quote "the local speed at which the medium oscillates across amplitude ξ₀" | abridged; the full wording is in H7 |
| "yielded" at PP l.518 | the words are at PP l.1082; l.518 says the metric "cavitates, generating a phase defect" |
| "unknotted loops relax" as a general rule | he exempts the electron (H25) |

## 2. Departures from his maths

| Id | What we do | Why | He says instead | How much it matters | Remove by |
|---|---|---|---|---|---|
| D1 | incompressible outside (0a, 0b) | the radial motion is then an ODE at the wall | ν_P = 0.4963, P waves at c (NG l.405) | swirl alone is shear and carries no compression: none for the spin-down. Radial ringing would lose sound | rung 0w is compressible |
| D2 | the wall is a material surface with σ·n = 0 | no law for a moving wall | H8, H9 static; Rayleigh for a sphere | tested against H10 as a driven wall | his law |
| D3 | interior: void and stream both run | H1 against H2 | — | measured | his answer |
| D4 | lower-convected rate; unstressed at t = 0 | his Almansi strain, as ELASTIC | prints ∂σ/∂t | in circular shear the shear stress is the same for both convected rates (exact); only normal stresses differ | — |
| D5 | no charge, no Maxwell traction | not modelled | NG l.654–657 | not measured | a later rung |
| D6 | no biharmonic term in the medium; P_curv only as a holding pressure | it acts on Φ, not on the flow | CM l.236–266 | on his 1/r swirl ∇² and ∇⁴ both vanish, so it gives no torque | — |
| D7 | seven laws for how α_s acts, all run | H12–H16 disagree | — | measured | his answer |
| D8 | no contact or reconnection rule | none given | "brittle fracture", "strand reconnection" | not reached at rung 0 | his rule |
| D9 | α_s = 0 wherever his formula gives α_s² < 0 | the h/M flow breaks H4 | M_s > 1 does not occur | only the h/M cases | drop those cases |
| D10 | where the medium has yielded (law Y) it carries no shear and forgets its strain; it heals when M_s < 1 | H16 has no law | — | the face rule is varied | his law |
| D11 | μ_s = ρ_τv_s² (CM), not αP_c (NG) | H22; it keeps his v_s as the wave speed | — | a factor 2 in μ_s is √2 in time | his answer |
| D12 | swirl cut off smoothly at a finite radius in some runs | an infinite line has infinite angular momentum; a closed loop does not | closed loops | measured | rung 2 |
| D13 | for a tube of radius r_t, the curvature pressure is balanced at r_t | he gives it only for a sphere of radius r_c | H18 | radius only, not swirl | his formula for a tube |

## 3. Questions for him, and our default

| Question | Default |
|---|---|
| Is the tube empty (H1) or a stream (H2)? | both |
| Does the wall slide freely (H9) or grip the medium (H10)? If it grips, what keeps it turning? | free; and driven, reporting the work it costs |
| Is h/M a flow of material or of phase (H5, H6)? | both |
| What does the medium do at α_s = 0: no viscosity (H13), infinite viscosity (H14), infinite inertia (H12), or no stiffness (H15, H16)? | all but H14, which can only couple the swirl more strongly |
| Which pressure holds the cavity open: spin against P_c (H17, H19) or curvature against 2πP_p (H18)? | both |
| Is μ_s = αP_c or 2αP_c (H22)? | 2αP_c |

## 4. Amendments to the preregistration

**CA-1 (2026-12-11 07:38 EST, rung 0w, before any 0w run).** Added variant **em**: shear waves with his inertia αρ_τ (H28), so that they travel at c, for the modes that are pure shear (cylinder along the axis, sphere toroidal), with constant moduli and with both profiles, all with relaxation. Reason: it is his statement about propagating waves, found after the freeze, and it can only help reading W. Its declared modes (m ≤ 3, l ≤ 2) count towards CQ2 like the others. Seen: no rung 0w result; of rung 0b only the progress line of two runs.

**CA-2 (2026-12-11 09:56 EST, rung 0b, after seeing 123 of 668 runs).** A validity rule the frozen text lacks. Laws S and Q tie the stiffness to the local speed, so strain stored while soft is stressed again when the medium stiffens: the law itself makes energy. In partial results the energy books of some S and Q runs are off by up to 1e5 of the starting energy, while K and Y stay below 1e-2. Rule: a run whose books (energy now + losses − work done on it) exceed the starting energy by more than 10 % is **void**, whatever its class. Laws I and N are exempt, because their books leave out the inertia and the viscous loss they add. Void runs count neither as survival nor as a kill. Seen when written: those books, and that the vs- cases spin down while several hM cases do not.

**CA-3 (2026-12-11 09:56 EST, attacks 1 to 3 of [READINGS.md](READINGS.md), before any of them was run or derived numerically).** Common to all: a survivor whose protection was put in by hand is **undecided**, not survived.

- **Attack 1, frozen twist, no flow.** Quantity: shear stress held at the wall, and elastic energy, over their start. Classes as in section 2 of the preregistration (persists, slowly dying, fails under 20 τ₀). Readings: (a) twist held by a gripping wall; (b) twist around a free wall; (c) a hollow dislocation (H31); each under H20 as an equation; and (d) the same under relaxation by place (H32). Also stated for each: does it carry angular momentum? A spin of ħ/2 is his claim, so a reading with none has lost the spin even if the twist stays.
- **Attack 2, wave inside the cavity.** Sphere of radius r_c, modes l = 0 (his j₀), 1 and 2, his compressible medium with relaxation, for the neutron (r_c = 0.21 fm) and the electron (r_c = 386.16 fm). What fills the inside: (a) nothing (H1); (b) his medium, continuous across r_c; (c) a stream at α_s = 0 (H2, H15) or incompressible (CM l.266); (d) his medium, with a gap so that both faces are free (H9 on both sides); (e) his medium in normal contact but slipping; (f) his medium on both sides with α_s² = \|1 − (r/r_c)^(±2)\|, zero on the wall, from H3 with a stream turning rigidly inside and H5 outside, with a floor δ on α_s² taken to zero. Alive: Q ≥ 100 at a frequency within 10 % of c/r_c, πc/r_c or 4.4934 c/r_c. Dead: Q < 10 or no mode. (d) is sealed by assumption: at best undecided. (f) is undecided if its Q depends on δ without limit, or if the swirl that makes α_s vanish is one that rung 0b kills. Reported for each: does the mode carry angular momentum (l = 0 cannot)?
- **Attack 3, no relaxation (OURS: it drops his damping).** t_r → ∞. Rung 0b: the 11 cases with laws K, I and Y, three extents, at 800 shells (K also at 1600), same classes. T equals K here, N has no t_r, S and Q are covered by CA-2. Rung 0w: the declared modes with t_r → ∞ for constant moduli, both profiles and the em variant, same windows and marks.

**CA-4 (2026-12-11 10:07 EST, stop rules for rung 0b and attack 3, after seeing 136 of 668 runs).** The cavity counts as closed below 1/100 of its starting radius (the code had 1/1000, which the frozen text does not give). A run whose energy exceeds ten times its start stops and is void (CA-2). A run stops after 1.5 million steps and is called unfinished. Seen when written: under law I the over-limit swirl winds the medium up and its tension shrinks the cavity to 1/250 by about 6 τ₀ while the step size falls without end; S and Q runs that make energy run away. Finished runs are kept; the smallest radius any of them settled at is 1/27, so the new threshold changes none of them except by closing sooner.

**CA-5 (2026-12-11 15:03 EST, paper check of the one survivor, before it was computed).** The survivor of rung 0b is Γ = h/M as a material flow, which yields his medium out to r_c/√α = 2.46 fm around a straight line. Check, for closed loops of his sizes: a ring of tube length L_n (radius 1.2905 fm), his neutron trefoil `n` and proton `p`, all with Γ = h/M of their own mass and a hollow tube of radius r_t. Velocity: Biot–Savart of the centre line (closed loop, no images), medium only outside the tubes. α_s² from H3: (i) all of \|u\| counts as material shear, α_s² = 1 − \|u\|²/v_s² (as in rung 0b); (ii) the part along the nearest strand counts as longitudinal, α_s² = 1 − u_∥²/c² − u_⊥²/v_s². Code check first: a long straight line must yield to 2.46 fm within 2 %.

**The survivor stays alive for that knot only if both hold:**
- **S1, stressed medium between strands:** for every pair of strands at a local closest approach whose walls are apart, the segment between the walls contains unyielded medium (α_s² > 0).
- **S2, a sheath and not a blob:** the yielded region is thinner than half the closest wall-to-wall gap around every tube, so each tube has its own sheath.

**It dies for that knot** if S1 fails at any gap where the walls are apart. Then no stressed medium separates the strands, the knot is one yielded blob, and nothing in the medium carries its knottedness. Contact points with zero gap (the neutron's throat, by his construction, NG l.306) are reported apart and decide nothing. Reported beside the marks: the yielded volume over the volume of the sphere of radius R_max, the number of connected yielded regions, and the farthest yielded point. The ring has a single gap, across its hole.
