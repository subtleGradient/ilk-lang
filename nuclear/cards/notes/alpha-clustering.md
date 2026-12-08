# α clustering

In light nuclei, nucleons often arrange themselves as **α particles** (⁴He, an unusually tightly bound unit) that keep part of their identity inside the nucleus. Clustering shows up as:

- **States near cluster-decay thresholds.** The Ikeda picture: cluster structure appears as the excitation energy approaches the threshold for breaking into those clusters.
- **Rotational bands** with large moments of inertia (dumbbell or chain shapes).
- **Large α-decay or α-transfer widths.**
- **Dilute "α-gas" 0⁺ states.** The prototype is the **Hoyle state** in ¹²C at 7.654 MeV, just above the 3α threshold. It makes carbon in stars.

**Ab initio results with a geometric picture.** Lattice EFT calculations reached the Hoyle state ([Epelbaum et al., PRL 106, 192501 (2011)](https://doi.org/10.1103/PhysRevLett.106.192501)). For ¹⁶O they found the ground state to be "a tetrahedral configuration of alpha clusters" and the first excited 0⁺ (6.049 MeV) "a square configuration of alpha clusters" ([Epelbaum et al., PRL 112, 102501 (2014)](https://doi.org/10.1103/PhysRevLett.112.102501)). See the [¹⁶O 0⁺₂ card](../dossiers/nuc-8-8-L1.md).

**Measured anchors on the cards** (ENSDF via IAEA Live Chart, `data/ensdf/levels.csv`):

| Card | State | Value |
|---|---|---|
| `nuc-6-6-L2` | ¹²C Hoyle state | 🍌 7654.07 keV, width 🍌 9.3(9) eV |
| `nuc-8-8-L1` | ¹⁶O 0⁺₂ | 🍌 6049.4(10) keV, T½ 🍌 67(5) ps |
| `nuc-8-8-L35` | ¹⁶O 0⁺ near the 4α threshold | 🍌 15097 keV, width 🍌 166(30) keV |
| `nuc-10-10-L5` | ²⁰Ne 1⁻ (α + ¹⁶O band) | 🍌 5787.7 keV, width 🍌 0.028(3) keV |
| `nuc-4-4` | ⁸Be ground state | 🍌 81.9(3.7) as (NUBASE2020); decays to two α |

**Why conventional theory finds this expensive.** Harmonic-oscillator-basis methods (no-core shell model) converge very slowly for spatially extended cluster states. Cluster-model wavefunctions (THSR, AMD, FMD) work well but put the clustering in by hand. Lattice methods are supercomputer-scale. The theory side here ranks a dedicated machine, `alpha-gas-0plus`, as its best "expensive-for-conventional" target ([machines.md](../../theory/machines.md)). It has work files for ¹²C only, with no published 🍏 value yet; its replica gives 7.466 MeV against 🍌 7.654 MeV for the Hoyle state. Citations in machines.md marked † are unverified.

Related: [shape coexistence](shape-coexistence.md), [cluster radioactivity](cluster-radioactivity.md).
