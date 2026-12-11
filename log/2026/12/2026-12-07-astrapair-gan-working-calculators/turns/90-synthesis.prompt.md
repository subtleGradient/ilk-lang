You are side A (astra-A); the other side is astra-B.

ROLE: synthesizer. Below is the QUESTION and both sides' final plans plus the last attacks. Write the
single plan both sides could act on: keep what survived attack, drop what did not, and where they still disagree,
choose with a reason and list the disagreement under a final heading "Open disagreements". The result must stand
alone as the deliverable. End with the line: VERDICT: SYNTHESIS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): log/2026/12/2026-12-07-astrapair-gan-working-calculators.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# Which calculators from Binyamin's theory can actually work, and in what order?

## Decision needed

A ranked build plan of 3–5 property calculators derived from Binyamin's
asymmetric-metric-tensor / continuum-mechanics theory (pinned upstream
`d2bda8d`) that have a real chance of matching measurements on data they were
not tuned on, and ideally doing it more cheaply than conventional methods. For
each: the exact physics route (equations, file and line), what we must add
ourselves, the first falsifying test, and the stop rule.

## What has been tried (all preregistered, results in `nuclear/theory/results/`)

| Calculator | Result |
|---|---|
| hydrogenic-1s (Dirac formula with reduced mass) | matches; drift grows with Z (no QED, finite size) |
| alpha-bond (α blocks + 4-point α–α potential, N=Z) | B/A within 2.3% for 12C–60Zn unfitted; overbinds past 56Ni; radii 15–21% large |
| alpha-gas (hyperspherical nα on recomputed V_BO) | Hoyle +0.372 vs +0.379 MeV (calibration); n≥4 mostly misses; pairwise-only overbinds n≥5 |
| cluster-rotor (rigid α rotor) | works for 8Be, 12C, 20Ne/24Mg B(E2); E(2+) 3–12× too low beyond |
| odd-block-moment (block moment + g_l = Z/A) | loses to Schmidt; wrong sign for every j = l−½ |
| block-bond v1 (block sums + constant contacts, lattice) | rms 44.8 MeV vs liquid drop 14.6 |
| block-bond v2 (full V_BO, immersion contacts, annealed) | rms 288 MeV; contact term grows unbounded, α pairs collapse |
| running now | alpha-gas-3b (three-α force fixed on 12C g.s.); ILK port of the working four |

