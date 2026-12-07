# Weird things found while sampling

Measured values that disagree with each other or with models, or bookkeeping that doesn't add up. Each entry links its dossier and its sources. "Weird" means worth a second look; it does not mean wrong.

## Tensions between measurements or evaluations

1. **²⁸⁰Ds half-life: NUBASE2020 says 25(20) ms; the only firm event (2021) fissioned at 518 µs.**
   - NUBASE2020 lists T½ = 25(20) ms, SF, discovery year 1999.
   - Såmark-Roth et al. ([PRL 126, 032503 (2021)](https://doi.org/10.1103/PhysRevLett.126.032503)) report one ²⁸⁴Cn → ²⁸⁰Ds decay followed by fission after 518 µs.
   - The FRIB discovery database credits 2021, calling earlier RIKEN reports "tentative" or "uncertain".
   - Wikipedia gives 360 (+172 −16) µs, with a derivation I could not trace.
   - A factor of about 50 separates the evaluated value from the event. The deck should not show the NUBASE2020 value alone.
   - → [nuc-110-170](../dossiers/nuc-110-170.md)

2. **²³¹Pa cluster decay: two experiments differ by 2.2×, and the only ²³F event sits above every model.**
   - Price et al. ([PRC 46, 1939 (1992)](https://doi.org/10.1103/PhysRevC.46.1939)) measured B(²⁴Ne/α) = (13.4 ± 1.7) × 10⁻¹², which is 2.2 times the earlier Tretyakova et al. value (252 events).
   - Their single ²³F event gives B(Ne/F) = 1347 (+6440 −940), while models predict 3–400. The abstract calls this a "4σ deviation" (truncated in our copy).
   - NUBASE2020 adopts Price.
   - → [nuc-91-140](../dossiers/nuc-91-140.md)

3. **²⁷³Hs: three half-lives in three places.**
   - NUBASE2020: 1.06(50) s.
   - ENSDF (Live Chart, 2021 cut-off): 0.51 (+0.30 −0.13) s, with α 100 % *and* SF 12.5 %.
   - Wikipedia, citing a 2025 TASCA workshop talk: 0.68 (+0.30 −0.16) s.
   - They are statistically compatible (few events), but the ENSDF branches sum to 112.5 %.
   - → [nuc-108-165](../dossiers/nuc-108-165.md)

4. **⁸⁴As: the half-life drifted and an isomer was retracted.**
   - 5.8(5) s in the 1968 discovery, 4.2(5) s with Jπ (3⁻) in ENSDF, 3.16(58) s with (2⁻) in NUBASE2020.
   - NUBASE2020 keeps ⁸⁴ᵐAs (650 ms) flagged `non-exist`.
   - 16 NUBASE2020 rows carry that flag: ⁷⁶ᵐCu, ⁸⁴ᵐGa, ⁸⁴ᵐAs, ⁸⁵ⁿNb, ⁸⁶ⁿNb, ¹¹⁷ᵐLa, ¹³⁸ᵐPm, ¹⁴²ᵐNd, ¹⁴⁴ⁿCs, ¹⁵²ⁿPm, ¹⁷⁴ᵐW, ¹⁷⁴ⁿW, ¹⁸¹ᵐPb, ¹⁹⁰ⁿTl, ¹⁹⁶ᵐPb, ¹⁹⁷ⁿBi.
   - The sampler originally treated these as real isomers. It now rejects them.
   - → [nuc-33-51](../dossiers/nuc-33-51.md)

5. **A = 4 hypernuclei: charge-symmetry breaking is large, at the 150–230 keV scale, and it flips sign with spin.** (I did not gather a sourced comparison with the strong-interaction CSB in ordinary mirror nuclei.)
   - STAR 2026: ΔB_Λ(0⁺) = +0.15 ± 0.05 ± 0.04 MeV and ΔB_Λ(1⁺) = −0.17 ± 0.05 ± 0.04 MeV ([arXiv:2606.06873](https://arxiv.org/abs/2606.06873)).
   - J-PARC E13 had found CSB large in 0⁺ and vanishing in 1⁺ ([PRL 115, 222501 (2015)](https://doi.org/10.1103/PhysRevLett.115.222501)).
   - The two results disagree on the 1⁺ state (STAR: −0.17 MeV; E13: about 0). Not reconciled here.
   - B_Λ(⁴ΛH): MAMI 2.12 ± 0.09 MeV vs STAR 2.24 ± 0.045 MeV, a 1.2σ difference.
   - → [exotic-lambda-nuc-1-2](../dossiers/exotic-lambda-nuc-1-2.md)

6. **⁴ΛH and ³ΛH live about 17 % shorter than a free Λ.**
   - STAR τ = 218 ± 14 ps and 221 ± 24 ps, vs τ_Λ = 261.7 ± 1.0 ps (PDG 2026).
   - For the very loosely bound hypertriton, ALICE and STAR historically disagreed (the "hypertriton lifetime puzzle", [arXiv:2006.16718](https://arxiv.org/abs/2006.16718)).
   - → [exotic-lambda-nuc-1-2](../dossiers/exotic-lambda-nuc-1-2.md)

7. **ΛΛ⁶He: the headline number moved by 0.34 MeV because the Ξ⁻ mass changed.**
   - ΔB_ΛΛ went from 1.01 MeV (2001) to 0.67 ± 0.17 MeV (2013, [PRC 88, 014003](https://doi.org/10.1103/PhysRevC.88.014003)).
   - A "measured" hypernuclear binding depends on an external particle-mass input, so cards need to record such dependencies.
   - → [exotic-lambda-lambda-nuc-2-2](../dossiers/exotic-lambda-lambda-nuc-2-2.md)

## Bookkeeping that doesn't add up

8. **⁹¹ᵐY branches:** ENSDF lists IT 100 % and β⁻ 1.5 % (sum 101.5 %). NUBASE2020 lists "IT ~100; B- ?". → [nuc-39-52-m1](../dossiers/nuc-39-52-m1.md)
9. **Discovery years disagree** between NUBASE2020 and the FRIB database:
   - ¹²¹ⁿSn: 1995 vs 1992
   - ⁴⁴ᵐS: 2005 vs 2010
   - ²⁸⁰Ds: 1999 vs 2021

   → [nuc-50-71-m2](../dossiers/nuc-50-71-m2.md), [nuc-16-28-m1](../dossiers/nuc-16-28-m1.md)
10. **Ground-state half-lives, NUBASE2020 vs older ENSDF:**
    - ⁴⁴S: 100(1) ms vs 117(6) ms (2.8σ)
    - ¹²⁷Ag: 89(2) ms vs 109(25) ms
    - ¹²⁷Xe: 36.342(3) d vs 36.346(3) d (0.9σ)

    These are mostly ENSDF lag, but cards that pull from the Live Chart API will silently show the older value.
11. **Phantom isomer:** NUBASE2020's ¹²⁷ᵐAg is entirely systematics (20# keV, 20# ms), so the only observed isomer has the "n" label. → [nuc-47-80-m2](../dossiers/nuc-47-80-m2.md)

## Historical (resolved) puzzles

12. **Kaonic helium 2p shift.**
    - Old experiments reportedly gave about −40 eV. That figure is from memory of the review literature and **not re-checked**.
    - KEK E570 and SIDDHARTA found 0 ± 6 ± 2 eV ([PLB 681, 310 (2009)](https://doi.org/10.1016/j.physletb.2009.10.052)).
    - → [exotic-kaonic-nuc-2-2](../dossiers/exotic-kaonic-nuc-2-2.md)
13. **²⁷³Hs was "discovered" in 1999 and retracted in 2002** (Ninov et al.) before its real 2010 discovery. → [nuc-108-165](../dossiers/nuc-108-165.md)

## Mine (sampler errors caught)

- The v1 hypernucleus hand list mixed id conventions and marked ²⁰⁹ΛPb "observed". Only ²⁰⁸ΛPb has been measured ([PRC 53, 1210 (1996)](https://doi.org/10.1103/PhysRevC.53.1210)). Ids and labels are fixed; weights are kept so seeds replay. → [exotic-lambda-nuc-82-126](../dossiers/exotic-lambda-nuc-82-126.md)
