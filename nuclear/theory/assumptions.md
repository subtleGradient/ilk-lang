# Gap-fill assumptions (A1, A2, …)

Where Binyamin's theory is silent, ambiguous or self-inconsistent, we pick one reading, log
it here and ask him ([questions](questions-for-binyamin.md)). These are **our** choices,
not his. Every derived value lists the ids it depends on. Pin: `d2bda8d`. File shorthand
(NG, CS, CM, M00–M04) as in the [theory README](README.md#pin-and-sources).

Format: **Seems to mean** · **Alternatives** · **Going with** (why) · **If wrong**.
"Q#" points to the question draft.

<a id="a1"></a>
### A1 — Which text is "the theory"

- **Seems to mean:** the V3.4 monograph (NG at `d2bda8d`) supersedes the V3.3 scripts.
- **Alternatives:** (a) the scripts are canonical, since they are what runs; (b) the newer
  CM lectures override NG where they disagree; (c) each document is valid within its own
  scope.
- **Going with:** NG for nuclear content. CS/CM for leptons and atoms, where NG is silent.
  Scripts are evidence of method, not of V3.4 numbers. The author labels V3.4 as current, and
  the scripts are byte-identical to V3.3 ([change notes](../upstream/changes-cb149d3-to-d2bda8d.md)).
- **If wrong:** re-derive constants that differ between documents (A3, A4); machines keep their
  structure. Q1.

<a id="a2"></a>
### A2 — Coupling set

- **Seems to mean:** Part II couplings G_S = 144.80, C_FB = +41.61 (fitted at A = 2),
  G_M = (9/10)√α ħc = 15.171 MeV/fm, G_B ≡ 0, frozen for A ≥ 3 (NG L155, L804–807).
- **Alternatives:** the Part I bank (265.97, 506.16, 21.82, 37.92), still used by M02's static
  3D geometries (M02 L46) and M01's contact spectra.
- **Going with:** Part II everywhere. Any geometry that comes from M02 is recomputed with
  Part II before use. NG L155 says Part II is frozen across A = 3–208.
- **If wrong:** static-geometry results (machine #4 scission, any M02 reuse) change. Q2.

<a id="a3"></a>
### A3 — Conflicting nucleon scales in Cavitation Mechanics

- **Seems to mean:** CM is a teaching re-derivation that predates NG's numbers.
- **Conflicts:** CM gives L_p = 7.3809 fm, r_t,p = 0.125305 fm, r_E(p) = 0.84674 fm
  (CM L1119), pitch b_n = 2/3, b_p = 1/3 and charge from Lk_n = −4.0 / Lk_p = −3.5
  (CM L814, L996), and ν = (3−2α)/(6+2α) (CM L800). NG gives L_p = 8.1195 fm,
  r_t,p = 0.12142 fm, r_E(p) = 0.8195/0.8408 fm, b = √2/3, √2/6, Lk = −6 for both, and
  ν = (1−2α)/(2(1−α)) (NG L308–316, L373, L405–408, L592). The deuteron also differs:
  r_d 2.1750 fm and P_D 6.19% (CM L1126) vs 2.208 fm and 5.04% (NG L861).
- **Alternatives:** CM is newer (created at this pin) and therefore preferred; b in CM uses
  another normalisation, so both are right.
- **Going with:** NG values for every nucleon and nuclear quantity, because NG is the
  document that carries them into nuclei.
- **If wrong:** single-nucleon inputs to radii (A16) and moments (A17) change by a few percent.
  Q3.

<a id="a4"></a>
### A4 — Proton geometry inside a nucleus

- **Seems to mean:** for A ≥ 2 the proton is squeezed onto the neutron's cubic trefoil
  b = √2/3 (NG L740). M00 and M03 do this (`B_U_CORE`, M00 L48).
- **Alternatives:** bound protons keep b = √2/6, as M01 (L57, L668) and M02 assemblies do.
  Or a secret third thing: the pitch depends on the local Σ, continuously between the two.
- **Going with:** √2/3 for all bound nucleons (A ≥ 2), as NG states it and the Part II code
  implements it.
- **If wrong:** wake overlaps, contact distances and any explicit trefoil-level geometry
  change. Block-level machines (#1, #2) are unaffected. Q4.

<a id="a5"></a>
### A5 — Charge of a squeezed proton

- **Seems to mean:** charge is fixed by boundary shape: cubic → Q = 0, tetrahedral → Q = +1
  (NG L513). With A4, a bound proton is cubic, so shape alone would make it neutral.
- **Alternatives:** (a) Q is a conserved flux label set when the nucleon formed and kept
  through the squeeze (NG Theorem L499–511 conserves total flux); (b) the squeeze is partial
  and keeps enough inversion asymmetry; (c) bound protons really do carry less charge (ruled
  out by Z-counting in every NG calculation).
- **Going with:** (a). Z counts the trefoils carrying +1 flux whatever their pitch.
  This matches every calculation in NG (Coulomb uses Z).
- **If wrong:** the definition of Z in the topology mapping needs a new rule. No number
  changes. Q5.

<a id="a6"></a>
### A6 — Topology of a whole nucleus

- **Seems to mean:** A disjoint trefoil cavities (NG L634), all of the same handedness
  (writhe < 0 for both n and p, NG L371), that touch and mesh ("gear-meshing", NG L709) but
  are not threaded through each other: a split link of A trefoils.
- **Alternatives:** (a) neighbouring trefoils are linked (linking number ≠ 0) inside blocks;
  (b) a block (α) is a single connected multi-component link with a definite link type;
  (c) handedness can differ between nucleons (e.g. per isospin or per spin state).
- **Going with:** an unlinked, same-handed union. The card property "geometry/knot type" is
  then `A × 3_1 (split), block partition …`. The topology is the same for every nucleus with
  the same A; only the block geometry distinguishes them.
- **If wrong:** the geometry card gains a link-type field per block, and some nuclei could
  have topological (not just energetic) stability rules. Q6.

<a id="a7"></a>
### A7 — Meaning of "figure-eight" and "torus"

- **States:** the pion's "figure-eight" is a two-lobe closed curve isotopic to the unknot
  (NG L388), not the figure-eight knot 4₁. Leptons are single-lobe tori, c(K) = 0
  (CS L2905; CM L591–596). The trefoil is the (2,3) torus knot on a torus of radii
  R₀ = 3/5, a = 2/5 (unit contact).
- **Going with:** these meanings verbatim. No knot other than 0₁ and 3₁ occurs in the theory
  at this pin. No assumption is needed beyond reading the text, so no question is raised.

<a id="a8"></a>
### A8 — Super-nucleon partition of any (Z,N)

- **Seems to mean:** take as many α as possible, then pairs, then one light block for the
  remainder (NG L1351, Table L1402–1412, L1385).
- **Rule we use:** n_α = min(⌊Z/2⌋, ⌊N/2⌋); leftover (z′, n′) with min(z′, n′) ≤ 1:
  (1,1) → d; (1, n′≥2) → t + (n′−2) neutrons; (z′≥2, 1) → h + (z′−2) protons; then like
  nucleons pair into 2n/2p, and a single odd one stays as n/p. d only for (1,1), since NG
  introduces it for odd–odd N = Z (L986). This reproduces every partition NG names: ⁶Li, ⁶He,
  ⁷Li, ⁷Be, ⁹Be, ¹⁰B, ¹³C, ¹⁴C, ¹⁴N, ¹⁹F, ⁴⁸Ca, ⁵⁶Fe and ²⁰⁸Pb. ¹⁵N and ¹¹B match through the
  α-complement duality NG states. **Exception:** ¹¹Li, where NG uses 3t ⊕ 2n (L1374–1380),
  and our rule gives α ⊕ t ⊕ 2(2n).
- **Alternatives:** (a) NG's 8-neutron "spin frustration" argument (L1377) applies generally,
  with tritons replacing α whenever N ≥ 2Z + 2; (b) the partition minimises energy, so no fixed
  rule exists without the energies.
- **Going with:** the rule above, with ¹¹Li hard-coded to NG's stated partition and flagged.
- **If wrong:** the partition labels on neutron-rich light nuclei change; energies built on
  them change. Q7.

<a id="a9"></a>
### A9 — Anchor macro-cores between the listed ones

- **States:** anchors ⁴He, ¹²C, ¹⁶O, ²⁸Si, ⁴⁰Ca, ⁴⁸Ca, ⁵⁶Ni, ²⁰⁸Pb (NG L1351); the ladder
  claims "stepping-stone anchors (ΔA₀ ≤ 8) spanning A = 5–208" (NG L1412). The list has gaps
  of 152 nucleons (⁵⁶Ni → ²⁰⁸Pb), and N_osc^min per anchor is not given.
- **Alternatives:** (a) every even–even N = Z or doubly-magic 0⁺ nucleus is an anchor;
  (b) every 0⁺ even–even nucleus is an anchor (then the ladder is one block from any nucleus);
  (c) only the listed eight.
- **Going with:** (b) for the ladder, with each anchor's E_A0 taken from the best available
  machine for that anchor. This is the reading that makes "ΔA₀ ≤ 8" possible. N_osc^min from
  harmonic-oscillator filling of the anchor's Z and N.
- **If wrong:** ladder energies need different reference states. Q8.

<a id="a10"></a>
### A10 — Module 05

- **States:** NG cites Module 05 for the super-nucleon Jacobi solver and the A = 16–208
  ladder (NG L156, L1032, L1062). It is absent from the repository at this pin.
- **Going with:** the ladder Hamiltonian (NG L1359–1360) is a specification we must
  implement. Our implementation is labelled ours. We do not attribute its numbers to Binyamin.
- **If wrong:** if he has Module 05 privately, we replace ours with his and compare. Q9.

<a id="a11"></a>
### A11 — Block internal energies E_I(0)

- **Seems to mean:** vacuum energies of the sealed blocks are the Part II results:
  α −28.243 MeV (LOCV, NG L863, L934), t −8.117, h −7.346 (NG L862), d −2.2246 (calibrated),
  2n +0.066 (NG L975).
- **Alternatives:** α −25.951 MeV (CG, NG L863); t/h −8.287/−7.419 from the three-mode basis
  used inside A = 7 (NG L1199).
- **Going with:** the values above. NG calls −28.243 MeV the α "ground-state mass-energy"
  (L934). The −8.287/−7.419 values are basis-internal.
- **If wrong:** about 2.3 MeV per α shifts machine #1 linearly in n_α (about 8% of the binding).
  Q10.

<a id="a12"></a>
### A12 — Immersion response χ₁, χ₂

- **States:** E_I^int(Σ_ext) = E_I(0) + χ₁Λ̃ + ½χ₂Λ̃² + Coulomb term, with "zero adjustable
  constants … extracted directly from the four-fermion solver" (NG L952–955, L978, L1008).
  No numbers are given.
- **Going with:** χ₁ = χ₂ = 0 until we extract them ourselves by re-running the A ≤ 4 solver
  with Σ → Σ + Σ_ext. Machines that use blocks say so.
- **If wrong:** block energies in medium change, possibly by MeV. Q11.

<a id="a13"></a>
### A13 — Mean core stress Σ̄_core

- **States:** Σ̄ = 0.240 for ¹²C (NG L1226); Σ_α ≈ 1.15 inside an α (NG L1113). There is no rule
  for other cores, yet Σ̄ sets the Plebanski E2 screening and effective charges (NG L1143–1145,
  L1365).
- **Alternatives:** (a) a universal Σ̄ ≈ 0.24; (b) Σ̄ computed from the wake model (NG
  eq. single_nucleon_wake, L742) averaged over the charge density; (c) Σ̄ scales with density.
- **Going with:** (b), computed per nucleus from the machine #1 or #1b geometry. Until that
  exists, (a) as a flagged placeholder.
- **If wrong:** B(E2) and e_eff shift by (5/(5+2Σ̄))², i.e. about 17% at Σ̄ = 0.24. Q12.

<a id="a14"></a>
### A14 — Ground-state spin-parity rule

- **Seems to mean:** sealed 0⁺ cores; odd block in the lowest Saito-allowed oscillator shell
  (2n_r + ℓ ≥ N_Saito); spin-orbit from the Magnus V_LS puts j = ℓ+½ lower for particles and
  inverts for holes (NG L1351, L1362).
- **Missing:** the ordering of different ℓ within a major shell (e.g. 0d5/2 vs 1s1/2) needs
  eigenvalues of h_rel, which needs the core potentials.
- **Going with:** even–even → 0⁺. Odd-A: the block's J^π from the h_rel spectrum once #1b
  exists. Until then no derived J^π for odd-A, rather than borrowing a conventional ordering.
- **If wrong:** —. Q13.

<a id="a15"></a>
### A15 — Existence / drip criterion

- **States:** S_weak(A,Z) = min over two-cluster splits of E(C₁) + E(C₂) − E(A,Z)
  (NG L1271); unbound if negative.
- **Alternatives:** splits only along super-nucleon seams (as the text suggests), versus all
  two-fragment splits including single nucleons and non-block fragments.
- **Going with:** all two-fragment splits, which includes S_n, S_p, S_2n, S_2p and S_α. Our
  existence card is then particle-bound (S_weak > 0), resonance or unbound.
- **If wrong:** a nucleus could be "bound" by seam rules while unstable to a non-seam split.
  Q14.

<a id="a16"></a>
### A16 — Single-nucleon radii used in nuclear radii

- **States:** forward r_Ep = 0.8195 fm (zero parameters) and closure 0.8408 fm, the latter
  an inverse solve to the measured target 0.84075 fm (NG L605, L674; M01 L2476;
  [history](../upstream/history-light-results.md#p-d-and-helium-where-the-numbers-enter)).
  The scripts use 0.8195 inside nuclear radii.
- **Going with:** 0.8195 fm and ⟨r²⟩_n = −0.11699 fm² (forward), so radii stay derived, not
  fitted.
- **If wrong:** r_E shifts by about +0.015 fm in light nuclei. Q15.

<a id="a17"></a>
### A17 — Nucleon moments used in nuclear moments

- **States:** circular torus (+2.9814, −1.7683), parameter-free ovalised ±√α
  (+2.8192, −1.9260), and the free-boundary closure that equals experiment
  (NG Table L550–568, L672–675). Block moments are built from empirical μ_p plus
  Δμ_IV (NG L1003–1006).
- **Going with:** ovalised ±√α values for nucleons (derived). For t/h blocks, NG's formula
  as written, which mixes empirical μ_p, μ_n with the model shift. Values from it are
  labelled `fitted` (uses measured nucleon moments) unless rebuilt on ovalised values.
- **If wrong:** —. Q16.

<a id="a18"></a>
### A18 — α-decay half-life recipe

- **States:** ⁸Be width by WKB from R_in = 6.66 fm to R_out, Γ = 18.9 eV (NG L1204); heavy
  chains reduce to 1D L = 0 core ⊕ α tunnelling (NG L1388). The assault prefactor, the
  R_in rule and the barrier dressing (1 + Σ_spec) for heavy nuclei are not given.
- **Going with:** Q_α from measured AME masses (a different property, flagged
  `uses_measured_q`); R_in = outer turning point of the theory's α–core potential when it
  exists, else contact of α and core charge radii (√(5/3)·r_E each); assault frequency
  v/(2R_in) with v from the kinetic energy at R_in (Gamow); Σ_spec = 0 outside the core.
- **If wrong:** log₁₀ T½ shifts by O(1) per factor in the prefactor. Q17.

<a id="a19"></a>
### A19 — One-electron atomic law

- **States:** E_bind(Z) = m_e c²(1 − √(1 − (Zα)²)) and E_n = −Z²α² m_e c²/(2n²)
  (CS L4028–4032; CM L1140).
- **Going with:** E_bind(Z) as the 1s binding (= first ionization energy of the hydrogen-like
  ion), E_n for n ≥ 2. Both documents agree, and this is the Dirac point-nucleus 1s energy.
- **If wrong:** —. No question.

<a id="a20"></a>
### A20 — Reduced mass for one-electron ions

- **Seems to mean:** CS applies μ_M = (1 + m_e/M_α)⁻¹ to helium (L4064) but not to the
  hydrogenic formulas.
- **Going with:** multiply E_bind(Z) by μ_M = (1 + m_e/M_nuc)⁻¹ for every nuclide. This is the
  only nucleus (N) dependence in machine #0.
- **If wrong:** H vs D differ by 3.7 meV, and the effect falls off as 1/A. Q18.

<a id="a21"></a>
### A21 — Nuclear mass inside μ_M

- **Going with:** M_nuc = Z·M_p + N·M_n from the five constants (no binding energy, no
  measured mass). The resulting error in μ_M is below 10⁻⁵ relative. No question.

<a id="a22"></a>
### A22 — No finite-size, QED or hyperfine terms in atoms

- **States:** nothing on Lamb shift, finite nuclear size or hyperfine intervals for atomic
  levels. The 21-cm treatment locates field nulls only (NG L592; CM L1140).
- **Going with:** omit them and report the residual as the theory's error. No conventional
  correction is added.
- **If wrong:** if the theory has its own finite-size term, high-Z values change by about
  10⁻³ relative. Q19.

<a id="a23"></a>
### A23 — Card mapping for atomic values

- **Going with:** the hydrogen-like species of nuclide (Z,N) is `atom-1-N` for Z = 1, else
  `ion-Z-N-q(Z−1)`. The property is `ionization_energy[1]` in eV. Measured comparators must be
  experimental. NIST values that come from QED theory are `conventional`, not `measured`.
  No question (our bookkeeping).

<a id="a24"></a>
### A24 — Two-electron formula for every Z

- **Seems to mean:** CS derives V_He = [(Z − I₀)² + I₁²/(2I₀)] α² V_τ with I₀ = 5/16,
  I₁ = 3/16 and evaluates it at Z = 2 (CS L4044–4064). The integrals I₀, I₁ do not depend on Z
  in the derivation.
- **Going with:** the same expression for helium-like ions of every Z. First ionization of the
  He-like ion is μ_M[(Z − 5/16)² + 9/160 − Z²/2] α² m_e c², which reduces to CS's 1157/1280 at Z = 2.
- **If wrong:** the He-like machine is limited to Z = 2. Q20.

<a id="a25"></a>
### A25 — Atoms with three or more electrons

- **Going with:** no derived value (an explicit gap). No route exists at this pin.

<a id="a26"></a>
### A26 — Replay values carry their provenance

- **Going with:** light-nucleus values imported from M03/M04 replays are `derived` only when
  the replay computed them. Values that subtract a literal reference (e.g. Hoyle minus
  −92.288 MeV, M04 L3202–3203) or quote docstring text are marked as such
  ([history](../upstream/history-light-results.md)). Calibration inputs (E_d, a_np) are
  `fitted`. No question beyond Q9.

<a id="a27"></a>
### A27 — α–α interaction is pairwise, undressed

- **Seems to mean:** NG has spectator-dressed V_αα(R; Σ_spec) and 3B/4B inclusion–exclusion
  terms (NG L958–962, L1110).
- **Going with:** for machine #1, a sum of the bare 2α potential over all pairs (Σ_spec = 0,
  no 3α terms). This is the simplest reading using only stated numbers.
- **If wrong:** binding shifts by an amount that grows with the number of contacts. The
  residual pattern of machine #1 measures it. Q21.

<a id="a28"></a>
### A28 — The 2α potential V_BO(R) from four stated points

- **States:** Pauli core +9.14 MeV at 1.50 fm, minimum −2.405 MeV at 4.20 fm, zero at 6.0 fm,
  Coulomb crest +0.486 MeV at 10.50 fm (NG L1204). The curve itself is not tabulated. M04
  builds it on a 15-point mesh in `run_section20_covariant_closure`.
- **Going with:** piecewise-linear through the four points, constant +9.14 MeV inside 1.50 fm,
  bare Coulomb 4αħc/R beyond 10.50 fm (a 0.06 MeV step at the join). Version 2 replaces this
  with the curve recomputed from M04.
- **If wrong:** second- and third-neighbour pair energies change by tenths of an MeV.
  Q21.

<a id="a29"></a>
### A29 — Static cluster geometry for n α

- **Seems to mean:** "12-sphere kissing coordination around one central B_α", i.e. 3D
  close packing (NG L1383); ¹²C a ring/triangle, ¹⁶O = 4α (NG L1351).
- **Going with:** α centres on an FCC lattice at the V_BO minimum spacing 4.20 fm, filled
  shell by shell around a central α; ties broken by contact count, then nearness to the
  centroid, then lexicographic order. Classical minimum, **no zero-point energy**. This gives
  a triangle for n = 3, a tetrahedron for n = 4 and a cuboctahedron for n = 13.
- **Disclosure:** the first prototype used pure greedy maximum-contact growth. We switched to
  the central-shell rule after one run because it is what L1383 describes. The switch made the
  32 ≤ A ≤ 40 residuals worse, not better.
- **If wrong:** the geometry and contact counts change for some n. Hexagonal close packing (HCP)
  or non-lattice packings give up to 3n − 6 contacts. Q21.

<a id="a30"></a>
### A30 — Charge radius of an α cluster

- **Going with:** r_E² = ⟨R²⟩_α-centres + r_E(α)², with r_E(α) = 1.690 fm (theory, NG L892).
  This follows NG eq. 128 (L822) when every proton sits in an α: the α's own r_E already
  contains r_Ep and the neutron term.
- **If wrong:** —. This follows from the stated formula, so no question.