Pattern: the geometry works for few-α clusters and light nuclei; every
attempt to scale up (heavier nuclei, odd nucleons, many-body) fails. Missing
pieces the upstream text names but does not quantify: saturating many-body /
dressing terms, a hard α–α exclusion, Module 05 core ladder, χ₁/χ₂ response,
level ordering for odd-A spins. Questions to Binyamin are open (issues
#103–#109 on lilalittle/asymmetric-tensor).

## Prior

The highest-yield calculators are ones where the theory's structure is
complete enough to compute without per-nucleus invention, the target data are
plentiful and not used in its inputs, and conventional methods are expensive.
Candidates I expect to be strong: light-nucleus (A≤16) spectra and transitions
from the few-α / block geometry, where NCSM/GFMC are expensive; mirror-nucleus
energy differences and isospin-breaking (Coulomb between blocks is simple
geometry); and the atomic sector, where the theory claims Bohr/Dirac
reproduction (helium closed form) — but known physics rewritten is not a win.
Chart-wide masses look premature until a saturating term exists. I may be
wrong about all of this; argue against it.

## Constraints

- Derive from the theory; label every gap-fill as ours. No tuning to held-out
  targets. One calibration observable per new parameter, declared up front.
- Measurements and comparators already in repo: AME2020/NUBASE2020, ENSDF
  levels/gammas/moments, charge radii, post-2020 blind set (353 masses, 142
  discoveries), 23 published models, NIST ASD atomic data.
- Hardware: cake (M4), tosh (i7 + GTX 1080), gold; hours not weeks per run.
- Do not propose what was already tried unless you name the specific change
  that addresses its recorded failure.

## The answer must contain

1. Ranked list of 3–5 calculators with: property and card roster; theory route
   with citations to the upstream files; required gap-fills and how each is
   fixed (calibration observable or derivation); conventional comparator and
   its cost; first falsifying test and numeric stop rule; expected effort.
2. For each failed calculator above: abandon, or the one change that could fix
   it and what would show it worked.
3. What would most change the plan if Binyamin answered one question.
4. The strongest argument that the theory cannot produce a working
   chart-wide calculator at all, and what evidence would refute it.



===== CONTEXT FILE nuclear/theory/README.md =====
# What Binyamin's theory says matter is made of

Plain-language map of the asymmetric-metric-tensor / continuum-mechanics theory, as far as it
bears on nucleons, nuclei, electrons and atoms. Companion files:
[property map](property-map.md) · [gap-fill assumptions](assumptions.md) ·
[questions for Binyamin](questions-for-binyamin.md) · [machines to build](machines.md).

## Pin and sources

| | |
|---|---|
| Upstream | `lilalittle/asymmetric-tensor`, vendored at `repos/asymmetric-tensor/` |
| Revision | **`d2bda8d83b861568d0b79c8ab5d3c7d25769c766`** (squashed subtree pull, local commit `37cc9ff`; see [upstream change notes](../upstream/changes-cb149d3-to-d2bda8d.md)) |
| Monograph | **NG** = [`Nuclear Geometry/Nuclear Geometry.tex`](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex), V3.4, Dec 2026 |
| Cheat sheet | **CS** = [`Continuum Mechanics/Cheat Sheet - Condensed.tex`](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex) |
| Lectures | **CM** = [`Cavitation Mechanics/Cavitation Mechanics.tex`](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex) (new at this pin) |
| Scripts | **M00–M04** = `Nuclear Geometry/trefoil_0{0..4}_*.py`, plus `temp.py`. Byte-identical to `cb149d3`; they implement monograph **V3.3**, not V3.4 ([change notes §2](../upstream/changes-cb149d3-to-d2bda8d.md)) |

"L123" means line 123 of the named file at the pin. This page reads the text; it does not
re-check the derivations. Prior project findings this builds on:
[no whole-chart binding evaluator](../atlas/general-law-audit.md),
[no all-isotope radius driver](../atlas/charge-radii/route-audit.md),
[light-nucleus and atomic history](../upstream/history-light-results.md),
[census](../atlas/README.md).

## The picture in one paragraph

Space is filled by a compressible elastic medium (the "metric") whose shear-wave speed
squared is α times the longitudinal speed squared (NG L95, L405–408). Particles are
**cavities in this medium that are kept open by circulating flow**: an empty tube whose
wall the medium presses on, with the particle's rest mass sitting in the strained medium
*outside* the tube as added mass (NG L474–479). The shape of the tube is the particle.
A closed tube with one lobe (a plain vortex ring, the unknot) is a lepton. A tube with two
opposite-handed lobes is a meson. A tube tied as a **(2,3) torus knot, the trefoil**, is a
baryon. A nucleus is A trefoils held together by their overlapping wakes in the medium; an
atom is a nucleus plus Z electron vortex rings riding a drift current around it.

## Particle by particle

### Electron (and other leptons): an unknotted single-lobe vortex ring

- A lepton is a closed, single-lobe torus, crossing number c(K) = 0 (CS L2905; CM L591–596).
- Its size is fixed by a radial standing-wave condition with a *Dirichlet* root j₀(x) = 0,
  x = π for e⁻, 2π for μ⁻, 3π for τ⁻ (CS L3459–3461; CM L596). Radius = Compton length
  ħ/(m c), 386 fm for the electron (CM L596). Charge −1 for the electron
  (CS table L3483–3511, row L3489).
- Heavier leptons decay because an unknotted ring can relax; knots cannot (CM L965).

### Quarks: open lobes that cannot exist alone

- A *Neumann* root (tan x = x, x ≈ 4.493…) leaves the wall with an unclosed "overhang", so a
  single lobe leaks and must join partner lobes (CM L597–612; CS L3461). Up/down quarks are
  lobes with charge set by a projection angle (CS L3492–3496). There is no free-quark state.

### Pion: a two-lobe "figure-eight" that is topologically an unknot

- Spin-0 mesons are one closed filament with two lobes of opposite handedness, parameterised
  as (sin t, ½ sin 2t, ¼ cos 3t) (NG eq. two_lobe_meson, L383–387).
- **It is not the figure-eight knot 4₁.** It has one crossing, |Δ(−1)| = 1, and "is isotopic
  to the unknot 0₁" (NG L388). "Figure-eight" here means a lemniscate-like curve. The lobes'
  angular momenta cancel (L_z = ∓4/3), giving J = 0 (NG L388, L472).
- Mass m(π±) = 2 m_e/α = 140.05 MeV, π⁰ by an electromagnetic self-energy (NG L389–394).

### Nucleon: a trefoil tube, cubic for the neutron, tetrahedral for the free proton

- Centre-line: the (2,3) torus knot r(φ) = (R₀ + a cos 3φ) ρ̂(2φ) + b sin 3φ d̂₁₁₁ (NG eq.
  master_trefoil, L183). Touching three skew edges of a cube with 90° self-crossings fixes
  R₀ = 3/5, a = 2/5, b = √2/3: **the neutron** (NG Theorem L187–196).
- Halving the axial pitch, b = √2/6, gives 109.47° (tetrahedral) outer angles: **the free
  proton**, with 13.4% open "throat" clearance (NG L223–235, L316).
- Absolute size: tube radius r_t = ħc/(√3 M) ≈ 0.121 fm; neutron length L_n = 8.108 fm set by
  the self-contact (ropelength-type) bound; proton L_p = (M_n/M_p) L_n = 8.120 fm; outer radius
  R_max = 0.706 fm (n), 0.813 fm (p) (NG L308–316).
- Baryon number B = 1 is the knot itself: Alexander determinant 3, Frenet linking number
  Lk = Wr + Tw = −6 for both (NG L356, Table L358–380). All nucleons have the same handedness
  (writhe −3.90 n, −3.64 p).
- Spin ½: the wall is tethered to the medium, so a 2π turn twists the exterior and 4π is
  needed to undo it (NG L472).
- Charge is a **boundary condition, not derived**: the centrosymmetric cubic neutron carries
  zero exterior flux, the inversion-asymmetric tetrahedral proton carries +1. Deriving |Q| = 1
  from the field equations is listed as open (NG L513, L1440). Conservation of total flux is a
  theorem (NG L499–511).
- β⁻ decay: a free neutron relaxes from the 90° cube to the 109.47° tetrahedron, extruding an
  electron ring (Q = −1) and an uncavitated twist wave, the antineutrino (CS L3530–3533;
  NG L506). There is no decay-rate formula for nuclei.
- Nucleon masses are **inputs** (two of the five constants, NG L152). The n–p mass difference
  is split into an electromagnetic part, calculated, and a mechanical part, taken as the
  remainder of the measured difference (NG L616–620).
- Inside a nucleus (A ≥ 2) the proton is said to be squeezed onto the neutron's cubic
  geometry b = √2/3 (NG L740). See [A4/A5](assumptions.md#a4) for why this matters.

### Nucleus: A trefoil cavities held by overlapping wakes, organised into sealed blocks

- Formally: A disjoint toroidal cavities, each in the trefoil isotopy class, in an elastic
  exterior, with a stated (unsolved) free-boundary problem (NG L634–657).
- Working picture: a "dynamic, self-organizing hydrodynamic assembly of spinning cavitated
  rotors" (NG L703). Neighbouring rotors share low-pressure wakes (attraction), a shear-ceiling
  spring stops them overlapping (the core), and overlapping wakes create a dense "pocket" that
  softens zero-point motion (cooperative binding without three-body forces) (NG L704–711,
  Table L713–737).
- The two-body interaction is eq. universal_v2b_parity (NG L796–801). **Two constants are
  fitted** at A = 2: G_S = 144.80, C_FB = +41.61, to the deuteron energy and the np singlet
  scattering length (NG L155, L807).
- **⁴He** is a C₂ᵥ "disphenoid": two protons with opposite spins on an upper ridge, two
  neutrons on an orthogonal lower ridge; all vector and anapole moments cancel (NG
  Proposition L842–856).
- **Blocks ("super-nucleons").** Bound A ≤ 4 states are sealed into blocks that interact only
  through their boundaries: α (2p2n, 0⁺), dineutron/diproton (0⁺), quasideuteron (1⁺),
  triton/helion (½⁺), single nucleons (NG L918–1009). Larger nuclei are arrangements of blocks:

  | Nucleus | Block geometry stated | Where |
  |---|---|---|
  | ⁶Li | α + deuteron seated *transversely* (T-bridge) | NG L992, L1198 |
  | ⁷Li / ⁷Be | α + triton / helion | NG L1199 |
  | ⁸Be | two α, quasi-bound behind a Coulomb barrier | NG L1204 |
  | ⁹Be | bent α–n–α "V-hinge" | NG L1205 |
  | ¹⁰B | 2α + d, triaxial | NG L1205 |
  | ¹²C | three α (ring/triangle); Hoyle state = dilute 3α gas | NG L1210–1227 |
  | ¹³C, ¹⁴C, ¹⁴N | 3α + n / 2n / d at polar, bevel or waist sites | NG L1228 |
  | ¹¹Li | triangle of three tritons + axial dineutron | NG L1374–1380 |
  | ⁵²Fe / ⁵⁶Fe | 1 + 12 kissing α spheres; ⁵⁶Fe = 13α + 2 dineutrons | NG L1382–1387 |
  | ¹⁶O, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ²⁰⁸Pb | 4α; 10α; 10α + 4(2n); 14α; 41α + 22(2n) | NG L1351 |

- **Up the chart:** sealed 0⁺ "anchor" cores plus or minus one block, solved as a two-body
  problem (particle ⊕ / hole ⊖), with α-complement duality linking the two descriptions
  (NG Theorem L1353–1370, Table L1391–1415, law L1417–1425).
- Breakup: a nucleus splits along the seam between blocks, never inside an α; the weakest
  two-fragment split sets stability (NG eq. seam_cleavage_law, L1269–1273).

**How A, Z, N map to topology.** A = number of trefoil components (B = 1 each). Z = number of
components carrying +1 boundary flux. N = A − Z. The theory never assigns a single composite
knot or link type to a nucleus; it does not say whether the A trefoils are linked or merely
packed side by side ([A6](assumptions.md#a6)). The nucleus's "geometry" is two-level:
(i) every nucleon is the same trefoil; (ii) the arrangement of trefoils into blocks and of
blocks in space. Level (ii) is where "every nucleus has a geometry" lives. Only the light
cases above are worked out; above them, the paper gives a partition into blocks, not
coordinates.

### Atom: nucleus plus electron rings locked to a drift current

- An electron captured by a nucleus orbits without radiating when locked to the Stokes
  drift current v = αc. This gives the Bohr radius, shells r_n = n²a₀/Z, energies
  E_n = −Z²α² m_e c²/(2n²) and a relativistic 1s binding
  m_e c²(1 − √(1 − (Zα)²)) (CS L4028–4032; CM L1129–1140).
- 1→2 transition energy (3/8) α² m_e c² for hydrogen (CS L4036–4039).
- Two-electron (helium) ground state in closed form, plus a three-parameter variational
  value, first ionization energy with an α reduced-mass factor (CS L4044–4064).
- The H atom also organises the surrounding medium: separatrix bubble, nodal cells, 21-cm
  magnetic null ring (CM L1140; NG L592). No hyperfine interval is calculated
  ([history](../upstream/history-light-results.md#atomic-hydrogen-and-helium)).
- Nothing is given for atoms with three or more electrons.

## Four kinds of content, kept apart

### 1. What Binyamin states

Everything above, plus quantitative claims across A = 1–14 (NG Tables L867–897,
L1232–1341, ledger L1469–1507). The abstract claims a "recursive nuclear periodic ladder"
through A = 208 (NG L84, L95). For A > 14 the text gives block partitions and selected
structural statements (¹¹Li, ⁵⁶Fe, α-decay chains above ²⁰⁸Pb at L1388). It gives no
energies, radii or rates there.

### 2. What his scripts do

- M01 builds the trefoil geometry, the boundary-element charge and magnetic calculations and
  the Part I four-coupling two-body fit. M02 optimises **static 3D placements of trefoil tubes**
  for selected light nuclei and computes weakest-link graph cuts. This is the only code that
  produces explicit nuclear geometries. It uses the **retired Part I couplings**
  (G_S, G_M, G_B, C_FB) = (265.97, 506.16, 21.82, 37.92) and proton pitch √2/6 (M02 L46; M01 L57).
- M00 builds the Part II bank (universal pitch √2/3 for both nucleons, M00 L48). M03 solves
  A = 2–5 with correlated Gaussians. M04 builds *hand-chosen* cluster configurations for named
  Z = 3–7 nuclei and diagonalises projected GCM matrices.
- There is **no Module 05**, though the monograph cites it for the super-nucleon Jacobi
  solver and the A = 16–208 ladder (NG L156, L1032, L1062). There is no loop over (Z,N).
  Some reported values use literal reference numbers (e.g. the Hoyle excitation subtracts a
  literal ¹²C energy, M04 L3202–3203) ([history](../upstream/history-light-results.md)).
- V3.4 headline numbers for A = 6–14 match only the docstring of `temp.py`, which does not run
  to completion ([change notes](../upstream/changes-cb149d3-to-d2bda8d.md)).

### 3. Known physics rewritten in the theory's vocabulary

| Theory construct | Standard counterpart |
|---|---|
| Stokes-drift orbit, Kelvin shells, compliance binding (CS L4028–4032) | Bohr model; Dirac point-nucleus 1s energy |
| Two-vortex shell, perimetric envelope (CS L4044–4064) | Screened-hydrogenic He estimate (Z − 5/16) plus Hylleraas-type variational ansatz |
| Sealed blocks, Saito seam projector, AQCM, Hill–Wheeler/GCM, correlated Gaussians, LOCV | Wildermuth–Tang/Saito cluster model; Itagaki AQCM; standard few-body methods (all cited by him, NG L1532, L1536) |
| Plebanski factor (2ℓ+1)/((2ℓ+1)+ℓΣ̄) (NG L1140–1148) | Multipole transmission out of a dielectric sphere; plays the role of an effective charge |
| WKB width of ⁸Be, α-chain tunnelling (NG L1204, L1388) | Gamow α-decay theory |
| Foldy term, Cottingham integral, Breit–Fermi contact, Sachs form factors | Standard nucleon electromagnetic structure formulae |
| 12 kissing α, close-packed α clusters (NG L1382) | α-cluster / Hafstad–Teller bond counting |
| Yukawa wake e^(−d/R_π)/d | One-pion-exchange range |
| Vortex atoms (Kelvin 1867, cited CM L1319) | Historical precedent for knotted-vortex matter |

### 4. Genuinely new (claims; correctness not assessed here)

- The nucleon as a specific **trefoil cavity** whose shape constants come from cube and
  tetrahedron tangency, with n/p differing only in axial pitch.
- Single-nucleon observables (μ_p − μ_n, radii, g_A) as **curve integrals** of that trefoil
  (Darboux curvature-binormal integral, Gauss writhe), with zero fitted parameters.
- Hadronic scales from (ħc, α, M_n, M_e) alone: r_π = 1.43877 fm via a Hookean spring at r_e/3,
  m_π = 2m_e/α, G_M = (9/10)√α ħc (NG L325–330, L389–391, L802–806).
- A **compliance-depletion pocket**, α_s² = (1 + Σ)⁻¹, as one mechanism behind kinetic
  softening (in place of three-body forces), anti-screened Coulomb, spin-orbit and E2
  screening (NG L156, L708, L1124–1148).
- Environment-dependent sealed blocks with their own equation of state, α-complement
  duality, and a recursive particle/hole ladder as the route to the whole chart
  (NG L918–1009, L1353–1370).
- Charge as quantized exterior flux set by the cubic vs tetrahedral boundary (NG L499–513).

## What this means for property machines

Only the atomic one- and two-electron formulas can run for every (Z,N) today without our
own construction. Every nuclear property beyond A = 14 needs pieces the paper names but does
not supply: anchor energies, block–core potentials, a placement rule and Module 05. The
[property map](property-map.md) lists each gap; [machines.md](machines.md) ranks what to build.



===== CONTEXT FILE nuclear/theory/machines.md =====
# Property machines: ranked build list

A **property machine** computes one card property for many cards at once from Binyamin's
theory. It writes `nuclear/cards/data/derived/<machine>.json` in the
[schema §7](../cards/schema.md) shape, lists its [assumptions](assumptions.md), and earns its
error bars on cards it did not calibrate on. Code lives in [`machines/`](machines/).
Gaps per property: [property map](property-map.md).

**Order of work (per the user's steering, 2026-12-06):** first a calibration tier on
properties that are measured for many known nuclei (masses, radii) and on the atomic
pipeline. Then targets where conventional theory is expensive or complicated but the
theory's geometric/continuum route could be cheap, ranked by interest × feasibility.

Citations marked † are from memory and must be checked before anything is published.

## Tier 0–1: calibration (build first)

| # | Machine | Property | Cards | Status | Conventional cost / difficulty | Plausible cost under the theory |
|---|---|---|---|---|---|---|
| 0 | `hydrogenic-1s` | `ionization_energy[1]` of the H-like ion | all 3,557 nuclides with Z ≥ 1 | **implemented**, [code](machines/hydrogenic_1s.py) | Trivial at this level; the frontier is bound-state QED (Yerokhin & Shabaev, J. Phys. Chem. Ref. Data 44, 033103 (2015)†) | < 0.1 s for all |
| 1 | `alpha-bond` | `binding_energy_per_nucleon`, `charge_radius`, `cluster_geometry` | 25 N = Z α-conjugate nuclei, ⁴He–¹⁰⁰Sn | **implemented**, [code](machines/alpha_bond.py) | Cheap with mass models (FRDM2012, Möller et al., ADNDT 109–110, 1 (2016)†); ab initio over the chart is costly (VS-IMSRG, Stroberg et al., PRL 126, 022501 (2021)†) | < 1 s for all 25 |
| 1b | `block-bond` | same three properties | all (Z,N): partition (A8) plus contact energies of 2n/2p/d/t/h/p/n blocks | spec only | as #1 | seconds for the chart; needs block–block contact energies (A11, A12, Q21) |
| 1c | `he-like` | `ionization_energy[1]` of the He-like ion | all Z ≥ 2 | spec only (A24) | Trivial; precision frontier is QED | microseconds |
| 1d | `light-replay` | binding, radii, lines | about 15 nuclei, A ≤ 14 | import from the existing [replay](../atlas/binding/replay/results.md) | NCSM/GFMC solve these well | done (1975 s batch on cake) |

## Tier 2+: post-calibration targets, ranked by interest × feasibility

Interest and feasibility are each scored 1–5; rank = product.

| Rank | Machine | Property | Interest | Feas. | Conventional cost / difficulty (SOTA, why expensive) | Plausible cost under the theory | Theory hooks |
|---|---|---|---:|---:|---|---|---|
| **2** | `alpha-gas-0plus` | energy of the dilute nα 0⁺ state ("Hoyle analogue") | 5 | 4 | The Hoyle state needs very large bases and does not converge in harmonic-oscillator NCSM. It was first reached ab initio on the lattice (Epelbaum et al., PRL 106, 192501 (2011)†; ¹⁶O: PRL 112, 102501 (2014)†). Cluster models need THSR/AMD/FMD wavefunctions (Tohsaki et al., PRL 87, 192501 (2001); Funaki et al., PRL 101, 082502 (2008)†; review Freer et al., RMP 90, 035004 (2018)†). | Coupled hyperradial ODEs on a 1D grid per nucleus: < 1 s. One-time recomputation of V_BO(R) from M04 (minutes on tosh/cake). | Coupled-K Jacobi Hoyle on V_BO (NG L1227); E0 pair decay (L1336) |
| 3 | `cluster-rotor` | Q₀ / β₂ from α geometry, E(2⁺₁) rigid rotor, B(E2↓) with Plebanski screening | 4 | 4 | Deformation and shape coexistence need beyond-mean-field GCM with symmetry restoration (Bender, Heenen, Reinhard, RMP 75, 121 (2003)†; Heyde & Wood, RMP 83, 1467 (2011)†) or large-scale shell model, whose dimension explodes mid-shell (Caurier et al., RMP 77, 427 (2005)†). | Moments of inertia and Q₀ from #1 coordinates: microseconds. Σ̄ per nucleus from the wake model (A13): seconds. | Additive rotor (NG L1219–1225), Plebanski T₂ (L1143), α-geometry (L1351, L1383) |
| 4 | `cluster-fission` | binary-breakup (scission) energy and barrier along a separation path | 4 | 3 | Fission barriers: macroscopic–microscopic potential-energy surfaces (Möller et al., PRC 79, 064304 (2009)†). Self-consistent multi-dimensional HFB surfaces and time-dependent (TDHF/TDGCM) dynamics are costly (Schunck & Robledo, Rep. Prog. Phys. 79, 116301 (2016)†). | Graph min-cut on the #1/#1b contact graph (polynomial with max-flow; M02's exhaustive cut is 2^(A−1)) plus V_BO between rigid fragments along a path: seconds per nucleus. | Weakest-link W_cut and scission tracers (M02 L255–340, L704); cleavage law (NG L1271) |
| 5 | `odd-block-moment` | magnetic dipole moment of odd-A ground states | 3 | 4 | Shell model with meson-exchange currents and core polarisation; DFT needs time-odd fields. Hard to systematise far from closed shells. Data: Stone, ADNDT 90, 75 (2005)†. | Block moment + orbital hub g_l given J^π: microseconds. Uses measured J^π as input (a different property). | μ_t, μ_h, μ_d(Σ) (NG L987–1006), hub g_l (L1199), hole sign rule (L1363) |
| 6 | `halo-drip` | particle-boundness (S_weak > 0) and halo tail κ⁻¹ near the drip lines | 4 | 2 | Weakly bound states need continuum coupling (Gamow shell model, Michel et al., J. Phys. G 36, 013101 (2009)†); drip-line predictions differ between models. | S_weak over all two-fragment splits, given #1b energies: seconds. Borromean dineutron binding needs Σ_crit and χ values (A12). | Seam cleavage law (L1271), B_2n Σ_crit ≈ 0.08 (L975), ¹¹Li (L1374–1380) |
| 7 | `alpha-wkb` | α-decay half-life | 2 | 3 | Cheap already (Gamow, Geiger–Nuttall, Viola–Seaborg). Not a showcase. | ms per nuclide, but uses measured Q_α (A18) | NG L1204, L1388 |
| 8 | `superheavy` | binding/fission/α for Z ≥ 104 | 5 | 1 | Predictions diverge between EDFs; experiments are sparse (Oganessian & Utyonkov, Rep. Prog. Phys. 78, 036301 (2015)†). | Needs #1b, #4 and #7 validated first | 41α ⊕ 22(2n) style partitions (NG L1351) |
| 9 | `heavy-spectra` | excited levels of medium/heavy nuclei beyond rotor bands | 4 | 1 | Large-scale shell model dimensions grow combinatorially (Caurier et al. 2005†) | Needs the ladder h_rel (Module 05, A10) | NG L1353–1370 |

Why #2 is the "expensive-for-conventional" pick: dilute α-condensate 0⁺ states are among the
hardest targets for basis-expansion ab initio methods. The theory, by contrast, already
reduced the ¹²C case to a few coupled hyperradial channels on one 2α potential. It reports
7.466 MeV against 7.654 MeV for the Hoyle state (NG L1227; the replay printed 7.466 using a
literal ground energy, see [history](../upstream/history-light-results.md#carbon-the-hoyle-basis-really-changes-the-extra-rotor-basis-is-a-separate-claim)).
Extending that to n = 4–7 α costs almost nothing.

---

## Machine #0 — `hydrogenic-1s` (implemented)

- **Property:** `ionization_energy[1]` in eV on `atom-1-N` (Z = 1) or `ion-Z-N-q(Z−1)` (A23).
- **Equation:** E = μ_M · m_e c² · (1 − √(1 − (Zα)²)), with μ_M = (1 + m_e/(Z M_p + N M_n))⁻¹
  (CS L4031 eq. heavy_ion_compliance; CM L1140; A19–A21).
- **Assumptions:** A1, A19, A20, A21, A22, A23. **Label:** derived. Zero fitted parameters.
- **Leave-out:** elements split by sha256("Z=<Z>") mod 2. The calibration half
  (Z = 1, 5, 6, 10, 11, 14, 15, 20, …: 58 elements) sets per-band relative 68% errors
  (bands Z 1–10, 11–36, 37–118). The other 60 elements are held out and their coverage is
  reported. Whole elements are held out, so isotopes never leak across the split.
- **Run:** `python3 -B nuclear/theory/machines/hydrogenic_1s.py --measured <long-format csv>`.
  The measured CSV must carry experimental H-like ionization energies under that card id and
  property (the atomic worker's job). Without it, unc = null.
- **Sanity:** ¹H 13.5985 eV, ²H 13.6022 eV, ⁴He⁺ 54.418 eV, ²³⁸U⁹¹⁺ 132.28 keV (point Dirac;
  finite size and QED absent by A22).
- **What it tests:** the pipeline and the theory's atomic baseline. Agreement is expected,
  because this is the Dirac formula. Residuals measure the omitted finite-size/QED terms.

---

## Machine #1 — `alpha-bond` (calibration machine; implemented, fully specified)

### Inputs

| Input | Value | Source |
|---|---|---|
| α block energy E_α(0) | −28.243 MeV | NG L863, L892, L934 (A11) |
| α charge radius r_E(α) | 1.690 fm | NG L863, L892 |
| 2α potential V_BO(R) | +9.14 MeV @ 1.50 fm; **−2.405 MeV @ 4.20 fm**; 0 @ 6.0 fm; +0.486 MeV @ 10.50 fm | NG L1204 (A28) |
| α, ħc | 1/137.035999084; 197.3269804 MeV·fm | NG L152 |
| Card list | every N = Z = 2n row of the census, n = 1…25 | [ground-states.csv](../atlas/ground-states.csv) |

No measured value enters any derived number. AME2020 masses and the frozen charge-radius
table are read only by the error model.

### Equations

1. **Partition.** (Z,N) = (2n, 2n) → n α blocks (NG L1351; A8).
2. **Geometry** (A29). FCC sites with nearest-neighbour distance d₀ = 4.20 fm (the V_BO
   minimum). Seed one α at the origin. Add blocks one at a time, choosing by: innermost shell
   around the seed; then most contacts (|R_ij − d₀| < 10⁻⁹); then nearest the running
   centroid; then lexicographic order. This gives a triangle for n = 3 (¹²C), a regular
   tetrahedron for n = 4 (¹⁶O) and the 1 + 12 cuboctahedron for n = 13 (⁵²Fe), matching NG L1383.
3. **Energy** (A27, A28): E(n) = n·E_α + Σ_{i<j} V(R_ij), where V is piecewise-linear through
   the four V_BO points, +9.14 MeV inside 1.50 fm, and 4αħc/R beyond 10.50 fm. Output
   B/A = −E/(4n) in keV. AME B/A uses atomic masses; the electron-binding difference is below
   1 keV/nucleon here, far under the model error.
4. **Radius** (A30): r_E = √(⟨|R_i − R_cm|²⟩ + r_E(α)²).
5. **Geometry card:** text `"<n> alpha; fcc-central-shell; contacts=k; second-moment axes fm2=(…)"`
   plus `coords_fm` (centre-of-mass frame) for viewers and for machines #2–#4.

### Assumptions

A1, A2, A8, A11, A27, A28, A29; the radius also uses A30. Label `derived` on all three files.

### Leave-out scheme

Fixed before the first full run: **calibration = A ≤ 28** (⁴He … ²⁸Si, the sd-shell region
nearest to where the theory's own engine was developed). **Held-out = A ≥ 32.** The
uncertainty is unc = q₆₈(|relative residual| on calibration) × value. The audit block records
held-out coverage and every residual. Measured references: AME2020 `evaluated_non_extrapolated`
masses from [ground-states.csv](../atlas/ground-states.csv) (`#` estimates excluded) and
`radius_val` from the [frozen radius table](../atlas/charge-radii/charge_radii.csv).

### Output

`nuclear/cards/data/derived/alpha-bond-binding.json`, `alpha-bond-radius.json`,
`alpha-bond-geometry.json`:

```json
{"machine": "alpha-bond-binding", "property": "binding_energy_per_nucleon",
 "upstream_rev": "d2bda8d83b861568d0b79c8ab5d3c7d25769c766",
 "assumptions": ["A1","A2","A8","A11","A27","A28","A29"], "label": "derived",
 "audit": {"split": "calibration A <= 28, held-out A > 28", "rel_unc_q68": 0.01326, "...": "..."},
 "values": {"nuc-6-6": {"value": 7662.0, "unc": 102.0, "unit": "keV"}, "...": {}}}
```

Run: `python3 -B nuclear/theory/machines/alpha_bond.py [--outdir DIR]` (stdlib, 0.7 s).
**Not yet written to `cards/data/derived/`**: this worker writes only under `theory/`. The
coordinator runs it with the default `--outdir`.

### First run (scratch output, 2026-12-06)

| Nucleus | n_α | contacts | B/A model (keV) | B/A AME (keV) | Δ | r_E model (fm) | r_E meas (fm) | set |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| ⁴He | 1 | 0 | 7060.8 | 7073.9 | −0.19% | 1.690 | 1.6755 | cal |
| ⁸Be | 2 | 1 | 7361.4 | 7062.4 | +4.23% | 2.696 | — | cal |
| ¹²C | 3 | 3 | 7662.0 | 7680.1 | −0.24% | 2.956 | 2.4702 | cal |
| ¹⁶O | 4 | 6 | 7962.6 | 7976.2 | −0.17% | 3.078 | 2.6991 | cal |
| ²⁰Ne | 5 | 8 | 8019.9 | 8032.2 | −0.15% | 3.468 | 3.0055 | cal |
| ²⁴Mg | 6 | 11 | 8158.3 | 8260.7 | −1.24% | 3.626 | 3.057 | cal |
| ²⁸Si | 7 | 14 | 8252.2 | 8447.7 | −2.31% | 3.792 | 3.1224 | cal |
| ³²S | 8 | 17 | 8314.6 | 8493.1 | −2.10% | 3.976 | 3.2611 | held-out |
| ³⁶Ar | 9 | 20 | 8365.3 | 8519.9 | −1.81% | 4.098 | 3.3905 | held-out |
| ⁴⁰Ca | 10 | 23 | 8397.0 | 8551.3 | −1.80% | 4.225 | 3.4776 | held-out |
| ⁴⁴Ti | 11 | 27 | 8477.6 | 8533.5 | −0.66% | 4.296 | 3.6115 | held-out |
| ⁴⁸Cr | 12 | 31 | 8546.4 | 8572.3 | −0.30% | 4.348 | — | held-out |
| ⁵²Fe | 13 | 36 | 8650.9 | 8609.6 | +0.48% | 4.375 | — | held-out |
| ⁵⁶Ni | 14 | 40 | 8674.5 | 8642.8 | +0.37% | 4.507 | — | held-out |
| ⁶⁰Zn | 15 | 44 | 8690.7 | 8583.1 | +1.25% | 4.622 | — | held-out |
| ⁶⁴Ge | 16 | 48 | 8700.8 | 8528.8 | +2.02% | 4.721 | — | held-out |
| ⁶⁸Se | 17 | 52 | 8702.6 | 8477.0 | +2.66% | 4.834 | — | held-out |
| ⁷²Kr | 18 | 56 | 8700.6 | 8429.3 | +3.22% | 4.930 | 4.1635 | held-out |
| ⁷⁶Sr | 19 | 60 | 8695.4 | 8393.9 | +3.59% | 5.014 | — | held-out |
| ⁹²Pd | 23 | 75 | 8587.6 | 8275.6 | +3.77% | 5.413 | — | held-out |
| ¹⁰⁰Sn | 25 | 84 | 8568.5 | 8251.6 | +3.84% | 5.539 | — | held-out |

⁸⁰Zr, ⁸⁴Mo, ⁸⁸Ru and ⁹⁶Cd have only estimated (`#`) masses and are not scored. AME values are
computed from the census atomic masses (Z·M(¹H) + N·M(n) − M) with 931494.10242 keV/u.

**Earned error bars.** Binding: calibration q₆₈ = 1.33%, held-out coverage 5/14 = 36%. The
error model is too narrow beyond ⁵⁶Ni, where the model overbinds by 1–4%. Radius: q₆₈ = 19.0%,
held-out coverage 2/5. Radii are systematically about 15–21% too large, because α centres sit
at the 2α pocket distance (4.20 fm) instead of overlapping.

**What it says about the theory.** With nothing but the theory's own α energy and the minimum
of its own 2α potential, bond counting reproduces α-conjugate binding to within 2.3% from ¹²C
to ⁶⁰Zn. This is the Hafstad–Teller α-particle-model regularity (Phys. Rev. 54, 681 (1938)†):
the bond energy the theory produces, 2.405 MeV, is the right size. This is a consistency check
of the 2α potential and the α energy. It does not show the trefoil picture is needed. ⁸Be is
overbound by 2.4 MeV because the classical minimum omits zero-point motion; NG's own quantum
⁸Be (−56.57 MeV, L1251) shows the size of that term. The growing overbinding past ⁵⁶Ni is
where real N = Z nuclei lose to Coulomb and symmetry energy, which pairwise V_BO does not
capture (A27).

**Next steps for #1:** (i) recompute V_BO(R) from M04 instead of four points (A28); (ii) add
harmonic zero-point energy from the V_BO curvature; (iii) #1b: extend to every (Z,N) with
non-α blocks.

---

## Machine #2 — `alpha-gas-0plus` (best expensive-for-conventional target; specified)

**Property:** `cluster_state_energy[0+ alpha-gas]`, the excitation energy in keV of the
lowest dilute n-α 0⁺ state on `nuc-2n-2n`, n = 3…7 (¹²C … ²⁸Si), later up to n = 10. Also
written: the energy relative to the nα threshold, E − n·E_α, which needs no ground-state
reference.

### Inputs

- E_α(0) = −28.243 MeV; M_α = 2M_p + 2M_n + E_α (NG L934).
- V_BO(R): **recomputed** from M04 `run_section20_covariant_closure` (its 15-point two-α mesh,
  M04 L3153–3208), tabulated once and frozen with a hash. The four-point fallback is A28.
- Ground-state reference E_gs: machine #1 (same potential, so the same systematics), with NG's
  −92.288 MeV for ¹²C printed alongside as his value.

### Equations

n identical bosons of mass M_α, mass-weighted hyperradius ρ² = Σ_i |r_i − R_cm|², d = 3(n−1).
Expand in symmetric hyperspherical harmonics K = 0, 2, 4, 6, as NG does for 3α (L1227):

  [−(ħ²/2M_α) d²/dρ² + (ħ²/2M_α)·(K + (d−1)/2)(K + (d−3)/2)/ρ²] u_K(ρ) + Σ_K′ U_KK′(ρ) u_K′(ρ) = E u_K(ρ),

with U_KK′(ρ) = (n(n−1)/2)·⟨K|V_BO(r₁₂)|K′⟩. For K = K′ = 0 the projection is the
standard one-dimensional integral over the hyperangle φ with r₁₂ = √2 ρ sin φ and weight
sin²φ cos^(d−4)φ. Higher K follow from Jacobi-polynomial hyperharmonics. Solve on a uniform
ρ grid (0–40 fm, 2000 points, Dirichlet at both ends). Then check the box: the selected state
must move by less than 10 keV when the box grows to 60 fm. Otherwise it is a continuum state
and is reported as "no quasi-bound gas state".

**Selecting the gas state:** NG takes eigenvalue index 1 for ¹²C (M04 L3202). We generalise
this to "the eigenstate with the largest ⟨ρ²⟩ that is quasi-bound below the hyperradial
Coulomb barrier top". The rule is validated by requiring that it picks NG's state for ¹²C and
reproduces about 7.47 MeV (in his reference) before any n ≥ 4 value is published. New
assumption to log when built: **A31** (selection rule), **A32** (K_max = 6 truncation).

### Leave-out and comparators

No fitted parameters. Calibration of the error model: ¹²C Hoyle (ENSDF `nuc-6-6-L2`). Held
out: candidate α-condensate 0⁺ levels in ¹⁶O, ²⁰Ne, ²⁴Mg and ²⁸Si from ENSDF adopted levels
(via the measured layer). Assignments are contested, so each comparison carries `tentative`.
Also compare the threshold-relative energy with the nα threshold from AME.

### Cost and output

Each nucleus is a 4-channel × 2000-point banded eigenproblem: well under 1 s. The one-time
V_BO recomputation runs M04 section 20 (minutes; run on tosh/cake via `tools/ilk-remote`, not
on gold). Output `nuclear/cards/data/derived/alpha-gas-0plus.json` with
`assumptions: ["A1","A2","A11","A27","A28","A31","A32"]` and label `derived`.

### Why it is worth it

If the theory's single 2α potential gives sensible nα gas states for n = 4–7, the result is
cheap and checkable where conventional ab initio is expensive. If it fails, it fails on a
calculation the theory itself chose as a showcase.



===== CONTEXT FILE nuclear/theory/property-map.md =====
# Property map: card property → what in the theory computes it

For each card property: the equations or constructions that would produce it, the inputs and
fitted parameters, what is missing, rough cost, and whether it can run for **all (Z,N)**
without building each nucleus by hand. Pin `d2bda8d`; file shorthand and line conventions
as in the [theory README](README.md#pin-and-sources). Assumption ids refer to
[assumptions.md](assumptions.md). Ranked build plan: [machines.md](machines.md).

**Parameters common to every nuclear row:** five constants ħc, α, M_p, M_n, M_e (NG L152),
plus **two couplings fitted at A = 2**, G_S = 144.80 and C_FB = +41.61, against E_d and a_np
(NG L155, L807). Nucleon masses are inputs, not outputs.

**Cost anchors:** NG claims "seconds to minutes per nuclide on 1 CPU" (NG L1464). The cake
replay of the whole M04 suite took 1975 s ([history](../upstream/history-light-results.md#local-replay-addendum--cake-december-6)).

| Card property | Theory route (where) | Inputs | Free / fitted | Missing at this pin | Cost | All (Z,N)? |
|---|---|---|---|---|---|---|
| **Mass / binding energy** | (a) A = 2–5: correlated Gaussians + pocket kinetic operator T̂_pocket (NG §11 L858–897; Thm L812–825; M03). (b) Z = 3–7: covariant GCM with sealed-box inertia on hand-built cluster configurations (NG L1193–1263; M04, `temp.py`). (c) A > 14: ladder Ĥ_{A₀⊕B_I}, Ĥ_{A₀⊖B_I} (NG L1359–1360). (d) **Ours:** sum of α-block energies and pairwise V_BO (machine #1). | (a, b) potential bank (M00), configurations. (c) E_A₀, E_I^int(Σ), V_core,I, V_LS, Saito projector. (d) E_α, V_BO. | G_S, C_FB fitted. (d) adds no fit but four fills (A27–A29). | (c): E_A₀ for anchors, block–core potentials, χ₁, χ₂ (A12), Σ_core (A13), anchor list (A9), **Module 05** (A10). No (Z,N) loop anywhere ([audit](../atlas/general-law-audit.md)). | (a) seconds; (b) minutes per nuclide, hand setup; (d) < 1 s for all | (a, b) no, about 15 nuclei; (c) no, until built; (d) **N = Z α-conjugate only** (25 nuclei); block-bond extension #1b aims at all |
| **Separation energies** S_n, S_p, S_2n, S_α, S_d | Differences of ground energies. NG also tabulates "weakest-link" thresholds (Table L1276–1303). | Ground energies of parent and fragments | As above | Same as binding | 2× binding | Only where binding is |
| **Drip lines / existence** | Seam cleavage law S_weak = min over splits of [E(C₁) + E(C₂)] − E(A,Z) (NG L1271); ⁵He parity-node gate (L864); dineutron binds only for Σ_ext ≥ Σ_crit ≈ 0.08 (L975) | Ground energies of all fragments | As above | A chart-wide energy (A15 on which splits count) | Cheap once energies exist | No until binding is chart-wide |
| **Half-life and decay mode** | α: WKB/Gamow through anti-screened Coulomb (⁸Be, NG L1204; heavy chains, NG L1388). β⁻: neutron 90° → 109.47° reconnection picture (CS L3530–3533) with no rate for nuclei; τ_n is treated only for the free neutron (CM L968–1026). γ: B(M1)/B(E2) give partial widths for named light states (e.g. ⁷Li* 107.1 fs, L1199). | Q_α (from masses), α–core potential, R_in; transition matrix elements | Prefactor and R_in not specified (A18) | Heavy α-decay recipe details; any β or fission rate | α: milliseconds per nuclide | α only, given measured Q_α (A18) |
| **Spin-parity** | Block J^π (Table L1402–1410); sealed even–even cores 0⁺ (L1351); J-projected Hill–Wheeler for light nuclei (L1102, L1132); hole conjugation inverts spin-orbit order (L1362) | Partition (A8); shell (Saito) rule; h_rel spectrum | — | Level ordering within a major shell (A14) | Cheap once h_rel exists | Even–even 0⁺ only today |
| **Magnetic moment** | Nucleons: Darboux integral + Mach ovalisation (Table L550–568, L672–673). Blocks: μ_t, μ_h with Δμ_IV (L1003–1006), μ_d(Σ) (L987–990). Odd nuclei: block moment plus orbital hub g_l (⁷Li/⁷Be, L1199). Holes keep μ sign (L1363). | J^π, valence block, its ℓ; Σ_ext | Block moments use empirical μ_p, μ_n (A17) | ℓ assignment (A14), Σ_ext | Microseconds per nuclide | **Odd-A, yes**, if measured J^π is taken as input (a different property) |
| **Quadrupole moment / deformation** | Sealed 0⁺ cores have Q₂^int ≡ 0 (L1351, L928); d block quenched Q/(1+Σ) (L988); holes flip Q_spec sign (L1363); "Bernoulli-tidal" E2 effective charge (L1365); Plebanski screening (L1143–1145); triaxial full-K projection (L1132). **Ours:** Q₀ of the α-centre geometry from machine #1. | Bare matrix elements or geometry; Σ̄ | — | Σ̄ per core (A13); radial wavefunctions for e_eff × ⟨r²⟩ | Cheap given geometry | α-conjugate via #1 geometry; others need #1b |
| **Charge radius** | Nucleons: Gordon–Sachs + Foldy (L587–611). Nuclei: r_E² = ⟨x_p²⟩ + r_Ep² + (N/Z)⟨r_n²⟩ (eq. 128, L822) from the solved wavefunction; reusable operator in M04 L934–964 needs hand-assembled matrices ([route audit](../atlas/charge-radii/route-audit.md)). **Ours:** α-cluster version (A30). | Wavefunction or geometry; r_Ep (A16) | — | Wavefunctions beyond Z = 7 | (d) < 1 s | (d) α-conjugate only; light replay about 12 nuclei |
| **Excited states** | Same-J^π levels as orthogonal roots of one Hill–Wheeler matrix (Thm L1150–1162); additive rotor budget for ¹²C 2⁺ (L1219–1225); Hoyle 0₂⁺ by coupled-K hyperspherical 3α on V_BO (L1227); γ ledger (Table L1305–1341) | Configurations per nucleus; V_BO | — | A configuration generator; a general many-α solver | Minutes per nucleus (M04); ms for hyperradial | No (hand-built). Machines #2/#3 make cluster states and rotor 2⁺ chart-wide over α-conjugates |
| **Geometry / knot type** | Nucleon: (2,3) trefoil, fixed (NG L183–196, L229). Nucleus: A disjoint trefoils (L634; A6) arranged into blocks (L918–1009) and blocks into stated shapes for light nuclei ([README table](README.md#nucleus-a-trefoil-cavities-held-by-overlapping-wakes-organised-into-sealed-blocks)); M02 optimises explicit 3D trefoil placements for selected light nuclei with the Part I bank (M02 L142–340; A2) | (Z,N) for the partition; energies for placements | — | Placement rule beyond the light cases (A29) | Partition: microseconds. M02 optimisation: minutes for A ≤ 14 | **Partition label: yes** (A8). Coordinates: α-conjugate via #1 |
| **Fission / scission** | Static weakest-link graph min-cut W_cut over 2^(A−1) − 1 bipartitions and continuous rearrangement/scission tracers for light nuclei (M02 L13–17, L255–340, L704); cleavage law (L1271) | Pair-energy matrix of an explicit geometry | Part I bank in M02 (A2) | Heavy-nucleus geometry; exhaustive cut is exponential in A, so heavy nuclei need max-flow/spectral cuts | Light: seconds | No. α-conjugate cluster fission via #1 geometry (#4) |
| **Atomic spectra / ionization energies** | One-electron: E_n, E_bind(Z) (CS L4028–4032; CM L1130–1140); 1→2 line (3/8)α²m_ec² for Z = 1 (CS L4036–4039). Two-electron: closed form + 3-parameter variational (CS L4044–4064). H-atom field topology, no hyperfine interval (NG L592; CM L1140) | Z, N (reduced mass) | None | Finite size, QED (A22); ≥ 3 electrons (A25) | Microseconds | **Yes**: H-like for all nuclides (#0); He-like for all Z with A24 |

## Results already on record (light nuclei)

NG's own tables give ground energies, radii, moments and lines for A = 2–14 (NG Tables
L867–897, L1232–1341). Their provenance is uneven: some come from runnable scripts, some only
from the `temp.py` docstring, and some subtract literal reference energies. Use the
[light-nucleus history](../upstream/history-light-results.md) and the
[binding replay](../atlas/binding/replay/results.md) before importing any of them as
`derived` (A26).



===== CONTEXT FILE nuclear/theory/results/alpha-gas.md =====
# Machine #2 `alpha-gas-0plus`: results

Dilute nα 0⁺ ("Hoyle-analogue") states for n = 2–7 from the theory's own 2α potential.
Preregistration: [alpha-gas-prereg.md](alpha-gas-prereg.md), commit **990ec1a**, frozen
before any n ≥ 4 run or lookup. Spec: [machines.md, machine #2](../machines.md). Code:
[`alpha_gas_vbo.py`](../machines/alpha_gas_vbo.py) (V_BO table),
[`alpha_gas.py`](../machines/alpha_gas.py) (solver; sha256 `ecba3459…` unchanged since the
prereg), [`alpha_gas_collect.py`](../machines/alpha_gas_collect.py) (selection, error model,
JSON). Raw runs: [`alpha-gas-work/`](alpha-gas-work/).

## Bottom line

1. **¹²C Hoyle (calibration, no free parameter): +0.372 MeV above the 3α threshold vs
   +0.379 measured.** With the AME threshold, E_x = 7.646 MeV vs 7.654. That is closer
   than NG's own 7.466. The anchor-convention sensitivity is ±0.19 MeV, so the 7 keV agreement
   is partly luck.
2. **NG's 7.466 MeV is not a property of his potential.** We reproduce it exactly
   (−84.8219 MeV → 7.4661 MeV). Four recipe choices move it by 0.5–1.3 MeV each: the 12.5 fm
   box, a non-symmetric K = 2 channel weighted ×3, a curve shifted 0.464 MeV/pair deeper
   than the V_BO the text states, and a literal ground energy. In a large box the as-coded
   potential has no state at NG's energy (table below).
3. **Held out (n = 4–7): the theory's V_BO, used pairwise, fails the n-trend.**
   - ¹⁶O: the lowest quasi-bound 4α 0⁺ lies at +0.25 ± 0.36 MeV, against +0.66 for the
     15.097 MeV 0⁺₆ candidate. That is "consistent" under the prereg tolerance, not a hit.
   - ²⁰Ne, ²⁴Mg, ²⁸Si: the gas state sinks below the nα threshold (−0.02, −0.40,
     −0.85 MeV). The candidates and conventional α-boson models instead rise to +2 to +5 MeV.
   - Cause: the attraction is pairwise only and grows as n(n−1)/2, with no 3α repulsion
     ([A27](../assumptions.md#a27), A-AG-3). The preregistered selection rule does no better
     (§4).
4. **⁸Be: +249 keV (Γ = 12.5 keV) vs +91.84 keV (Γ = 5.57 eV).** This matches NG's own
   statement that the static "Helmholtz" ⁸Be is unbound by 0.26 MeV (L1204).

## 1. V_BO(R), recomputed (A-AG-1, A-AG-2)

**Run.** `alpha_gas_vbo.py` imports the pinned Module 04 file **unmodified**, as a library
(sha256 `7ab92882…`, upstream `d2bda8d`). It evaluates the per-point body of
`run_section20_covariant_closure` (M04 L3122–3171): J = 0-projected 2α "dumbbell" energy with
the covariant IE kernel, plus the box and Gordon terms, minus 2E_α. The mesh is 591 points,
0.5–30 fm, step 0.05 fm. Host `tosh` (i7-7700K, Python 3.12.16, NumPy 2.5.5),
2026-12-07T03:45Z, 309 s. E_α = −28.24325 MeV.

**Checks.**
- The 15 upstream mesh points match an independent 15-point run to all printed digits.
- J = 0 β quadrature, 16+16 vs 32+32 nodes: < 2 keV for R ≤ 12.42 fm, but up to 0.11 MeV
  beyond 16 fm.
- Beyond ~13 fm the kernel energy is not 1/R. It bumps up to +6.55 MeV at 19 fm and then
  decays, because the kernel's Coulomb is a sum-of-Gaussians fit (`VCoul_erf`).

**Which curve NG states vs which he uses.**

| R (fm) | NG L1204 states | e(R) − c, c = e(12.42) − 4αħc/12.42 = 5.0964 ("text") | e(R) − e(12.42) (M04 as coded, "ng15") |
|---:|---:|---:|---:|
| 1.50 | +9.14 | +9.140 | +8.676 |
| 4.20 | −2.405 (called the minimum) | −2.409 (true minimum −2.573 at 3.90) | −2.873 |
| 6.0 | 0 | −0.061 | −0.525 |
| 10.50 | +0.486 (crest) | +0.482 (crest at 10.7) | +0.018 |
| > 12.42 | Coulomb tail implied | bare 4αħc/R | **0** |

So the text's V_BO is the kernel curve **joined to bare Coulomb at 12.42 fm**. M04's Hoyle
solve (L3172) instead subtracts e(12.42), which still contains 0.464 MeV of Coulomb. Its
potential is therefore 0.464 MeV deeper per pair at every R, with no Coulomb tail.
We use "text" (preregistered); "ng15" is a reported variant.

**For reuse (block-bond v2 etc.):** [`cards/data/derived/alpha-gas-vbo-curve.json`](../../cards/data/derived/alpha-gas-vbo-curve.json).
- **Format:** `rows` = `[R_fm, V_MeV, e_raw_MeV]`, with V = e_raw − c and c = 5.09642 MeV.
- **Validity:**
  - 0.5 ≤ R ≤ 12.42 fm: use V.
  - R > 12.42 fm: use 4αħc/R = 5.7598/R MeV. The raw values there are kept for audit only;
    they are not physics.
  - R < 0.5 fm: not computed. We hold V(0.5) = +9.77 MeV constant. Note that the core is
    **soft**: the maximum is +10.1 MeV at 1.0 fm.
- **Interpolation:** linear on 0.05 fm is adequate.
- **Build:** the file has no `machine` key, so `build.py` skips it ("skip … 'machine'").

## 2. NG's Hoyle number, decomposed (n = 3, M04 recipe)

Our replica (`ng_replica`, same FD grid and channels) reproduces his E(0⁺₂) = −84.8219 MeV
and 7.4661 MeV. In the same box, his own model's lowest 0⁺ lies only 1.699 MeV below the 3α
threshold. The *internal* excitation is therefore 1.607 MeV. The 7.466 comes from the literal
−92.288 MeV ground energy (M04 L3203), which belongs to a different calculation.

| Potential | Box | Channel weights | lowest, 2nd eigenvalue (MeV vs 3α) | "Ex" with −92.288 |
|---|---:|---|---|---:|
| ng15 | 12.5 | ×3 all K (as coded) | −1.699, **−0.092** | **7.466** |
| ng15 | 40 | ×3 all K | −1.708, −0.634 | 6.925 |
| ng15 | 12.5 | symmetric f_k f_k′ | −0.805, +1.038 | 8.596 |
| ng15 | 40 | symmetric f_k f_k′ | −0.828, −0.026 | 7.532 |
| text | 12.5 | ×3 all K | −0.482, +1.186 | 8.744 |

The ×3 recipe keeps a K = 2 channel. No L = 0 state of three identical bosons lives there:
f₂² = 0, which our Monte Carlo confirms. That channel adds about 0.9 MeV of spurious
binding. In the 40 fm box the second state is a discretized-continuum level, not a
resonance. With the correct weights and a large box, the as-coded potential gives one bound
3α state (−0.88 MeV at K ≤ 12) plus a near-threshold extended state (−0.056 MeV, rms ρ 22 fm).
Neither is a sub-barrier resonance, because there is no Coulomb tail.

## 3. Method as run (prereg §2)

- **Equations.** PHEM coupled hyperradial equations for n point α bosons. Channels K ≤ 0, 6,
  12, 20. The f_k² were checked by Monte Carlo (n = 3, 4, 5, 7; ≤ 0.01).
- **Radial solve.** Sine DVR with h = 0.15 fm. Resonances come from a CAP (Riss–Meyer
  stationary point over 18 η), cross-checked by box stabilization at 40/50/60 fm.
- **Batch.** Host `tosh`, 2026-12-07 04:15–05:33Z, 78 min wall, five n in parallel. The cost
  is almost all dense complex diagonalization at K ≤ 20. A real solve takes seconds.
- **Calibration-stage bug, found and fixed before the prereg.** The DVR kinetic matrix was
  doubled. The replica disagreed with the DVR, and a particle-in-a-box test confirmed the
  factor. The fix predates the prereg hash, and the buggy draft is in 3ca3dc8.

## 4. Results

Energies are in MeV relative to the nα threshold (E_thr). σ is the preregistered
√(Δ₁₂C² + σ_K² + σ_conv²), with Δ₁₂C = −0.0076 MeV.

**Lowest quasi-bound 0⁺ (deviation D1; this is what goes on the cards):**

| Nucleus | E_thr, K≤0 / 6 / 12 / 20 | σ_K | σ_conv | σ | Γ | α-centre rms (fm) | size ⊕ r_E(α) (fm) | E_x (AME thr) |
|---|---|---:|---:|---:|---|---:|---:|---:|
| ⁸Be (n=2) | +0.249 (s-wave, exact in 1D) | — | — | — | 12.5 keV | — | — | 0.249 |
| ¹²C | 0.913 / 0.442 / 0.380 / **0.372** | 0.008 | 0.186 | 0.187 | ≈ 20 eV (CAP, unvalidated) | 3.87 | 4.23 | **7.646** |
| ¹⁶O | 1.581 / 0.601 / 0.281 / **0.252** | 0.029 | 0.363 | 0.364 | < 1 eV | 3.88 | 4.23 | 14.689 |
| ²⁰Ne | 2.279 / 0.784 / 0.042 / **−0.020** | 0.062 | 0.573 | 0.577 | bound in model | 3.90 | 4.25 | 19.147 |
| ²⁴Mg | 3.016 / 0.969 / −0.292 / **−0.397** | 0.105 | 0.813 | 0.820 | bound in model | 3.94 | 4.28 | 28.086 |
| ²⁸Si | 3.797 / 1.144 / −0.683 / **−0.845** | 0.162 | 1.077 | 1.089 | bound in model | 3.97 | 4.32 | 37.622 |

- **Grid check (h = 0.10 vs 0.15 fm, K ≤ 12):** ¹²C 0.37999 vs 0.37999; ²⁸Si −0.68321
  vs −0.68321.
- **K convergence:** the last step (K 12 → 20) moves ≤ 0.16 MeV and is shrinking, so the
  lowest state is converged under the prereg's 0.10 MeV flag for n ≤ 5 and marginal for
  n = 6, 7.
- **Size:** it barely grows with n (3.9 fm α-centre rms). These are **not dilute** in the
  Yamada–Schuck sense, whose radii rise to 5.2 fm.

**Preregistered rule, applied literally (largest inner rms below the K = 0 barrier):**

| Nucleus | E_thr | Γ | σ | Converged? |
|---|---:|---:|---:|---|
| ¹²C | 0.372 | — | 0.187 | yes (same state as D1) |
| ¹⁶O | 1.364 | 0.78 MeV | 0.555 | **no**: σ_K = 0.47, and the rule picks different states at different K |
| ²⁰Ne | 2.549 | 1.92 MeV | 0.808 | **no**: σ_K = 0.47 |
| ²⁴Mg | 2.594 | 1.66 MeV | 1.942 | **no**: σ_K = 1.67 |
| ²⁸Si | 2.139 | 1.07 MeV | 4.161 | **no**: σ_K = 3.48; h = 0.10 gives 3.04 vs 5.62 at K ≤ 12 |

For n ≥ 4 these picks are broad CAP pseudo-resonances: discretized higher-K continuum with
c-norm inner fraction > 0.5. The prereg rule had no width cut. That is why D1 exists (§6).

**Other narrow states** (the 1-node "breathing" excitation of the D1 state, Γ < 0.15 MeV):

| Nucleus | E_thr | Γ |
|---|---:|---:|
| ²⁰Ne | +1.703 | 31 keV |
| ²⁴Mg | +1.736 | 122 keV |
| ²⁸Si | +1.555 | 8.5 keV |

Also listed in [collect.out](alpha-gas-work/collect.out) (post hoc, not scored).

**As-coded potential (ng15, K ≤ 12), lowest states:**

| Nucleus | E_thr |
|---|---:|
| ¹²C | −0.88 |
| ¹⁶O | −2.13 |
| ²⁰Ne | −3.81 |
| ²⁴Mg | −5.88 |
| ²⁸Si | −8.30 |

Everything is overbound and nothing is gas-like; ⁸Be is bound by 177 keV.

## 5. Comparison with measurement and conventional models

Measured E_thr = E_x − S_nα, using AME2020 thresholds (prereg §1).

| Nucleus | Measured candidate (E_x → E_thr) | Status | D1 pred. | Prereg-rule pred. | Conventional (verified) |
|---|---|---|---|---|---|
| ⁸Be | g.s. 0⁺, E_R = +91.84 keV, Γ = 5.57(25) eV (ENSDF, Tilley 2004) | established | +249 keV, Γ 12.5 keV | same | Yamada–Schuck 2α potential is **fitted** to 92 keV |
| ¹²C | 0⁺₂ 7.6541 MeV → **+0.379**, Γ 9.3(9) eV (ENSDF, Kelley 2017) | established | **+0.372** (cal.) | same | Lattice EFT: −85(3) MeV total vs −84.51 exp (Epelbaum+, PRL 106, 192501 (2011)). Yamada–Schuck point-α Hill–Wheeler: −0.01 (PRC 69, 024309 (2004), Table V) |
| ¹⁶O | 0⁺₆ 15.097(5) MeV → **+0.660**, Γ 166(30) keV (ENSDF, Tilley et al. evaluation, cut-off 1992) | **disputed as condensate.** Funaki+ 4α OCM puts their condensate 0⁺₆ "about 2 MeV above" threshold, R ≈ 5 fm (PRL 101, 082502 (2008)). Barbui+ see a 4α structure near 15.2 MeV (PRC 98, 044601 (2018)). Bishop+ find no evidence that the 15.1 decays via the Hoyle state (PRC 100, 034320 (2019)) | +0.252 ± 0.364: Δ = −0.41, **consistent** | +1.364 ± 0.555 (unconverged): Δ = +0.70, **consistent** | Yamada–Schuck +0.11 (rms 3.90 fm). Funaki OCM ≈ +2 |
| ²⁰Ne | 23.6 → **+4.43** (primary, first named); 21.8 → +2.63; 21.2 → +2.03 (Adachi+, PLB 819, 136411 (2021)). Not in the ENSDF evaluation (1998 cut-off) | **tentative** candidates (coincidence with ¹⁶O condensate candidate) | −0.020 ± 0.577: **miss** (all three) | +2.55 ± 0.81: **miss** vs primary (Δ = −1.89); would hit 21.2/21.8 | Yamada–Schuck +1.11 (rms 4.20) |
| ²⁴Mg | 33.3 → **+4.82** (Fujikawa+, PLB 2023, 138384, ¹²C+¹²C → ¹²C(0⁺₂)+¹²C); ~34 MeV peak in 4α events (Barbui+ 2018) | **tentative**. Bishop+ 2019 saw no new states up to ²⁴Mg | −0.397 ± 0.820: **miss** | +2.59 ± 1.94 (unconverged): Δ = −2.22, **consistent** | Yamada–Schuck +3.13 (rms 4.69) |
| ²⁸Si | none found (arXiv and OpenAlex search, 2026-12-07) | no candidate | −0.845 ± 1.089 | +2.14 ± 4.16 | Yamada–Schuck +5.58 (rms 5.24) |

**Scores (prereg §4).**
- **Prereg-literal:** ¹⁶O consistent (unconverged), ²⁰Ne miss, ²⁴Mg consistent (σ ≈ 2 MeV,
  unconverged), ²⁸Si unscorable.
- **D1:** ¹⁶O consistent, ²⁰Ne miss, ²⁴Mg miss.
- **Hits:** none, under either rule.

Unverified and so not cited: THSR numbers for n ≥ 4, AMD/FMD 0⁺ energies, and the lattice
¹⁶O condensate-state energy. The ¹⁶O lattice paper (PRL 112, 102501 (2014)) is cited only
for structure.

**Where a confident prediction would matter.** The disputed ¹⁶O 0⁺₆ and the tentative
²⁰Ne/²⁴Mg candidates. Here the theory's pairwise V_BO says ¹⁶O sits closer to threshold than
OCM (+0.25 vs ≈ +2) and near Yamada–Schuck (+0.11). For n ≥ 5 its states lie *below*
threshold, opposite in sign to every candidate and model. That is a sharp, falsifiable
statement, and the tentative data already disfavour it.

## 6. Deviations from the prereg

- **D1 (selection rule).** The card value is the lowest quasi-bound 0⁺ state, not the
  preregistered largest-rms state.
  - **Why:** the prereg rule had no width cut. For n ≥ 4 it selects broad (Γ ≈ 0.8–1.9 MeV)
    continuum pseudo-states that are K- and grid-unconverged.
  - **What is kept:** both are reported and scored, and the derived JSON keeps the prereg
    values per card (`prereg_rule_*`).
  - **Why this choice:** in a point-α model with a shallow local V_BO there is no compact
    Pauli ground state, so the lowest 0⁺ *is* the all-α-in-one-orbit state. This matches the
    Yamada–Schuck GP/Hill–Wheeler identification.
  - **Cost:** chosen after seeing n ≥ 4 output. D1 scores no better than the prereg rule.
- **Measured E_thr for ¹²C.** The prereg wrote 0.3795 (7.6542). ENSDF gives 7.6541 → 0.3794.
  Negligible.
- No code change after the prereg (solver hash unchanged). `alpha_gas_collect.py` was written
  after the prereg; it only post-processes.

## 7. Assumptions (A-AG-n; theory-wide ones in [assumptions.md](../assumptions.md))

| Id | Going with | Alternatives | Rework impact |
|---|---|---|---|
| A-AG-1 | V_BO = M04's own kernel, imported unmodified; we change only the mesh | Reimplement the Slater/GCM engine (~1000 lines) | None if the kernel is what NG means. A reimplementation would add our errors, not test his |
| A-AG-2 | "text" anchor: join to bare Coulomb at 12.42 fm (reproduces L1204) | "ng15" as coded; anchor at 10.5 fm | ng15 lowers the lowest state by 1.3–7.6 MeV (n = 3–7, K ≤ 12). Anchor choice: σ_conv = 0.19–1.08 MeV. **Second most important.** Q for Binyamin: which curve is V_BO? |
| A-AG-3 | Point α bosons; pairwise V_BO only; no 3α/4α terms, no spectator dressing (extends A27) | NG's spectator-dressed V_αα(R; Σ_spec) and 3B/4B inclusion–exclusion (NG L958–962, L1110); a Yamada–Schuck-style 3α repulsion | **Most important.** It drives the n ≥ 5 collapse below threshold. A repulsive 3α term of Yamada–Schuck size (+0.1 to +0.8 MeV for n = 3–7, their Table II) would push these states up toward the candidates. Rework: add a 3-body hyperradial term; minutes |
| A-AG-4 | PHEM: s-wave pair correlations, l = 0 potential harmonics, K ≤ 20 | Full symmetric HH with l > 0 pairs; correlated Gaussians/SVM | K tail ≤ 0.16 MeV for the D1 state. Missing l > 0 pair components would most likely lower energies further (variational direction unknown for PHEM) |
| A-AG-5 | Selection rule as preregistered, plus D1 | Width-cut rule; node-count rule (NG's "index 1") | §4–§6 |
| A-AG-6 | M_α = 2M_p + 2M_n + E_α(theory) | Measured M_α | ~0.01% in ħ²/2M; negligible |
| A-AG-7 | E_x uses the measured AME nα threshold, because the model has no bound compact ground state (n = 3, 4) and, for n ≥ 5, its lowest state *is* the gas state | NG's literal −92.288 for ¹²C (gives 7.930); machine #1 ground energies | Only the E_x file depends on it. The threshold-relative file is purely derived |
| A-AG-8 | V(R < 0.5 fm) = V(0.5); the core is soft (~10 MeV) | A hard core | Small for dilute states. Relevant to the overbinding at large n |

## 8. Outputs

- [`cards/data/derived/alpha-gas-0plus.json`](../../cards/data/derived/alpha-gas-0plus.json):
  `alpha_condensate_0plus_energy[above_nalpha_threshold]`, keV, label `derived`, zero fitted
  parameters.
  - Cards: nuc-4-4 (⁸Be, calibration), nuc-6-6 (calibration), nuc-8-8 … nuc-14-14
    (held-out).
  - Extras per card: width, radii, σ parts, prereg-rule values.
- [`cards/data/derived/alpha-gas-0plus-ex.json`](../../cards/data/derived/alpha-gas-0plus-ex.json):
  `alpha_condensate_0plus_energy[excitation]`. Same values plus the AME threshold (A-AG-7).
- [`cards/data/derived/alpha-gas-vbo-curve.json`](../../cards/data/derived/alpha-gas-vbo-curve.json):
  the V_BO curve (§1).

**Reproduce:**

```sh
python3 alpha_gas_vbo.py --m04 "<repo>/repos/asymmetric-tensor/Nuclear Geometry/trefoil_04_part2_quantum_gcm_z3_to_z7.py" --out vbo_dense.json --rmin 0.5 --rmax 30 --dr 0.05  # tosh, 5 min
bash alpha-gas-work/runall.sh            # tosh, 78 min (main + variants)
python3 -B nuclear/theory/machines/alpha_gas_collect.py   # local, stdlib
```



===== CONTEXT FILE nuclear/theory/results/block-bond-v2.md =====
# Block-bond v2 (machine #1b, iteration 2): results

Chart-wide binding energy and charge radius from Binyamin's sealed-block picture. v2 replaces
v1's four-point α–α potential with the recomputed V_BO curve, puts Coulomb between every charged
block, makes each non-α block's binding depend on its environment (NG's immersion form,
calibrated only on NG's own light-nucleus energies), and optimises the geometry.
Preregistration: [block-bond-v2-prereg.md](block-bond-v2-prereg.md), commit **`7d4878f`**,
committed before any comparison. Code: [`block_bond_v2.py`](../machines/block_bond_v2.py)
(model, optimiser), [`block_bond_v2_run.py`](../machines/block_bond_v2_run.py) (chart driver),
[`block_bond_v2_score.py`](../machines/block_bond_v2_score.py) (scoring, card JSON). v1:
[block-bond.md](block-bond.md). Upstream pin `d2bda8d`.

**Bottom line: v2 fails, and fails worse than v1.** All four preregistered verdict criteria
fail (section 8 of the prereg).

| criterion | threshold | result |
|---|---|---|
| v2 improves on v1 | BB2-0 all-measured rms < 44.8 **and** split-R < 47.2 MeV | **288.3** and **303.8** MeV: fails |
| competitive at k = 0 | ≤ 14.6 MeV (fixed Geant4 drop) | 288.3: fails |
| BB2-fit like-for-like with LD-refit (k = 5) | split-H oos ≤ 3.7 **and** split-R ≤ 54.9 MeV | **27.6** and **115.4**: fails |
| drip line | counts only | 93/129 observed nuclides bound, 1/11 unbound ones unbound (LD-refit 120/129, 11/11) |

The cause is precise. NG's light-nucleus seam energies are cooperative: per-contact binding grows
with the number of contacts. Fitting NG's own immersion form S = χ₁Λ̃ − ½χ₂Λ̃² to them gives
χ₂ < 0. Extrapolated from the calibrated range (Λ̃ ≤ 0.27, at most 3 contacts) to bulk
coordination (Λ̃ ≈ 0.52), each dineutron in a heavy nucleus is bound by about 45 MeV. ¹⁴C,
where it was calibrated, gives 13 MeV, and the measured S_2n of heavy nuclei is 10–16 MeV. Binding
therefore grows almost linearly with the number of 2n blocks. That gives overbinding of
+486 MeV mean at A ≥ 200, a neutron-excess slope of 39 MeV per unit I²A, and no neutron drip
line anywhere on the chart. The geometry optimiser makes it worse, because it finds the
configurations that exploit the immersion term: dineutrons interleaved among α blocks, and in
373 nuclides α pairs stacked on top of each other through V_text's soft core.

What v2 fixed: the α–α part. With the full curve and Coulomb everywhere, α-conjugate nuclei
up to ⁴⁰Ca are within +0.3 to +5.3 MeV of experiment (v1: −0.2 to −6.2), with zero fitted
parameters. That success is confined to N = Z: ⁵⁶Ni is +18 and ¹⁰⁰Sn +74 MeV.

## 1. Binding energy on measured masses (AME2020, non-`#`, A ≥ 2, 0 < Z < A, n = 2,548)

ΔB = B_model − B_AME (MeV, total). Cells: **rms / median |ΔB| / mean ΔB**. A positive mean
means the model overbinds.

| model | k | all | 2–19 (93) | 20–59 (333) | 60–119 (665) | 120–199 (989) | 200+ (468) |
|---|---|---|---|---|---|---|---|
| **BB2-0** (preregistered, `derived`) | 0 | **288.3** / 223.0 / +234.0 | 12.8 / 4.3 / +7.8 | 35.0 / 23.9 / +28.0 | 113.5 / 98.8 / +104.4 | 301.0 / 293.9 / +292.5 | 491.7 / 490.4 / +486.1 |
| v1 BB-0 | 0 | 44.8 / 23.6 / +16.5 | 6.6 / 3.5 / +1.1 | 14.0 / 11.1 / −10.7 | 23.7 / 19.5 / −14.7 | 40.3 / 27.0 / +18.8 | 81.0 / 79.9 / +78.3 |
| Geant4 liquid drop (fixed) | 0 (5 upstream) | 14.6 / 12.1 / +11.8 | 11.1 / 4.0 / −6.7 | 5.3 / 3.7 / +2.1 | 8.5 / 8.3 / +8.0 | 14.9 / 15.0 / +14.2 | 23.3 / 24.8 / +22.7 |
| **BB2-fit**, split H out-of-sample | 5 | **27.6** / 19.8 / −6.5 | 8.3 / 4.1 / +4.3 | 14.8 / 10.7 / −7.3 | 27.7 / 24.1 / −23.1 | 30.8 / 22.2 / −5.5 | 29.7 / 20.3 / +13.6 |
| v1 BB-fit, split H oos | 9 | 23.4 / 16.3 / −5.8 | 9.8 / 5.5 / +6.7 | 14.3 / 7.5 / −8.1 | 28.5 / 25.7 / −18.9 | 20.8 / 14.3 / −8.9 | 27.5 / 19.4 / +18.6 |
| LD-refit, split H oos | 5 | **3.7 / 2.0** / +0.0 | 8.9 / 3.2 / −4.1 | 4.1 / 3.0 / +1.7 | 2.9 / 2.1 / +0.9 | 2.6 / 0.8 / −1.1 | 4.3 / 3.4 / +0.7 |

**Split R** (train A ≤ 40, n = 256; test A > 40, n = 2,292), rms / median / mean on the test set:
BB2-0 303.8 / 256.1 / +258.5; v1 BB-0 47.2 / 27.1 / +18.9; Geant4 LD 15.2 / 13.0 / +13.4;
**BB2-fit 115.4** / 70.6 / +87.5 (v1 BB-fit 89.0); LD-refit 54.9 / 29.0 / +39.1.

**BB2-fit coefficients** (scale factors on the BB2-0 terms; 1 = no change). All-data:
α–α nuclear 0.78, {n,p} 2.24, {2n,2p} 0.65, d 0.87, {t,h} 1.12. Trained on A ≤ 40:
1.09, 0.60, 0.61, 0.50, 0.85. The fit cuts the dineutron immersion by a third, but five
global scale factors cannot turn the quadratic-in-N_2n growth into a symmetry energy (section 5).

**Light nuclei.** On the 82 A ≤ 19 nuclides that are not calibration inputs, BB2-0 has
rms 13.6, median 5.3, mean +8.8 MeV. v1 had 7.0 / 4.4 / +1.1, Geant4 LD 11.8 / 5.0 / −7.4 and
LD-refit 9.5 / 4.0 / −4.7. v1's one possible win is gone. Selected cases (ΔB, MeV):
- ⁶He +1.7 (v1 +3.2)
- ¹¹Li +9.1 (v1 −22.5): X–Y wake contacts now bind the 3t ⊕ 2n halo, and overdo it.
- ¹⁶Be +41.9, ²⁴O +30.2, ⁴⁸Ca +44.3, ¹³²Sn +253, ²⁰⁸Pb +436, ²³⁸U +570.

**α-conjugate nuclei (N = Z = 2n_α, no non-α block; zero fitted parameters).** ΔB in MeV:

| nucleus | BB2-0 | v1 |
|---|---:|---:|
| ¹²C | +0.29 | −0.22 |
| ¹⁶O | +0.79 | −0.22 |
| ²⁰Ne | +2.2 | −0.2 |
| ²⁸Si | +0.77 | −5.5 |
| ³²S | +3.3 | −5.7 |
| ⁴⁰Ca | +5.3 | −6.2 |
| ⁴⁸Cr | +9.7 | −1.2 |
| ⁵⁶Ni | +18.0 | +1.8 |
| ⁶⁴Ge | +28.3 | +11.0 |
| ⁷²Kr | +39.7 | +19.5 |
| ¹⁰⁰Sn | +73.8 | +31.7 |

The recomputed curve's minimum is −2.573 MeV at 3.90 fm, deeper than v1's −2.405 at 4.20, and
its attraction reaches 6 fm. That improves A ≤ 40 and overbinds by about 3 MeV per added α beyond
⁴⁰Ca. Coulomb is now complete, so this overbinding is not a hidden Coulomb omission as it was in
v1 (driver 1 of v1).

Diagnostics for BB2-0 (rms / mean, MeV):

| group | n | rms | mean |
|---|---:|---:|---:|
| even-even | 663 | 298 | +243 |
| odd-A | 1275 | 289 | +235 |
| odd-odd | 610 | 275 | +223 |
| N = Z | 42 | 40 | +27 |
| has an h block | 54 | 13 | +9 |
| magic Z or N, A > 40 | 184 | 247 | +197 |
| non-magic, A > 40 | 2108 | 308 | +264 |

The error is so large that shell structure cannot be seen. Per-nuclide numbers:
[block-bond-v2-residuals.csv](block-bond-v2-residuals.csv). Map:
[block-bond-v2-residuals.png](block-bond-v2-residuals.png), same layout as v1. Panels are
BB2-0, BB2-fit out-of-sample, and LD-refit out-of-sample; colour saturates at ±20 MeV, red =
overbinds. All metrics: [block-bond-v2-metrics.json](block-bond-v2-metrics.json).

## 2. Variants (preregistered; same 2,548 measured nuclides)

The second column is **post hoc**, not preregistered. It is the same variant's best *lattice*
state, before the continuous relaxation that lets α pairs collapse (section 5, driver 3).

| variant | rms / median / mean (prereg) | collapsed (α–α < 1 fm) | post hoc: lattice-only rms / mean | A ≥ 200 mean (prereg) |
|---|---|---:|---|---:|
| **BB2-0** | 288.3 / 223.0 / +234.0 | 373 | 270.6 / +216.8 | +486 |
| BB2-greedy (v1 lattice, no optimisation) | 179.2 / 113.9 / +135.5 | 0 | same | +329 |
| BB2-ng15 (as-coded curve) | 608.5 / 466.1 / +489.1 | 56 | 588.5 / +478.1 | +1055 |
| BB2-lin (χ₂ = 0, saturating) | 339.8 / 164.6 / +235.4 | 1571 | 96.9 / +72.1 | +653 |
| BB2-clamp (Σ capped at k = 3) | 214.9 / 75.3 / +137.7 | 1351 | **37.5 / +20.8** | +412 |
| BB2-s06 (σ_c = 0.06) | 498.1 / 378.3 / +401.7 | 1073 | 421.7 / +340.8 | +841 |
| BB2-s24 (σ_c = 0.24) | 437.7 / 232.7 / +317.6 | 1672 | 155.5 / +122.2 | +822 |
| BB2-dress (NG anti-screening; lattice only by prereg) | **73.4** / 51.5 / −0.4 | 0 | same | +38 |

Reading:

- **Every preregistered variant fails.** The best is BB2-dress: rms 73.4 MeV with a small mean
  error, but band means of −9, −15 and +38 MeV. NG's anti-screening terms make Coulomb stronger
  in proportion to immersion, and that partly cancels the immersion overbinding. Its rms is
  still above v1's 44.8.
- **ng15 doubles the error.** 0.464 MeV/pair over every pair inside 12.42 fm is a large bias,
  which confirms that "text" is the right curve for a chart-wide machine.
- **The σ_c variants are worse on both sides.** The calibration rescales χ, so the wake strength
  does not cancel out: s06 extrapolates further in contact number, and s24 lets more neighbours
  inside the saturated region.
- **Post-hoc clamp (37.5 MeV rms) is below v1's 44.8, but it is not a result.** It combines a
  bracket chosen after seeing the calibration constants with an optimiser setting chosen after
  seeing collapse. It only points at the mechanism: when immersion cannot exceed what NG
  calibrated, the machine stops running away. Its split-H, region, drip-line and blind behaviour
  were not evaluated.
- **The optimiser residual is negligible by comparison.** On 30 nuclides (every 30th measured
  A ≥ 40), 4× moves and 4 restarts change B by rms 7.8 MeV, max 24.6, mean −0.2. That is small
  next to 288 MeV.
- **The geometry gain is real, and it goes the wrong way.** Annealing lowers E by a mean of
  81 MeV relative to v1's greedy lattice, and relaxation by another 17 MeV (rms 43).

## 3. Published models, like for like by fitted-parameter count

These are on identical nuclide sets (rms MeV). Most models were fitted to these masses;
out-of-fit rows are shown where tables flag them.

| model (k ≈) | n | model | BB2-0 | BB2-fit oos (k=5) | LD-refit oos (k=5) | v1 BB-0 |
|---|---:|---:|---:|---:|---:|---:|
| WS4 (≈ 13 + corr.) | 2457 | 0.29 | 293.5 | 28.0 | 3.20 | 45.6 |
| DZ28 (28) | 2457 | 0.43 | 293.5 | 28.0 | 3.20 | 45.6 |
| HFB-24 (≈ 30) | 2457 | 0.56 | 293.5 | 28.0 | 3.20 | 45.6 |
| FRDM2012 (≈ 30+) | 2457 | 0.61 | 293.5 | 28.0 | 3.20 | 45.6 |
| FRLDM2012 (≈ 10–20) | 2457 | 0.71 | 293.5 | 28.0 | 3.20 | 45.6 |
| UNEDF0 (≈ 12) | 2484 | 1.43 | 290.3 | 27.7 | 3.26 | 44.8 |
| FRDM2012, its 322 out-of-fit nuclides | 322 | 0.79 | 336.9 | 26.9 | — | — |

The closest like-for-like comparison is the 5-parameter liquid drop against BB2-fit (k = 5):
3.7 vs 27.6 MeV. A model with 10–30 parameters is 40–100× better than BB2-fit. At k = 0, the
Geant4 drop beats BB2-0 by a factor of 20.

## 4. Blind post-2020 masses, drip line, neutron excess, radii

**Post-AME2020 masses** (`cards/data/post2020/`, scoring picks, score.py conventions;
model − measured mass excess, so a negative mean means the model is too bound). Cells: rms / mean, MeV.

| model | blind_clean (273) | was_est (60) | was_meas_clean (215) |
|---|---|---|---|
| **BB2-0** | 216.1 / −176.2 | 265.9 / −220.3 | 198.9 / −162.5 |
| BB2-fit (all-data fit) | 21.2 / +7.5 | 17.2 / −0.8 | 22.2 / +9.9 |
| BB2-dress | 90.8 / −31.5 | 117.8 | 81.3 |
| v1 BB-0 | 25.2 / +6.5 | 21.4 / −6.2 | 26.1 / +9.9 |
| v1 BB-fit | 23.1 / +13.0 | 20.2 / +5.5 | 23.8 / +15.0 |
| Geant4 LD (fixed) | 9.2 / −7.5 | 9.8 / −7.4 | 9.0 / −7.4 |
| LD-refit (all-data) | 3.5 / +0.7 | 3.4 / +1.3 | 3.5 / +0.5 |
| WS4 | 0.37 | 0.48 | 0.33 |
| FRDM2012 | 0.64 | 0.63 | 0.64 |
| DZ28 | 0.55 | 0.69 | 0.51 |
| UNEDF0 | 1.79 | 2.33 | 1.66 |
| AME2020 itself | 0.16 | 0.32 | 0.08 |

**Drip-line existence test** (`cards/samples/post-2020-discoveries.csv`, score.py rules and
skip list):

| source | bound obs. OK (tolerant) / n | unbound predicted unbound / n | not computable |
|---|---|---|---:|
| **BB2-0** | 93 / 129 | **1 / 11** | 0 |
| BB2-fit (all-data) | 80 / 129 | 4 / 11 | 0 |
| LD-refit (all-data) | 120 / 129 | 11 / 11 | 0 |
| v1 BB-0 | 103 / 129 | 3 / 8 | 3 |
| WS4 | 128 / 129 | 7 / 7 | 4 |
| FRDM2012 | 128 / 129 | 7 / 7 | 4 |
| AME2020 (incl. #) | 43 / 43 | 8 / 8 | 89 |

BB2-0 binds every observed-unbound neutron-rich system (²⁷O, ²⁸O, ³⁰F; minimum S 6.6–10.3 MeV).
It also makes 36 observed proton-rich and superheavy nuclei proton-unbound, by 2 to 179 MeV.
Those huge negative separation energies are mainly α–α collapse (section 5, driver 3), which
varies from one nucleus to the next.
- **Example, ¹⁴⁷Yb:** S_2p = −168 MeV, because the relaxation of ¹⁴⁵Er gains 236 MeV by stacking
  α pairs.
- **Without the relaxation:** the lattice-only energies of ¹⁴⁵Er, ¹⁴⁶Tm and ¹⁴⁷Yb are smooth
  (−1322, −1316, −1321 MeV).
- **Partition switches (α ↔ t/h) add smaller jumps.** **Neutron drip line:** for Z = 8, 10, 20, 28, 40 and 50, BB2-0 has
S_2n > 0 out to the last N in the table (N = 34, 40, 72, 82, 102, 126). WS4's last bound N is
16, 24, 44, 58, 82 and 108.

**Neutron excess.** Mean ΔB by N − Z, MeV:

| model | < 0 | 0–9 | 10–19 | 20–29 | 30–39 | ≥ 40 | slope vs I²A (A ≥ 20) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BB2-0 | +11 | +46 | +175 | +256 | +338 | +505 | **+38.9** |
| BB2-fit oos | −7 | −15 | −6 | −14 | −10 | +19 | +2.9 |
| v1 BB-0 | −5 | −5 | +2 | +10 | +24 | +74 | +5.7 |
| Geant4 LD | +0.4 | +4 | +10 | +14 | +15 | +23 | +1.4 |
| LD-refit oos | +0.4 | +0.6 | +0.1 | −0.3 | −1.9 | +1.5 | −0.0 |

The slope is the size of the missing symmetry term. BB2-0's is about 7× larger than v1's,
with the opposite physics from a symmetry energy: neutron excess gains binding.

**Charge radii** (907 measured, A ≥ 2; rms / median |Δr| / mean, fm):

| model | all | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---|---|---|---|---|---|
| **BB2-0** | 1.26 / 1.29 / +1.17 | 0.28 / 0.24 / +0.24 | 0.66 / 0.60 / +0.62 | 1.12 / 1.09 / +1.09 | 1.33 / 1.39 / +1.25 | 1.68 / 1.72 / +1.67 |
| v1 | 0.87 / 0.91 / +0.86 | 0.41 / 0.43 / +0.37 | 0.67 / 0.69 / +0.67 | 0.83 / 0.81 / +0.82 | 0.94 / 0.95 / +0.94 | 0.90 / 0.93 / +0.90 |
| r₀A^{1/3}, split H (k = 1) | 0.12 / 0.05 / −0.02 | 0.45 / 0.35 / −0.40 | 0.19 / 0.17 / −0.17 | 0.07 / 0.03 / −0.04 | 0.05 / 0.04 / +0.02 | 0.09 / 0.07 / +0.08 |

- BB2-0 radii have a median error of **+27%** (v1 +18%). The light band is better than v1 and
  better than r₀A^{1/3} on rms, but this is the same caveat as v1: it beats the formula's
  worst light cases, not its typical ones.
- Heavy radii are worse because the optimiser interleaves dineutrons among the α blocks, which
  dilutes the charge (²⁰⁸Pb 7.28 vs 5.50 fm).
- Model radii on the same nuclides are 0.02–0.05 fm rms.
- Post-2020 radii (43): BB2-0 rms 0.97, mean +0.88 fm; v1 0.75.

**Earned uncertainty (BB2-0, q68 of |ΔB| per band, cross-fold):**

| A band | 2–19 | 20–59 | 60–119 | 120–199 | 200+ |
|---|---:|---:|---:|---:|---:|
| q68 (MeV) | 8.3 | 34.3 | 125.6 | 327.2 | 537.2 |
| fold-swap coverage | 0.67–0.69 | 0.62–0.72 | 0.60–0.76 | 0.68 | 0.63–0.76 |

The bands are honest and useless. Agreement with AME `#` values is 401 MeV rms; agreement with
WS4 beyond AME is 850 MeV rms (v1: 64 and 143). **Block-bond v2 supplies no usable mass
information anywhere above A ≈ 20.**

## 5. Why it fails, precisely

1. **The calibrated immersion function is extrapolated about 2× beyond its data, and it is convex.**
   - **The fit.** From NG's seam energies (prereg 3.4): n: 1.03 MeV at k = 1 and 4.82 MeV at
     k = 3; d: 1.00, 2.76, 10.18 at k = 1, 2, 3. The fit gives χ₂ = −109 (n) and −479 (d). The
     2n, t and h blocks inherit n's shape.
   - **Where bulk blocks sit.** In heavy nuclei the mean immersion of a dineutron is Σ = 1.10
     (Λ̃ = 0.52). The calibration stops at Σ = 0.36 (Λ̃ = 0.265).
   - **Consequence.** S_2n(0.52) = 45 MeV, against 13.0 at the ¹⁴C calibration point.
   - **Budget for ²⁰⁸Pb (41α ⊕ 22·2n), MeV:**

     | term | MeV |
     |---|---:|
     | block internal | −1156.5 |
     | α–α, including +566.6 Coulomb | +67.5 |
     | immersion (22 × 44.9) | −988.3 |
     | steric | +4.4 |
     | **total** | **−2072.9**, vs −1636.4 measured |

   - **Same driver in ¹³²Sn and ⁴⁸Ca.** Immersion per 2n is 39.9 MeV in ¹³²Sn and 36.0 MeV in ⁴⁸Ca.
     Because each added dineutron adds ~40 MeV, there is no symmetry energy and no neutron drip
     line.
2. **The energy optimisation exploits the runaway term.**
   - Annealing moves 2n blocks into α-rich interiors, where Σ is largest: +81 MeV mean
     overbinding over v1's greedy lattice.
   - BB2-greedy (v1 lattice, same energy) has rms 179 MeV against BB2-0's 288.
   - Minimising a wrong energy function more thoroughly makes the prediction worse.
3. **α–α collapse through V_text's soft core** (a pathology of the preregistered rules, not
   patched).
   - The recomputed V_BO is at most 10.1 MeV inside 1 fm (alpha-gas A-AG-8). Wakes are additive,
     so two coincident α double the immersion of every neighbouring block.
   - The continuous relaxation finds this in 373 of 2,548 BB2-0 nuclides, and in 1,000–1,700
     for lin, clamp, s06 and s24. Lattice states, where sites are exclusive, never collapse.
   - In BB2-0 it adds about 17 MeV mean (lattice-only rms 270.6 vs 288.3). It varies from one
     nucleus to the next, up to about 240 MeV: ¹⁴⁵Er, for example. That roughness is what
     produces most of the proton-side drip-line misses.
   - In the saturating variants it is the dominant error: lin goes from 96.9 to 339.8, and clamp
     from 37.5 to 214.9.
   - NG's Saito seam projector (2n_r + L ≥ 4, L960) is supposed to forbid this. It is not in
     V_BO(R).
4. **Partition jumps** (A8 kept fixed for comparability). Moving one nucleon can replace an α
   block by a t or h block with a borrowed-shape immersion function. For example, ¹⁴⁶Tm vs
   ¹⁴⁷Yb changes the immersion by 35 MeV and adds 16 MeV of t–α Coulomb. These jumps add
   stripes to the map on top of the collapse roughness.
5. **What v2 did fix.** The α–α sector: full curve and complete Coulomb give α-conjugates to
   A = 40 within 5 MeV, at zero parameters. Charged-block Coulomb is consistent. The ¹¹Li
   underbinding (−22.5 in v1) is gone because X–Y contacts act through the wakes. None of this
   matters against driver 1.

## 6. Gap-fill assumptions (A-BB2-n; full table in the prereg, section 9)

These are the ones that decide the result, most important first.

| Id | going with | if wrong |
|---|---|---|
| **A-BB2-5** | S_X = χ₁Λ̃ − ½χ₂Λ̃², with χ fitted to NG's seam energies; 2n, t and h take n's shape | **Decides everything.** A saturating or capped S (post-hoc lattice clamp: 37.5 MeV rms) versus a convex one (288). Needs the solver's χ (A12, Q11) |
| **A-BB2-4** | additive wakes, σ_c = 0.12 per α contact (from Σ̄(¹²C) = 0.240), weights B_J/4, α not immersed | σ_c 0.06 and 0.24 both worsen. The additive form is what rewards collapse |
| **A-BB2-7 / A-BB2-1** | steric exclusion only for pairs with a non-α block; α–α relies on V_text's soft core | 373 collapsed BB2-0 nuclides. A Saito-type α–α exclusion would remove driver 3 |
| A-BB2-6 | ladder read as its static limit (core–block energy and immersion lumped into S(Σ)) | If the ladder's V_core,I saturates per anchor shell, it is the missing cap. Module 05 would settle this |
| A-BB2-9 | partition fixed (A8) | Odd-Z/odd-N jumps (stripes in the map) |
| A-BB2-10 | no 3α/4α or spectator dressing in BB2-0 | BB2-dress (NG L944–962) cuts rms from 288 to 73 |

## 7. What Binyamin's answers would change

- **#106 (Q11 χ₁/χ₂; Q21 V_BO dressing, 3B/4B)** has the largest impact.
  - **χ from his solver.** If his four-fermion solver gives χ₂ ≥ 0, or χ₁/χ₂ that saturate
    at Σ ≈ 1, driver 1 goes and the machine becomes testable again. The post-hoc clamp suggests
    the residual error would then be tens of MeV, not hundreds.
  - **Dressing and many-body terms.** If his spectator-dressed V_αα and 3B/4B terms are what
    make the seam energies look cooperative, our calibration double-counts them. In that case the
    seam energies should be divided into pair, immersion and many-body parts, not fitted by one
    convex S(Σ).
  - **Saito exclusion.** If the α–α Saito exclusion is meant to be a hard constraint, driver 3
    disappears.
- **#105 (Q7–Q9 partition, anchors, Module 05; Q12 Σ̄_core).**
  - **The ladder.** If the intended chart-wide method is the ⊕/⊖ ladder with explicit anchor
    energies, both v1 and v2 are the wrong machine. A ladder needs E_A₀ per anchor from a
    non-mass source. Module 05 would provide it.
  - **Σ̄_core.** A rule for Σ̄_core would replace our σ_c guess.
  - **Partition.** A partition-minimisation rule would remove the jumps.

## 8. Outputs

| file | content | label / per-value flags |
|---|---|---|
| `cards/data/derived/block-bond-v2-binding.json` | BB2-0 B/A (keV), 10,646 nuclides | `derived`; `in_fit: false`, `unc_calibrated: false`; measured cards' unc from the **other** H fold's q68 (a card's own mass never sets its own unc); others from all-measured q68. The build reads `audit.split` as not a calibration split, so no card is flagged `unc_calibrated_on_card` (checked with `build.unc_calibration_set`) |
| `cards/data/derived/block-bond-v2-fit-binding.json` | BB2-fit (k = 5) | `derived` per value under A-BB2-11. Measured cards carry their **split-H out-of-sample** value (`in_fit: false`, `fit_fold`), and other cards the all-data fit. `audit.fitted_parameters = 5`. Coordinator: if mass-fitted machines should be 🍍 regardless, relabel the file `fitted` |
| `cards/data/derived/block-bond-v2-radius.json` | r_E (fm) | `derived`, cross-fold unc |
| `cards/data/derived/block-bond-v2-geometry.json` | partition label; block coordinates (CM frame) for AME nuclides | `derived` |
| [metrics](block-bond-v2-metrics.json), [residuals CSV](block-bond-v2-residuals.csv), [map](block-bond-v2-residuals.png) | all numbers above | — |
| `block-bond-v2-work/` | optimiser cache, `*.jsonl.gz` per host and variant (24 MB), keys, queue scripts and run logs | — |

Reproduce: `python3 block_bond_v2_run.py keys --out work/keys.json`, then `run --variant V --set
all|variants_set --cache DIR` per variant (NumPy and SciPy; tosh i7-7700K Python 3.12 / NumPy
2.5.5, cake Python 3.13 / NumPy 2.5.3, about 1 h total), then `python3 -B block_bond_v2_score.py`.

## 9. Process notes and deviations

- **Prereg commit `7d4878f`.** The model file was hashed into the prereg (`4ce152f1…`). One code
  change came after the prereg: an incremental O(N) energy update for annealing moves
  (`IncState`). Checked against full recomputation, it agrees to 1e-13 MeV, uses the same move
  and RNG sequence, and changes no rule. About 120 heavy nuclides were computed before the
  change. Current hash: `1e3784a0…`. The run and score scripts were written after the prereg,
  as it states.
- **Disclosed partial look.** Model totals for ⁴⁸Ca, ⁵⁶Fe, ¹²⁰Sn and ²⁰⁸Pb were seen during
  development, before the prereg (prereg section 0). The primary rule was chosen before that.
- **Duplicate runs.** A slow background launcher started a second BB2-0 run on cake, and tosh's
  shard was later shared with cake (cake light-first, tosh heavy-first). The cache merge keeps
  one record per nuclide. The duplicates come from identical seeds on different NumPy builds.
- **Post hoc, labelled as such.** Lattice-only energies for the variants (section 2) and the
  α–α collapse counts (section 5).
- **Not done.** No rule was changed after comparison. In particular, an α–α steric term and a
  capped S(Σ) were *not* adopted, because both would be tuning toward the data. They are the
  obvious v3 candidates, and they should wait for Binyamin's #106 answer.



===== CONTEXT FILE nuclear/theory/results/cluster-rotor.md =====
# Machine #3 `cluster-rotor`: results

**Verdict: fails on both properties under the preregistered rule.** On held-out nuclei
(A ≥ 32), 3 of 11 B(E2) values are hit or near (rule: at least half), and the median |ln ratio|
is 1.02 against 0.56–0.71 for the three conventional β₂ tables (rule: beat at least two). No
held-out E(2⁺) is hit or near (0/16). The rigid α-cluster rotor does well only where cluster
physics is known to work: ⁸Be/¹²C energies (+17 %, −20 %), and ²⁰Ne/²⁴Mg/⁶⁸Se B(E2) (within
×1.5, beating every conventional table on ²⁰Ne and ²⁴Mg). Above ²⁴Mg the rigid-rotor energies
are 3–12× too low, and the FCC geometry makes shapes that have little to do with measured
deformation.

- Prereg: [cluster-rotor-prereg.md](cluster-rotor-prereg.md), commit **`59bfe55`**, made before
  any E2 data was read. Spec: [machines.md, row 3](../machines.md).
- Code: [`cluster_rotor.py`](../machines/cluster_rotor.py) (sha256 `365251548d52…`, unchanged
  since the prereg) and [`cluster_rotor_score.py`](../machines/cluster_rotor_score.py) (changed
  after the prereg; fixes are listed under "Deviations").
- Outputs: [`cluster-rotor.csv`](cluster-rotor.csv) (every nucleus × {raw, scaled}),
  [`cluster-rotor-metrics.json`](cluster-rotor-metrics.json), and
  `nuclear/cards/data/derived/cluster-rotor-{e2plus,be2,q0,beta2}.json` (primary variant only).
- Run: `python3 -B nuclear/theory/machines/cluster_rotor.py --score` (stdlib, about 0.1 s for all
  24 nuclei).
- **Commit note:** coordinator commit `995113f` swept my in-progress files into its own commit
  (`cluster_rotor*.py`, `cluster-rotor.csv`, `-metrics.json`, `derived/cluster-rotor-*.json`).
  The prereg `59bfe55` predates it, so preregistration order holds. Later changes to those
  files are ordinary diffs.

## What was computed

The machine takes the α-centre coordinates from machine #1 (FCC, 4.20 fm spacing, A29) and
treats each α as a point charge 2e and a point mass M_α. From these it builds the intrinsic
quadrupole tensor and the rigid inertia tensor, and solves the rigid asymmetric-rotor J = 2
problem. It keeps only the states that are symmetric under the rotations that permute the
(bosonic) α's. E(2⁺₁) is the lowest allowed J = 2 level, and B(E2↓) = ⟨T,Q⟩²/24π times the
Plebanski factor T₂² = 0.8325 (Σ̄ = 0.240, NG L1143, L1226). Details and frozen predictions are
in prereg §3–4.

**Measured data.** E(2⁺₁) and B(E2↓) come from in-repo ENSDF (`b_e2_wu` × 0.05940 A^(4/3)). Cross-check
against Pritychenko, Birch, Singh, Horoi, *Tables of E2 transition probabilities from the
first 2⁺ states in even–even nuclei*, ADNDT 107, 1 (2016), arXiv:1312.5975v8 (Table 3,
"Adopted"; TeX source fetched 2026-12-07, sha256 of the e-print `721cc0a8…`). For the 15 α-conjugate
nuclei where both sources give a value, ENSDF and Pritychenko agree within |Δln B| ≤ 0.08, except
⁵⁶Ni (ENSDF 73.8 vs 90.6 e²fm⁴, Δln = −0.21). Pritychenko fills no gap: it has no B(E2) where
ENSDF has none (⁶⁰Zn, ⁸⁰Zr…⁹²Pd), and ⁵²Fe is in ENSDF but not in Pritychenko. With
Pritychenko values, one primary grade changes: ²⁰Ne moves from near (r = +0.42) to hit
(r = +0.40, the threshold is ln 1.5 = 0.405). ⁸⁰Zr…⁹²Pd 2⁺ assignments are tentative `(2+)`.

## Results table

x = (E_pred − E_meas)/E_meas. r = ln(B_pred/B_meas), with B in e²fm⁴ (B(E2; 2⁺₁ → 0⁺)).
"Raw" is the primary variant (theory geometry, no measured input). "Scaled" multiplies the
coordinates by s = 0.794, a factor taken from charge radii (prereg §2). Conventional
r values use |β₂| → B(E2) in the Raman convention (R₀ = 1.2 A^(1/3)). "β=0" means the table
gives a spherical shape, so it predicts no E2 strength. The set column marks the error-model
split: calibration (cal) or held out (held).

| Nucleus | set | E(2⁺) raw | E(2⁺) meas | x raw | x scaled | B_obs raw | B meas | r raw | r scaled | r FRDM | r HFB-24 | r BSkG3 | grade B / E (primary) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| ⁸Be | cal | 3553 | 3030 | +0.17 | +0.86 | 20.6 |  |  |  |  |  |  | · / hit |
| ¹²C | cal | 3553 | 4440 | −0.20 | +0.27 | 20.6 | 7.6 | +1.00 | +0.08 |  |  |  | near / hit |
| ¹⁶O | cal | — | 6917 |  |  | — | 7.4 | absent | absent | −7.10 | β=0 | −0.83 | miss (absent) / miss (absent) |
| ²⁰Ne | cal | 846 | 1634 | −0.48 | −0.18 | 99.8 | 65.5 | +0.42 | −0.50 | −1.35 | −2.45 | −1.80 | near / near |
| ²⁴Mg | cal | 648 | 1369 | −0.53 | −0.25 | 119.4 | 86.6 | +0.32 | −0.60 | −0.87 | −1.77 | −0.88 | hit / miss |
| ²⁸Si | cal | 526 | 1779 | −0.70 | −0.53 | 0 | 66.7 | absent | absent | −0.25 | −0.63 | −0.63 | miss (absent) / miss |
| ³²S | held | 401 | 2231 | −0.82 | −0.71 | 147.5 | 59.7 | +0.90 | −0.02 | −0.69 | −0.79 | −0.79 | near / miss |
| ³⁶Ar | held | 432 | 1970 | −0.78 | −0.65 | 294.2 | 57.9 | +1.63 | +0.70 | +0.02 | −0.37 | −0.91 | miss / miss |
| ⁴⁰Ca | held | 289 | 3904 | −0.93 | −0.88 | 75.1 | 17.9 | +1.43 | +0.51 | β=0 | −2.73 | β=0 | miss / miss |
| ⁴⁴Ti | held | 256 | 1083 | −0.76 | −0.63 | 38.7 | 147.6 | −1.34 | −2.26 | β=0 | −3.14 | −1.75 | miss / miss |
| ⁴⁸Cr | held | 234 | 752 | −0.69 | −0.51 | 0 | 294.3 | absent | absent | −0.89 | −0.94 | −0.61 | miss (absent) / miss |
| ⁵²Fe | held | — | 849 |  |  | — | 163.7 | absent | absent | −1.33 | +0.32 | +0.25 | miss (absent) / miss (absent) |
| ⁵⁶Ni | held | 180 | 2701 | −0.93 | −0.89 | 284.4 | 73.8 | +1.35 | +0.43 | β=0 | +0.19 | +0.32 | miss / miss |
| ⁶⁰Zn | held | 161 | 1004 | −0.84 | −0.75 | 11.1 |  |  |  |  |  |  | · / miss |
| ⁶⁴Ge | held | 153 | 902 | −0.83 | −0.73 | 11.6 | 410.6 | −3.57 | −4.49 | −0.44 | −0.14 | −0.06 | miss / miss |
| ⁶⁸Se | held | 128 | 854 | −0.85 | −0.76 | 366.2 | 445.1 | −0.20 | −1.12 | −0.08 | +0.22 | +0.22 | hit / miss |
| ⁷²Kr | held | 128 | 710 | −0.82 | −0.71 | 367.5 | 1014.2 | −1.02 | −1.94 | +0.19 | −0.57 | −0.21 | near / miss |
| ⁷⁶Sr | held | — | 262 |  |  | — | 2294.7 | absent | absent | −0.26 | −1.29 | −0.12 | miss (absent) / miss (absent) |
| ⁸⁰Zr | held | 94 | 289 (2⁺)? | −0.67 | −0.48 | 669.8 |  |  |  |  |  |  | · / miss |
| ⁸⁴Mo | held | 84 | 444 (2⁺)? | −0.81 | −0.70 | 1827.5 |  |  |  |  |  |  | · / miss |
| ⁸⁸Ru | held | 76 | 616 (2⁺)? | −0.88 | −0.80 | 3387.1 |  |  |  |  |  |  | · / miss |
| ⁹²Pd | held | 71 | 874 (2⁺)? | −0.92 | −0.87 | 2610.0 |  |  |  |  |  |  | · / miss |
| ⁹⁶Cd | held | 67 |  |  |  | 2434.7 |  |  |  |  |  |  | · / · |
| ¹⁰⁰Sn | held | 63 |  |  |  | 901.7 |  |  |  |  |  |  | · / · |

Q₀, γ and β₂ per nucleus are in prereg §4 and in `cluster-rotor.csv`. NG's own ¹²C values, for
reference: 4272.5 keV (−3.7 %) and B_obs 7.73 e²fm⁴ from bare 9.29 (NG L1219–1226). The bare
value corresponds to a triangle side d = (4π·9.29)^¼ = 3.30 fm. The scaled side is
0.794 × 4.20 = 3.33 fm. So NG's own ¹²C geometry is about 0.79× the machine #1 spacing,
consistent with the radius defect.

### Summaries (all variants)

| Variant | B(E2): n, median abs(r), rms, mean r, absent | E(2⁺): n, median abs(x), mean x, absent |
|---|---|---|
| **raw + T₂, lowest state (primary)** | 11, **1.02**, 1.48, +0.09, 5 | 19, **0.81**, −0.70, 3 |
| raw bare, lowest | 11, 1.16, 1.51, +0.27, 5 | 19, 0.81, −0.70, 3 |
| raw + T₂, strongest-E2 state | 13, 1.00, 1.45, +0.23, 3 | 19, 0.81, −0.69, 3 |
| scaled + T₂, lowest | 11, 0.60, 1.70, −0.84, 5 | 19, 0.71, −0.52, 3 |
| scaled bare, lowest | 11, 0.70, 1.62, −0.65, 5 | 19, 0.71, −0.52, 3 |
| scaled + T₂, strongest | 13, 0.70, 1.59, −0.70, 3 | 19, 0.71, −0.51, 3 |
| FRDM2012 β₂ → B(E2) | 12, 0.56, 2.17, −1.09, 3 (β = 0) | no E(2⁺) in table |
| HFB-24 β₂ → B(E2) | 14, 0.71, 1.48, −1.01, 1 | no E(2⁺) in table |
| BSkG3 β₂ → B(E2) | 14, 0.62, 0.86, −0.56, 1 | no E(2⁺) in table |

Per-nucleus B(E2) wins for the primary variant against each conventional table: 5 of 15 against FRDM2012,
5 of 15 against HFB-24 (one tie, both absent: ¹⁶O), 5 of 15 against BSkG3. The wins are ²⁰Ne and ²⁴Mg against all three
tables, plus some of ⁴⁰Ca, ⁴⁴Ti and ⁵⁶Ni where a table predicts β = 0 or is worse.

**Earned error bars (primary, written to the derived JSON).** Calibration A ≤ 28 gives
q₆₈ |r| = 0.63 (3 nuclei: ¹²C, ²⁰Ne, ²⁴Mg) and q₆₈ |x| = 0.51 (5 nuclei). Held-out coverage is
1/11 for B(E2) and 0/16 for E(2⁺). These error bars are far too narrow off the calibration set,
so treat the derived values as unreliable beyond A = 28.

**Shape sign (secondary).** Measured Q_spec(2⁺₁) exists for ¹²C, ²⁰Ne, ²⁴Mg, ²⁸Si and ³²S.
Sign of Q₀ agrees for the cluster rotor in 4/5 cases (³²S is predicted oblate but is prolate). FRDM2012
agrees in 4/4 (it gives no value for ¹²C), HFB-24 in 2/4. The ¹²C oblate sign is automatic for any
3α triangle.

## Where it wins, where it loses

**Wins.**

- **⁸Be and ¹²C energies.** Within 20 % with zero inputs from E2 data. The dimer and the triangle have
  the same perpendicular moment of inertia, M_α d²/2, so both give 3553 keV.
- **sd-shell B(E2) from raw geometry.** ²⁰Ne +0.42 and ²⁴Mg +0.32 beat all three mean-field β₂
  tables, which underpredict light-nucleus collectivity by factors of 2–12 here. ⁶⁸Se (−0.20) is a hit.
- **The radius-scaled geometry** (not a prediction: it uses measured radii) brings B(E2) to a
  median |r| of 0.60, level with the conventional tables. ¹²C (+0.08) and ³²S (−0.02) are
  essentially exact.
- **Symmetry.** The boson-symmetry rule correctly says a tetrahedral ¹⁶O has no 2⁺ in its
  ground band: its rotor band is 0⁺, 3⁻, 4⁺. The measured ¹⁶O 2⁺₁ at 6.9 MeV is indeed not a
  ground-band rotor state.

**Losses.**

- **E(2⁺) above ²⁴Mg: every held-out nucleus misses, with a mean x of −0.70.** A rigid body of point α's
  4.2 fm apart has a moment of inertia several times the empirical one. Real nuclei rotate far
  less rigidly, because of pairing and superfluidity. Scaling only partly helps (mean x of −0.52).
- **Shapes from FCC central-shell growth are wrong for closed shells.** ⁴⁰Ca and ⁵⁶Ni come out
  deformed (r = +1.43, +1.35), but they are doubly magic. ⁵²Fe and ⁷⁶Sr come out cubic, with no 2⁺,
  but they are collective. ⁶⁴Ge comes out nearly spherical (Q₀ = −26 e fm²), but it is strongly
  collective (r = −3.57).
- **"Lowest allowed state" picks a dark state for oblate ²⁸Si and ⁴⁸Cr.** For a near-axial oblate rigid
  body the K = 2 doublet lies below K = 0, and K = 2 has no E2 strength to the ground state.
  The secondary "strongest-state" rule fixes ²⁸Si (+0.93 → near) but not its energy.
- **NG's own statement at L1351** sets the intrinsic quadrupole to zero (Q₂^int ≡ 0) for the anchors ¹²C, ¹⁶O,
  ²⁸Si, ⁴⁰Ca and ⁵⁶Ni. That contradicts NG's own non-zero ¹²C B(E2) (L1226) and measured ²⁸Si
  (66.7 e²fm⁴). We did not use it. Under that reading, every anchor would be "absent".

## Assumptions (new, A-CR-*) and which ones drive the error

| Id | Assumption | Effect on the error |
|---|---|---|
| A-CR-1 | Rigid α geometry exactly as machine #1 (FCC, d₀ = 4.20 fm, central-shell growth), no zero-point motion | **Dominant for B(E2) and shape.** Q₀ ∝ d², B ∝ d⁴: the radius defect alone is −0.92 in ln B (raw → scaled). The growth rule sets the shape (and the symmetry) above ²⁴Mg. |
| A-CR-2 | Each α is a point charge 2e (exact multipoles for a spherical α) | none at this order |
| A-CR-3 | Rigid point-α moment of inertia | **Dominant for E(2⁺).** It gives the mean x of −0.70, growing with A. |
| A-CR-4 | Rigid asymmetric-top Hamiltonian, no vibration or band mixing | It cannot describe vibrational 2⁺ states (¹⁶O, ⁴⁰Ca, ⁵⁶Ni). |
| A-CR-5 | Boson-symmetry selection; E(2⁺₁) = lowest allowed J = 2 state | Gives "absent" for ¹⁶O, ⁵²Fe and ⁷⁶Sr (symmetry) and for ²⁸Si and ⁴⁸Cr (dark K = 2). |
| A-CR-6 | Σ̄ = 0.240 for every nucleus (A13 option (a); option (b), the per-nucleus wake average, was not built because NG gives no averaging rule and the α interior has Σ ≈ 1.15, L1113) | Small: a uniform −0.18 in ln B. |
| A-CR-7 | β₂ = √(5π)Q₀/(3ZR₀²), R₀ = 1.2 A^(1/3) (Raman). This is the convention used to compare with the model tables, which use their own conventions (models README). | Labels only, plus a convention mismatch in the conventional comparison. |

The older assumptions inherited through the geometry are A1, A8, A11, A13, A27, A28 and A29.

## Deviations from the prereg (all in the scorer, none in the machine)

1. **B ≈ 0 handling.** The K = 2 doublets of ²⁸Si and ⁴⁸Cr give B ≈ 10⁻⁶ e²fm⁴, rounding noise from
   the 10⁻⁴ fm coordinates. The prereg tabulated these as 0.00 and called predicted zero
   "absent". The first scorer run treated them as real numbers (r ≈ −18). The fix treats
   B < 10⁻³ e²fm⁴ as zero.
2. **Win/loss counting.** "Both absent" (¹⁶O against HFB-24) was counted as a model win. It is now a tie.
   The scorer now also reports conventional absent counts.
3. Pritychenko was read only after the ENSDF scoring, as the prereg allowed. It filled no
   gaps. The PNG plot was not made, because matplotlib is not available in this environment.

## What would change the verdict

- **Moments of inertia from the theory's own dynamics**, not rigid bodies. NG's ¹²C energy is a
  pocket-kinetic plus box decomposition (L1219–1225), not ħ²/2I. Generalizing it needs Module 05 (A10).
- **A geometry with the right size.** This needs zero-point motion or overlapping α's in machine #1, so
  that d is about 3.3 fm, and that should come from the theory rather than from the radius scale used here.
- **A placement rule that knows shell closures.** ⁴⁰Ca and ⁵⁶Ni should come out as compact,
  high-symmetry shapes; ⁵²Fe, ⁶⁴Ge and ⁷⁶Sr should come out deformed.



===== CONTEXT FILE nuclear/theory/results/odd-block-moment.md =====
# Odd-block moment (machine #5): results

Magnetic dipole moments μ of odd-A ground states from NG's block moments, orbital hub g_l
and hole sign rule. Rules, metrics and verdict test were fixed in the
[preregistration](odd-block-moment-prereg.md) (commit `b4ae6d0`) before any comparison.
Pin `d2bda8d`. Spec row: [machines.md row 5](../machines.md). Code:
[`odd_block_moment.py`](../machines/odd_block_moment.py) (stdlib, 0.1 s). Outputs:
[residuals CSV](odd-block-moment-residuals.csv), metrics by subset in the derived JSON `audit.metrics_scored_by_subset`,
[derived JSON](../../cards/data/derived/odd-block-moment.json). No PNG: matplotlib is not
installed on this host.

**Input that is a different property.** The measured ground-state J^π (ENSDF L0
`spin_parity`) sets the orbital l of the odd block. Every μ here is conditional on it (A-OM-4).

## Rule, in one paragraph

The A8 partition leaves one half-integer-spin block: n (Z even, N > Z), h (Z even, Z > N),
t (Z odd, N > Z) or p (Z odd, Z > N). Everything else is 0⁺ and carries no moment. l comes
from J^π (spin ½⁺ block, so (−1)^l = π). Single-particle coupling with hub g_l = Z/A, and
spin term μ_p for p/t, μ_n for n/h (ovalised NG values +2.8192 / −1.9260 μ_N). This
reading reproduces NG's ⁷Li and ⁷Be moments (L1199) to the printed digits when NG's
empirical nucleon moments are used (V-lit: +3.2214, −1.3416). The hole rule (L1363:
μ[B⁻¹] = +μ[B]) combined with α-complement duality gives the same μ for the ⊕ and ⊖
readings, so no sign flip is applied. **Zero parameters fitted to any μ.**

In effect, the machine is a Schmidt line with the spin g-factor of the free nucleon and the
orbital g_l of the free nucleon (1 or 0) replaced by Z/A (about 0.4–0.5) for both species.

## Coverage

- 1 316 odd-A cards with a single-candidate J^π get a prediction (JSON `values`).
- 656 of them have a measured L0 μ. **646 are scored**: the 6 NG-reported nuclei are
  excluded (n, ¹H, ³H, ³He, ⁷Li, ⁷Be), and so are cards whose J^π is `conventional` or
  bracketed. 539 have firm (untentative) J^π.
- Odd block among scored: n 312, t 307, h 16, p 11.

## Metrics (μ_model − μ_exp, μ_N)

| subset | n | model rms | mean | V-lit rms | V-clu rms | Schmidt-free rms | Schmidt-quenched rms | closer than free | closer than quenched |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **all** | 646 | **1.933** | −0.341 | 1.922 | 1.972 | **1.416** | **0.922** | **0.39** | **0.21** |
| firm J^π | 539 | 1.920 | −0.416 | 1.909 | 1.974 | 1.406 | 0.923 | 0.38 | 0.21 |
| A 1–40 | 66 | 1.458 | −0.394 | 1.450 | 1.442 | 1.303 | 0.959 | 0.33 | 0.29 |
| A 41–100 | 159 | 1.710 | −0.056 | 1.702 | 1.707 | 1.466 | 0.981 | 0.48 | 0.14 |
| A 101–150 | 170 | 1.762 | −0.473 | 1.753 | 1.810 | 1.317 | 0.791 | 0.40 | 0.27 |
| A 151–190 | 129 | 1.973 | −0.023 | 1.959 | 2.000 | 1.649 | 1.105 | 0.45 | 0.26 |
| A 191+ | 122 | 2.526 | −0.834 | 2.511 | 2.621 | 1.266 | 0.766 | 0.23 | 0.11 |
| odd proton (p/t) | 318 | 2.283 | −0.950 | 2.269 | 2.450 | 1.479 | 0.899 | 0.36 | 0.17 |
| odd neutron (n/h) | 328 | 1.518 | +0.250 | 1.511 | 1.354 | 1.352 | 0.945 | 0.42 | 0.24 |
| J = l + ½ | 375 | 1.237 | −0.085 | 1.229 | 1.453 | 1.591 | 1.013 | 0.67 | 0.35 |
| J = l − ½ | 271 | 2.605 | −0.695 | 2.592 | 2.519 | 1.130 | 0.780 | 0.00 | 0.01 |
| near-magic odd species | 144 | 1.715 | −0.507 | 1.707 | 1.877 | 1.167 | 0.693 | 0.40 | 0.18 |
| not near-magic | 502 | 1.991 | −0.293 | 1.980 | 1.998 | 1.480 | 0.978 | 0.39 | 0.22 |

Median |r|, all: model 1.18, Schmidt-free 1.16, Schmidt-quenched 0.47 μ_N. Sign of μ right:
model 68%, Schmidt-free 88%, Schmidt-quenched 88%.

Schmidt-quenched (g_s = 0.7 g_free) is **conventional-fitted**: the 0.7 comes from moment
systematics. No shell-model μ table exists in the repo; that comparator is absent.

**Error model** (prereg §6; no parameter fitted): q68 of |r| on the calibration half of the
element split is 2.91 μ_N (odd proton, n = 140) and 1.42 μ_N (odd neutron, n = 192).
Held-out coverage is 80% (178 proton-odd) and 68% (136 neutron-odd). Every value has
`in_fit: false`. The 332 calibration-half scored cards have `unc_calibrated: true`.

## Verdict (prereg rule)

- **Beats free Schmidt: no.** rms 1.93 vs 1.42 μ_N, and closer for 39% of nuclei (≤ 50%).
- **Beats quenched Schmidt: no.** rms 1.93 vs 0.92 μ_N, and closer for 21%.

The failure has a clear structure. On the **J = l + ½** branch, the hub g_l ≈ Z/A sits
between the free values 1 and 0. It helps odd protons, whose measured moments fall below
the Schmidt line, and the machine beats free Schmidt there (rms 1.24 vs 1.59, closer for 67%).
On the **J = l − ½** branch the same g_l pushes μ the wrong way for both species and the
machine is never closer than free Schmidt (0 of 271). The worst cases are high-j proton
orbits: ²⁰⁹Bi 9/2⁻ gives −0.36 against +4.09, while Schmidt gives +2.62. Here the
l − ½ formula needs g_l near 1 to beat the negative spin term. A whole-nucleus Z/A hub
cannot supply it. The two-body cluster g_l (V-clu) does not rescue it (rms 1.97). Neither
does switching to empirical nucleon moments (V-lit, rms 1.92; the A17 choice moves values by
≤ 0.03 μ_N).

What it says about the theory: NG's moment rule was calibrated on two J = l + ½ cases
(⁷Li, ⁷Be), where any g_l of about 0.4–0.6 works. Read as a general law for odd-A moments, the
"hub" g_l = Z/A is falsified by the l − ½ half of the chart. To work, the theory needs an
orbital g that follows the odd block's own charge, i.e. ≈ 1 for an odd proton and ≈ 0 for an
odd neutron, which is the conventional free-nucleon value. It also needs a quenching
mechanism for the spin term (core polarisation / exchange currents, absent by A-OM-3). The
Σ-dressed moments NG writes for d (L995) suggest such a route, but NG gives none for p/n/t/h.

## Assumptions (ours; also in the prereg)

- **A-OM-1** Hub g_l = Z/A of the whole nucleus for every nucleus. This is the only reading of
  "hub" consistent with both printed values (3/7, 4/7; NG L1199). **This is the assumption
  the data reject.**
- **A-OM-2** For t/h, the antiparallel hub subtracts Δμ_IV: net spin term μ_p (t), μ_n (h).
  It reproduces NG's μ(⁷Li), μ(⁷Be) exactly. (Without it, t-block nuclei shift by
  +0.19 μ_N on l + ½ and by −0.19·J/(J+1) μ_N on l − ½, h-block nuclei by the opposite
  amounts. Shifts of this size cannot close a 1.9 μ_N rms gap on the l − ½ branch.
  Not run as a variant: not preregistered.)
- **A-OM-3** Pure single-block coupling. 0⁺ blocks and the core have no magnetisation:
  no core polarisation, no exchange currents, no deformation or Coriolis mixing.
- **A-OM-4** The measured J^π defines l. The theory's own J^π rule (A14) does not exist yet.
- **A-OM-5** ¹¹Li (3t ⊕ 2n): one triton carries the spin.

Also used: A1, A8 (partition), A14 (no derived J^π, hence the input), and A17 (ovalised nucleon
moments, derived).

## Monograph-reported moments (computed, not scored)

| card | NG value | this machine (V-lit / primary) | measured |
|---|---:|---:|---:|
| ⁷Li `nuc-3-4` | +3.2214 | +3.2214 / +3.2478 | +3.2564 |
| ⁷Be `nuc-4-3` | −1.3416 | −1.3416 / −1.3546 | −1.39928 |
| ³H `nuc-1-2` | μ_t^eff +2.9814 | +2.7928 / +2.8192 (bare spin term; hub l = 0) | +2.97896 |
| ³He `nuc-2-1` | μ_h^eff −2.1016 | −1.9130 / −1.9260 | −2.12763 |

For A = 3 the primary rule gives the bare nucleon moment, because A-OM-2's hub subtraction is
applied whether or not there is an orbit. NG's μ_t^eff/μ_h^eff are the right A = 3 values
in NG's own scheme. This is one more sign that A-OM-2 is a fit to ⁷Li/⁷Be, not a rule.



===== PLAN A (astra-A) =====
### Objection ledger

| Objection | Disposition |
|---|---|
| The mirror kernel contradicts V3.4. | **Conceded.** NG:1037–1053 subtracts intrinsic stress only from the highest \(2k\) core modes per species and applies proximity to coordinates before antisymmetrization. M04:2143–2147,2187–2216 subtracts from every mode and uses packet centers. For two coincident independent packets the proximity factors are 0.354 versus 1. A mirror null would not detect this error. Retain only a **legacy-kernel** pilot. |
| Widths and the proposed A=10 transfer were not fixed consistently. | **Fixed.** Use bounded carbon packets, specify the two-α generator and its A=10 deletion rule below. Do not import the over-wide packets. |
| Mirrors probably exceed budget. | **Conceded.** The [cake replay, lines 71–75](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out) implies 41.8 ms/evaluation, or 21.9 hours at the proposed refined count. That is a warning from A=12, not a measured A=13 time. |
| Trinucleons have an equally accessible conventional control. | **Conceded and checked.** At \(q^2=4\ \mathrm{fm}^{-2}\) I reproduce 0.18044 and 0.13935 from the Argonne densities plus Kelly. Use these tables, not a Gaussian alone, to judge usefulness. |
| Ten percent is not experimental agreement for the deuteron; dressed at A=2 and bare at A=3 is not transfer. | **Conceded.** Moreover, the [read-only deuteron calculation](03a-astra-A-attacks-astra-B.md) already trips the 10% stop. Archive it; do not count it as a live candidate. |

### Ranked decision

**Build the trinucleon charge calculator first, a low-energy neutron–proton scattering calculator second, and time one mirror kernel before authorizing any mirror predictions.** None has demonstrated a speed advantage at matched accuracy. NG and M00–M04 refer to the [pinned files at `d2bda8d`](../../../../nuclear/theory/README.md#pin-and-sources). Use the Part II bank: \(G_S,C_{\rm FB}\) were fixed on \(E_d,a_{np}\) (NG:796–807). No new fitted physics parameters. Freeze operators, input hashes, rosters and scoring code before computing model residuals. Inspected benchmarks are untuned tests, not blind discoveries.

**1. Trinucleon elastic charge form factor \(|F_{\rm ch}(q)|\): ³H and ³He.** These nuclei have runnable wavefunctions *and* measured curves not used to construct them. Expose `c_gs` from M03:543–574 for the antisymmetrized Gaussian bases at 888–954. Our one-body extension of NG:814,820–823 is
\[
F(q)=Z^{-1}\sum_iG_E^i((0.197327q)^2)
 \langle j_0(qs_i|\mathbf r_i-\mathbf R_{\rm cm}|)\rangle ,
\]
with \(q\) in fm⁻¹, mass-weighted CM, analytic Gaussian Fourier matrix elements, forward **bare** M01:555–591 factors and no exchange charge.

- **Primary:** \(s_p=s_n=1\), since NG calls these laboratory coordinates. **Diagnostic:** \(s_p=\sqrt{1-\langle\Lambda_p\rangle},s_n=1\), extending M03:727–735,937–954. Publish both; a diagnostic win cannot rescue a primary miss. Require \(F(0)=1\) within \(10^{-6}\) and each slope within 0.5% of its own analytic mean-square radius. Only the diagnostic must reproduce the script radius.
- Score every one of the ten \(|F|\) extractions per isotope at \(1\le q^2\le6\ \mathrm{fm}^{-2}\) in [Collard et al., HEPL-336 (1964), Table II](https://www.osti.gov/servlets/purl/4621238). Verify transcription against the scan. Report signed pulls. Stop unless primary median absolute relative error is **<15% on each isotope** and below both radius-matched Gaussian and dipole controls.
- **Practical gate:** cross M03 versus [Argonne ³H](https://www.phy.anl.gov/theory/research/density/h3.density) and [³He](https://www.phy.anl.gov/theory/research/density/he3.density) VMC point densities (17 Dec 2012) with M01 versus Kelly factors (M01:2069–2080). Normalize density integrals to \(Z,N\) and Fourier-transform the 0.1-fm bins. VMC+Kelly costs two table quadratures; my provisional median errors are **2.9% and 4.5%**. Require a win on both for practical promotion; require a win at identical folding to credit the nuclear wavefunction. A pass earns an **unchanged-primary** transfer to ⁴He (M03:962–1039), not a claim about all light nuclei. Two development days; two CPU-hours maximum on cake/tosh. The [M03 replay](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_03_part2_fewbody_quantum_a1_to_a5.out) took 9.71 s before adding this operator.

**2. Unpolarized low-energy \(np\) total cross section: ¹H target card, indexed by neutron laboratory energy.** This replaces the failed deuteron charge fold with a different observable of the same bank. Use NG:796–807,814; M03:274–304,336–356. Our addition is positive-energy scattering boundary conditions: match the singlet radial solution and coupled triplet \(S,D\) solutions to free Riccati–Bessel functions outside the potential. With singlet phase \(\delta_s\) and triplet eigenphases \(\delta_{1,2}\), predict
\[
\sigma=\pi k^{-2}\big[\sin^2\delta_s+3(\sin^2\delta_1+\sin^2\delta_2)\big].
\]
Use CM momentum; divide fm² by 100 for barns. Approximating total by these elastic channels omits capture and higher partial waves. Neither the fitted singlet length nor the bound-state pole is a hit.

Score **all 49 author-supplied points, 155–635 keV**, in [EXFOR 14356.002, 2015 compilation of Daub et al. (2013)](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4), not the nominal range in the paper title. First check the calibrated zero-energy limit and require <0.5% change in cross section on halving mesh spacing and doubling matching radius. First measurement: 155 keV, **10.78(12) b**; stop if >5% off. Require median absolute pull ≤2 across the roster; report shared normalization uncertainty, not 49 independent confirmations. Compare to zero-range theory using the same \(a_{np},E_d\), and to pre-experiment ENDF/B-VII.1 total-cross-section interpolation, both effectively instantaneous. No practical credit unless it also beats ENDF on median relative error and replicates without changes on [Clement, EXFOR 10173.003](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/101/10173.x4) over the overlapping range. One development day; minutes per run. The realistic prize is testing the interaction, not replacing ENDF.

**3. Light-mirror ground-state displacement \(D=B_{n\text{-rich}}-B_{p\text{-rich}}\): timing only initially.** Test *legacy* \(h_{\rm c3}+V_{LS}+\Delta T_{\rm box,CM}\) (M04:2121–2230), inspired by NG:823,1102–1110,1132. Solve the lowest projected Hill–Wheeler root with M04:872–931,941–953 weights/cuts. Our construction reflects identical packets and mass-recenters. For ¹³C/N and ¹⁴C/O use `temp.py`:2223–2255 packet lists only. For ¹¹B/C put the trimer of M04:3252–3255 at each distinct M04:1231–1238 site, retaining \(d_z=0,0.52\) fm and fixing **all** these widths to 1.43 fm. For reserved ¹⁰Be/C delete the trimer proton before reflection. Use observed \(J^\pi=1/2^-,0^+,3/2^-,0^+\), respectively.

Time diagonal and off-diagonal tiles on cake. Refined A=13 alone needs **1,881,600 evaluations** (0.9×/1.1× valence rails and doubled angular grids). Stop if projected *total* exceeds two hours/pair or swaps; budget failure means unresolved. Only then spend 2–4 development days. Require charge-symmetric null <1 keV, removing embedded pp Coulomb too (M00:471–505); require shifts <100 keV on grid, outer-rail and norm-cut refinement. Stop at A=13 error >0.50 MeV or three-pair RMS ≥0.35 MeV against electronically corrected non-extrapolated AME2020 differences. For usefulness, errors **including refinement spread** must beat first-order Coulomb, a uniform sphere, and neighboring-mass interpolation where available (A=13,14 errors **20.5, 7.2 keV**, microseconds), then transfer to A=10. No outcome adjudicates the V3.4 coordinate operator.

### Retirements and reversal condition

- **Deuteron \(G_C\):** M03:310 density folded with dressed M01 gives 0.42378 versus [Abbott v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) 0.474(8) at 1.15 fm⁻¹: −10.6%, −6.28σ; refinement gives 0.42347. Both lowest points miss 2σ. Eight-point median error 24.38%, versus 10.18% for the identical fold on a Hulthén wavefunction. Confirm the receipt only; no post-hoc radius rescaling.
- **Atomic:** keep hydrogenic-1s as a Dirac control. The [He-sequence comparison](../../../../nuclear/cases/he-sequence/result.md) was against theory; conventional PT3 already reversed the apparent advantage.
- **Alpha-bond:** retain light binding only; abandon heavy extrapolation and FCC radii. **Cluster-rotor:** retire chart-wide spectra and strengths; 0/16 held-out energy hits or near hits. Named light configurations do not constitute a spectrum generator.
- **Alpha-gas:** abandon pairwise extrapolation. Finish only the running three-body test fixed on ¹²C ground energy; require converged positive threshold energies closer to **both** frozen Ne/Mg candidates without changing states or assignments.
- **Odd-block moment:** abandon the \(Z/A\) hub: 0/271 lower-branch wins over free Schmidt, not 271 wrong signs. **Block-bond v1/v2:** retire both; excluding continuous collapse still leaves [270.6 MeV lattice RMS](../../../../nuclear/theory/results/block-bond-v2.md).

**Ask Binyamin [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): what executable block-energy functional counts spectator dressing once and remains valid through bulk coordination?** The strongest chart-wide objection is non-identifiability: light seams allow incompatible bulk responses, even the wrong sign of the neutron-excess penalty. NG:1355–1368’s ladder requires anchor energies and core potentials; it does not supply them. Reverse the decision for a frozen construction with independently derived anchors, stable density, positive symmetry curvature and no stacking that beats a comparably calibrated liquid drop on both mass and separation-energy RMS on newly sequestered chains. The inspected post-2020 set is a regression test. This is a limit of the pinned theory, not an impossibility theorem.

VERDICT: REVISED


===== PLAN B (astra-B) =====
### Objection ledger

| Objection | Disposition |
|---|---|
| The deuteron charge fold already fails. | **Conceded; retire it.** I checked [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) and the arithmetic, not an independent eigensolve. At \(q=1.15\ {\rm fm}^{-1}\), the reported factors give \(0.494593\times0.856821=0.42378\), versus \(0.474(8)\): **10.6% low, 6.28 quoted uncertainties**. The eight-point median error is 24.38%, versus the attacker’s 10.18% with a Hulthén wavefunction and identical nucleon factors. Archive a replay; do not change operators and rescore. |
| Trinucleon data need not wait for Beck; neutron contraction is not verified by the slope. | **Fixed.** Collard supplies both isotopes. I checked the table text and the authors’ description: these are form factors separated from cross sections, not direct point-charge measurements. Keep our original operator as primary; label its neutron contraction explicitly. |
| Mirrors deserve timing, not a production run. | **Conceded.** Retain the four-hour cap and the cheap neighbor comparator. Also restrict the verdict to the draft kernel actually timed: its box operator differs from the pinned monograph. |

### Ranked build plan

**Build the trinucleon charge calculator first. Replace the failed deuteron fold with a free neutron–proton scattering test, not another deuteron charge prescription. Time the mirror kernel third.** None has demonstrated a computational advantage at matched accuracy.

File abbreviations follow the [upstream manifest at `d2bda8d`](../../../../nuclear/theory/README.md#pin-and-sources). Use the Part II bank, whose two couplings were calibrated jointly on \(E_d,a_{np}\) (NG 796–807). **Zero new fitted physics parameters.** Freeze code, rows, controls and gates before solving; record signed residuals, wall time and peak memory on cake/tosh. Inspected benchmarks are not blind.

**1. Elastic charge magnitude \(|F_{\rm ch}(q)|\): ³H and ³He, `nuc-1-2` and `nuc-2-1`.** M03 542–574, 888–954 provides an antisymmetrized correlated-Gaussian ground vector and mass-weighted center of mass. Export `c_gs` and evaluate the Gaussian Fourier matrix elements. **Our extension** of M03’s radius prescription is the one-body impulse operator
\[
F(q)=Z^{-1}\sum_iG_E^i(Q^2)
 \left\langle j_0\!\left(q\sqrt{1-\langle\Lambda_p\rangle}\,
 |\mathbf r_i-\mathbf R_{\rm cm}|\right)\right\rangle,\qquad Q^2=(0.197327q)^2\ {\rm GeV}^2.
\]
Use \(q\) in fm⁻¹ and M01 507–591 forward induced-charge, **bare-plus-Foldy** factors. No exchange charge or measured radius. M03 727–735 weights the contraction by **protons**; using it on neutrons too is ours. Since \(G_E^n(0)=0\), neutron contraction first affects \(q^4\). Report proton-only contraction and NG 820–823’s uncontracted coordinates as diagnostics, never substitutes for the primary.

Require \(F(0)=1\) within \(10^{-6}\) and the primary squared slope radius within 0.5% of M03’s. Score all ten rows per isotope at \(1\le q^2\le6\ {\rm fm}^{-2}\) in [Collard et al., Table II, p. 28 (1964 report; published 1965)](https://www.osti.gov/servlets/purl/4621238). Verify transcription against the scan; at \(q^2=4\) the rows read 0.175(4) and 0.1326(15). **Stop on either isotope** if mean absolute magnitude error is ≥0.05, fails to beat both model-radius Gaussian and dipole controls, or median relative error exceeds 25% on resolved \(q>1.75\) points.

For practical credit also beat the [Argonne AV18+UX density tables (Wiringa et al., 2014; archive updated 2025)](https://www.phy.anl.gov/theory/research/density/) folded with Kelly on each isotope; the preliminary median errors are only 2.9% and 4.5%. Cross the two densities with both nucleon prescriptions to identify what helped. Those tables cost just two quadratures. **2–3 development days, two CPU-hours maximum**; M03 alone took 9.71 s. A pass earns independent experimental replication and unchanged-operator transfer to ⁴He (M03 1029–1039), not a general charge-density claim.

**2. Low-energy unpolarized \(np\) total cross section: `nuc-1-0`, neutron projectile, energy-qualified rows in barns.** This tests the *energy dependence* of the parity-projected interaction without using a charge form factor. NG 796–807, 810–814 give the potential and divergence-form kinetic energy. Use M03 274–303 for the coupled triplet operator and 336–355 for the singlet. **Ours:** solve at positive CM energy, matching regular solutions to free Riccati–Bessel waves as in M03 407–422, generalized to the coupled channel. For the singlet phase and two triplet \(J=1\) eigenphases use
\[
\sigma=\pi k^{-2}\,[\sin^2\delta_s+3(\sin^2\delta_\alpha+\sin^2\delta_\beta)].
\]
This is a low-energy truncation. Check the omitted P waves with the odd-parity bank; require their correction and the grid/outer-matching-radius refinement each below 0.2%. Radiative capture is negligible at this precision ([Daub et al., 2013, §I](https://arxiv.org/abs/1211.2203)). Replay \(E_d,a_{np}\) as calibration checks, not hits.

The [author-supplied EXFOR subentry 14356002, April 2015](https://github.com/IAEA-NDS/exfor_master/blob/main/exforall/143/14356.x4) has **49 hydrogen points at 155–635 keV**, not a measured grid through 800 keV. Use every row and its total uncertainty, without floating normalization; report energy-resolution sensitivity. Stop if median absolute relative error exceeds 3% or fewer than two-thirds lie within two quoted uncertainties. The points share systematics: this is one experiment, not 49 independent confirmations. Compare against the instantaneous zero-range formula with \(a_s=a_{np},\,a_t=\hbar/\sqrt{2\mu|E_d|}\), and pre-experiment ENDF/B-VII.1 interpolation. Beating only zero range establishes finite-range information, not practical superiority. **One development day, 30-minute CPU cap.**

**3. Mirror binding displacement \(D=B_{n\text{-rich}}-B_{p\text{-rich}}\): ¹³C/¹³N, then ¹⁴C/¹⁴O. Timing pilot only.** Solve \(H^{J\pi}f=EN^{J\pi}f\) in the observed \(1/2^-,0^+\) sectors (NG 823, 1102–1110, 1132–1134). **Ours:** reflect `temp.py` 2227–2255 packets by exchanging species and recentering; use identical lowest-root IE4 + spin-orbit + radial/tangential box kernels on both sides (1649–1707, `nc_box=6, need_c3=True`). Load definitions through line 2476 only. This tests the **draft approximation**: lines 1373–1384 and 1418–1424 use stress averaging and packet-center weights rather than NG 1037–1053’s highest-core-mode subtraction and coordinate operator.

Time diagonal and off-diagonal tiles first. At 7,040 tiles, 2.05 s/tile consumes four hours before convergence checks. Stop on projected swapping or **four hours/pair**; budget failure means *unresolved*. Otherwise allow 2–4 development days. Require \(|D|<1\) keV after equalizing masses and all charge-dependent channels, including embedded pp Coulomb (M00 470–505). Double angular grids, insert radial midpoints, extend bounded-width valence rays to 4 then 8 fm, and lower norm cuts by a decade; require a retained outer direction and shifts <50 keV. Physics gate: both electronically corrected AME2020 errors <0.30 MeV and lower MAE than both uniform-sphere and first-order finite-charge Coulomb. Practical gate: MAE **plus** mean numerical uncertainty from decreasing refinement shifts <13.866 keV—the MAE of microsecond interpolation of \(D/|N-Z|\) between A=12 and 15. Two pairs cannot establish transfer.

### Retirements and reversal condition

- Keep **hydrogenic-1s** as a Dirac control. He-like ASD theoretical entries do not validate an experimental extrapolation.
- Keep **alpha-bond** only as a light binding baseline; retire heavy extrapolation and FCC radii. Retire **cluster-rotor**: 0/16 held-out first-\(2^+\) energies hit or near.
- Retire pairwise **alpha-gas** extrapolation. Finish only the running three-α-force test calibrated on ¹²C ground energy. Require converged positive energies closer to **both** frozen Ne/Mg candidates without reselecting levels; assignments remain tentative.
- Retire **odd-block-moment**: 0/271 lower-branch cases closer than free Schmidt, *not* 271 wrong signs. Retire **block-bond v1/v2**: 44.8/288.3 MeV RMS versus 14.6 for the fixed drop; [v2 before continuous collapse still gives 270.6](../../../../nuclear/theory/results/block-bond-v2.md).

**One question for Binyamin:** [#106](https://github.com/lilalittle/asymmetric-tensor/issues/106): what executable spectator-dependent block energy counts pair, immersion and many-body binding exactly once through bulk coordination?

**Chart-wide decision:** NG 1353–1370 conditions its ladder on unknown anchor energies and core operators. Light seams admit bulk responses with different neutron-excess penalties; better minimization of v2 makes masses *worse*. That is underdetermination, not an impossibility theorem. Reopen chart-wide work for a frozen functional with derived anchors, stable density, positive symmetry curvature and consistent particle/hole energies that beats a comparably calibrated liquid drop on **both mass and separation-energy RMS on newly sequestered chains**. The inspected post-2020 set is now a regression test.

VERDICT: REVISED


===== LAST ATTACK ON A =====
**Run the deuteron test. Add a published-density control before promoting the trinucleon test. Keep the mirror work at timing-only: the proposed kernel implements a prescription the pinned monograph explicitly rejects.**

### BLOCKING — The mirror pilot times a different operator from the one whose physics it proposes to test

At `d2bda8d`, **NG:1037–1053** makes two choices that matter for a core plus valence nucleons: subtract the intrinsic α stress from only the highest \(n_c=2k\) modes per species, and evaluate \(w_{\rm co}=\exp[-|\mathbf r_a-\mathbf r_b|^2/(2b_{\rm core}^2)]\) as a two-body **coordinate operator before antisymmetrization**. Line 1053 specifically warns that weighting by generator-packet labels breaks the cancellation of Pauli-forbidden modes.

The proposed `delta_t_box_cm` instead subtracts `sig_a0` from **every** stress eigenvalue (M04:2143–2147), and `co_mask` takes distances between **packet centers** (2187–2192, 2206–2216). These are not equivalent even on a diagonal element. For two independent opposite-spin Gaussian packets of width \(b_{\rm core}\) with coincident centers, the code’s proximity factor is **1**; the expectation of NG’s coordinate factor is **\(2^{-3/2}=0.354\)**. This is a check on the factor, not an estimate of the total energy error. A charge-symmetry null cannot detect a mistake shared by both mirror partners.

There is a second pin mismatch: NG:1118 requires individual widths in **[1.43, 1.56] fm**, whereas the proposed A=14 basis contains 1.65 and 1.75 fm (M04:1299–1316), and the A=11 trimer modes include 1.72 fm (3252–3255). The monograph says to represent the tail by moving packet centers, not by widening the packets. `temp.py`:2223–2255 already provides a bounded-width alternative for A=13,14.

**Disposition:** either call this a test of the *legacy M04 approximation*, with no V3.4 verdict, or implement the core-only increments and coordinate matrix element, validate the Gaussian case, and freeze bounded-width bases before looking at displacements. For an “unchanged” A=10 transfer, freeze its basis generator too; rules for three named nuclei do not determine a fourth.

### BLOCKING for trinucleon promotion — A conventional comparator already clears the 15% accuracy threshold without a new solve

Argonne publishes the actual point-proton and point-neutron densities, not just plotted charge curves: [³H](https://www.phy.anl.gov/theory/research/density/h3.density) and [³He](https://www.phy.anl.gov/theory/research/density/he3.density), AV18+UX VMC tables dated **17 December 2012** ([Wiringa et al., 2014; archive updated 20 February 2025](https://www.phy.anl.gov/theory/research/density/)). I summed \(4\pi r^2\rho_{p,n}(r)j_0(qr)\,\Delta r\) over the 0.1-fm bins, normalized the species integrals to \(Z,N\), and folded with the conventional Kelly nucleon factors already coded at M01:2069–2080. No Collard observable set a coefficient.

| At \(q^2=4\ {\rm fm}^{-2}\) | VMC table + Kelly | [Collard et al., Table II (1964)](https://www.osti.gov/servlets/purl/4621238) |
|---|---:|---:|
| ³H | 0.18044 | 0.175(4) |
| ³He | 0.13935 | 0.1326(15) |

Across the ten proposed rows my provisional median absolute relative errors are **2.9% and 4.5%**, respectively, using the report’s text extraction; verify transcription against the scan before locking the scorer. This is a practical control, not a parameter-count victory: VMC generation was expensive, the densities have sampling error, and Kelly is empirical. But the cost *to this project* is two table quadratures. A 12% result beating a Gaussian and a dipole would not justify replacing that calculation.

Keep the plan’s primary and secondary operators separate. Cross **M03 versus tabulated VMC density** with **M01 versus Kelly nucleon factors** on the same rows. That distinguishes a gain from the nuclear wavefunction from one due to nucleon folding. Replication on another experiment would test reproducibility for these two nuclei; transfer to another nucleus requires freezing one operator and applying it unchanged.

### MINOR for running the deuteron test — Separate its early stop from agreement with measurement

The revised CD-Bonn control and the explicit failed radius prediction resolve my earlier objections to running it. But at Abbott’s first two points, **10% means 5.7 and 5.9 quoted standard uncertainties**, respectively ([Abbott et al., v2, 25 February 2000, Table 1](https://arxiv.org/html/nucl-ex/0002003v2)). Passing that stop is not a measurement hit. Publish the signed pulls; reserve “agreement at the first two points” for, say, both within two quoted uncertainties. Also, M03:311–312 and 937–954 use the **same** nucleon-radius constants at A=2 and A=3. Dressed at A=2 but bare at A=3 is defensible as two named tests, not as one transferred charge prescription.

### Practical audit

There is already a useful timing warning in the [cake M04 replay, lines 71–75](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_04_part2_quantum_gcm_z3_to_z7.out). From the start of packet pair 1 to the start of pair 36, the A=12 loop took **87.8 s for 35 pairs × 60 angle/parity evaluations** (M04:2689–2701, 2708–2732): **41.8 ms/evaluation**, versus **3.83 ms/evaluation** needed for the proposed A=13 refinement alone. At the replay rate that is **21.9 hours**, not two. The replay includes a tangential kernel the proposal omits and uses a smaller nucleus; this is not an A=13 timing. It does justify withholding the multi-day implementation until an actual tile benchmark clears the cap.

**What holds up:** the deuteron is a feasible one-day falsifier, not a claimed speed win. Retiring both chart-wide block models is justified: even before continuous collapse, v2’s [lattice-only RMS was 270.6 MeV](../../../../nuclear/theory/results/block-bond-v2.md). Asking #106 for the executable bulk response is more informative than fitting another cap. The trust risk is calling a cheap, informative failure a failed *theory* when the operator differed from the text—or calling a coarse pass a useful *calculator* when a downloadable table does better.

VERDICT: BLOCKING


===== LAST ATTACK ON B =====
**Move the trinucleon data check to first. The proposed deuteron calculator already fails its stop rule.** I would authorize a short independent replay of that negative result, not a development day or a new choice of charge operator.

### BLOCKING — #1 misses the second Abbott point by 10.60%, and loses to the same-operator control

I independently evaluated the specified fold in read-only Python. I unpacked the pinned [M03 bank, lines 118–135](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_03_part2_fewbody_quantum_a1_to_a5.py), solved its lines 274–310 as a two-channel block-tridiagonal system, and integrated the normalized \(u_d^2+w_d^2\), **without** the SRG replacement. For the nucleon factors I evaluated [M01, lines 469–591](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/trefoil_01_part1_hadron_and_static_suite.py), using the threefold symmetry of its 1,080-panel charge problem. No Abbott value enters either calculation.

| \(q\) (fm⁻¹) | Proposed \(G_C\) | [Abbott et al., Table 1, v2 (2000)](https://arxiv.org/html/nucl-ex/0002003v2) | Residual / quoted uncertainty |
|---:|---:|---:|---:|
| 0.860 | 0.59220 | 0.627(11) | −3.16 |
| 1.150 | **0.42378** | **0.474(8)** | **−6.28** |
| 1.580 | 0.23682 | 0.289(6) | −8.70 |
| 1.740 | 0.18613 | 0.238(5) | −10.37 |
| 2.026 | 0.11685 | 0.160(5) | −8.63 |
| 2.030 | 0.11606 | 0.163(5) | −9.39 |
| 2.352 | 0.06445 | 0.100(4) | −8.89 |
| 2.490 | 0.04882 | 0.087(4) | −9.55 |

Three checks distinguish a physics miss from a coding discrepancy:

- The original grid gives \(E_d=-2.224570\) MeV, \(P_D=0.002454\%\), point radius 2.07884 fm and dressed slope radius 2.24296 fm. At \(Q^2=0.05\ {\rm GeV}^2\) my nucleon factors are 0.838195 and 0.022435, matching the [cake M01 replay, line 247](../../../../nuclear/upstream/replay/cb149d3/cake/trefoil_01_part1_hadron_and_static_suite.out) to its printed precision.
- At \(q=1.15\), the point-nucleon integral is 0.494593 and the dressed isoscalar factor is 0.856821. Their product is below the 10%-miss boundary, **0.42660**. Doubling the box to 48 fm and approximately halving the radial spacing gives **0.42347**: the shift is only −0.00030 and goes the wrong way for a rescue. Both lowest points also fail the separate two-uncertainty gate.
- Across all eight points, median absolute relative error is **24.38%**. Substituting just the plan’s analytic Hulthén wavefunction while retaining the **identical M01 factors** gives **10.18%**, and is closer on every row. Thus the miss is not merely a consequence of requiring competition against an empirically fitted nucleon form factor.

This rejects **this one-body fold**. It does not reject the trinucleon calculation, which uses different wavefunctions and an explicitly different charge prescription. The trust objection would be justified if, after this result, either side switched to bare factors, rescaled the deuteron radius, or dropped the second point and rescored Abbott as held out.

### MINOR — #2 need not wait for a Beck table

[Collard et al., HEPL-336 (1964), Table II, p. 28; published in 1965](https://www.osti.gov/servlets/purl/4621238) already supplies ten separated charge-form-factor rows per isotope from \(q^2=1\) through \(6\ {\rm fm}^{-2}\). I checked the table text: at \(q^2=4\), it gives **0.175(4)** for ³H and **0.1326(15)** for ³He. Both are resolved signals at \(q=2\ {\rm fm}^{-1}\), so the proposed high-\(q\) gate has something to score. Spend the half-day verifying transcription against the scan, units and normalization; do not cancel because Beck is unavailable. Reserve a separate experiment for replication. M03:727–735, 937–954 constructs a **proton-weighted** contraction; applying it to the neutron density too is our assumption, not something the slope test verifies, since \(G_E^n(0)=0\).

**What holds up:** #3 is now a timing pilot with separate accuracy and usefulness thresholds. I have no measured tile time to contradict it; keep the four-hour cap and call a budget stop *unresolved*. Retiring the chart-wide machines is also warranted: [block-bond v2 §2](../../../../nuclear/theory/results/block-bond-v2.md) reports 270.6 MeV lattice-only RMS even before continuous collapse. The immediate decision is therefore narrow: record the deuteron miss, proceed with the trinucleon benchmark, and time mirrors before funding them. Do not count the retired deuteron fold as a third live candidate.

VERDICT: BLOCKING