# amtflow: a plan for his cavity wall, forward first and then in reverse

Drafted 2026-12-11, UNRATIFIED. Nothing here has been run. It follows [HANDOFF.md](HANDOFF.md), [ELASTIC.md](ELASTIC.md) and [SOLVER.md](SOLVER.md): smooth cores bonded to his medium radiate away as shear waves within about 4 τ₀ (τ₀ = 0.37758 fm/c), so the missing piece is the cavity. The graph is [task-cavity](../../.tasks/task-cavity.md).

Sources at upstream `02617fb`, as in [GOVERNING.md](GOVERNING.md): CM (Cavitation Mechanics), NG (Nuclear Geometry), PP (Preprint), CS (Cheat Sheet), lean. Tags: **HIS**; **HIS-R** (his words, our reading); **OURS**; **SILENT**; **CONTRA** (he says two things). Literature citations are from memory; check before using a number.

**Corrected 2026-12-11** after checking every quote against his files: eight points in §1 and §2 misread or missed him. The corrected reading is in [CAVITY-LEDGER.md](CAVITY-LEDGER.md), which overrides §1, §2 and the first table of §6. Most important: he also says the wall grips and shears the medium (NG l.470–472), the material moves at v_s while the *phase* moves at c (CS l.2759–2762), and α_s multiplies the acceleration (CS l.2703).

## 1. What his cavity is

| Question | What he says | Status |
|---|---|---|
| What is inside? | "A hollow cavitation core contains zero internal matter" (CM l.300); "the evacuated cavity interior carries zero intrinsic mass" (NG l.472). But also: a standing strain wave j₀(kr) regular at the centre fills r < R (CM l.578–597); a stream "carrying fluid of density ρ_τ at velocity u_mat" runs along the tube and chokes at v_s in the throat (CM l.631, l.821; CS l.4651); the core is "incompressible" and "yielded" (CM l.266; PP l.518) | **CONTRA.** Two readings: **C1 void** (empty, P_in = 0) and **C2 yielded channel** (medium at α_s = 0: no static pressure, no shear rigidity, flowing) |
| When does the medium cavitate? | When α_s → 0: α_s² = 1 − (v₀² + \|dh\|²)/c² − (v⊥² + r_Ω²Ω²)/(αc²) (PP l.155). For a vortex at rest, when the material shear speed reaches v_s = √α c (CM l.199–200; PP l.1079–1086; lean `topological_phase_lock_cavitation`, `generalized_cavitation`) | **HIS** |
| Wall condition | Flow tangent: u·n = 0 (CM l.228; NG l.651). Zero traction: σ_tot·n = 0 (NG l.651). Shape residual: −P_c√(1 − ΔP/P_c) + 2μ_s ε_dev,nn + ½ε_τ\|∂_nΦ\|² − ½μ_τ⁻¹\|Ω∥\|² = 0, ΔP = −P_c∇·ξ + ½(P_c/c²)\|v\|² (NG l.637–654). Wall speed \|u_wall\| ≤ v_s (NG l.472) | **HIS**, for a static problem |
| Slip or no slip? | Not stated. Zero traction means the wall drags nothing. ν_eff = α_s ν_visc → 0 at the wall (CM l.1031) | **HIS-R**: free slip |
| Surface tension or surface energy? | None. The medium has "membrane tension" and "bending stiffness", the operator ∇² − r_c²∇⁴ (CM l.236–247; PP l.788–812), a property of the bulk whose length r_c is the particle's own radius | **SILENT** on a surface term |
| What holds it open? | An "outward biharmonic curvature pressure" P_curv = ħc/(4πR⁴) against a bag pressure, P_curv(r_c) = 2πP_p, P_p = m⁴c⁵/(8π²ħ³) (CM l.249–266; CS l.2974–2996). P_p is built from the particle's mass, so the balance returns r_c = ħ/mc for any m. It does not select m. Separately: tangential flow needs only "the centripetal deflection ρ_τu²/R" (CM l.228), which is Kelvin's hollow-vortex balance | **HIS**, but circular. **HIS-R**: Kelvin's balance, swirl against ambient pressure |
| What sets the radius? | r_c = ħ/mc where three conditions meet: u_mat = v_s, the pressure balance, and incompressibility (CM l.264–266). In depleted ambient pressure r_c = r_c,0/α_s (CM l.269–283). For the trefoil the tube radius is r_t = r_c/√3 (NG l.306) | **HIS**; m is an input |
| Wall speed | v_s (CM l.264; NG l.472). c: "v_φ = c r_c/r ⟹ Γ = 2πr_c c" (CS l.2878; CM l.562). √2 c: where NG l.637's ΔP reaches P_c | **CONTRA** |
| How circulation threads it | Outside, irrotational: u_φ = v_s r_c/r (material), v_phase = c r_c/r (CM l.562). Γ = ∮λ∇β = h/M (NG l.469). Also ∮ over C∥ = h/M along the tube (NG l.646) | **CONTRA** on which loop and which speed. Fact of ours: outside a closed tube the flow is irrotational, so the only free circulation is around the tube; along the tube it is Γ times the linking number of the path with the core |
| Is the swirl a flow or a wave? | u_mat is "the local speed at which the medium oscillates across amplitude ξ₀", the net transport being the Stokes drift αc (CM l.122–133). Elsewhere a steady circulation (CM l.562) and "a rigid gyroscope" (NG l.472) | **CONTRA**: **F** steady flow, **W** circulating wave |
| Does the wall move? | Radially by Besant–Rayleigh and Keller–Miksis, which radiate when ΔP_wall ≠ 0 (CM l.217–223, l.566–570). The nucleon problem is static, ∇·σ = 0 (NG l.647). No law for a general moving wall | **HIS** for a sphere; **SILENT** otherwise |
| When does it heal? | A void without spin collapses in 0.915 R₀√(ρ_τ/P_c) (CM l.223). Curl-free cavities decompress in 1.6e-22 s (CM l.1064). No rate law for α_s recovering | **HIS** for the spinless case; **SILENT** otherwise |
| Medium outside | Navier–Cauchy solid, v_s²/c² = α, Maxwell relaxation t_r = r_e/c; solid for r < r_e = 2.82 fm (CM l.141–165, l.829; NG l.316, l.404). Yet with Γ = h/M the swirl exceeds v_s out to r_c/√α = 2.46 fm, where his own rule says the medium has yielded | **CONTRA**: solid or yielded inside 2.5 fm? (ELASTIC question 2) |

