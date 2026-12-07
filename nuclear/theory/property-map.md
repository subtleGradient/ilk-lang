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
