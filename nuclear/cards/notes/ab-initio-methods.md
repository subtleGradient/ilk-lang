# Ab initio nuclear methods: what they reach and what they cost

"Ab initio" here means starting from nucleon–nucleon and three-nucleon forces, usually from chiral effective field theory, and solving the many-body problem with controlled approximations. Dossier sections titled "Why conventional theory finds this hard" refer to these families:

| Method | Typical reach | Cost driver / limitation |
|---|---|---|
| **Faddeev / Faddeev–Yakubovsky, hyperspherical** | A = 3–4 (and few-body continuum) | exact but combinatorial in A |
| **Green's-function / quantum Monte Carlo (GFMC, AFDMC)** | light nuclei to A ≈ 12–16; neutron matter | sign problem; local forces only |
| **No-core shell model (NCSM)** | p-shell, A ≲ 16 | basis dimension explodes with A and ħΩ truncation; slow convergence for clusters and halos |
| **Coupled cluster (CC), in-medium SRG (IMSRG), self-consistent Green's functions** | closed (sub)shell nuclei up to ²⁰⁸Pb | single-reference: struggles with deformation, shape coexistence, open shells |
| **Valence-space IMSRG / CC effective interactions** | open-shell nuclei across the chart (a shell model is derived ab initio) | needs a valence space; cross-shell intruders (islands of inversion) are hard |
| **Lattice EFT** | α-cluster states, ¹²C Hoyle state, ¹⁶O | Monte Carlo on supercomputers; sign problems grow with A |

**Recent landmarks (verified on the cards):**
- First ab initio Hoyle state ([PRL 106, 192501 (2011)](https://doi.org/10.1103/PhysRevLett.106.192501)) and ¹⁶O spectrum with α-cluster geometry ([PRL 112, 102501 (2014)](https://doi.org/10.1103/PhysRevLett.112.102501)), both lattice EFT.
- ²⁰⁸Pb treated ab initio by combining coupled-cluster methods, statistical tools and emulators. The abstract notes that such a heavy nucleus "has been out of reach for ab initio theory" before this ([Hu et al., Nature Phys. 20, 169 (2024)](https://doi.org/10.1038/s41567-023-02324-9)).
- Ab initio no-core shell model of charge-symmetry breaking in A = 4 hypernuclei ([Gazda & Gal, PRL 116, 122501 (2016)](https://doi.org/10.1103/PhysRevLett.116.122501)).
- Quantum Monte Carlo with hyperons on the neutron-star "hyperon puzzle" ([Lonardoni et al., PRL 114, 092301 (2015)](https://doi.org/10.1103/PhysRevLett.114.092301)).

**Where it doesn't reach (cards tagged `abinitio_heavy`, `heavy_odd`, `superheavy`, `fission`):**
- odd and odd-odd heavy nuclei
- strongly deformed mid-shell nuclei
- fission barriers
- superheavy nuclei

These still rely on density functionals (Skyrme, Gogny, covariant) or macroscopic–microscopic models (FRDM, liquid drop plus Strutinsky shell correction, [Strutinsky 1967](https://doi.org/10.1016/0375-9474(67)90510-6)). Those models have tens of fitted parameters. Their mass rms errors on measured nuclides are about 0.3–1.5 MeV, and the measured-layer comparison in [block-bond results](../../theory/results/block-bond.md) lists DZ28, FRDM2012, HFB-24, WS4 and UNEDF0 on the same nuclides.

The cost statements in this note are general characterisations of the field. Specific numbers should be cited from the papers above.
