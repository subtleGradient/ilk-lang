# amtflow: alternatives while we wait, sliced

Drafted 2026-12-12, UNRATIFIED. Nothing here has been run. Written while Binyamin's reply to issue #117 ([CAVITY-NOTE.md](CAVITY-NOTE.md)) is pending and the first sweep (S1) runs. It widens [SHATTER-PLAN.md](SHATTER-PLAN.md) and [COLLIDER-PLAN.md](COLLIDER-PLAN.md); their rules on planted shapes, knobs, holdout, storage and scheduling stand. The graph is [task-alt](../../.tasks/task-alt.md).

**The user's objective, in order:**

1. **Reality is a hard filter.** A medium whose simulations are unlike our universe is cut away, however close it is to his theory.
2. **Among what is left, find the point least unlike his theory.**

The second never buys back the first. Everything marked "on paper" below is our expectation from the literature and from our own results, unchecked until its run. Literature claims are from memory.

## 1. The wider latent space

### The pile

Twenty media and rules, each added to be as unlike the others as we could make it. "His" marks what his own text names.

| | Medium | One line |
|---|---|---|
| M01 | his medium as written | Maxwell solid, α_s compliance, swirl bounded by v_s. Killed at rung 0b |
| M02 | the shatter model | his medium, a void, wall at c, a broken sheath. Running now |
| M03 | ideal compressible fluid with hollow vortices | Kelvin's vortex atoms |
| M04 | the same with surface energy on the void | one extra term |
| M05 | fluid with a single-valued phase (Madelung, Gross–Pitaevskii) | circulation comes in whole steps; a vortex core is empty by itself. His: "Madelung form" (NG l.807), diffusivity ħ/2m (NG l.1591), and his operator ∇² − r_c²∇⁴ (PP l.811) has the same dispersion form |
| M06 | the relativistic version of M05 (nonlinear Klein–Gordon) | one wave operator, one c |
| M07 | a unit-vector (director) field built from his Clebsch pair, with his Lagrangian ¼P_c(Û:Û − 4) | knotted textures with integer Hopf charge. His: "unit Clebsch spinor director", charge as its degree (CM l.812); action (PP l.668). Our [clebsch package](../clebsch/README.md) already holds charge-1 knots with it |
| M08 | a rotation field with its own inertia (Cosserat, micropolar) | the mechanical home of an asymmetric stress. His: "a micropolar Cosserat continuum" (PP l.159) |
| M09 | elastic solid with dislocations and disclinations, no relaxation | defects as particles. His: "incompatible strain … a phase defect" (PP l.518); "solid inside r_e" (H32) |
| M10 | the same as geometry: torsion (Einstein–Cartan, a "world crystal") | his: PP l.1770 |
| M11 | viscoelastic solid that fractures (cracks, phase-field damage) | "shatters" taken literally |
| M12 | two-phase medium with a diffuse interface (phase field) | a void with built-in surface energy |
| M13 | granular or jammed medium | grains, friction, dilatancy |
| M14 | his medium with a nonlinear yield law (Bingham, Tresca) | already axes L1 and L3 |
| M15 | his medium with a gauge field (a superconductor-like medium) | flux tubes; loops held open by a current ("vortons") |
| M16 | a medium with a frozen-in field (ideal magnetohydrodynamics) | knots cannot untie; helicity conserved. His: an "Alfvén" limit (CM l.201) |
| M17 | sine-Gordon chain | kinks in 1D; a known answer for almost every reality test |
| M18 | a lattice | atoms of space |
| M19 | a fluid with odd viscosity (handed by law) | lossless transverse stress, mirror symmetry broken in the law itself |
| M20 | a driven, dissipative medium (the expansion as the drive) | structures that exist because energy flows through them |

### The slices

Heads points away from our universe or toward more put in by hand. Tails points toward both.