**His electron.** "A single circular torus (1 lobe) that bends uniformly around a single centre", sealed alone because its boundary sits at a Dirichlet root j₀(kR) = 0, x₁ = π, R = r_c,e = 386.16 fm; the muon and tau are x₂, x₃ (CM l.590–597, l.932–938). Elsewhere a sphere with two polar nodes and equatorial circulation (CS l.2901). Spin ½ħ from the Cauchy–Stokes split (CM l.396–417). Charge −1 as a winding number (CS l.3489). He gives no minor radius, no equation of motion, and no statement that it translates. **HIS** for the radius and the root; **SILENT** on the shape's second length; **CONTRA** sphere or torus. It is simpler than a trefoil only if read as a hollow vortex ring, and a ring moves through the medium (Hicks: U = Γ/(4πR)[ln(8R/a) − ½]).

## 2. The readings we carry

Declared now, run as grids, never chosen by outcome:

- **Interior:** C1 void, C2 yielded channel.
- **What circulates:** F flow, W wave.
- **Amplitude and wall:** Γ = h/M with the wall where u = c (Kelvin with P_c = ½ρ_τc²; radius exactly r_c); or the material circulation with the wall where u = v_s (Γ = 2πa v_s, a = r_c or r_t).
- **How α_s enters the medium:** μ_s constant (as M3e); μ_s and η scaled by α_s (CM l.1031 for η; ours for μ_s); medium yielded (no shear rigidity) wherever M_s ≥ 1.

One classical fact anchors all of it. Kelvin's hollow vortex (1880), void inside and irrotational swirl outside, balances at ½ρU_wall² = P_ambient. With his P_c and Γ = h/M this gives U_wall = c and a = ħ/Mc. His "three conditions at r_c" are that balance.

## 3. The forward model: a ladder with known answers

"Start from the stable proton" assumes the thing under test. Each rung below asks whether a stationary state exists and persists. The criteria are stated here, before any run, and go into the preregistration (§6).

