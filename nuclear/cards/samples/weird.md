# Weird things found while sampling

Measured values that disagree with each other or with models, and bookkeeping that doesn't add up. Each entry links its dossier and sources, and ends with one line:

**likely cause:** `measurement`, `evaluation`, `model` or `unknown`, with the reasoning.

"Weird" means worth a second look; it does not mean wrong. See also [evaluation disagreements](../notes/evaluation-disagreements.md).

## Tensions between measurements or evaluations

1. **²⁸⁰Ds half-life: NUBASE2020 says 25(20) ms; the only firm event (2021) fissioned at 518 µs.**
   - NUBASE2020: T½ = 🍌 25(20) ms, SF, discovery year 1999.
   - Såmark-Roth et al. ([PRL 126, 032503 (2021)](https://doi.org/10.1103/PhysRevLett.126.032503)): one ²⁸⁴Cn → ²⁸⁰Ds decay followed by fission after 518 µs.
   - The FRIB database credits 2021 and calls the earlier RIKEN reports "tentative" or "uncertain".
   - Wikipedia gives 360 (+172 −16) µs, with a derivation I could not trace.
   - About a factor of 50 separates the evaluated value from the event, so the deck should not show the NUBASE2020 value alone.
   - → [nuc-110-170](../dossiers/nuc-110-170.md)

   **likely cause:** evaluation. NUBASE2020 predates the 2021 paper and seems to rest on the earlier tentative assignment; few-event statistics make every value soft.

2. **²³¹Pa cluster decay: two experiments differ by 2.2×, and the only ²³F event sits above every model.**
   - Price et al. ([PRC 46, 1939 (1992)](https://doi.org/10.1103/PhysRevC.46.1939)) measured B(²⁴Ne/α) = (13.4 ± 1.7) × 10⁻¹², 2.2 times the earlier Tretyakova et al. value (252 events).
   - Their single ²³F event gives B(Ne/F) = 1347 (+6440 −940), where models predict 3–400. The abstract mentions a "4σ deviation" (truncated in our copy).
   - NUBASE2020 adopts Price.
   - → [nuc-91-140](../dossiers/nuc-91-140.md)

   **likely cause:** measurement for the 2.2× (track-detector efficiency or charge-identification systematics in one of the two experiments), plus unknown for the one ²³F event, which rests on Poisson statistics of a single count.

3. **²⁷³Hs: three half-lives in three places.**
   - NUBASE2020: 1.06(50) s.
   - ENSDF (Live Chart, 2021): 0.51 (+0.30 −0.13) s, with α 100 % *and* SF 12.5 %.
   - Wikipedia, citing a 2025 TASCA talk: 0.68 (+0.30 −0.16) s.
   - → [nuc-108-165](../dossiers/nuc-108-165.md)

   **likely cause:** evaluation and measurement. Few-event statistics combined differently, and the dataset grows with each new chain. The 112.5 % branch sum is a separate export issue (see item 14).

4. **⁸⁴As: the half-life drifted and an isomer was retracted.**
   - 5.8(5) s (1968) → 4.2(5) s with Jπ (3⁻) (ENSDF) → 3.16(58) s with (2⁻) (NUBASE2020).
   - NUBASE2020 keeps ⁸⁴ᵐAs (650 ms) flagged `non-exist`. Sixteen NUBASE2020 rows carry that flag: ⁷⁶ᵐCu, ⁸⁴ᵐGa, ⁸⁴ᵐAs, ⁸⁵ⁿNb, ⁸⁶ⁿNb, ¹¹⁷ᵐLa, ¹³⁸ᵐPm, ¹⁴²ᵐNd, ¹⁴⁴ⁿCs, ¹⁵²ⁿPm, ¹⁷⁴ᵐW, ¹⁷⁴ⁿW, ¹⁸¹ᵐPb, ¹⁹⁰ⁿTl, ¹⁹⁶ᵐPb, ¹⁹⁷ⁿBi.
   - → [nuc-33-51](../dossiers/nuc-33-51.md)

   **likely cause:** measurement. Early fission-product chemistry mixed activities, including the phantom isomer, which lengthened the apparent half-life. Later isotope-separated measurements cleaned this up.

5. **A = 4 hypernuclei: charge-symmetry breaking is large (150–230 keV) and flips sign with spin; experiments disagree on the 1⁺ state.**
   - STAR 2026: ΔB_Λ(0⁺) = +0.15 ± 0.05 ± 0.04 MeV and ΔB_Λ(1⁺) = −0.17 ± 0.05 ± 0.04 MeV ([arXiv:2606.06873](https://arxiv.org/abs/2606.06873)).
   - J-PARC E13 found the 1⁺ CSB "vanishingly small" ([PRL 115, 222501 (2015)](https://doi.org/10.1103/PhysRevLett.115.222501)).
   - B_Λ(⁴ΛH): MAMI 2.12 ± 0.09 MeV vs STAR 2.24 ± 0.045 MeV.
   - → [exotic-lambda-nuc-1-2](../dossiers/exotic-lambda-nuc-1-2.md)

   **likely cause:** unknown. Partly measurement (different B_Λ inputs for ⁴ΛH: emulsion, MAMI, STAR). The sign flip itself is physics that theory has to explain.

6. **⁴ΛH and ³ΛH live about 17 % shorter than a free Λ.**
   - STAR: 218 ± 14 ps and 221 ± 24 ps, vs τ_Λ = 261.7 ± 1.0 ps (PDG 2026).
   - The hypertriton "lifetime puzzle": ALICE and STAR historically disagreed ([arXiv:2006.16718](https://arxiv.org/abs/2006.16718)).
   - → [exotic-lambda-nuc-1-2](../dossiers/exotic-lambda-nuc-1-2.md)

   **likely cause:** model. A shorter lifetime than the free Λ is expected from Pauli and binding effects plus non-mesonic channels, but calculations disagree on its size. The ALICE–STAR spread is a measurement issue.

7. **ΛΛ⁶He: the headline number moved by 0.34 MeV because the Ξ⁻ mass changed.**
   - ΔB_ΛΛ: 1.01 MeV (2001) → 0.67 ± 0.17 MeV (2013, [PRC 88, 014003](https://doi.org/10.1103/PhysRevC.88.014003)).
   - → [exotic-lambda-lambda-nuc-2-2](../dossiers/exotic-lambda-lambda-nuc-2-2.md)

   **likely cause:** evaluation. An external input (the PDG Ξ⁻ mass) was updated; the event itself didn't change.

8. **A claimed four-proton resonance about 137 MeV above threshold.**
   - Olimov et al. report pppp invariant-mass peaks at 3890 and 3920 MeV, each with >4σ significance and widths of about 1.2–1.3 MeV, in ¹²C¹²C collisions at 3.37 GeV/nucleon ([IJMPE 35, 2550054 (2026)](https://doi.org/10.1142/S0218301325500545)). That is a narrow state far above any nuclear binding scale.
   - → [nuc-4-0](../dossiers/nuc-4-0.md)

   **likely cause:** unknown, leaning measurement. A single experiment; the significance claimed in an invariant-mass spectrum depends on the background model; no theoretical expectation exists; not confirmed elsewhere.

9. **²⁰²Pb: the first ground-state half-life (1954, "∼3 × 10⁵ y") was about 6× the modern 🍌 52.5(2.8) ky.**
   - → [nuc-82-120](../dossiers/nuc-82-120.md)

   **likely cause:** measurement. Early specific-activity determinations of very long electron-capture half-lives depended on poorly known sample masses and X-ray efficiencies.

## Bookkeeping that doesn't add up

10. **⁹¹ᵐY branches:** ENSDF lists IT 100 % and β⁻ 1.5 % (sum 101.5 %). NUBASE2020 lists "IT ~100; B- ?". → [nuc-39-52-m1](../dossiers/nuc-39-52-m1.md)

    **likely cause:** evaluation. "IT 100" is probably a rounded "≈ 100" stored next to an upper-limit-like β⁻ value.

11. **Discovery years disagree** between NUBASE2020 and the FRIB database:
    - ¹²¹ⁿSn: 1995 vs 1992
    - ⁴⁴ᵐS: 2005 vs 2010
    - ²⁸⁰Ds: 1999 vs 2021

    → [nuc-50-71-m2](../dossiers/nuc-50-71-m2.md), [nuc-16-28-m1](../dossiers/nuc-16-28-m1.md), [nuc-110-170](../dossiers/nuc-110-170.md)

    **likely cause:** evaluation. Different criteria for what counts as discovery (first hint vs first firm assignment).

12. **Ground-state half-lives, NUBASE2020 vs older ENSDF:**
    - ⁴⁴S: 100(1) ms vs 117(6) ms (2.8σ)
    - ¹²⁷Ag: 89(2) ms vs 109(25) ms
    - ¹²⁷Xe: 36.342(3) d vs 36.346(3) d
    - ¹¹⁷Ag: 73.6(1.4) s vs 72.8 (+2.0 −0.7) s

    **likely cause:** evaluation (cut-off lag). Cards that pull from the Live Chart API will silently show the older value.

13. **Phantom isomer:** NUBASE2020's ¹²⁷ᵐAg is entirely systematics (20# keV, 20# ms), so the only observed isomer carries the "n" label (`-m2`). → [nuc-47-80-m2](../dossiers/nuc-47-80-m2.md)

    **likely cause:** evaluation. Evaluators insert expected-but-unseen states from systematics.

14. **Identical "SF 12.5 %" next to "α 100 %" on two superheavies.** The Live Chart API shows exactly α 100 % *and* SF 12.5 % for both ²⁷³Hs and ²⁸¹Cn (same evaluator, cut-off 2021-09-14). NUBASE2020 has "SF ?" for both. → [nuc-108-165](../dossiers/nuc-108-165.md), [nuc-112-169](../dossiers/nuc-112-169.md)

    **likely cause:** evaluation or export. The identical figure on two different nuclides suggests a template or field-mapping artefact in the ENSDF→API export rather than two measurements. Not verified against the ENSDF file itself.

15. **¹¹⁷Ba β⁺p:** NUBASE2020 has 13(3) %; the Live Chart API row shows 0 % for both β⁺p and β⁺α. → [nuc-56-61](../dossiers/nuc-56-61.md)

    **likely cause:** evaluation or export. A "?" or an unquantified branch is probably being written as 0.

16. **"Known" and "beyond" are relative to 2020.** NUBASE2020 contains 218 ground states with no discovery year, i.e. systematics placeholders ([existence](../notes/existence.md)). Examples drawn:
    - ²⁶³Bh is a gap inside the observed ²⁶⁰–²⁷⁴Bh range.
    - ⁷⁹–⁸¹Nb; the lightest observed Nb is ⁸²Nb.
    - ⁶⁰Sc has only a lifetime lower limit.
    - ¹²⁴Nd was then still undiscovered.

    Meanwhile ¹⁴⁹Lu (2022), ¹²⁴Nd (2025) and ²⁰⁰Re (2026) were discovered after the cut-off. → [nuc-107-156](../dossiers/nuc-107-156.md), [nuc-41-37](../dossiers/nuc-41-37.md), [nuc-60-64](../dossiers/nuc-60-64.md), [nuc-71-78](../dossiers/nuc-71-78.md), [nuc-75-125](../dossiers/nuc-75-125.md)

    **likely cause:** evaluation (cut-off and convention), not physics. The sampler's `nuclide_known`/`nuclide_beyond` split inherits this.

17. **Wikipedia's niobium lead says "⁸²Nb to ¹¹⁰Nb"; NUBASE2020 runs to ¹¹⁶Nb.** → [nuc-41-37](../dossiers/nuc-41-37.md)

    **likely cause:** evaluation (stale secondary source). Not resolved.

## Theory-only oddities worth measuring

18. **Xe-like ions with no 5p⁶.** NIST ASD's (theoretical, 🍊) ground configurations are:
    - Nd⁶⁺: 4f²5p⁴
    - Bi²⁹⁺: [Kr]4d¹⁰4f⁸
    - Dy¹⁰⁺ (Ba-like): 4f⁸

    Every one has outer shells emptied before 4f. → [ion-60-82-q6](../dossiers/ion-60-82-q6.md), [ion-83-126-q29](../dossiers/ion-83-126-q29.md), [ion-66-98-q10](../dossiers/ion-66-98-q10.md)

    **likely cause:** model. These are real orbital-ordering effects in principle, but the specific configurations are calculations nobody seems to have checked spectroscopically.

## Historical (resolved) puzzles

19. **Kaonic helium 2p shift.**
    - Old experiments reportedly gave about −40 eV. That figure is from memory of the review literature and **not re-checked**.
    - KEK E570 and SIDDHARTA found 0 ± 6 ± 2 eV ([PLB 681, 310 (2009)](https://doi.org/10.1016/j.physletb.2009.10.052)).
    - → [exotic-kaonic-nuc-2-2](../dossiers/exotic-kaonic-nuc-2-2.md)

    **likely cause:** measurement. Older liquid-target experiments suffered from Compton background and energy-calibration problems; this is the commonly given explanation, not verified here.

20. **Retracted discoveries.** The 1999 Berkeley chain (element 118 → ²⁸¹Cn → ²⁷³Hs) was retracted in 2002 before the real 2010 discoveries. Early ²²⁵Ac, ²⁴¹Np, ¹⁹⁸Pb and ²⁰²Pb half-life assignments were also wrong (FRIB abstracts). → [nuc-108-165](../dossiers/nuc-108-165.md), [nuc-112-169](../dossiers/nuc-112-169.md)

    **likely cause:** measurement for the early half-life misassignments (activities assigned before isotope separation). For the 1999 chain, our sources cite only the 2002 retraction, so the cause there is unknown from what we read.

## Added in round 3 (seeds 20261211–13)

21. **⁵³Ca: three half-lives that don't agree.**
    - 🍌 90(15) ms (Langevin 1983), 🍌 230(60) ms (Mantica et al. 2008, PRC 77, 014313), 🍌 461(90) ms (NUBASE2020).
    - The first and last differ by about 4σ.
    - Per the FRIB abstract, Mantica et al. fitted both earlier values, found the longer one "slightly better", and noted that "a second β-decaying state could have contributed".
    - → [nuc-20-33](../dossiers/nuc-20-33.md)

    **likely cause:** measurement. Decay-curve fits of a weakly produced, neutron-rich activity contaminated by parent and daughter activities, plus a possible second (isomeric) β-decaying state. The NUBASE source was not traced.

22. **²⁴⁰Pu SF branch: 5.796 vs 5.769.** NUBASE2020 gives 🍌 5.796(39) × 10⁻⁶ %. The Live Chart (ENSDF 2024) row gives 5.769(39) × 10⁻⁶ %, with the same uncertainty and the last two digits swapped. → [nuc-94-146](../dossiers/nuc-94-146.md)

    **likely cause:** evaluation (a transcription error in one of the two). Identical uncertainties with swapped digits strongly suggest a typo, not a re-evaluation. Not checked against the original measurements.

23. **More discovery-year disagreements** (extends item 11):
    - ¹²⁶Nd: NUBASE2020 says 2000; FRIB credits 2025, because the 2000 report was only a conference proceeding.
    - ¹⁹⁵Bi: NUBASE2020 says 1971; FRIB says 1970, "changed … to credit the original Russian publication".
    - ¹²⁶Nd is also in [post-2020-discoveries.csv](post-2020-discoveries.csv).

    → [nuc-60-66](../dossiers/nuc-60-66.md), [nuc-83-112](../dossiers/nuc-83-112.md)

    **likely cause:** evaluation (differing discovery criteria).

24. **A measured lifetime on an estimated energy.** ¹⁹⁰Pb (12⁺) has T½ 🍌 24.3(2.1) µs but E* 🥝 2665#(50#) keV (NUBASE2020). → [nuc-82-108-m2](../dossiers/nuc-82-108-m2.md)

    **likely cause:** measurement limit. The isomer's decay presumably goes through an unobserved low-energy transition, so its energy is bracketed rather than measured (our reading).

25. **Two measured half-lives, unknown ordering.** ¹¹⁷Cs has β⁺ activities of 🍌 8.4(6) s and 🍌 6.5(4) s. Which one is the ground state is uncertain (`*`), and both spins are systematics. → [nuc-55-62](../dossiers/nuc-55-62.md)

    **likely cause:** measurement (no spectroscopy linking the two states).

26. **Proton-unbound but lives 3 s.** ¹⁸¹Tl has S_p = 🍌 −163(14) keV (AME2020) yet T½ ≈ 3 s by β⁺ and α. It is listed here because it *looks* contradictory; it is not. The negative S_p is real, but a ~160 keV proton cannot tunnel through the Coulomb barrier at any observable rate. → [nuc-81-100](../dossiers/nuc-81-100.md)

    **likely cause:** none (physics). This is a reminder that "unbound" (S < 0) and "short-lived" are different card properties.

27. **Proton structure in muonic-hydrogen hyperfine theory.** A baryon-chiral-perturbation-theory calculation of the polarizability correction is "in significant disagreement with the current data-driven evaluations" ([Hagelstein et al., EPJC 83, 762 (2023)](https://doi.org/10.1140/epjc/s10052-023-11866-4)). That matters for the planned 1 ppm measurement. → [exotic-muonic-nuc-1-0](../dossiers/exotic-muonic-nuc-1-0.md)

    **likely cause:** model (truncation of the chiral expansion versus assumptions in the dispersive evaluation).

28. **"Observed chart" edges hide behind systematics rows** (extends item 16). The lightest *observed* Co is ⁵⁰Co (1987); ⁴⁷–⁴⁹Co are placeholders, and ⁴⁹Co has a T½ < 35 ns limit. The heaviest observed Al is ⁴³Al, with only a >170 ns limit and a systematic mass. → [nuc-27-19](../dossiers/nuc-27-19.md), [nuc-13-38](../dossiers/nuc-13-38.md)

    **likely cause:** evaluation (placeholder rows), as in item 16.

## Added in round 4 (seeds 20261214–16, hole-boosted)

29. **¹⁰He lifetime: the evaluations differ by a factor of about 6.**
    - NUBASE2020: T½ = 🍌 260(40) ys.
    - ENSDF (2004 cut-off): width Γ = 🍌 0.3(2) MeV. The Live Chart converts this to 1.5 × 10⁻²¹ s.
    - Using NUBASE's own T½ ≈ 4.562 × 10⁻²² s / Γ[MeV], 260 ys ↔ Γ ≈ 1.75 MeV.
    - → [nuc-2-8](../dossiers/nuc-2-8.md)

    **likely cause:** evaluation (ENSDF's A = 10 cut-off is 2004; later measurements are newer) plus measurement (unbound-resonance widths depend on the production reaction and final-state interactions).

30. **A limit turned into a value.** ²²C β⁻2n is "< 37 %" in NUBASE2020, but the Live Chart API row shows β⁻2n = 37 %. → [nuc-6-16](../dossiers/nuc-6-16.md)

    **likely cause:** evaluation or export (the limit operator dropped in the API).

31. **²⁹F branches:** NUBASE2020 has β⁻n 🍌 60(40) %. The Live Chart API row lists "β⁻n 100 (80) %" *and* "β⁻ 100 %". → [nuc-9-20](../dossiers/nuc-9-20.md)

    **likely cause:** evaluation or export.

32. **Third superheavy with impossible branches.** ²⁶⁷Rf in ENSDF (2021) has SF 100 % *and* α 33.3 %, a sum of 133 %. NUBASE2020 has SF = 100 %. It is the same evaluator and cut-off as ²⁷³Hs and ²⁸¹Cn (item 14). → [nuc-104-163](../dossiers/nuc-104-163.md)

    **likely cause:** evaluation or export. Three cases from one 2021 evaluation strongly suggest a systematic field-mapping issue. Worth reporting to the data provider after checking the ENSDF file itself.

33. **²²⁸ᵐFr: a 1 MeV isomer that outlives its ground state, on thin evidence.**
    - E* = 🍌 1004(30) keV, T½ = 🍌 180(110) s (ground state 38 s); no spin; decay "IT ?, β⁻ ?"; discovery year 2008 (NUBASE2020).
    - The FRIB isomer database has no abstract for it.
    - → [nuc-87-141-m1](../dossiers/nuc-87-141-m1.md)

    **likely cause:** unknown, leaning measurement. A single report with a ±60 % half-life and unidentified decay.

34. **¹²⁷Cd: a β-decaying isomer found only in 2019.**
    - The 11/2⁻ state at 🍌 285(8) keV (360 ms) was established by a mass measurement (origin code MD) in 2019, decades after the 1986 discovery.
    - Ground-state half-lives: 🍌 480(100) ms (NUBASE2020), 🍌 0.37(7) s (ENSDF 2009), 0.43(3) s (1986).
    - → [nuc-48-79](../dossiers/nuc-48-79.md)

    **likely cause:** measurement. Two β-decaying states with similar half-lives were unresolved in early work, so older half-lives mix them.

35. **The chart keeps moving under the sampler** (extends items 16 and 28). ¹⁸¹Er was drawn as "beyond NUBASE2020" but was discovered in 2026 (RIKEN). It is now in [post-2020-discoveries.csv](post-2020-discoveries.csv). → [nuc-68-113](../dossiers/nuc-68-113.md)

    **likely cause:** evaluation cut-off.

## Mine (sampler and dossier errors caught)

- **Hypernucleus ids and status.** The v1 hand list mixed id conventions and marked ²⁰⁹ΛPb "observed"; only ²⁰⁸ΛPb has been measured ([PRC 53, 1210 (1996)](https://doi.org/10.1103/PhysRevC.53.1210)). Fixed, with weights kept. → [exotic-lambda-nuc-82-126](../dossiers/exotic-lambda-nuc-82-126.md)
- **Four-proton emission.** The first version of [nuc-10-4](../dossiers/nuc-10-4.md) said 4p emission had never been observed. ¹⁸Mg → ¹⁴O + 4p was observed in 2021 ([PRL 127, 262502](https://doi.org/10.1103/PhysRevLett.127.262502)). Corrected.
- **A typo caught before commit.** While drafting [nuc-12-20](../dossiers/nuc-12-20.md) I typed a ³²Si half-life from memory (153 y). NUBASE2020 gives 157(7) y. Corrected; it is the reason every number is now copied from a fetched source.
- **Arithmetic slips caught before commit (round 3).**
  - The muonic-hydrogen draft said "about a third remain after 1 µs". With τ = 2.197 µs it is 63 %.
  - The ²⁰³Pb draft said 9 % remains after a week; it is 11 %.
  - The ²⁴⁰Pu draft said about 10⁶ spontaneous fissions per second per kg; it is about 5 × 10⁵.

  All three were recomputed from fetched values.
- **Round 4.**
  - I typed the ⁸He half-life from memory as 119.1(1.2) ms; NUBASE2020 says 119.5(1.5) ms. Caught before writing.
  - The sampler hand list's "observed 2011 (18 events)" note for anti-⁴He is unverified; the dossier does not use it.
  - The ¹⁴²Sm draft verdict contained a self-correction ("→ wait"); now cleaned.