| Slice | Heads | Tails | Heads examples | Tails examples |
|---|---|---|---|---|
| S1 a steady pattern | leaks | keeps everything | M01, M11, M13, M20; any viscosity where the swirl shears | M03, M05–M10, M17 |
| S2 how much charge or spin | any amount | whole steps, by topology | M02, M03, M04, M09 as a continuum, M16 | M05–M08, M15, M17 |
| S3 the medium's rest frame | shows: patterns do not contract, or are dragged | hides: one wave operator governs waves and patterns alike | M02, M03, M05, M13 | M06, M07, M17; M09 for screw defects |
| S4 waves | sound only | transverse waves at the limiting speed | M03, M05, M06 | M07, M08, M09, M15 |
| S5 handedness | none, or unprotected | handed structures that cannot change hand | a plain ring in M02–M06 | M07, M08, M09 (screw), M17 |
| S6 mirror symmetry of the law | the law itself is handed | the law is even, the structures are handed | M19 | all the others |
| S7 what a particle is | a hole, needing rules for its wall, contact and healing | a twist in a field, with no boundary | M02, M03, M04, M12 | M07, M08, M09, M17 |
| S8 turning | 2π brings everything back | only 4π does | M02–M06, M16 | M07 (odd charge), M08; his H30 |
| S9 lengths | none, or one per particle put in | exactly one, the medium's | M03 (none); M01 (ħ/2M, P_p) | M02, M05, M07 |
| S10 what is in it | more than the fluid's own variables | density, velocity and his Clebsch pair only | M15, M16, M08 | M02, M05, M07 |
| S11 why it lasts | a balance that must be tuned | it cannot unwind, and has a size it prefers | M02, M04 | M07 (with his cavitation wall), M17 |
| S12 grain | fixed directions | the same in every direction | M18 | the rest |

### Ranked: cheapest test, largest cut

| Rank | Slice | Test | Cuts |
|---|---|---|---|
| 1 | S1 leaks | on paper: does the steady state dissipate? Then 1D | about half the pile, including his medium as written |
| 2 | S2 any amount | on paper per family; one 2D run | every classical continuum without a phase |
| 3 | S4 sound only | on paper | every medium without shear or rotation waves |
| 4 | S3 rest frame shows | 1D and 2D: push a pattern to 0.3c, 0.6c, 0.9c | Galilean media, and media with two wave speeds |
| 5 | S8 turning | on paper (topology of the field), then 3D | scalar phases and plain rings |
| 6 | S5, S6 | on paper | achiral spectra; handed laws |
| 7 | S11, S7, S9, S10 | these measure distance and effort, not reality | none by themselves |

**Pairs make squares.** S1 × S2 leaves four cells, and only "keeps everything, whole steps" survives: M05–M08, M15, M17. Crossing with S3 and S4 leaves M07 and M08 (and M15, far from his text). The walls line up as a corridor, each naming the next ingredient:

- M02 has no whole steps → a **single-valued phase** (M05).
- M05 has nothing that stays put in 3D, no transverse waves and no 4π → a **second component**: his Clebsch pair as a director (M07).
- M07 may lack a 1/r² force and the mass ratio → a **gauge field** (M15), or something of his we have not read right.

## 2. Reality razors

The hard filter. Each is a yes/no test a simulation can fail. All apply to **species**: structures that formed by themselves in evidence runs and recur ([COLLIDER-PLAN.md](COLLIDER-PLAN.md) §3).

