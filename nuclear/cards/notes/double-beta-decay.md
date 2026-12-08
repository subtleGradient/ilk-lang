# Double-beta decay and double electron capture

When single β decay is forbidden by energy (the intermediate odd-odd nucleus is heavier) but the even-even nucleus two charges away is lighter, a nucleus can change Z by two at once:

- **2νβ⁻β⁻:** (Z,A) → (Z+2,A) + 2e⁻ + 2ν̄. Observed in about a dozen nuclides, with T½ ~ 10¹⁸–10²⁴ y (general; not sourced here).
- **2νβ⁺β⁺, 2νεβ⁺, 2νECEC:** the proton-rich analogues. Positron modes need Q above 1022 or 2044 keV.
- **0ν modes:** these would violate lepton number and require the neutrino to be its own antiparticle (Majorana). They have never been observed. A special case is **resonant 0νECEC**, where Q nearly matches an excited state of the daughter.

On the cards:
- [⁹⁶Ru](../dossiers/nuc-44-52.md): Q_2EC = 🍌 2714.50(21) keV (our subtraction of NUBASE2020 mass excesses). Only lower limits exist, e.g. T½(2νεβ⁺) ≥ 8.0 × 10¹⁹ y and T½(0ν2K) ≥ 1.0 × 10²¹ y (90 % CL), from 0.5–0.7 kg of Ru measured with ultra-low-background HPGe detectors at LNGS ([Belli et al., PRC 87, 034607 (2013)](https://doi.org/10.1103/PhysRevC.87.034607)).
- ⁷⁴Se ([on the ⁷⁴As card](../dossiers/nuc-33-41.md)): NUBASE2020 lists "stable" with T½ > 🍌 2.3 Ey and "2β⁺ ?".

**How "stable" is written.** NUBASE2020 prints `stbl` with a bound and a "2B+ ?" or "2B- ?" decay-mode flag. The cards keep the bound as `half_life_bound_stable` ([half-life](half-life.md)). A limit is not a measured half-life, and the cards never show it as one.

Theory: half-lives depend on nuclear matrix elements (QRPA, shell model, IBM, ab initio). Different methods differ by factors of 2–3 for the same nucleus. That is a general statement about the field; Belli 2013 gives QRPA estimates for ⁹⁶Ru.
