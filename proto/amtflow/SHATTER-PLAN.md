# amtflow: the shatter model, a search plan

Drafted 2026-12-11, UNRATIFIED. Nothing here has been run. The user has set the model; this plan fixes its axioms, the space of "his formulas, slightly tweaked" we may search, what counts as matching our universe, and the order of work. It builds on [CAVITY-RESULTS.md](CAVITY-RESULTS.md), [READINGS.md](READINGS.md) and [CAVITY-LEDGER.md](CAVITY-LEDGER.md) (his statements H1–H34, our departures D1–D13). The graph is [task-shatter](../../.tasks/task-shatter.md).

**Extended and corrected the same day by [COLLIDER-PLAN.md](COLLIDER-PLAN.md), which wins where the two differ:** no shape is put in. Evidence runs start from generic flows with no cavity in them, and a cavity, ring or knot has to form by itself; a planted hollow vortex, ring or trefoil is an instrument check or a prior for the scheduler and decides nothing. So the planted runs of §4 and §7 below (S1 to S3) are probes, and the go/no-go is on that file's razors E1 and E3. The search is scheduled by information per wall-clock minute, and runs are kept in tiers. Axioms, axes, scorecard, knob rule and holdout rule stay as written here.

Sources at upstream `02617fb`: CM, NG, PP, CS as in [GOVERNING.md](GOVERNING.md). τ₀ = 0.37758 fm/c. Estimates below are marked as such.

## 1. Axioms (the user's, fixed for every variant)

| | Axiom | Where he says it | What of his conflicts |
|---|---|---|---|
| A1 | There is only a fluid: his AMT medium, nothing added | "a compressible, refractive continuum" (CS abstract); velocity v = dh + v⊥ + λdβ and the tensor built from it (PP l.105, l.203); Maxwell medium (CM l.828) | Three things he puts in by hand, which a fluid alone must produce or do without: Γ = h/M (H6; no equation enforces it, family D); the bag pressure built from the particle's mass (H18); the viscosity ħ/2M built from the particle's mass (H13) |
| A2 | Past its breaking point, De = 1, it shatters, and that cavitates | "An electron collision shatters the metric … when its kinetic state hits the glass transition (De = 1)" (CS l.1921); "triggering structural shattering" at v → c (CS l.1944); "the internal structure yields. The metric cavitates" (PP l.1082) | At De = 1 he also says the metric "freezes" into a solid (CS l.1888, l.2025; NG l.705): stiffer, not broken. Pinned down below |
| A3 | A cavity is a void. It has no edge to grip: its surface slips perfectly | H1 (CM l.300; NG l.472); H9, σ·n = 0 (NG l.651) | H2 (a stream inside); H10 (the wall "in continuous mechanical contact", shearing the medium, NG l.470–472) |
| A4 | The flow at the void's surface goes at c, the universal limit | P_c = ½ρ_τc² is the kinetic energy density "maximized to the acoustic phase limit (c)" (PP l.131), so a void opens by Bernoulli where u = c; Γ = 2πr_c c (CS l.2878; CM l.562); h/M as circulation (H6); irrotational flow is his dh, bounded by c, and the outside of a cavity is irrotational (PP l.105, l.155; CM l.559) | H4: material circulation is "bounded by the shear cavitation limit" v_s, M_s > 1 does not occur (CS l.2526–2535). H5: c is the phase speed, v_s the material speed (CS l.2759). NG l.472: \|u_wall\| ≤ v_s. The axiom takes H6 over H4 and H5 |

**Which criterion is the breaking point?** He uses "De" for five quantities and treats them as one:

| Form | His formula | Where |
|---|---|---|
| state | De = α/α_s, so De = 1 ⟺ α_s = α, and α_s → 0 ⟺ De → ∞ | CS l.323, l.2025 |
| place | De = r_e/r | CM l.957; NG l.316 |
| rate | De = t_r/t_obs = Ω t_r | CM l.957 |
| energy | De = αE/m_ec² | CS box 15 |
| boost | De = αγ | CS l.1919 |