| | Razor | From the real universe | Test |
|---|---|---|---|
| RR1 | a pattern persists | electron lifetime > 6.6e28 yr, proton > 1e34 yr | no loss beyond the numerical floor; on paper, no dissipation in the steady state |
| RR2 | charge comes in whole steps, and all copies are alike | \|q_p + q_e\|/e < 1e-21; identical particles | only isolated values persist; species from different seeds agree within the floor |
| RR3 | exact mirror pairs | e⁺ and e⁻ masses equal to 8e-9 | the mirror image of a species is a species of equal energy and opposite charge |
| RR4 | charge and handedness conserved; creation in pairs | no electron decay; pair production | books of net charge close across collisions |
| RR5 | one limiting speed; moving patterns contract and slow | Michelson–Morley, Kennedy–Thorndike, Ives–Stilwell | width ∝ √(1 − v²/c²), energy ∝ γ, internal period ∝ γ, each within 2 % at 0.3c, 0.6c, 0.9c |
| RR6 | the medium cannot be detected from inside | no ether wind (isotropy of c to 1e-17); Newton's first law | a moving species is not slowed; a light clock built from the medium's own waves and a species-built rod reads the same at rest and moving |
| RR7 | transverse waves at the limiting speed, two polarisations | light | small transverse disturbances travel at the same c that limits species |
| RR8 | spin ½ | neutron interferometry: 2π flips the sign, 4π restores | the species' field admits it (on paper), and S/(MΓ) = 1/4π (S1) |
| RR9 | unlike charges attract, like repel, as 1/r² | Coulomb | interaction energy of two species against separation |
| RR10 | no preferred direction | Hughes–Drever | the same result turned on the grid |
| — | the scorecard | SHATTER-PLAN §3 | dev and holdout exactly as before; H1–H7 only at a gate |

**What dies cheaply** (on paper; ✗ dies, ✓ passes, ? needs the run):

| | RR1 | RR2 | RR3–4 | RR5–6 | RR7 | RR8 |
|---|---|---|---|---|---|---|
| M01 his medium as written | ✗ (rung 0b) | | | | | |
| M02 shatter | ? (one survivor) | ✗ expected (wall E5) | ? | ? (see below) | ✓ but at v_s, not c | ✗ for a plain ring |
| M03, M04 ideal fluid, with or without surface energy | ✓ | ✗ | ✗ | ? | ✗ | ✗ |
| M05 phase fluid | ✓ | ✓ | ✓ | ✗ for vortices | ✗ | ✗ |
| M06 relativistic phase | ✗ in 3D: loops shrink or run | ✓ | ✓ | ✓ | ✗ | ✗ |
| M07 director with his Lagrangian | ✓ expected (our clebsch result) | ✓ | ✓ | ✓ by construction, if run as a wave equation | ✓ | ✓ for odd charge (Finkelstein–Rubinstein) |
| M08 rotation field | ? | ✓ | ✓ | ✓ only if its wave speeds are equal | ✓ | ✓ |
| M09 solid with defects | ✓ without relaxation | ✗ as a continuum | ✓ | ✓ for screw defects, against v_s | ✓ | ? |
| M11, M13, M20 | ✗ | | | | | |
| M16 frozen-in field | ✓ | ✗ | ? | ✗ | ✓ | ✗ |
| M19 handed law | | | ✗ | | | |

One caution on RR5 for fluids. In a compressible fluid the flow around a moving body does contract by √(1 − M²) in the linear theory, with the sound speed as c. So M02 is not dead on paper there: the run decides.

His own Lean file states where his medium has a rest frame: a boost leaves the medium unchanged only if α_s = 1 (`lorentz_symmetry_broken`, FieldCalculus l.961). RR6 tests whether a loaded region can be told from inside.

## 3. Distance to his theory

A written convention, ours, frozen with this file's commit and changed only by amendment, so that it is not adjusted to favour a path.

**D = Σ w × s over his statements + additions.**

