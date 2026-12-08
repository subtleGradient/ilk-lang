# Hypernuclei

A **hypernucleus** contains one or more **hyperons** (baryons with strange quarks: Λ, Σ, Ξ) in addition to protons and neutrons. A Λ is not Pauli-blocked by the nucleons, so it can sit in the lowest orbit of any nucleus.

**Notation.** ᴬ_ΛZ: A counts *all* baryons including the Λ, and Z is the proton number. Examples:
- ³ΛH = p + n + Λ (hypertriton)
- ⁴ΛH = p + 2n + Λ
- ΛΛ⁶He = 2p + 2n + 2Λ

**Card ids** follow [schema.md](../schema.md): `exotic-lambda-nuc-<Z>-<N>` embeds the nucleon core, e.g. [exotic-lambda-nuc-1-2](../dossiers/exotic-lambda-nuc-1-2.md) is ⁴ΛH. A common pitfall is that the reaction (π⁺,K⁺) on ²⁰⁸Pb turns a *neutron* into a Λ, giving ²⁰⁸ΛPb with a ²⁰⁷Pb core, not ²⁰⁹ΛPb ([exotic-lambda-nuc-82-126](../dossiers/exotic-lambda-nuc-82-126.md)).

**Key quantities.**
- **B_Λ:** the Λ separation energy.
- **ΔB_ΛΛ:** the extra binding of two Λs, from the Nagara event: 🍌 0.67 ± 0.17 MeV ([Ahn et al., PRC 88, 014003 (2013)](https://doi.org/10.1103/PhysRevC.88.014003)).
- **Lifetime:** weak decay. The free Λ has τ = 🍌 2.617(10) × 10⁻¹⁰ s ([PDG 2026](https://pdgapi.lbl.gov/summaries/S018T)). Light hypernuclei have τ ≈ 220 ps ([STAR, PRL 128, 202301 (2022)](https://doi.org/10.1103/PhysRevLett.128.202301)).

**How they are made and measured.**

| Method | Facility (example) | Gives |
|---|---|---|
| (π⁺,K⁺), (K⁻,π⁻) missing mass | KEK SKS, J-PARC | Λ single-particle levels, e.g. ²⁰⁸ΛPb ([Hasegawa et al., PRC 53, 1210 (1996)](https://doi.org/10.1103/PhysRevC.53.1210)) |
| γ-ray spectroscopy with Ge arrays | J-PARC E13 | spin doublets, e.g. ⁴ΛHe 1⁺→0⁺ 🍌 1406 ± 2 ± 2 keV ([PRL 115, 222501 (2015)](https://doi.org/10.1103/PhysRevLett.115.222501)) |
| decay-pion spectroscopy, (e,e′K⁺) | MAMI A1 | B_Λ(⁴ΛH) 🍌 2.12 ± 0.01 ± 0.09 MeV ([PRL 114, 232501 (2015)](https://doi.org/10.1103/PhysRevLett.114.232501)) |
| emulsion + Ξ⁻ capture | KEK E373, J-PARC E07 | double-Λ hypernuclei |
| heavy-ion collisions | RHIC STAR, LHC ALICE | lifetimes, yields, antihypernuclei |

**Why theory struggles.** Hyperon–nucleon scattering data are sparse. The ΛNN three-body force and charge-symmetry breaking (A = 4 mirror puzzle, [weird.md](../samples/weird.md)) are poorly constrained. The same ingredients decide whether hyperons soften neutron-star matter (the "hyperon puzzle"; [Lonardoni et al., PRL 114, 092301 (2015)](https://doi.org/10.1103/PhysRevLett.114.092301)). Review: [A. Gal et al., RMP 88, 035004 (2016)](https://doi.org/10.1103/RevModPhys.88.035004).