So in his algebra shattering (De = 1, α_s = α) comes just before cavitation (α_s → 0). Around a swirl the two surfaces differ by 3 parts in 10⁵ of the radius: one surface in practice. But the five forms are different local tests in a simulation, and they disagree by orders of magnitude between the electron and the nucleon (our arithmetic, Γ = h/M, wall at c):

| Where the medium is past the breaking point | neutron (r_c = 0.210 fm) | electron (r_c = 386.2 fm) |
|---|---|---|
| state, all swirl counted as shear (α_s² = 1 − u²/v_s²) | out to 2.46 fm | out to 4520 fm |
| state, irrotational swirl counted as dh (α_s² = 1 − u²/c²) | at the wall only | at the wall only |
| rate, t_r × shear rate ≥ 1 | out to 1.09 fm | nowhere: 2α at the wall |
| place, r ≤ r_e = 2.82 fm | the whole nucleon | none of it: the wall is 137 r_e out |

**Pinned down:** the breaking point is a local test on the medium's state, with threshold De = 1 in the form chosen on axis L1 below. His default is the state form with his α_s. The void is where the medium has shattered **and** its pressure has fallen to zero (axis L8). A sharp requirement follows: one law has to let an electron-sized and a proton-sized cavity both persist.

## 2. The latent space

The axes we may vary. "His" marks his own value. A variant is one choice per axis. Every choice off his value is a **tweak** and gets a row in `SHATTER-LEDGER.md` (what, why, what he says instead, how the answer depends on it, how to remove it), written before its first run.

| Axis | What | His value | Declared range |
|---|---|---|---|
| L1 | breaking test | state form, De = α/α_s ≥ 1 | the five forms above; a Tresca form, largest shear stress ≥ k Π_shear (CM l.169); threshold De* ∈ {0.5, 1, 2} |
| L2 | what loads α_s | CM l.199: swirl against v_s. PP l.155: dh against c, rotation against v_s | all shear; irrotational part as dh (follows from A4); split by local vorticity |
| L3 | what shattered medium does | "yields" (PP l.1082), no law. η → α_s η (H13); μ, K → α_s² (H15); inertia ρ_τ/α_s (H12); viscosity diverges (H14) | Y no shear stress and strain forgotten; T; Q; I; H14 as a variant expected to fail |
| L4 | healing | silent; α_s is a function of the local state, so at once (H26) | at once; after t_heal ∈ {0.1, 1, 10} t_r; never |
| L5 | relaxation | t_r = r_e/c as an equation (H20); or by place, solid inside r_e (H32) | t_r × {¼, ½, 1, 2, 4}; by place; none |
| L6 | shear modulus | μ_s = ρ_τv_s² = 2αP_c (CM l.154) or αP_c (NG l.632) (H22) | × {½, 1, 2} |
| L7 | compressibility | K = 2P_c = ρ_τc² (CM l.153); K_local = α_s²K (H15) | incompressible (control); linear K; K softening with α_s |
| L8 | pressure law and the wall-speed rule | P_static = α_s²P_c (PP l.155); or P_c√(1 − ΔP/P_c) with ΔP = ½(P_c/c²)v² (NG l.637) | Bernoulli with P_c = ½ρc² (wall at exactly c); NG's law (√2 c); linear-K gas law (1.18c); ambient P_c/ρc² ∈ {0.4, 0.5, 0.6} |
| L9 | inertia of shear waves | ρ_τ for trapped medium, αρ_τ for waves (H28) | both |
| L10 | his extra terms | curvature pressure from ∇² − r_c²∇⁴ (H18); hyperelastic C₁ (PP l.244); ρ_dyn inertia (PP l.506); field traction on the wall (NG l.654, Φ_mot undefined, H34) | each off, or on at his form with coefficient in {¼, 1}; traction only if he defines Φ_mot |
| L11 | α, as a control axis only | 1/137.036 | 1/100, 1/137.036, 1/200: is anything special at his value? Never fitted |

Not axes: A1–A4; the constants ρ_τ, c and t_r, which only set units; the circulation, size and shape of a cavity, which are initial conditions scanned to see what persists.

**Out of scope**, because it is not "his formulas, slightly tweaked": any new field (a phase, an order parameter, quantum pressure); surface tension; any constant per species; any forcing, tether or driven wall; a circulation quantum put in by rule.