| Weight w | His statements |
|---|---|
| 8 | his axioms: one continuous medium with the tensor Û = S + A and compliance α_s (PP l.203); stress T̂ = P_c(Û − η) with ∂T̂ = 0; rest mass as the lock at α_s → 0; c as the limit and α as the modulus ratio; particles as topological structures with charge as a winding. And any statement proved in his Lean files that is central to these (`navier_stokes_momentum_conservation`, `bernoulli_energy_conservation`, `topological_phase_lock_cavitation`, `generalized_cavitation`, `relational_vorticity_wedge_identity`, `constitutive_stress`, `noether_translational_stress_conservation`, `lorentz_symmetry_broken`) |
| 4 | his laws and mechanisms: Maxwell relaxation (H20); the forms of De; his moduli; how α_s acts (H12–H15); the void and its wall (H1, H8, H9); Γ = h/M (H6); the swirl bound v_s (H4, H5); the trefoil nucleon; other Lean-proved statements |
| 1 | side constants and readings: the factor 2 in μ_s (H22), ν = ħ/2M, r_t = r_c/√3, a Poisson-ratio formula, a threshold's exact value |

| Size s | Departure |
|---|---|
| 0 | kept as written |
| ¼ | one of two statements of his that contradict each other is taken (a CONTRA row of the ledgers) |
| ½ | kept in form, with a constant changed within a factor 2, or with our reading (HIS-R) |
| 1 | dropped or replaced |
| 2 | the variant asserts the opposite |

A Lean statement counts as departed from when the variant makes one of its hypotheses false in the regime where he uses it, or its conclusion false.

Additions: a new field or equation +4; a new term in his equations +2; a new constant +1. An ingredient his text names but does not use (Cosserat, the Madelung form, the Clebsch director, the biharmonic operator, his action as a wave equation) costs half.

The table of statements (H1–H34, the axiom rows, the Lean list) with each path's s goes in the ledger ([task-alt-distance](../../.tasks/task-alt-distance.md)). D is compared only among variants that have passed every reality razor run so far. Ties go to fewer additions.

## 4. Candidate paths

Ranked by what they teach per unit cost now. The final choice is by §3 among survivors, not by this order. D values are first estimates.

| # | Path | D (est.) | Razors it must pass; where we expect trouble | Cost | Teaches even if it fails |
|---|---|---|---|---|---|
| P1 | **the razor bench**, on sine-Gordon (M17) | not a candidate | RR3–RR6: known to pass | 1D, seconds per run | whether our reality razors can say "yes" at all; the protocol for RR5 and RR6 |
| P2 | **the shatter model, razored for reality** (M02) | 6 | RR5, RR6 on the 1D and 2D survivors; RR2 is the expected wall | already running; the boost test is minutes | whether a void fluid has a visible rest frame; kills or keeps the whole void family at once |
| P3 | **his medium with a single-valued phase** (M05, then M06) | 15 | RR2–RR4 expected ✓ from generic starts; RR5 for M06; expected walls RR1 at rest in 3D, RR7, RR8 | 2D spectral, seconds to minutes | whether one term closes wall E5; what quantised, self-made pairs look like in our instruments |
| P4 | **his Lagrangian as a director medium** (M07) | 17 | RR1–RR8 expected ✓ on paper; RR9 and the mass ratios (H1) are the doubts | 3D, reuses the clebsch package; minutes to hours | whether knots form by themselves from random fields, in pairs; the first candidate that could reach a holdout gate |
| P5 | **a rotation field** (M08) | 19 | as P4, with spin by construction; RR5 only if its wave speeds are made equal | 3D, extends P4 | whether his asymmetric stress needs it: without couple stress, an asymmetric stress does not balance angular momentum |
| P6 | **driven and dissipative** (M20) | 7 | RR1 and RR6 expected ✗ | 1D, 2D, minutes | whether a flow of energy can pick sizes with no phase at all |
| P7 | solid with defects (M09) | 20 | RR2 ✗ as a continuum; with a periodic order it becomes P1 or P4 | 2D | which of his "solid" statements survive without relaxation |
| P8 | a gauge field (M15) | 35 | most ✓; far from his text | 3D, new code | only opened if P4 walls at RR9 |

**Walls.** P2 at RR2, P3 at "stays put, transverse, 4π", P4 perhaps at RR9: each is recorded in `walls.md` with the ingredient it points to, and goes to Binyamin as a PROPOSED tweak with its derivation, run beside his version.

