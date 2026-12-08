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