Size of the space: about 10⁵ combinations. It is sampled, not enumerated: one axis at a time from two bases (his defaults; the day's survivor), then a seeded Latin-hypercube sample.

## 3. What "matches our universe" means

Only dimensionless targets count, because a fluid has no ħ in it. The unit map is his: r_e = c t_r = 2.818 fm. A cavity's Compton radius is Γ/2πc, measured.

Measured on a persistent structure: M = total energy/c²; Γ; S = angular impulse; handedness = sign of helicity; μ/Q = ½⟨r × u⟩ over the void's surface (his charge is a flux through the cavity boundary, NG l.497–511); size.

"Persists" means: for 300 turns of the wall, the fitted loss rates of energy, of impulse, and of the outer edge of any shattered region are indistinguishable from the ideal-fluid control on the same grid, or give a half-life above 10⁵ turns. Wall circulation alone is not enough: an inviscid sheath can keep it while eroding from outside.

| Id | Target | Value | Split |
|---|---|---|---|
| E1 | an unknotted toroidal void persists | yes | dev |
| E2 | it is chiral, and its mirror image behaves identically (e⁻, e⁺) | yes | dev |
| Q1 | quantised circulation: over a scan of Γ at fixed medium, only isolated values persist | at least one gap; half and double Γ fail | dev |
| Z1 | size of the stable unknotted void: Γ/(2πc · c t_r) | 1/α = 137.04 | dev |
| S1 | spin: S/(MΓ) | 1/4π | dev |
| C1 | charge as his winding number: handedness takes exactly two values, ±1 unit | yes | dev |
| G1 | electron moment: g/2 = M(μ/Q)/S | 1.0012 | dev |
| M1 | second, shorter-lived unknotted size: mass ratio to the first (muon) | 206.77 | dev |
| P1 | a knotted void (trefoil) persists | yes | dev |
| N1 | a second trefoil state of higher energy exists (neutron), with M_n > M_p + M_e | yes | dev |
| X1 | creation from unknotted flow gives mirror pairs only | yes | dev |
| H1 | m_p/m_e | 1836.15 | **holdout** |
| H2 | μ_p in nuclear magnetons, and μ_n/μ_p (his Darboux law, NG l.545, on the shapes that persisted) | 2.7928; −0.6850 | **holdout** |
| H3 | proton charge radius × m_pc/ħ | 4.00 (0.8409 fm) | **holdout** |
| H4 | (m_n − m_p)/m_e | 2.531 | **holdout** |
| H5 | one action for all: MΓ of the proton over MΓ of the electron | 1 | **holdout** |
| H6 | m_τ/m_e | 3477.2 | **holdout** |
| H7 | pair channels: opposite spins leave as two waves, parallel spins do not (Binyamin's positronium answer, [task-cavity-events](../../.tasks/task-cavity-events.md)) | yes | **holdout** |

A numeric target is **matched** within 5 % (H4 within 20 %), **near** within 30 %. Yes/no targets are matched or not.

Targets are scored on **species**: structures that formed by themselves in evidence runs, persist and recur (COLLIDER-PLAN §3). E1 and P1 name a toroidal void and a trefoil because those are his shapes; they are met by any persistent unknotted and any persistent knotted species, with the shape recorded.

Two facts to know before reading a score, both ours:

- A vortex ring without swirl has linear impulse and no angular momentum about its centre, and it is its own mirror image. So a plain ring scores zero on E2, S1 and C1 by theorem. An electron with spin and a sign needs swirl as well, which in an irrotational exterior a torus cannot carry. Spin has to live in the shattered region, where the medium is a fluid with vorticity.
- With one action for all, the proton and electron differ only by a factor 1836 in size, and an ideal fluid has no scale. The mass ratio can only come from the medium's own length c t_r. H1 is therefore a test of the breaking law, not of the knot.

**Knobs against targets.** k = the number of axes off his value (a continuous axis set between its declared grid values counts 2). m = dev targets matched.

- A variant is **kept** only if m ≥ k + 2, and E1 is among them.
- A variant goes to a **holdout gate** only if m ≥ k + 3 and it passes every control of §6.
- At a gate, holdout targets are evaluated once, by someone other than the search (the orchestrator), from stored runs. It **passes** with at least three holdout matches, including H1 or H6 and including H2.
- Every look at holdout is logged. After a failed gate, variants descended from that one may not return for the same targets with fewer than two new dev matches.
- A variant that matches dev with k ≥ m is reported as overfit and dropped.

## 4. Order, cheapest first

| Stage | What | Cost (estimates) |
|---|---|---|
| S0, paper | the breaking-test table of §1 checked; a compressible hollow vortex solved exactly under each L8 law (wall speed, radius, density at the wall); the erosion bound: with any viscosity acting where the swirl shears, life is about Γ/(4π²ν) turns (3000 for the electron at his Maxwell viscosity), so only variants with no dissipation in the steady state can persist; the solver worker's sheath check on a ring and knot (CA-5) | hours, no machine |
| S1, line | the 1D radial code, made compressible, across the latent space: both bases one axis at a time, then 2000 sampled variants. Per variant: sizes a/c t_r over four decades (does an electron-sized and a proton-sized cavity persist, and nothing between?), Γ × {¼, ½, 1, 2, 4} (Q1), the controls of §6 | 1–5 min of one core each; 18 cores on tosh and cake: about 10⁴ runs a day |
| S2, ring | axisymmetric (ρ, z) with poloidal flow and swirl, for the variants kept by S1: a toroidal void, plain and with swirl, relaxed to a steady state if one exists. E1, E2, Q1, Z1, S1, C1, G1, M1 | minutes to an hour per run on the GTX 1080 |
| S3, knots | 3D, for variants that hold a ring: trefoil voids. The shape is found by relaxation from a family (size, pitch), not taken from his L and r_t: a tube of radius r_c does not fit his trefoil, whose strands are 2r_t = 1.15 r_c apart. P1, N1, then the first holdout gate | hours per run at 384³ on tosh (estimate; a finite-volume code is lighter than the spectral one) |
| S4, creation | smooth, unknotted flows pushed past De = 1: two jets or two rings colliding, a converging compression pulse, a shear layer (his Tresca roll-up, CM l.169–189). Axisymmetric first, where a mirror-symmetric collision can only make mirror pairs, then 3D for knots. Does cavitation form rings or knots by itself? Do the conserved quantities force partners? X1, H7 | axisymmetric: as S2. 3D: as S3 |

S4's axisymmetric part needs only S2's solver and one kept variant, so it starts beside S3.

Partners, from his texts and his answer: charge by exterior Gauss conservation (NG l.497–505), linking, impulse, angular momentum, helicity. Two waves meeting can make only an opposite-spin pair. The same rule holds for p with p̄.

## 5. Numerics

**What a wall at c changes.** The medium's own signal speed is c, so near the wall the flow is transonic and density varies at order one. The incompressible codes (the 1D shell code, the spectral solver, M3e) cannot be used as they are. The equations become compressible: mass, momentum with pressure from L8, his Maxwell stress, and the breaking test as a local field.

**The cheapest faithful void.** A pressure cut-off: where the medium has shattered and its pressure would go negative, it carries none, and its density falls towards zero. This is the standard cut-off cavitation model of compressible codes. No interface is tracked. The void's shape is wherever the medium has let go, which is the user's picture; it slips by construction, because nothing is there to carry stress; and it opens, closes, splits and merges without a rule of ours.

| Stage | Solver | Reuse |
|---|---|---|
| S1 | 1D radial, Lagrangian shells, float64: no advection, so no numerical friction | `cavity/radial.py`: add radial compressibility (shells no longer keep their area), the L8 pressure laws, the L1–L5 options as fields |
| S2, S4 | axisymmetric (ρ, z), finite volume, a Riemann solver that keeps density positive next to a void, a stretched grid (the electron's cavity is 137 c t_r wide) | the solver worker's attack-5 design for the medium and the compliance field; add poloidal velocity, density and the pressure cut-off |
| S3, S4 | the same scheme in 3D, on the GPU | grid, streams and instruments of `amtflow`; core lines become void surfaces |

**The numerical floor.** A fixed grid smears the slip surface and so brakes the swirl. Each grid therefore runs the ideal hollow vortex first (Kelvin's radius and frequencies in 1D; Hicks's ring speed in (ρ, z)), and its spin-down there is the floor. "Persists" is always measured against that floor, at two grids. Checks carried over: Rayleigh collapse of a spinless void; the 1D line as the limit of a large ring; the day's kills at v_s reproduced by the compressible 1D code with the wall forced to v_s.

Hosts: tosh for GPU runs and half the 1D sweep; cake for the other half and float64 references; nothing on gold.

## 6. Guards

Negative controls, each with its outcome stated now:

| Control | Must give |
|---|---|
| no circulation | a void that collapses in the Rayleigh time; no structure |
| a medium that never shatters (L1 threshold at infinity) | no persistent cavity: today's kills |
| a gripping surface in place of A3 | spin-down like the bonded core |
| H14, viscosity diverging at the limit | spin-down, faster |
| wrong α on L11 | if the scorecard is as good at 1/100 and 1/200, nothing ties the result to his constant, and we say so |
| a planted wrong target: the scorecard with 1836.15 replaced by a random number in [500, 5000], and 1/α by one in [50, 500] | the search must match it no more often than the true one. If it does as well, the search is fitting noise |
| a planted impossibility: one charged structure created alone; a parallel-spin pair from two waves | never found |
| mirror-symmetric start | mirror-symmetric debris |
| rerun of every kept variant from a different seed and at the next grid | the same dev matches |

No knot, ring or circulation quantum is ever put in to be found: S4 starts from flows with zero helicity and unknotted vortex lines, checked.

**Progress is the gap to the scorecard.** After each batch: the best m − k so far, the count of dev targets matched by any kept variant, and the smallest distance to each unmatched numeric target. Stop rules: S1 stops when 500 new sampled variants raise none of the three; the whole search stops at a failed second holdout gate, or when no variant has m − k ≥ 2 after S2. A stop is reported with the map of what killed each region of the space.

A new preregistration, `SHATTER-PREREG.md`, freezes §1–§3 and §6 with tolerances before S1's sweep. The amendment and SYNTHETIC rules of [PREREG.md](PREREG.md) carry over.

## 7. Day one

1. **Paper (S0), morning.** The exact compressible hollow vortex under each L8 law. The breaking-test table. The erosion bound applied to every L3 option: which can have a steady state with no dissipation at all, and which are dead before any run. Read the solver worker's sheath result for the ring and knot.
2. **Ledger and freeze.** `SHATTER-LEDGER.md` with the axioms and one row per axis value; `SHATTER-PREREG.md` frozen.
3. **Compressible 1D code** from `cavity/radial.py`, checked against the exact compressible vortex, Kelvin, Rayleigh and today's kills.
4. **First sweep, afternoon and overnight:** both bases one axis at a time (about 60 variants × sizes × Γ scan × controls, about 3000 runs), then the sampled variants.

**Go/no-go after the first sweep.**

- No variant holds both an electron-sized and a proton-sized cavity: report which axis values kill, and stop before building S2.
- Variants hold cavities but none selects Γ or size: go on to S2 for the ring, with Q1 and Z1 recorded as failing, because selection may need a closed loop.
- A variant holds both sizes and selects something: S2 for it first.

**Risks.**

1. **Nothing quantises.** A fluid has no ħ. If no variant makes isolated circulations or sizes special, Q1, Z1 and every mass ratio stay unmatched, and the honest result is that the axioms need one more ingredient than a fluid.
2. **Persistence may be only slow erosion.** Any dissipation where the swirl shears gives a finite life. The persistence test is on global rates for that reason, and the paper bound comes first.
3. **Spin and charge need more than a ring.** By theorem a plain ring has neither. If swirl in the shattered region cannot be held, the electron targets fail together.
4. **A large space invites fitting.** The knob rule, the holdout custody and the planted targets are the defence; they cost matches we might otherwise claim.
5. **Numerical friction at a slip surface** can pass for physics, in either direction. Hence the floor on every grid.