**Values inverted once.** Three "bad" options that might be right:

- **No void at all (P4).** The user's picture has a cavity. But his own text says the medium "cavitates … stabilizing the defect before crossing into an imaginary state" (CS l.2535): a wall approached and never crossed. A twist that is held open by that wall has no surface to slip or stick, no contact rule and no healing law. It keeps his cavitation limit and loses the hole.
- **A rest frame is fine.** A medium with a rest frame is not dead if its own patterns cannot detect it: that is Lorentz's ether. So RR5 and RR6 are stated as what an inside observer measures, not as symmetry of the equations.
- **Dissipation as the selector (P6).** Lossless media have no reason to prefer a size; driven, lossy ones do. It is the closest path to his text after the shatter model (it keeps his relaxation), and probably dies at RR1 and RR6. It is cheap to find out.

## 5. Three things to run now

All start from generic flows, are labelled, keep recipes at tier T0 with summaries at T1, and enter the scheduler's queue. Pass marks go into `ALT-PREREG.md` before each first run ([task-alt-prereg](../../.tasks/task-alt-prereg.md)). None touches a holdout target.

1. **The razor bench (P1), on idle CPU cores of cake and tosh, today.**
   - Medium: φ_tt − c²φ_xx + ω₀² sin φ = 0, on a periodic line, float64.
   - Starts: smooth random fields from the generic ensemble (family G1 in 1D), amplitudes from 0.5 to 8 in units of 2π, 8 seeds. No kink is put in; they form in pairs.
   - Measure on what forms: count of kinks and antikinks (RR3, RR4); width and energy against speed (RR5); deceleration of a free kink (RR6); the same at half the step and twice the grid.
   - Known answers: width ∝ √(1 − v²/c²), E = γE₀, zero net charge always.
   - Labelled `known-answer`: it validates the razors and is not a candidate universe. Then the same RR5 and RR6 tests go onto the shatter survivors as soon as the 2D solver holds one (P2).
2. **The phase fluid (P3), on cake's GPU and tosh's second GPU slot.**
   - Medium: iψ_t = −½κ∇²ψ + (c²/κ)(|ψ|² − 1)ψ in 2D, split-step spectral, 512² then 1024². One new constant, the circulation step 2πκ, as healing length ξ = κ/c over c t_r ∈ {0.1, 1, 10}.
   - Starts: G1, G3 and G5 at M = 0.3 to 1.2, 8 seeds of block 0.
   - Razors: E1–E6 of COLLIDER-PLAN, and RR2 (every vortex that forms has circulation ±2πκ within 1 %), RR3, RR4.
   - Then the relativistic form, ψ_tt in place of iψ_t, for RR5.
   - About 300 runs of seconds to minutes each (estimate).
3. **His Lagrangian as a director medium (P4), on tosh's GPU when the M3e queue allows, else its CPU.**
   - Medium: the [clebsch package](../clebsch.ilk/spec.ilk) run free (`damp ≥ 0`), form 0 (his Lagrangian with the cavitation wall), at the ζ values that held a planted knot.
   - Starts: smooth random unit-vector fields with a stated spectrum, three energy levels, 8 seeds, 64³ then 96³. No knot ansatz: the package's earlier runs with one are `planted`.
   - A short damped stage lets the field cool; it is preparation, labelled and logged. The evidence stage runs with no damping.
   - Razors: does any texture with Hopf charge form and persist (E1, E3); is net charge zero and are they born in opposite pairs (RR3, RR4); do two grids agree.
   - First check, before any evidence run: that the package's free dynamics is the wave equation of his action, with one speed. If it is not, that is the first thing to fix.

The S1 sweep keeps the remaining cores. When any of the three finishes a batch, its outcomes become features for the scheduler, and the next candidates are chosen by information per minute as before.