"Persists" means: wall circulation ≥ 0.9 of its start at 100 τ₀, a fitted half-life ≥ 1000 τ₀, and size drift ≤ 5 %. "Fails" means a half-life under 20 τ₀. Between the two is "slowly dying", reported as such.

| Rung | System | Known answer (checks our code) | His-medium question | If it fails |
|---|---|---|---|---|
| 0a | Hollow line vortex, ideal fluid, 1D radial plus linear modes | a = Γ/(2πU_wall); Kelvin's frequencies ω = (U/a)(m ± √m); a spinless void collapses in 0.915 R₀√(ρ/P) | none: code check | our bug |
| 0b | The same in his medium: Maxwell stress outside, his wall, each reading of §2 | Newtonian limit: a spin-down layer √(νt) grows from a traction-free wall. Elastic limit: a front at v_s. Bonded wall: M3e's decay | Does the swirl persist? Our estimate says no for constant μ_s: the 1/r swirl shears the medium at every radius, a free wall cannot supply the torque, and spin-down takes about a/v_s = 3.8 τ₀ at a = r_t. Only a yielded sheath can decouple it | **No steady material swirl around a cavity exists in his medium as written.** Reading F is dead. The 3D void programme is then not his nucleon |
| 0w | Cavity (cylinder m ≤ 3, sphere l ≤ 2) in his compressible medium: complex eigenfrequencies, with constant moduli and with his profile α_s = √(1 − r_c/r) (CS l.2739) | circumferential waves on a cavity in an elastic solid leak (Viktorov) | Is there a mode with Re ω within 10 % of c/r_c and Q ≥ 100? He claims no radiation at a Dirichlet root (CM l.590) | Reading W is dead too if Q < 10 for all |
| 1 | Two hollow tubes in cross-section at his throat spacing (n: 2r_t, walls touching; p: 2.27r_t), and one tube in a strain | hollow vortex in strain and hollow pairs: exact shapes and a critical strain (Llewellyn Smith & Crowdy 2012; Pocklington 1895) | Do two free walls stay apart for 100 τ₀? | His neutron, fixed at self-contact (NG l.312), cannot be one clean tube: it needs a contact rule he has not given |
| 2 | Hollow vortex ring, axisymmetric | Hicks's speed; Pocklington: stable | Persists in his medium? | closed tubes fail even without knotting |
| 3 | His electron: the ring family scanned in R/a, his constraints imposed together (wall speed, Γ, envelope r_c,e) | none | Does a steady solution meeting all his constraints within 5 % exist, stable to m ≤ 2? Report its speed through the medium | his simplest particle is not an equilibrium of wall plus medium; rung 4 becomes exploratory |
| 4 | Neutron and proton trefoils, 3D | thin torus-knot filaments are steady and (2,3) is stable (Kida 1981; Ricca, Samuels & Barenghi 1999) | One smooth trefoil tube, no wall contact, within 5 % of a rigidly moving copy, for 100 τ₀? Then in his medium: energy loss under 1 % per 10 τ₀? | the nucleon as a cavity knot is not stationary; the reverse search has no target |

Rungs 0a–0w are 1D and take seconds to minutes. They decide whether anything above them is worth building.

## 4. Method

| Option | Thin tube (r_t = 1.5 % of L) | Free surface | Elastic stress outside | Knot-type change | Cost |
|---|---|---|---|---|---|
| Hollow-core slender filament (Biot–Savart with the hollow cut-off) | exact in the limit | implied, not resolved | no | no | seconds; differentiable |
| **Boundary integral on the wall** (potential flow outside; Baker, Meiron & Orszag 1982) | resolution lives on the surface: 720 × 16 nodes | sharp, exact conditions | no (ideal exterior); linear elastostatics only, which would hide radiation | no; stops at wall contact | estimate: 1–4 s per step on tosh in float64; 0.5–2 h per 100 τ₀ |
| Wall-fitted grid (radial, cross-section, axisymmetric) | by construction | sharp | yes, full Maxwell stress | no | minutes; rungs 0–3 only. In 3D the tube coordinates end where strands meet: at the wall itself for the neutron |
| Level set or volume of fluid, ghost-fluid void | 8 cells per r_t needs 264³ in 4 fm | sharp-ish | yes | yes | new finite-difference solver; days to build |
| Phase field | interface 3–4 cells: 12 cells per r_t, 400³ | diffuse | yes | yes | at tosh's memory limit |
| Our spectral solver with a compliance field (medium yields where α_s → 0; no interface) | 8 cells per r_t at 256³ | none: models C2, not C1 | yes (M3e's logarithmic form) | yes | reuses M3e; hours per run at 256³ |
| Spectral solver with a penalised void | — | penalisation makes walls no-slip: wrong condition | — | — | rejected |

**Primary: a sharp wall.** Wall-fitted grids with the full Maxwell exterior for rungs 0–3, where they are exact and cheap; the boundary-integral method for rung 4 in the ideal limit, where it is time-reversible (needed in §5) and puts all resolution on the wall.

**Independent cross-check: the compliance field in the M3e solver.** A volume method on a fixed grid sharing no code with the primary. It is the only option here that has radiation, the medium's stress and topology change together, and it tests reading C2. Its moduli law is fixed by rung 0b before it sees a knot.

The slender filament is kept as a third, cheap check of the ideal limit and as the differentiable model for §5.

A sharp wall with his medium outside in 3D is not planned. It is built only if primary and cross-check disagree at rung 4.

**Hosts.** tosh (GTX 1080): boundary integral in float64, compliance-field runs to 256³. cake (M4): wall-fitted 1D–2D work in float64 on CPU, a second boundary-integral instance as a hardware check, 256³–320³ field runs that need its 24 GB. gold: nothing, including the 1D rungs.

## 5. The reverse part

**What reversal cannot do.**

- His Maxwell relaxation and any viscosity lose information. Integrated backwards they amplify every short wave without bound. No backward runs at M1–M3e.
- In the ideal limit with a free wall the equations reverse exactly. But there Kelvin and Helmholtz hold: every material loop keeps its circulation and the tube keeps its knot type. Backwards from a trefoil is a trefoil at every earlier time. Reversal alone cannot un-make a knot.
- A trefoil tube also carries helicity Γ²(Wr + Tw) ≈ −3.9Γ² (NG l.369), which the ideal flow conserves. A medium at rest has none.

**The steps that can make or change a cavity, in his texts.**

| Step | Where | What it changes |
|---|---|---|
| Cavitation: the medium opens where α_s → 0 | PP l.155, l.1079 | a hole; circulation around it is whatever vorticity flux it swallowed. Kelvin does not forbid this: no fluid surface spans the new loop |
| Compression → Tresca 45° slip plane → shear layer rolls into a closed vortex; the baroclinic term ∇ρ × ∇P | CM l.169–189 | creates vorticity |
| Lobe stretched to 0.95 fm fractures and pinches off a figure-eight meson | CM l.873–910; CS l.4665 | reconnection; lobe count |
| β decay: "strand reconnection" changing Lk by +½ across a 246–250 GeV barrier, pinching off a second closed boundary (e⁻) and a twist wake (ν̄) | CM l.996, l.1023; NG l.1617–1622 | linking, charge |
| Collider cascade: eddies stretch and split until fragments cool to Re_c = 2 | CM l.1048–1050 | everything |

None of these comes with an equation of motion. Each is a rule we would have to implement, so each implementation is a ledger entry (§6).

**What must balance.** Charge: exterior Gauss conservation, ΣQ constant, Q = 2(Lk − Lk₀) (NG l.497–505; CM l.812). Baryon number: the knot type (NG l.354). Also momentum (a knot has impulse), angular momentum (½ħ each), helicity and energy. So **no event can create one proton alone.** The smallest events his own laws allow are a mirror pair (n with n̄, p with p̄) from a deposit of energy, or n → p + e⁻ + ν̄ from an existing neutron. The targets of the search are those, never a lone nucleon.

**The search, in three parts.**

1. **Backward, where it is well-posed.** From a rung-4 state plus small perturbations, integrate the ideal boundary-integral model backwards until the first wall contact. The contact geometries are the only configurations from which a reconnection could have produced the target. This maps the doorway and proves nothing about what came through it.
2. **Forward ensembles.** Start from states with no knot in them, taken from his own scenarios: a compression pulse along a slip plane; two unknotted rings colliding; a smooth vortex blob over the cavitation speed; a lobe stretched past 0.95 fm. Run the cross-check solver, which can cavitate and reconnect, and classify the debris.
3. **Gradient search.** On the differentiable filament model with an explicit reconnection rule, and by adjoint where the forward model allows, adjust the initial state's few parameters to raise the score. The adjoint runs backwards in time and is well-posed even with dissipation.

**Score**, per closed cavity in the debris at time T: knot type right (0 or 1) × exp(−d), with d the sum of relative errors in Γ, tube radius, length, and the shape distance to his curve after the best rotation and scale. A candidate then has to pass rung 4's persistence test, and the event's conservation ledger has to close to 1 %.

**How we would notice it finding what we put in.**

- **No knot in, checked.** Initial states come from families that are unknotted by construction: zero helicity, every vortex line an unknot, zero net charge and impulse. An initial state that already holds a trefoil line is disqualified.
- **Round trip is not discovery.** Forward(backward(target)) returning the target shows only that the integrator reverses.
- **Mirror test.** From a mirror-symmetric start the debris must be mirror-symmetric. A lone left-handed trefoil means the pipeline is broken.
- **Parameter count.** The initial family must have fewer free numbers than the target curve (three shape numbers and a placement). Otherwise the search is encoding the answer.
- **Basin, not a point.** A hit counts only if a neighbourhood of initial states gives it (at least 10 % of a 1 % perturbation ensemble).
- **Held-out target.** Tune on the neutron; the same event family must give the proton with his proton numbers and no retuning.
- **Planted impossibility.** Ask the search for an event his conservation laws forbid, such as a lone proton. It must fail.

So the reverse idea can work only as "which allowed event, with partners, leaves this debris", and only after rung 4 shows the debris can persist.

## 6. No cheating

Nothing is tuned so that a knot survives. The readings of §2 are declared grids. Every departure from his maths gets a row in [`CAVITY-LEDGER.md`](CAVITY-LEDGER.md) with these columns: id; what we did; why it was necessary; what he says instead (file and line); how the answer depends on it (measured by a run with the alternative); how to remove it.

First entries, to be completed by [task-cavity-ledger](../../.tasks/task-cavity-ledger.md):

| Id | Deviation | Why | He says | Remove by |
|---|---|---|---|---|
| D1 | incompressible exterior | wall-fitted and boundary-integral methods need it | ν_P = 0.4963, P waves at c (NG l.404) | rung 0w is compressible; compare |
| D2 | wall moves as a material surface with σ·n = 0 | he has no law for a moving wall | Rayleigh and Keller–Miksis for a sphere (CM l.217, l.566) | his law, if he gives one |
| D3 | interior C1 or C2 | contradictory | §1 row 1 | his answer |
| D4 | Almansi (lower-convected) Maxwell rate, unstressed start | as ELASTIC | prints ∂σ/∂t only | sensitivity already ≤ 2.5 % |
| D5 | no charge, no Maxwell traction at the wall | the electromagnetic sector is not modelled | traction term concentrated 1170× at the proton's apices (NG l.657) | add Φ to the boundary-integral model |
| D6 | no biharmonic term | its length is the particle's radius, an input | ∇² − r_c²∇⁴ (CM l.236) | run with it as a declared reading |
| D7 | α_s coupling to μ_s | he couples only η | CM l.1031; "strain-hardening" (PP l.2288) | his answer (ELASTIC question 5) |
| D8 | reconnection and contact rules | none given | "brittle fracture", "strand reconnection" | his rule |

**Negative controls.** Each has an expected outcome stated in advance.

| Control | Must do |
|---|---|
| void without circulation | collapse in the Rayleigh time (he says so, CM l.223) |
| bonded (no-slip) wall | radiate like M3e's smooth core |
| wrong circulation: Γ × 0.5 and × 2 | settle at a different radius or not at all. If every Γ persists equally, quantisation is doing nothing, and we say so |
| μ_s = 0 | recover Kelvin exactly |
| `tref_x1` (trefoil shape, unknotted) and a ring at nucleon size | he says unknotted loops relax (CM l.965): must not outlive the trefoil |
| `uuu`, `ddd` (his closure rule fails them) | must not outlive `p` |
| mirror image | identical scalars |
| target swapped for a random closed curve of equal length | the search must do no better on his curve than on it, or his curve is not special |

**Draft questions for the new preregistration** (`CAVITY-PREREG.md`, to be frozen by [task-cavity-prereg](../../.tasks/task-cavity-prereg.md) before rung 0b; not frozen here):

1. CQ1: in which readings of §2 does a hollow line vortex persist (rung 0b)?
2. CQ2: does a cavity in his medium hold a high-Q circulating mode near c/r_c (rung 0w)?
3. CQ3: do two walls at his throat spacing stay apart (rung 1)?
4. CQ4: does a ring, and his electron, exist as a steady state (rungs 2–3)?
5. CQ5: are the n and p trefoils relative equilibria, and does either outlast the other beyond the same-kind and grid floors (rung 4, with the swaps of PREREG §7.3)?
6. CQ6: does any allowed, unknotted initial event leave a persistent trefoil pair, under the checks of §5?

PREREG's noise floors, mirror rule, amendments and SYNTHETIC rule carry over. Its lessons too: A-005 to A-007 were written after results, so this one is frozen before rung 0b and the tracker tolerances are set from rung 0a.

## 7. First day, order, go/no-go, and what only Binyamin can settle

**Day one: rung 0, the experiment that can kill the idea.** A 1D radial solver in float64 for a hollow line vortex: swirl u_φ(r,t), shear stress σ_rφ(r,t), wall radius a(t); his Maxwell law outside; wall traction-free and at zero static pressure; the readings of §2. First 0a against Kelvin and Rayleigh. Then 0b at a = r_t and a = r_c, to 100 τ₀. Beside it 0w: the eigenfrequencies of a cavity, by root-finding. Both run on cake or tosh in minutes. The preregistration is frozen before 0b.

- **G1 (end of day one).** If no HIS-only reading persists at 0b and no high-Q mode exists at 0w: stop building. Write the result for Binyamin with the first three questions below. Rungs 1–4 run only in the ideal limit, labelled exploratory. If a reading persists: it fixes the wall and moduli law for everything after.
- **Then:** rung 1 (contact) and rung 2 (ring) in parallel; the compliance-field level in the M3e solver, checked against rung 0b; rung 3.
- **G2.** Rung 2 fails in his medium: stop before 3D. Rung 1 fails for the neutron only: go on with the proton and record the neutron as needing his contact rule.
- **Then:** boundary integral in 3D, checked on the ring; rung 4 for p, n, p_med and the controls; the cross-check on the same.
- **G3.** No persistent trefoil in either method: no reverse search. Report.
- **Then:** the conservation ledger for events; backward runs to first contact; forward ensembles and the gradient search with every check of §5.

**Only he can settle. The default keeps us moving.**

| Question | Default |
|---|---|
| Is the tube empty or a yielded stream? | run both |
| Is the swirl a material flow at v_s, a phase pattern at c, or a wave with drift αc? | run F at both amplitudes, and W |
| Does the medium lose shear rigidity where α_s → 0, and by what law? | three declared laws (§2) |
| Is the medium within 2.5 fm of a nucleon solid (De > 1) or yielded (M_s > 1)? | both |
| What is the law of motion of the wall? | material surface, zero traction |
| What happens when two walls touch (the neutron's throat)? | stop and record the contact; no merging rule |
| What is the electron's second length, and does it move through the medium? | scan R/a; accept a translating state and report U |
| What is the rule for reconnection and for β decay's half-twist? | none applied in the primary; the cross-check's reconnection is whatever its equations do, labelled |
| Is P_p a property of the medium or of the particle? | of the particle (as written); the medium has one ambient pressure P_c |

## 8. Risks

1. **Rung 0b may end it on day one.** Our estimate is that a steady swirl cannot coexist with shear rigidity around a traction-free wall. If so, the result is real and useful, but the user's reverse search has no target in his medium as written.
2. **His texts do not pick one cavity.** Void or stream, flow or wave, three wall speeds. We may find a reading that persists and have no way to say it is his. The ledger and the question list are the defence.
3. **The neutron starts at wall contact by his construction.** No sharp-wall method runs past contact without a rule he has not given.
4. **The reverse search invites self-deception.** Creation needs a rule (cavitation, reconnection) that we implement. A hit may be made by our rule. Hence the checks of §5, the held-out proton, and the planted impossibility.
5. **Cost of a faithful 3D model.** A sharp wall with his medium outside in 3D is beyond the week; the plan reaches it only through two cheaper methods that each lack something.
