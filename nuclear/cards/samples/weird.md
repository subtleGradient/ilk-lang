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

   **Verdict:** [weird/ds280-half-life.md](../weird/ds280-half-life.md): NUBASE's 25(20) ms is the symmetrized form of one tentative RIKEN event; the 2021 518 µs event is statistically compatible.

   **likely cause:** evaluation. NUBASE2020 predates the 2021 paper and seems to rest on the earlier tentative assignment; few-event statistics make every value soft.

2. **²³¹Pa cluster decay: two experiments differ by 2.2×, and the single ²³F event means F emission is *weaker* than every model predicts.** (Wording corrected 2026-12-07 after the [anomaly investigation](../weird/pa231-cluster-branch.md).)
   - Price et al. ([PRC 46, 1939 (1992)](https://doi.org/10.1103/PhysRevC.46.1939)) measured B(²⁴Ne/α) = (13.4 ± 1.7) × 10⁻¹², 2.2 times the earlier Tretyakova et al. value (252 events).
   - Their single ²³F event gives B(Ne/F) = 1347 (+6440 −940), the ratio of Ne to F emission. Models predict 3–400, i.e. relatively *more* F, so ²³F is seen *less* often than predicted.
   - The "4σ" in the abstract is the event's **charge identification** (its separation from Ne at σ_Z = 0.23), not a deviation from models.
   - The NUBASE/ENSDF ²³F branch is this one event re-expressed via the Ne branch; it is not an independent measurement.
   - NUBASE2020 adopts Price.
   - → [nuc-91-140](../dossiers/nuc-91-140.md)

   **likely cause:** measurement for the 2.2×, cause unresolved (the Tretyakova paper was not reachable). The ²³F case is a single count read with Poisson limits. **Verdict:** [weird/pa231-cluster-branch.md](../weird/pa231-cluster-branch.md).

3. **²⁷³Hs: three half-lives in three places.**
   - NUBASE2020: 1.06(50) s.
   - ENSDF (Live Chart, 2021): 0.51 (+0.30 −0.13) s, with α 100 % *and* SF 12.5 %.
   - Wikipedia, citing a 2025 TASCA talk: 0.68 (+0.30 −0.16) s.
   - → [nuc-108-165](../dossiers/nuc-108-165.md)

   **Verdict:** [weird/livechart-dropped-branch-operators.md](../weird/livechart-dropped-branch-operators.md): NUBASE symmetrizes 760 (+710 −240) ms to 1060(500) ms; ENSDF uses 7 events. The "SF 12.5 %" is ENSDF's `%SF LE 12.5` limit shown as a value by the API.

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

    **Verdict:** [weird/livechart-dropped-branch-operators.md](../weird/livechart-dropped-branch-operators.md): **API export**. ENSDF says `%SF LE 12.5`, and the Live Chart has no operator field for branches.

    **likely cause:** evaluation or export. The identical figure on two different nuclides suggests a template or field-mapping artefact in the ENSDF→API export rather than two measurements. Not verified against the ENSDF file itself.

15. **¹¹⁷Ba β⁺p:** NUBASE2020 has 13(3) %; the Live Chart API row shows 0 % for both β⁺p and β⁺α. → [nuc-56-61](../dossiers/nuc-56-61.md)

    **Verdict:** [weird/livechart-dropped-branch-operators.md](../weird/livechart-dropped-branch-operators.md): ENSDF says `%B+P>0`, and the API prints 0. **API export.**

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
    - Mantica et al. refitted the 1983 data with fixed half-lives of 90 and 230 ms. The **90 ms fit scored higher** (R² 0.952 vs 0.924), and they called the difference not significant. They also noted that a second β-decaying state could contribute. (Corrected 2026-12-07: the earlier wording said the longer value fit better, which reverses the paper; see the [anomaly investigation](../weird/ca53-half-life.md).)
    - Both evaluations adopt the γ-gated 🍌 461(90) ms of Crawford et al., PRC 82, 014311 (2010).
    - → [nuc-20-33](../dossiers/nuc-20-33.md)

    **likely cause:** measurement. Three real experiments; the γ-gated 2010 value removes daughter and background contamination, and a second β-decaying state remains possible. **Verdict:** [weird/ca53-half-life.md](../weird/ca53-half-life.md).

22. **²⁴⁰Pu SF branch: 5.796 vs 5.769.** NUBASE2020 gives 🍌 5.796(39) × 10⁻⁶ %. The Live Chart row, from the 2025 ENSDF evaluation (NDS 206, 359; 2024 cut-off), gives 5.769(39) × 10⁻⁶ %, with the same uncertainty and the last two digits swapped. → [nuc-94-146](../dossiers/nuc-94-146.md)

    **likely cause:** evaluation (a transcription error in one of the two). Both cite Bélier et al., PRC 98, 034612 (2018) with the same ±39; which one is right is unresolved. **Verdict:** [weird/pu240-sf-branch.md](../weird/pu240-sf-branch.md).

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

    **Verdict:** [weird/he10-half-life.md](../weird/he10-half-life.md): ENSDF 2004 uses the 1994 width; NUBASE2020 averages two 2010 widths of 1.76(27) MeV, giving 260(40) ys. Prefer NUBASE.

    **likely cause:** evaluation (ENSDF's A = 10 cut-off is 2004; later measurements are newer) plus measurement (unbound-resonance widths depend on the production reaction and final-state interactions).

30. **A limit turned into a value.** ²²C β⁻2n is "< 37 %" in NUBASE2020, but the Live Chart API row shows β⁻2n = 37 %. → [nuc-6-16](../dossiers/nuc-6-16.md)

    **likely cause:** export (the limit operator dropped in the API). **Verdict:** [weird/livechart-dropped-branch-operators.md](../weird/livechart-dropped-branch-operators.md): ENSDF says `%B-2N LT 37`.

31. **²⁹F branches** (*not* an export bug, per the [anomaly investigation](../weird/livechart-dropped-branch-operators.md): ENSDF itself has `%B-=100$%B-N=100 80`, from 1999): NUBASE2020 has β⁻n 🍌 60(40) %. The Live Chart API row lists "β⁻n 100 (80) %" *and* "β⁻ 100 %". → [nuc-9-20](../dossiers/nuc-9-20.md)

    **likely cause:** evaluation (ENSDF and NUBASE adopt different values; nothing was lost in export).

32. **Third superheavy with impossible branches.** ²⁶⁷Rf in ENSDF (2021) has SF 100 % *and* α 33.3 %, a sum of 133 %. NUBASE2020 has SF = 100 %. It is the same evaluator and cut-off as ²⁷³Hs and ²⁸¹Cn (item 14). → [nuc-104-163](../dossiers/nuc-104-163.md)

    **Verdict:** [weird/livechart-dropped-branch-operators.md](../weird/livechart-dropped-branch-operators.md): ENSDF has `%A LE 33.3`. **API export.**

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

## Added in round 5 (seeds 20261217–20, hole-boosted with `--focus`)

36. **The theory side's hydrogenic-1s machine drifts from NIST as Z grows.**

    | Ion | Offset from NIST |
    |---|---|
    | H-like Be (Z = 4) | +26 ppm |
    | H-like F (Z = 9) | +93 ppm |
    | H-like Gd (Z = 64) | +1471 ppm (+87 eV) |

    - The machine is 🍏 from `data/derived/hydrogenic-1s.json`; NIST ASD is 🍊 bound-state-QED calculations.
    - → [ion-4-5-q3](../dossiers/ion-4-5-q3.md), [ion-9-10-q9](../dossiers/ion-9-10-q9.md), [ion-64-94-q62](../dossiers/ion-64-94-q62.md)

    **likely cause:** model. The machine's Dirac point-nucleus formula omits QED (self-energy, vacuum polarisation) and finite nuclear size, which grow steeply with Z. Expected, and not a sign of anything new. Both sides are calculations, so no experiment is involved.

37. **Ordinary ions with unmeasured ionization energies.**
    - Re⁺ (Re II): 🍋 [16.6 ± 0.5] eV.
    - Tc⁺ (Tc II): 🍋 [15.26] eV, with no uncertainty at all.
    - These are the *second* ionization energies of two elements, still semi-empirical in NIST ASD.
    - → [ion-75-112-q1](../dossiers/ion-75-112-q1.md), [ion-43-54-q1](../dossiers/ion-43-54-q1.md)

    **likely cause:** measurement gap. Complex open-d-shell spectra lack a firmly identified Rydberg series. Tc has no stable isotope.

38. **Am⁴⁰⁺ joins the 4f-before-5s/5p club** (extends item 18). Cs-like Am XLI has NIST theoretical ground configuration [Kr]4d¹⁰4f⁹, with Am XL 4f¹⁰ and Am XLII 4f⁸. → [ion-95-148-q40](../dossiers/ion-95-148-q40.md)

    **likely cause:** model (🍊 only; no spectroscopy).

39. **¹⁸⁷Re half-life uncertainty field (checked in round 6).** NUBASE2020 prints 41.6 Gy with "0.02" in the uncertainty column. Read literally, that is 0.05 % precision. → [ion-75-112-q1](../dossiers/ion-75-112-q1.md)
    - **Not a parsing quirk.** The raw `nubase_4.mas20.txt` line has `41.6   Gy 0.02` in the T and dT columns (cols 70–88). The NUBASE2020 paper table (AMDC PDF, table line `Re −41216.5 0.7 … 41.6 Gy 0.02 5/2+ … 01Be81 T 1931`) prints the same.
    - **The paper's own remark:** "recommended in 01Be81, based on 96Sm.A data, in agreement with 01Ga01=41.2(1.1) (direct measurement); other: 96Bo37=32.9(2.0) y for q=75+ (bare ion)".
    - **Mismatch with its sources:** the cited direct measurement has a ±1.1 Gy uncertainty, 55 times larger. Uncertainty digits elsewhere in NUBASE match the value's last digit (⁸⁷Rb `49.7 Gy 0.3`), but here the uncertainty has a finer last digit than the value.
    - **The other evaluation disagrees:** ENSDF (cut-off Nov 2008, via Live Chart) gives 🍌 4.33(7) × 10¹⁰ y = 43.3(7) Gy. That differs from NUBASE's 41.6 by 1.7 Gy, 2.4σ on the ENSDF uncertainty (our arithmetic).

    **likely cause:** evaluation. Both are as printed, but the "0.02" uncertainty is not supported by any input the remark cites. A typo for 0.2 is plausible but unverified. 01Be81 (Begemann et al. 2001) was not fetched.

## Added in round 6 (seeds 20261221–28: anions, exotics, halo/shape lists)

40. **²²Al was "unbound" in AME2020 and is bound in reality.**
    - AME2020 systematics: ME 🥝 18200#(400#) keV, so S_p = −7(400) keV (our arithmetic; Live Chart −9(401)).
    - The first Penning-trap mass (LEBIT at FRIB, 2024): ME 🍌 18092.5(3) keV, so S_p = 100.4(8) keV. That is the smallest proton separation energy in the sd shell, and a proton-halo candidate.
    - → [nuc-13-9](../dossiers/nuc-13-9.md)

    **likely cause:** evaluation. The systematic value was within its own 400 keV error; it just fell on the wrong side of zero. Now resolved by measurement.

41. **¹⁷Ne β⁺α branch: 3.51(1) % (NUBASE2020) vs 2.77(19) % (ENSDF).** That is a 3.9σ difference on the ENSDF uncertainty. NUBASE prints "3.51 1" in both the raw file and the paper table, citing 02Mo19. A ±0.01 % absolute uncertainty on a 3.5 % branch is suspiciously tight. → [nuc-10-7](../dossiers/nuc-10-7.md)

    **likely cause:** evaluation (different input selection, or a dropped digit). Not checked against 02Mo19.

42. **Stripping an atom slows its isomer.**
    - ¹⁹²Osᵐ (10⁻, 2015 keV) has T½ 5.94(9) s neutral, but 10.5 (+1.0 −0.9) s as a hydrogen-like ion (GSI ESR, 15Ak02, quoted in the NUBASE2020 remarks). Internal-conversion channels vanish without electrons. It is the mirror image of ¹⁸⁷Re, whose decay speeds up when bare.
    - Separately, NUBASE2020 gives discovery year 1965 for this isomer, but FRIB credits Pakkanen & Heikkinen 1973.
    - → [nuc-76-116-m1](../dossiers/nuc-76-116-m1.md), [ion-75-112-q1](../dossiers/ion-75-112-q1.md)

    **likely cause:** physics (half-life; expected); evaluation (year).

43. **⁴⁴Cl half-life inputs disagree.** The inputs are 650(50) ms and 434(60) ms. NUBASE averages them to 562(106) ms with Birge ratio 2.77. → [nuc-17-27](../dossiers/nuc-17-27.md)

    **likely cause:** measurement.

44. **The hypertriton puzzle.**

    | Quantity | Value | Source |
    |---|---|---|
    | B_Λ | 0.13(5) MeV | emulsion "standard" |
    | B_Λ | 0.41(12)(11) MeV | STAR 2020 |
    | B_Λ | 0.102(63)(67) MeV | ALICE 2023 |
    | τ | 221(15)(19) ps | STAR 2022 |
    | τ | 253(11)(6) ps | ALICE 2023 |
    | τ (free Λ) | 262 ps | PDG |

    → [exotic-lambda-nuc-1-1](../dossiers/exotic-lambda-nuc-1-1.md)

    **likely cause:** measurement (low statistics; the newest values move toward the weak-binding picture).

45. **Claimed light hypernuclei that do not hold up.**
    - ⁶ΛH: FINUDA 2012 B_Λ 4.0(1.1) MeV, with an internal 0.98(74) MeV production/decay mismatch. J-PARC E10 2014 saw no peak (< 1.2 nb/sr).
    - nnΛ: HypHI 2013 reported 5σ-level signals. Standard interactions do not bind it, and JLab 2022 saw only possible enhancements.
    - → [exotic-lambda-nuc-1-4](../dossiers/exotic-lambda-nuc-1-4.md), [exotic-lambda-nuc-0-2](../dossiers/exotic-lambda-nuc-0-2.md)

    **likely cause:** measurement (or unknown physics if nnΛ were real).

46. **Implausible ⁹⁸Sr moment columns in `data/ensdf/levels.csv`.** The 4⁺₁ row has magnetic_moment = −1.9(2) and quadrupole = −2.1(2); the 6⁺₁ row has −1.2(3) and −1.3(2). These look like two quadrupole-moment solutions in the μ and Q columns. → [nuc-38-60](../dossiers/nuc-38-60.md)

    **likely cause:** evaluation export (field mapping in the ENSDF→Live Chart layer). Not checked against the ENSDF dataset; values not used.

47. **²⁶³Hsᵐ is listed with an energy but was never "discovered".** NUBASE2020 gives E* 330(110) keV with origin "AD" (α-energy difference), but only an estimated T½ (1# ms), no discovery year, and no FRIB isomer record. The ground state itself rests on 6 events. → [nuc-108-155-m1](../dossiers/nuc-108-155-m1.md)

    **likely cause:** evaluation (tentative assignment carried as an entry).

48. **Drip-line nuclei that theory said could not exist.**
    - ¹¹Li: "Garvey and Kelson predicted ¹¹Li to be unbound by 2.5 MeV" (1966).
    - ¹⁴Be: "surprising because it was thought to be unstable on the basis of both theoretical predictions and previous experiments" (1973).
    - Both are now archetypal halos.
    - → [nuc-3-8](../dossiers/nuc-3-8.md), [nuc-4-10](../dossiers/nuc-4-10.md)

    **likely cause:** model (mass systematics have no halo/continuum physics).

49. **¹⁶O's four-α condensate candidate sits lower than the cluster model puts it.**
    - Funaki et al.'s 4α OCM: 0⁺₆ "about 2 MeV above the 4α breakup threshold".
    - ENSDF: 15097(5) keV, 660 keV above S₄α.
    - The counting also differs: the model's 0⁺₆ is the ENSDF ordering column's 5th 0⁺.
    - This is the alpha-gas machine's preregistered n = 4 comparator. No machine number was computed or used here.
    - **Update (round 11):** alpha-gas is now committed (995113f). The preregistered rule gives +1.36 ± 0.56 MeV above threshold (Γ ≈ 0.8 MeV, K-unconverged); post-hoc D1 gives +0.25 ± 0.36 MeV. Both are "consistent" with the measured +0.66 MeV under the prereg tolerance, and neither is a hit.
    - → [nuc-8-8-L35](../dossiers/nuc-8-8-L35.md)

    **likely cause:** model.

50. **X17 in ⁸Be.**
    - ATOMKI 2016: >5σ e⁺e⁻ angular excess, a "16.70±0.35±0.5 MeV" boson.
    - MEG II 2025: "no significant signal", R₁₈.₁ < 1.2 × 10⁻⁵ (90 % CL).
    - → [nuc-4-4](../dossiers/nuc-4-4.md)

    **likely cause:** unknown (measurement/nuclear-physics background is the conventional reading).

## Added in round 7 (seeds 20261229–33: draining the hand lists)

51. **The post-2020 blind-test list held only about a third of the post-2020 discoveries.**
    - **The scan:** this round I scanned FRIB Discovery-of-Nuclides abstracts for every NUBASE2020 entry without a discovery year, plus 6 nuclides past each isotopic edge (1451 candidates). 140 have a first-cited NSR key dated 2021 or later.
    - **What was missing:** the list had 43 of them. The 97 missing include whole papers: 2024Sh17 (15 n-rich Cu–Kr), 2026Sh11, 2026Su01, 2026Su06, 2026Su24, 2025Ta21, 2024Ta07, 2023Ha31, the 2026Fu06 proton-rich five (¹⁵⁴Ta, ¹⁵³,¹⁵²Hf, ¹²⁰Pr, ¹¹⁸Ce), and Dubna superheavies (2022Og07/08, 2023Og03, 2024Og02, 2025Og03).
    - **Done:** all were added (142 rows), with a new `observation` column.
    - **Scorer consequence:** 11 rows are unbound resonances seen in invariant-mass or decay-energy spectra (⁹N, ¹³F, ¹⁸Mg, ²⁰,²¹Al, ²⁷,²⁸O, ³⁰F, ³⁴K, ³⁷,³⁸Sc). `data/post2020/scripts/score.py` assumes every listed discovery was identified in flight, i.e. bound. On a scratch copy it then scores ²⁷O, ²⁸O and ³⁰F as models wrongly predicting "unbound". The scorer should filter on `observation` before it is rerun.
    - **Limits:** the scan used only the first parenthesised NSR key in each abstract, and only the 1451 candidates. Discoveries elsewhere, and isomers, were not scanned.

    **likely cause:** mine (an incomplete curation in an earlier round); see "Mine".

52. **NUBASE2020 and FRIB disagree on discovery years.**

    | Nuclide | NUBASE2020 | FRIB |
    |---|---|---|
    | ²³⁵ᵐU | 1966 | 1957, Asaro & Perlman |
    | ²²⁹ᵐTh | 1994 | 1990, Reich & Helmer |
    | ¹⁸⁰ᵐTa | 1940 | 1955, White et al. |
    | ¹⁹²ᵐOs | 1965 | 1973 (item 42) |
    | ¹⁵³Hf | 2000 | 2026 (2026Fu06; the 2000 report was conference proceedings, 2000So11) |

    - **The reverse case:** the scan in item 51 also found 38 nuclides that NUBASE2020 lists with *no* discovery year but FRIB credits before 2021, e.g. ²⁶⁶,²⁶⁸,²⁷⁰Rf (2011Og07), ²⁰⁹Th (1996Ik01), ¹⁶⁴,¹⁶⁵Ir. Not investigated, and the first-key heuristic may pick non-observation papers.
    - → [nuc-92-143-m1](../dossiers/nuc-92-143-m1.md), [nuc-90-139-m1](../dossiers/nuc-90-139-m1.md), [nuc-73-107-m1](../dossiers/nuc-73-107-m1.md)

    **likely cause:** evaluation (different credit criteria, e.g. proceedings vs refereed papers, first sighting vs firm assignment).

53. **²²⁹ᵐTh energy:** NUBASE2020 has 8.15(10) eV; the 2024 laser resonance gives 2020.409(7) THz = 8.3557 eV. That is 2.1σ apart on NUBASE's error. → [nuc-90-139-m1](../dossiers/nuc-90-139-m1.md)

    - **NUBASE's inputs:** its remark says 8.15(10) eV is "rounded from 8.15(0.10) eV, average 20Si22 = 8.10(0.17) eV, 20Ge.A = 8.09(+0.14−0.19) eV, 19Se13 = 8.28(0.03,stat)(0.16,syst) eV".
    - **All low:** every input sits below the laser value (by 0.08 to 0.27 eV).

    **likely cause:** measurement (pre-2024 indirect determinations); now resolved by direct laser excitation.

54. **¹⁸⁰ᵐTa limit superseded.** NUBASE2020 gives > 45 Py. The Majorana Demonstrator (2023) excludes T½ < 2.9 × 10¹⁷ y in all channels, with limits up to 1.5 × 10¹⁹ y. → [nuc-73-107-m1](../dossiers/nuc-73-107-m1.md)

    **likely cause:** evaluation cut-off (newer data).

55. **¹¹Be β-delayed protons.** The 2019 TRIUMF TPC result is "orders of magnitude larger than any previous theoretical model predicted". It was discussed as a neutron dark-decay channel; follow-ups were not retrieved. → [nuc-4-7](../dossiers/nuc-4-7.md)

    **likely cause:** unknown (model, if the narrow ¹¹B resonance explanation holds).

56. **The ¹⁷⁸ᵐ²Hf "triggered decay".** In 1999, about 4 % intensity increases were reported under dental X-rays; independent repeats did not confirm this, per standard accounts (null papers not retrieved). → [nuc-72-106-m2](../dossiers/nuc-72-106-m2.md)

    **likely cause:** measurement.

57. **A ³¹Ne decay mode that NUBASE does not list.** Live Chart lists "B-4N" for ³¹Ne; NUBASE2020 has only β⁻n ? and β⁻2n ?. → [nuc-10-21](../dossiers/nuc-10-21.md)

    **likely cause:** evaluation export.

## Added in round 8 (seeds 20261234–35: default weights, no boost, no focus)

58. **Discovery-year disagreements are routine for isomers** (extends item 52).

    | Isomer | FRIB | NUBASE2020 |
    |---|---|---|
    | ¹⁷⁶ᵐYb | 1962 | 1967 |
    | ⁹¹ᵐTc | 1976 | 1975 |
    | ¹²⁵ⁿCd | 2012 | 2011 |

    - **Ground states too:** ¹¹⁵Te is 1960 in FRIB and 1961 in NUBASE2020.
    - Of the 7 isomer cards drawn this round, 3 disagree on the year. Some ±1 differences are probably online-publication vs issue year; the 1962/1967 case is not.
    - → [nuc-70-106-m1](../dossiers/nuc-70-106-m1.md), [nuc-43-48-m1](../dossiers/nuc-43-48-m1.md), [nuc-48-77-m2](../dossiers/nuc-48-77-m2.md)

    **likely cause:** evaluation (credit criteria; publication-date conventions).

59. **¹⁸³ᵐHg half-life: an estimate in NUBASE2020, measured since.** NUBASE2020 gives "> 5# µs" for the 13/2⁺ isomer; its decay was first observed in 2022, at 290(30) µs (PLB 833, 137345). → [nuc-80-103](../dossiers/nuc-80-103.md)

    **likely cause:** evaluation cut-off (newer data).

60. **¹⁴⁵Dy half-life:** 9.5(1.0) s (NUBASE2020) vs 6(2) s (ENSDF), 1.6σ apart. → [nuc-66-79](../dossiers/nuc-66-79.md)

    **likely cause:** evaluation (input selection).

61. **The hydrogenic-1s drift continues to Z = 91** (extends item 36). For H-like Pa, the machine gives 🍏 128935 eV against NIST's 🍊 128507(3) eV: +428 eV (+3330 ppm). The offset grows steeply with Z: Be +26, F +93, Gd +1471, Pa +3330 ppm. → [ion-91-140-q91](../dossiers/ion-91-140-q91.md)

    **likely cause:** model (no QED, no finite nuclear size).

62. **Repeat rate under default weights.** With no hole boost, 12 of the 42 draws (29 %) were cards that already had dossiers. All 12 were hand-list or other high-weight cards (Ps⁻, muonium, the hypertriton, ¹¹Li, ¹¹Be, ³¹Ne, ²⁹F, the Hoyle state, …). The expensive stratum's hand-listed subclasses are small populations with large weights. So a "representative" deck keeps re-drawing them, and the long tail of ordinary nuclides grows only through the existence stratum. → [README](README.md#batches)

    **likely cause:** sampler design (by construction, not an error).

## Added in round 9 (seed 20261236: `--no-repeat`, otherwise default weights)

63. **¹⁸⁴Os: NUBASE and ENSDF disagree on its half-life by a factor of 5, and on the decay mode.**
    - **NUBASE2020:** 11.2(2.3) Ty for α decay (remark: "α decay half-life from 14Pe22; other 2β⁺ 13Be07 > 25 Py").
    - **ENSDF via Live Chart:** 5.6 × 10¹³ y with decay_1 = 2B+.
    - So the half-life differs by 5×, and the number is attached to a mode NUBASE gives only a lower limit for.
    - → [nuc-76-108](../dossiers/nuc-76-108.md)

    **likely cause:** evaluation (ENSDF A = 184 data set predates the 2014 α measurement; mode label possibly mis-mapped in export). Not checked against the ENSDF data set itself.

64. **One more discovery-year disagreement** (extends items 52 and 58). FRIB dates ¹⁶⁹ᵐTm (316 keV, 660 ns) to 1948 (DeBenedetti & McGowan); NUBASE2020 says 1950. → [nuc-69-100-m1](../dossiers/nuc-69-100-m1.md)

    **likely cause:** evaluation.

65. **²⁶⁴Rf is a gap inside the known rutherfordium chain.** ²⁶³Rf (2003) and ²⁶⁵Rf (2010) are known, and ²⁶⁶,²⁶⁸,²⁷⁰Rf have been seen in decay chains. ²⁶⁴Rf has not been observed, although NUBASE estimates T½ ≈ 1 h. Its α-decay feeder ²⁶⁸Sg (found 2023) fissions instead (T_SF = 13 (+17 −4) s). → [nuc-104-160](../dossiers/nuc-104-160.md)

    **likely cause:** physics plus reaction kinematics (no feasible production path yet).

66. **A misprint in FRIB's own abstract.** The FRIB abstract for ²⁵⁷Sg has the title line "258 Sg", while its text says ²⁵⁷Sg. My round-7 bulk import copied the title, so the blind-test row read 258Sg until the blind-test worker caught it this round.

    **likely cause:** source typo (FRIB abstract), propagated by my parser.

## Added in round 10 (seed 20261237, `--no-repeat`)

67. **The Yb⁺ ²F₇/₂ clock-state lifetime doubled by erratum.**
    - **2021 (Lange et al., PRL 127, 213001; arXiv:2107.11229v1):** 4.98(25) × 10⁷ s = 1.58(8) y.
    - **2026 (erratum, PRL 136, 249901; arXiv v2, 2026-05-14):** 9.96(50) × 10⁷ s = 3.16(16) y.
    - The factor is exactly 2 and the relative uncertainty is unchanged, which suggests a factor-of-2 error in the analysis (e.g. a Rabi-frequency or polarisation convention). The cause was not traced.
    - → [atom-70-101-2f7](../dossiers/atom-70-101-2f7.md)

    **likely cause:** measurement analysis (corrected by the authors).

68. **¹³⁴Xe ground state: the Live Chart prints a lower limit as a half-life.** It shows "5.8E+22 Y, 2B-" with no "≥". NUBASE2020 has only "> 11 Py (2β⁻ ?)" plus 0νββ limits. 2νββ of ¹³⁴Xe has not been observed (per NUBASE's "?"). → [nuc-54-80-m2](../dossiers/nuc-54-80-m2.md)

    **likely cause:** evaluation export (the operator-drop issue in the [weird verdicts](../weird/README.md)).

69. **⁸²Zn half-life inputs disagree.** NUBASE adopts 177.9(2.5) ms and sets aside 228(10) ms (12Ma37) and 155(26) ms (16Al10) as "outweighed". The 2012 value is 4.9σ high. ENSDF has 166(11) ms. → [nuc-30-52](../dossiers/nuc-30-52.md)

    **likely cause:** measurement.

70. **Another discovery-year disagreement** (extends items 52, 58, 64). FRIB says isomerism in ³⁴Cl was established in 1953 (Stähelin & Preiswerk); NUBASE2020 gives 1965 for ³⁴ᵐCl. → [nuc-17-17-m1](../dossiers/nuc-17-17-m1.md)

    **likely cause:** evaluation.

## Added in round 11 (seed 20261238, `--no-repeat`)

71. **The evaluations disagree on ground-state spin and parity.**
    - ¹⁵¹Ce: (3/2⁻) in NUBASE2020, (5/2⁺) in ENSDF via Live Chart.
    - ¹²⁹Nd: 7/2⁻# (systematics) in NUBASE2020, (5/2⁺) in ENSDF.
    - Both are tentative in each source, and the parities differ.
    - → [nuc-58-93](../dossiers/nuc-58-93.md), [nuc-60-69-m1](../dossiers/nuc-60-69-m1.md)

    **likely cause:** evaluation (different data sets and spin arguments near the octupole region).

72. **Boron-like and beryllium-like ions with only semi-empirical ionization energies.**
    - NIST ASD gives bracketed (semi-empirical) values for B-like F⁴⁺, Si⁹⁺ and Rb³²⁺, and for Be-like Rb³³⁺, all from one reference, L11770 (Be-like Si¹⁰⁺ cites c192).
    - Even a light, astrophysically common ion like Si X has no ionization energy measured from a Rydberg series.
    - → [ion-9-10-q4](../dossiers/ion-9-10-q4.md), [ion-14-14-q9](../dossiers/ion-14-14-q9.md), [ion-37-48-q33](../dossiers/ion-37-48-q33.md)

    **likely cause:** measurement gap (series limits for these ions come from isoelectronic fits).

73. **Three more discovery-year disagreements** (extends items 52, 58, 64, 70).

    | Isomer | FRIB | NUBASE2020 |
    |---|---|---|
    | ²⁰⁵ᵐRa | 1996 | 1995 |
    | ²¹⁰ⁿAt | 1978 | 1975 |
    | ¹⁵⁹ᵐHo | 1965 | 1966 |

    **likely cause:** evaluation.

74. **⁶⁴As: proton-unbound by extrapolation, observed anyway.** AME2020's extrapolated mass gives S_p ≈ −100 keV, yet ⁶⁴As β⁺-decays with T½ = 69 ms. This is the same pattern as ²²Al (item 40) before its 2024 mass measurement. → [nuc-33-31](../dossiers/nuc-33-31.md)

    **likely cause:** evaluation (extrapolated mass), or a proton emitter slowed by the Coulomb barrier. A Penning-trap mass would settle it.

## Added in round 12 (seed 20261239, `--no-repeat`)

75. **Discovery credit is not the first-cited paper.** For ¹⁵⁶W and ¹⁶⁰Os the FRIB abstracts cite 2023Br10 first, but state: "Thus the primary credit for the discovery is given to Yang et al." (2024Ya04, submitted six days earlier). My round-7 bulk import used the first-cited key. Both rows of the [post-2020 list](post-2020-discoveries.csv) are now corrected, and a text scan of all 142 rows found no other credit notes. → [nuc-74-82](../dossiers/nuc-74-82.md), [nuc-76-84](../dossiers/nuc-76-84.md)

    **likely cause:** mine (import heuristic); FRIB's text is explicit.

76. **²⁸⁶Rg: three sources, three answers.**

    | Source | What it says |
    |---|---|
    | NUBASE2020 | discovery year 2016, with the measured half-life "not trusted by evaluator", replaced by a 10# s estimate |
    | ENSDF (Live Chart) | 11 (+51 −5) min |
    | FRIB | "²⁸⁶Rg has not been discovered yet": the chain was a 2016 reassignment, later disfavoured, "still uncertain" |

    My first draft of the card said "exists, observed 2016"; it is rewritten to "not established". → [nuc-111-175](../dossiers/nuc-111-175.md)

    **likely cause:** evaluation (single disputed chain).

77. **²⁶¹Rf: which state is the ground state?**
    - NUBASE2020: ground state 2.1 s (82 % SF), isomer 74 s (α), flagged "&" (ordering uncertain).
    - ENSDF via Live Chart: ground state 68(3) s, α.
    - → [nuc-104-157](../dossiers/nuc-104-157.md)

    **likely cause:** evaluation (unknown relative energies).

78. **¹⁸⁷Ta half-life.** NUBASE2020 prints "2.3 m 6", i.e. 2.3(6) min. ENSDF gives 283(10) s = 4.7 min, which is 4.0σ away on NUBASE's error (our arithmetic). → [nuc-73-114](../dossiers/nuc-73-114.md)

    **likely cause:** evaluation (newer data in ENSDF, or a NUBASE value error; not checked).

79. **¹²⁴In: is the "isomer" the ground state?**
    - NUBASE2020 gives the 8⁻ state E* = −20(60) keV ("BD"), i.e. possibly below the 3⁺ "ground state".
    - ENSDF gives the ground state (1)⁺, not 3⁺.
    - → [nuc-49-75](../dossiers/nuc-49-75.md)

    **likely cause:** evaluation (β-decay end-point energies only).

80. **Four more discovery-year disagreements** (extends items 52, 58, 64, 70, 73).

    | Isomer | FRIB | NUBASE2020 |
    |---|---|---|
    | ¹²⁰ⁿSn | 1986 | 1987 |
    | ¹⁴⁸ᵐPm | 1952 | 1951 |
    | ¹⁹²ᵐPo | 2003 | 1999 |
    | ¹²⁵ᵐCd | 1989 | 1986 |

    **likely cause:** evaluation.

81. **¹⁰Be half-life: 1.387(12) My (NUBASE2020) vs 1.51(4) My (ENSDF), 2.9σ apart.** ¹⁰Be is a standard cosmogenic dating isotope, so the choice matters for exposure ages (general). → [nuc-4-6](../dossiers/nuc-4-6.md)

    **likely cause:** evaluation (ENSDF data set older).

## Added in round 13 (seed 20261240, `--no-repeat`)

82. **⁴⁵P: a lower limit exported as a value.** NUBASE2020 has T½ "10# ms" with "> 200 ns" (in-flight identification), but Live Chart exports `half_life = 200, unit = ns`. This is the same operator-drop pattern as items 46 and 68. → [nuc-15-30](../dossiers/nuc-15-30.md)

    **likely cause:** evaluation export.

83. **Isomer discovery years, the largest gaps yet** (extends items 52, 58, 64, 70, 73, 80).

    | Isomer | FRIB | NUBASE2020 | Gap |
    |---|---|---|---|
    | ¹³⁹ⁿNd (276.8 ns) | 2008 | 1980 | 28 years |
    | ¹⁵⁷ᵐLu | 1991 ("isomerism first established") | 1972 | — |
    | ²¹⁵ᵐRa | 1988 | 1983 | — |
    | ²⁵⁰ⁿBk | 1966 | 1972 | — |

    - For ¹⁵⁷Lu, NUBASE also dates the isomer (1972) *before* the ground state (1977).
    - → [nuc-60-79-m2](../dossiers/nuc-60-79-m2.md), [nuc-71-86-m1](../dossiers/nuc-71-86-m1.md), [nuc-88-127-m1](../dossiers/nuc-88-127-m1.md), [nuc-97-153-m2](../dossiers/nuc-97-153-m2.md)

    **likely cause:** evaluation (what counts as "first observed": the activity vs the established isomeric assignment).

## Added in round 14 (seed 20261241, `--no-repeat`)

84. **¹²⁴Xe: an observed decay that the evaluations do not show.**

    | Source | Value |
    |---|---|
    | XENON1T 2019 (Nature 568, 532) | 2νECEC observed, T½ = 1.8 × 10²² y (stat 0.5, syst 0.1 × 10²²), 4.4σ |
    | XMASS 2018 (PTEP 2018, 053D03) | lower limit > 2.1 × 10²² y (90 % CL), above XENON1T's central value |
    | NUBASE2020 | "stbl > 200 Ty" |
    | Live Chart | "1.6E+14 Y" with decay 2B+ (no uncertainty or operator) |

    → [nuc-54-70](../dossiers/nuc-54-70.md)

    **likely cause:** evaluation cut-off or omission (NUBASE), plus the export operator drop (Live Chart). The XMASS/XENON1T pair is measurement tension at the 1σ level, not a contradiction.

85. **A NUBASE isomer that FRIB's isomer database lacks.** ¹³⁴Xe's 7⁻ isomer at 1965.5 keV (290 ms, NUBASE discovery year 1968) has no FRIB record. FRIB's "134Xe-1" is the 5 µs (10⁺) state, and "134Xe-2" does not exist. → [nuc-54-80-m1](../dossiers/nuc-54-80-m1.md)

    **likely cause:** compilation gap in FRIB.

86. **Three more isomer discovery-year disagreements** (extends item 83).

    | Isomer | FRIB | NUBASE2020 |
    |---|---|---|
    | ¹³²ᵐXe | 1965 | 1976 |
    | ⁶²ᵐMn | 1999 ("isomerism first established") | 1983 |
    | ⁷¹ᵐZn | 1955 | 1958 |

    **likely cause:** evaluation.

87. **Gaps inside the known chart.**
    - ²⁸⁰Mt sits between ²⁷⁸Mt (2010) and ²⁸²Mt (2016), and is not observed.
    - ²²⁴⁻²²⁸Am are unobserved, though ²²³Am (2015) is known.
    - These are like ²⁶⁴Rf (item 65).
    - → [nuc-109-171](../dossiers/nuc-109-171.md), [nuc-95-130](../dossiers/nuc-95-130.md)

    **likely cause:** reaction kinematics (no production route), not instability.

## Added in round 15 (seed 20261242, `--no-repeat`)

88. **Six more isomer discovery-year disagreements**, three of them over a decade (extends items 83 and 86).

    | Isomer | FRIB | NUBASE2020 | Note |
    |---|---|---|---|
    | ¹⁷⁸ᵐLu (9⁻, 23.1 min) | 1961 | 1951 | NUBASE puts it before the ground state (1957), like ¹⁵⁷ᵐLu in item 83 |
    | ²⁰⁵ᵐPb (2.3 keV, 24.2 µs) | 1976 | 1994 | 18 years |
    | ⁹⁴ᵐAg (7⁺, 470 ms) | 2002 | 1994 | NUBASE earlier |
    | ²⁰⁵ᵐTl (25/2⁺, 2.6 µs) | 1982 | 1976 | NUBASE earlier |
    | ¹⁷⁰ᵐYb (4⁻, 370 ns) | 1979 | 1981 | FRIB earlier |
    | ¹¹⁶ⁿAg (6⁻, 9.3 s) | 1971 | 1970 | 1 year |

    - The FRIB–NUBASE direction is not consistent: either can be earlier.
    - → [nuc-71-107](../dossiers/nuc-71-107.md), [nuc-82-123-m1](../dossiers/nuc-82-123-m1.md), [nuc-47-47-m1](../dossiers/nuc-47-47-m1.md), [nuc-81-124](../dossiers/nuc-81-124.md), [nuc-70-100](../dossiers/nuc-70-100.md), [nuc-47-69](../dossiers/nuc-47-69.md)

    **likely cause:** evaluation (different criteria for "first observed").

89. **²²²Fr: EC open or closed within one sigma.** AME2020 masses put ²²²Fr only 6(7) keV above ²²²Rn (our arithmetic; Live Chart Q_EC +6.1 keV). NUBASE2020 lists β⁻ 100 % with no EC entry, and an EC branch, if open at all, would be tiny next to a 2 MeV β⁻ (general). → [nuc-87-135](../dossiers/nuc-87-135.md)

    **likely cause:** measurement precision (masses).

90. **²³⁹Pa spin: systematics vs ENSDF.** NUBASE2020 gives 1/2⁺# (systematics), while ENSDF via Live Chart gives (3/2) without parity. → [nuc-91-148](../dossiers/nuc-91-148.md)

    **likely cause:** evaluation.

## Added in round 16 (seed 20261243, `--no-repeat`)

91. **²⁴¹Cf: evaluations 2σ apart.** NUBASE2020 has T½ = 2.35(18) min; ENSDF via Live Chart has 3.78(70) min (2.0σ, our arithmetic). → [nuc-98-143](../dossiers/nuc-98-143.md)

    **likely cause:** evaluation (different data selection).

92. **²⁷⁹Rg: half-life and decay mode differ between evaluations.** NUBASE2020 gives 170(110) ms with α = 100 %; ENSDF via Live Chart gives 0.09 (+0.17 −0.04) s and also lists SF. → [nuc-111-168](../dossiers/nuc-111-168.md)

    **likely cause:** measurement (few-event statistics) plus evaluation.

93. **An ion NIST lists with no ionization energy.** NIST ASD has a Mt XX (Th-like) row with ground configuration [Rn]5f⁴ ⁵I₄ but a blank ionization energy. Its neighbour Mt XIX has a calculated (445 ± 3) eV. → [ion-109-157-q19](../dossiers/ion-109-157-q19.md)

    **likely cause:** compilation gap (no calculation entered).

94. **A post-2020 isomer.** FRIB's "207At-2", a 3.5 µs isomer of ²⁰⁷At first observed in 2023, is absent from NUBASE2020. The FRIB "207At-1" (108 ns) is dated 1978 against NUBASE's 1981. → [nuc-85-122](../dossiers/nuc-85-122.md)

    **likely cause:** discovery after the evaluation cut-off (the isomer); evaluation (the year).

## Added in round 17 (seed 20261244, `--no-repeat`)

95. **²²⁷Ac discovered in 1851, according to NUBASE2020.** The discovery-year field reads 1851, decades before radioactivity was known. FRIB credits the first half-life measurement to 1911 and cites actinium reports from 1899, 1902 and 1904. → [nuc-89-138](../dossiers/nuc-89-138.md)

    **likely cause:** data-entry error (NUBASE).

96. **¹⁴⁶La: the two evaluations pick different ground states.** NUBASE2020 has (5⁻) 9.9 s as ground and (1⁻,2⁻) 6.08 s at 141.5 keV, with the order flagged uncertain ("*&"). The Live Chart's ground state is the (2⁻) 6.1 s state. → [nuc-57-89](../dossiers/nuc-57-89.md)

    **likely cause:** evaluation (unresolved level order).

97. **²³⁶Pa parity: 1(−) in NUBASE2020, 1(+) in ENSDF via Live Chart.** → [nuc-91-145](../dossiers/nuc-91-145.md)

    **likely cause:** evaluation.

98. **¹²⁸Pm export oddities.** The Live Chart lists Jπ as the string "5 6 7" and a second decay mode "A" (α). NUBASE2020 has 4⁺#, β⁺ ≈ 100 %, β⁺p = ?, p = 0, and no α. Also S_p = −401 keV (from an extrapolated mass), but no proton emission is seen. → [nuc-61-67](../dossiers/nuc-61-67.md)

    **likely cause:** evaluation export, plus mass-extrapolation uncertainty.

99. **³³F: a FRIB record for a non-existent nuclide.** FRIB's discovery database has an abstract for ³³F documenting that it is *unbound* (2019), with an earlier non-existence report from 2015. → [nuc-9-24](../dossiers/nuc-9-24.md)

    **likely cause:** none; FRIB records non-existence results too. Noted because the sampler's "beyond" stratum assumed no FRIB record.

100. **Blind-test hit: ²⁵²Rf.** Drawn as "beyond NUBASE", it was discovered in 2025: ground state 60 (+90 −30) ns, high-K isomer 13 (+4 −3) µs, so the isomer lives about 200 times longer. The post-2020 list row now links the dossier. → [nuc-104-148](../dossiers/nuc-104-148.md)

    **likely cause:** discovery after the NUBASE2020 cut-off.

101. **More isomer discovery-year disagreements.** ¹⁹¹ᵐHg: FRIB 1971, NUBASE 1954. ⁴³ⁿSc: FRIB 1971, NUBASE 1978. → [nuc-80-111-m1](../dossiers/nuc-80-111-m1.md), [nuc-21-22-m2](../dossiers/nuc-21-22-m2.md)

    **likely cause:** evaluation.

## Added in round 18 (seed 20261245, `--no-repeat`)

102. **The Live Chart's "ground state" is NUBASE's isomer, three more times** (extends item 96, ¹⁴⁶La).

    | Nuclide | NUBASE2020 ground | NUBASE2020 isomer | Live Chart "ground" |
    |---|---|---|---|
    | ⁷⁰Co | (1⁺) 508 ms | (7⁻) 112 ms | (6⁻ 7⁻), 112 ms |
    | ²⁵⁶Es | 7⁺# 7.6 h | 0⁺# 25.4 min | (1⁺ 0⁻), 25.4 min |
    | ¹⁶⁵Ta | (1/2⁺,3/2⁺) 31.0 s | (9/2⁻) 30# s | (9/2⁻), 31.0 s (mixes the two) |

    - All three are flagged "*&" or "*" (order uncertain) in NUBASE.
    - For ²⁵⁶Es, FRIB says explicitly that NUBASE2020 reassigned the 25 min activity (the 1981 discovery) to an isomer, with the 7.6 h ground state measured in 1989.
    - → [nuc-27-43](../dossiers/nuc-27-43.md), [nuc-99-157](../dossiers/nuc-99-157.md), [nuc-73-92](../dossiers/nuc-73-92.md)

    **likely cause:** evaluation (ENSDF and NUBASE resolve uncertain level order differently).

103. **FRIB "not discovered yet" records that NUBASE lists with discovery years.** FRIB's ²⁸³Rg record says it "has not been discovered yet" (only proposed as a decay-path member in 2017). FRIB's ²⁸⁶Rg record likewise says "not discovered yet" (a proposed reassignment), yet NUBASE2020 gives ²⁸⁶Rg a discovery year of 2016. → [nuc-111-172](../dossiers/nuc-111-172.md)

    **likely cause:** evaluation (what counts as a discovery).

104. **²⁶⁰Sg half-life.** 4.95(33) ms (NUBASE2020) vs 3.6(9) ms (ENSDF via Live Chart), 1.4σ apart. The ENSDF evaluation dates from 1999. → [nuc-106-154](../dossiers/nuc-106-154.md)

    **likely cause:** evaluation age.

## Added in round 19 (seed 20261246, `--no-repeat`)

105. **¹³⁰Cd half-life: the largest NUBASE-vs-ENSDF half-life gap logged so far** (the previous largest was ¹⁸⁷Ta, 4.0σ, item 78; checked by grepping the dossiers and this file). NUBASE2020 has 126.8(1.8) ms; ENSDF via Live Chart has 162(7) ms, 4.9σ apart (our arithmetic). ENSDF dates from 2008 ("ens 08"). ¹³⁰Cd is an N = 82 r-process waiting point, so the difference matters. → [nuc-48-82](../dossiers/nuc-48-82.md)

    **likely cause:** evaluation age (later measurements in NUBASE, not checked which).

106. **²⁴⁷Cm: an energetically open β⁻ decay that is never listed.** Q_β⁻ = +43.6 keV (Live Chart); 43(6) keV from AME2020 masses (our arithmetic). NUBASE2020 lists α = 100 % (T½ 15.6 My) only. Like ²²²Fr's EC (item 89), but here the window is clearly open. → [nuc-96-151](../dossiers/nuc-96-151.md)

    **likely cause:** none; the branch is presumably too slow to see. Noted as an untested decay mode.

107. **²³²Np spin and parity.** (5⁻) in NUBASE2020, (4⁺) in ENSDF via Live Chart. → [nuc-93-139](../dossiers/nuc-93-139.md)

    **likely cause:** evaluation.

## Added in round 20 (seed 20261247, `--no-repeat`)

108. **Blind-test hit: ¹⁴⁷Yb.** Drawn from the `dripline` stratum, it was discovered in 2026 (FRIB text: "3 events"). The post-2020 list row now links the dossier. The same paper ran a "¹⁴⁶Yb setting", yet [¹⁴⁶Yb](../dossiers/nuc-70-76.md) is still unobserved. → [nuc-70-77](../dossiers/nuc-70-77.md)

    **likely cause:** discovery after the NUBASE2020 cut-off.

109. **A nucleus "discovered" whose ground-state half-life was never measured.** ¹⁴⁰Dy was identified in 2002 through its 7 µs 8⁻ K isomer, which feeds the ground-state band. NUBASE2020 still has only an estimate (700# ms) for the ground state. → [nuc-66-74](../dossiers/nuc-66-74.md)

    **likely cause:** none; identification by isomer decay does not measure the ground-state lifetime.

110. **¹⁵²Dy charge radius ± 0.25 fm.** The Live Chart gives 5.0950(2482) fm, about 50 times the typical uncertainty of neighbouring radii (our comparison with ¹⁶¹Dy's 0.0459 fm and stable-isotope values of ~0.005 fm). → [nuc-66-86](../dossiers/nuc-66-86.md)

    **likely cause:** measurement (a model-dependent or poorly constrained radius; source not checked).

111. **Three more NUBASE-vs-ENSDF disagreements.**
    - ⁹⁵Ru T½: 1.607(4) h vs 1.643(13) h, 2.6σ.
    - ²⁵²Es Jπ: (4⁺) vs (5⁻).
    - ¹²⁶Sb: ENSDF dates from 2003, and a (13⁺) isomer found in 2019 post-dates it.
    - → [nuc-44-51](../dossiers/nuc-44-51.md), [nuc-99-153](../dossiers/nuc-99-153.md), [nuc-51-75](../dossiers/nuc-51-75.md)

    **likely cause:** evaluation.

## Added in round 21 (seed 20261248, `--no-repeat`)

112. **²⁷¹Hs: discovered (2008, six chains) but no adopted half-life.** NUBASE2020 has only an estimate, 10# s, and the Live Chart has none. The same pattern as ¹⁴⁰Dy (item 109), here for a superheavy. → [nuc-108-163](../dossiers/nuc-108-163.md)

    **likely cause:** evaluation (chains measured through chemistry, with lifetimes perhaps not separable from transport time; not checked).

113. **Live Chart export oddities, two more.**
    - ¹⁰²Y's ground-state Jπ is exported as the string "HIGH J".
    - ²⁶⁹Sg's half-life is "1.3E2" s with uncertainty "+10 −4", which reads as 130 (+100 −40) s only if uncertainties are in last-digit units. ⁹¹Nb's "6.8E+2 ± 13" y fits that reading (680(130) y in NUBASE).
    - → [nuc-39-63](../dossiers/nuc-39-63.md), [nuc-106-163](../dossiers/nuc-106-163.md)

    **likely cause:** evaluation export.

114. **Dy charge radii with ± 0.24 fm uncertainties, a second case.** ¹⁴⁹Dy 5.0567(2394) fm, after ¹⁵²Dy's 5.0950(2482) fm (item 110). → [nuc-66-83](../dossiers/nuc-66-83.md)

    **likely cause:** measurement (a common, poorly constrained method for neutron-deficient Dy; source not checked).

115. **More isomer discovery-year disagreements.**
    - ¹⁷⁵Hf 19/2⁺ (1.10 µs): NUBASE 1990, FRIB 1980.
    - ¹⁹⁷Pb 21/2⁻ (1.15 µs): NUBASE 1978, FRIB 1977.
    - ¹⁹⁷Tl: NUBASE dates its isomer (1953) before the ground state (1955).
    - → [nuc-72-103-m1](../dossiers/nuc-72-103-m1.md), [nuc-82-115-m2](../dossiers/nuc-82-115-m2.md), [nuc-81-116](../dossiers/nuc-81-116.md)

    **likely cause:** evaluation.

## Added in round 22 (seed 20261249, `--no-repeat`)

116. **²⁷⁸Bh: discovered (NUBASE), 19 min (Live Chart), "not discovered yet" (FRIB).** NUBASE2020 gives a 2016 discovery year with only an estimated 2# s half-life. The Live Chart shows 19 (+55 −5) min with SF and A. FRIB says the 2016 work only proposed reassigning an old chain via an EC step. This is the same split as ²⁸⁶Rg (item 103). → [nuc-107-171](../dossiers/nuc-107-171.md)

    **likely cause:** evaluation (whether a proposed reassignment counts as a discovery).

117. **⁶⁸Br discovery: 1995 (NUBASE2020) vs 2019 (FRIB).** NUBASE lists ⁶⁸Br as "~40 ns, p ?" discovered 1995. FRIB credits the first observation to a 2019 RIKEN secondary-reaction experiment. → [nuc-35-29](../dossiers/nuc-35-29.md)

    **likely cause:** evaluation (an earlier limit or indirect claim versus a direct observation; not checked which).

118. **Tiny EC windows, opposite outcomes.** ²⁴³Cm has Q_EC = 6.9 keV and a listed EC branch of 0.29 %. ²²²Fr has Q_EC = 6(7) keV and none (item 89). → [nuc-96-147](../dossiers/nuc-96-147.md)

    **likely cause:** none (²²²Fr's window may be closed, and its β⁻ is fast; ²⁴³Cm's competitor α is slow).

119. **Smaller NUBASE-vs-ENSDF splits.**
    - ¹⁶⁶Tb: Jπ (1⁻) vs (2⁻).
    - ¹⁰⁷Nb: T½ 286(8) vs 300(9) ms.
    - ¹⁵⁶ᵐTb: discovery 1950 (NUBASE) vs "isomerism first established" 1955 (FRIB).
    - → [nuc-65-101](../dossiers/nuc-65-101.md), [nuc-41-66](../dossiers/nuc-41-66.md), [nuc-65-91-m1](../dossiers/nuc-65-91-m1.md)

    **likely cause:** evaluation.

## Added in round 23 (seed 20261250, `--no-repeat`)

120. **Isomer discovery years: three FRIB-later-than-NUBASE gaps of more than a decade.**

     | Isomer | NUBASE2020 | FRIB |
     |---|---|---|
     | ¹²⁹In (29/2⁺), 110 ms | 2004 | 2021 |
     | ¹⁸⁰Hf 12⁺, 940 ns | 2000 | 2016 |
     | ¹⁸⁰Hf 4⁻, 570 µs | 1990 | 1999 |
     | ¹²¹Cd 11/2⁻, 8.3 s | 1982 | 1974 (FRIB earlier) |

     - For ¹²⁹In, FRIB credits a 2021 TRIUMF paper; NUBASE2020 already listed the state with 2004.
     - → [nuc-49-80-m1](../dossiers/nuc-49-80-m1.md), [nuc-72-108-m1](../dossiers/nuc-72-108-m1.md), [nuc-48-73-m1](../dossiers/nuc-48-73-m1.md)

     **likely cause:** evaluation (tentative vs firm assignment; not checked).

121. **An isomer that can β-decay while its ground state is stable.** ¹⁸⁰ᵐHf (8⁻, 1142 keV, 5.5 h) has a β⁻ branch of 0.31 %, but stable ¹⁸⁰Hf has Q_β⁻ = −846 keV. The isomer's energy opens a window of about +296 keV (our arithmetic). → [nuc-72-108-m1](../dossiers/nuc-72-108-m1.md)

     **likely cause:** none (energetics). Noted as a clean example.

122. **¹²⁹In half-life: 570(10) ms (NUBASE2020) vs 611(5) ms (ENSDF), 3.7σ apart** (our arithmetic). This is the third-largest half-life gap logged, after ¹³⁰Cd (4.9σ, item 105) and ¹⁸⁷Ta (4.0σ, item 78); ¹³⁰Cd is in the same N = 80–82 region. → [nuc-49-80-m1](../dossiers/nuc-49-80-m1.md)

     **likely cause:** evaluation (data selection near ¹³²Sn; not checked which).

123. **²⁶⁶Rf: estimated at 4 h, never seen.** NUBASE2020's estimate would make it one of the longest-lived superheavies. FRIB records it as "not discovered yet", noted only as a possible EC path from ²⁶⁶Db. → [nuc-104-162](../dossiers/nuc-104-162.md)

     **likely cause:** none (an estimate with no production route).

## Added in round 24 (seed 20261251, `--no-repeat`)

124. **Two more large superheavy-region half-life splits.**
     - ²⁵⁴Lr: 12.0(9) s (NUBASE2020) vs 18.1(1.8) s (ENSDF), 3.0σ. ENSDF's value sits near the 20.3 s isomer found in 2019, which suggests the ENSDF number mixes both states (not checked).
     - ²⁶¹Db: 4.7(1.0) s with SF 73 % (NUBASE2020) vs 1.8 (+0.4 −0.3) s with α listed first (ENSDF, evaluated 1999).
     - → [nuc-103-151](../dossiers/nuc-103-151.md), [nuc-105-156](../dossiers/nuc-105-156.md)

     **likely cause:** evaluation (unresolved isomer mixing; ENSDF age).

125. **¹⁸⁰W 14⁻ isomer discovery: 1966 (NUBASE2020) vs 2002 (FRIB).** At 36 years, this is the largest FRIB-later gap in this log (previous largest: ¹³⁹ⁿNd, 28 years, item 83; checked by grepping this file). → [nuc-74-106-m2](../dossiers/nuc-74-106-m2.md)

     **likely cause:** evaluation (an early tentative observation versus FRIB's criterion; not checked).

126. **¹¹⁶Mo: Live Chart lists only β⁻n and β⁻2n as decay modes.** decay_1 = "B-N", decay_2 = "B-2N", with no plain β⁻. NUBASE2020 has β⁻ = 100 % with β⁻n ? and β⁻2n ?. → [nuc-42-74](../dossiers/nuc-42-74.md)

     **likely cause:** evaluation export.

127. **Blind-test hit: ⁹⁸Sn (2025).** Drawn as "beyond NUBASE", it is the lightest tin known, two neutrons below ¹⁰⁰Sn. FRIB notes an earlier thesis report (2013). The post-2020 list row now links the dossier. → [nuc-50-48](../dossiers/nuc-50-48.md)

     **likely cause:** discovery after the NUBASE2020 cut-off.

128. **¹⁹⁷Po half-life: 53.6(9) s vs 84(16) s, 1.9σ** (NUBASE2020 vs ENSDF). → [nuc-84-113](../dossiers/nuc-84-113.md)

     **likely cause:** evaluation.

## Added in round 25 (seed 20261252, `--no-repeat`)

129. **Two more Live Chart export cases.**
     - ¹⁹²At: the Live Chart ground state is NUBASE's (9⁻,10⁻) isomer (88 ms), not the 3⁺# 11.5 ms state. The order is "*&", E* = 0(40) keV. This is the fifth such case (items 96, 102).
     - ⁵³Ar: the lower limit "> 620 ns" is exported as a half-life of "620 ns", with β⁻2n listed as the first decay mode. This is the same operator drop as ⁴⁵P (item 82).
     - → [nuc-85-107](../dossiers/nuc-85-107.md), [nuc-18-35](../dossiers/nuc-18-35.md)

     **likely cause:** evaluation export.

130. **Discovery-year disagreements, four more.**
     - ¹⁷⁷Hf (19/2⁻), 55.9 µs: NUBASE 1976 vs FRIB 1998.
     - ¹⁵³ᵐHo: NUBASE 1963 vs FRIB "isomerism first established" 1971.
     - ⁷³Rb: NUBASE 1996 vs FRIB 1993 (a proton-unbound excited state seen in β-delayed protons).
     - ¹⁷⁰Au: NUBASE 2002 vs FRIB 2004.
     - → [nuc-72-105-m2](../dossiers/nuc-72-105-m2.md), [nuc-67-86-m1](../dossiers/nuc-67-86-m1.md), [nuc-37-33](../dossiers/nuc-37-33.md), [nuc-79-88](../dossiers/nuc-79-88.md)

     **likely cause:** evaluation.

131. **A typo inside FRIB.** The ⁷²Rb abstract's first sentence says "The first identification of 72 Br was reported in 2017", while the cited title is "Discovery of 72 Rb: A Nuclear Sandbank Beyond the Proton Drip Line". → [nuc-37-33](../dossiers/nuc-37-33.md)

     **likely cause:** typo in the compilation.

## Added in round 26 (seed 20261253, `--no-repeat`)

132. **Blind-test hit: ¹⁹⁰At (2023).** Drawn as "beyond NUBASE", it was found by α decay: E_α = 7750(20) keV, T½ ≈ 1 ms. The FRIB abstract has an internal inconsistency: it says "natural tin target" but names the reaction ¹⁰⁹Ag(⁸⁴Sr,3n). The post-2020 list row now links the dossier. → [nuc-85-105](../dossiers/nuc-85-105.md)

     **likely cause:** discovery after the cut-off (the nuclide); typo (FRIB target).

133. **A 2025 isomer FRIB records and NUBASE2020 cannot.** FRIB "257Db-2" is a 0.71 ms isomer of ²⁵⁷Db, first observed in 2025. This is the second post-2020 isomer in the log, after ²⁰⁷At (item 94). → [nuc-105-152-m1](../dossiers/nuc-105-152-m1.md)

     **likely cause:** discovery after the cut-off.

134. **Format oddities.**
     - NUBASE2020 gives a ²⁵²Md level the Jπ field "am", with no half-life.
     - The Live Chart writes ²⁵⁵Lr's spin as "[1/2-]", with square brackets.
     - FRIB's ¹⁷⁶Tm text says "Takashi et al." while its reference line says "Takahashi".
     - → [nuc-101-151](../dossiers/nuc-101-151.md), [nuc-103-152](../dossiers/nuc-103-152.md), [nuc-69-107](../dossiers/nuc-69-107.md)

     **likely cause:** export or typo (the meaning of "am" is not checked).

135. **More NUBASE-vs-FRIB/ENSDF splits.**
     - ¹⁹⁸Pb 9⁻ isomer: discovered 1989 (NUBASE) vs 1973 (FRIB).
     - ¹¹⁵Ru spin: (1/2⁺) vs (3/2⁺).
     - ²⁷⁰Bh half-life: 3.8 min vs 1.0 min.
     - → [nuc-82-116-m1](../dossiers/nuc-82-116-m1.md), [nuc-44-71](../dossiers/nuc-44-71.md), [nuc-107-163](../dossiers/nuc-107-163.md)

     **likely cause:** evaluation.

## Added in round 27 (seed 20261254, `--no-repeat`)

136. **Two blind-test hits in one seed: ¹⁸Mg and ¹⁵⁸La.**
     - ¹⁸Mg (2021): drawn from the `dripline` stratum, a four-proton-unbound resonance decaying to ¹⁴O + 4p, with E_T = 4.865(34) MeV.
     - ¹⁵⁸La (2026): drawn as "beyond NUBASE", identified from one event.
     - 13 post-2020 list rows now link dossiers. Six were drawn from round 17 on (²⁵²Rf, ¹⁴⁷Yb, ⁹⁸Sn, ¹⁹⁰At, ¹⁸Mg, ¹⁵⁸La); seven were linked in earlier rounds (¹²⁴Nd, ¹²⁶Nd, ¹⁸¹Er, ¹⁴⁹Lu, ¹⁵⁴Ta, ²⁰⁰Re, ²⁸⁰Ds). Counted from the list's `dossier` column. Both new rows now link their dossiers.
     - → [nuc-12-6](../dossiers/nuc-12-6.md), [nuc-57-101](../dossiers/nuc-57-101.md)

     **likely cause:** discoveries after the NUBASE2020 cut-off.

137. **Uncertainty mismatches.**
     - ⁹⁷Ru: NUBASE2020 has 2.8370(14) d; the Live Chart has 2.83(23) d, an uncertainty about 160 times larger. That looks like a last-digit-units mismatch (cf. item 113).
     - ¹⁵⁷Tb: charge radius ± 0.15 fm, a third large rare-earth radius uncertainty after ¹⁵²Dy and ¹⁴⁹Dy (items 110, 114).
     - → [nuc-44-53](../dossiers/nuc-44-53.md), [nuc-65-92](../dossiers/nuc-65-92.md)

     **likely cause:** evaluation export (⁹⁷Ru); measurement method (¹⁵⁷Tb, not checked).

138. **⁴³Cl spin: (3/2⁺) in NUBASE2020 vs (1/2⁺) in ENSDF.** → [nuc-17-26](../dossiers/nuc-17-26.md)

     **likely cause:** evaluation.

## Added in round 28 (seed 20261255, `--no-repeat`)

139. **Live Chart ground-state and export issues, three more.**
     - ²⁷¹Ds: the Live Chart ground state is NUBASE's 1.7 ms α-emitting isomer, not the 144 ms SF-dominated state ("*&", E* = 68(27) keV). This is the sixth such case (items 96, 102, 129). NUBASE also dates that isomer (1995) before the ground state (1998).
     - ¹²⁵La: the Live Chart pairs the isomer's (3/2⁺) spin with the 64.8 s ground-state half-life (cf. ¹⁶⁵Ta, item 102).
     - ¹⁷⁸Er: the Live Chart exports T½ = "160 ns", although NUBASE2020 says only "> 300 ns". The exported value is *below* the evaluated lower limit, not just the limit with its operator dropped (cf. items 82, 129).
     - → [nuc-110-161](../dossiers/nuc-110-161.md), [nuc-57-68](../dossiers/nuc-57-68.md), [nuc-68-110](../dossiers/nuc-68-110.md)

     **likely cause:** evaluation export (¹⁷⁸Er's 160 ns source not checked).

140. **Blind-test hit: ²⁴¹U (2023).** NUBASE2020 lists it as an estimate; it was identified by mass spectrometry after multinucleon transfer. The post-2020 row now links the dossier, bringing linked rows to 14. → [nuc-92-149](../dossiers/nuc-92-149.md)

     **likely cause:** discovery after the cut-off.

141. **¹⁷³Ir spin: (1/2⁺,3/2⁺) in NUBASE2020 vs (3/2⁺,5/2⁺) in ENSDF.** → [nuc-77-96](../dossiers/nuc-77-96.md)

     **likely cause:** evaluation.

## Added in round 29 (seed 20261256, `--no-repeat`)

142. **¹⁷Be: a FRIB record that exists only to retract a typo.** "17 Be has been listed in a table in a paper by Dmitriev and Molin (1981DmZZ), however, that was a typographical error and should have read 7 Be." → [nuc-4-13](../dossiers/nuc-4-13.md)

     **likely cause:** typo in a 1981 report, corrected by the compilation.

143. **Live Chart half-life below NUBASE's lower limit, a second case.** ⁹⁴Se's ground state is "> 300 ns" in NUBASE2020 but "150 ns" in the Live Chart. This is the same pattern as ¹⁷⁸Er (item 139: "160 ns" vs "> 300 ns"). → [nuc-34-60-m1](../dossiers/nuc-34-60-m1.md)

     **likely cause:** evaluation export (source of the exported number not checked).

144. **Negative excitation energies in NUBASE2020.** A scan of the raw file finds 10 isomer rows with E* < 0, for example ⁹¹Ruᵐ at −340 keV, ¹⁵⁴Pmᵐ at −230 keV and ¹⁵²Tmᵐ at −100 keV. In each the "isomer" lies *below* the listed ground state within uncertainties; these are cases where the level order is unsettled. Three more rows are listed at exactly 0 keV (e.g. ¹⁹²ᵐAt, 0(40)). (Found while checking item 145's claim.)

     **likely cause:** evaluation convention for unresolved level order.

145. **²³⁵ᵐU really is the second-lowest measured isomer.** The scan ranks it after ²²⁹ᵐTh among isomers with measured, non-zero excitation energies (8.15 eV, then 76.7 eV). → [nuc-92-143-m2](../dossiers/nuc-92-143-m2.md)

     **likely cause:** none; a verified ranking.

146. **Smaller items.**
     - ²⁷⁰Hs: decay modes listed in opposite order (NUBASE α ≈ 100 %; Live Chart SF first).
     - ¹⁷³Au: the Live Chart lists proton emission, which NUBASE does not.
     - ²⁷⁰Ds: a K-isomer that outlives its ground state 20-fold.
     - → [nuc-108-162](../dossiers/nuc-108-162.md), [nuc-79-94](../dossiers/nuc-79-94.md), [nuc-110-160](../dossiers/nuc-110-160.md)

     **likely cause:** evaluation export (first two); none (third).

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
- **Round 5.**
  - The Ts⁸⁹⁺ draft gave an unsourced "10–20 keV" ionization-energy estimate; removed.
  - A dossier link pointed at a non-existent card; fixed.
  - The theory generator showed ¹²C ground-state agreement (block-bond −0.2 MeV) without saying that ¹²C is one of block-bond's input nuclides. The generator now flags the 11 input nuclides and alpha-bond's A ≤ 28 calibration split automatically.
  - Items 2, 21 and 22 were corrected after the [anomaly investigation](../weird/README.md):
    - ²³F means *less* F than models predict, and the "4σ" is the charge identification.
    - The 90 ms ⁵³Ca fit scored higher, not the longer one.
    - The ²⁴⁰Pu Live Chart row is the 2025 evaluation.
- **Round 6.**
  - The tauonium draft gave the para-annihilation width as 18.4 eV (and 0.04 fs). The correct value is 18.4 meV (36 fs): a unit slip of 1000. Fixed before writing the conclusion. Annihilation still beats the weak decay, but only by about 4×.
  - My old `facts.py` mapped NUBASE `m1` to the FRIB isomer abstract `-1`. FRIB numbers ¹⁶⁶Lu's isomers differently ("166Lu-1" is the 2.12 min 0⁻ state). The dossier cites "166Lu-2", which is the matching 1.41 min state.
  - ⁹⁸Sr moment columns were not transcribed (item 46).
- **Round 7.**
  - **Blind-test list gap.** My earlier curation of the post-2020 list missed about 97 discoveries (item 51). It is now rebuilt from a systematic FRIB scan.
  - **Sampler crash.** The sampler crashed (division by zero) once a hand list was fully drained. Fixed: categories at zero weight are skipped, and all 25 older seeds still replay.
  - **Seed peeking.** For Li/K Rydberg cards I first ran seeds 20261233–37 into scratch files and looked at the draws. That is seed-peeking. I discarded those runs and then used seed 20261233 as-is with n = 6, which drew no Li or K. Disclosed in the README.
  - **Ran another owner's script.** I ran `data/post2020/scripts/score.py` in place, which rewrote `scores_dripline.csv`. I reverted it with `git checkout` and reran it only on a scratch copy.
  - **Wrong author.** The H-dibaryon draft named the Belle paper's first author as "Kim" from memory. Replaced with "Belle Collaboration".
- **Round 8.**
  - **Bare-ion text.** The theory generator told bare-ion cards that the "many-electron pipeline is not built". A bare nucleus has no electrons at all. Fixed: bare ions now get their own sentence. This also rewrote the committed F⁹⁺ card.
  - **²²⁹ᵐTh check.** Last round I quoted NUBASE's ²²⁹ᵐTh 8.15(10) eV without reading the remark. The legend says precise values for that isomer are "given in the comments". I checked: 8.15(10) eV is the remark's average, so the card was right. Item 53 now lists the inputs.
- **Round 9** (blind-test worker's corrections and my own).
  - **Not discoveries.** My round-7 FRIB scan imported ¹⁸²Bi and ¹⁸³Bi as discoveries. Their FRIB abstracts say they "ha[ve] not been observed" (lifetime limit < 0.3 µs). The first-key heuristic only looked at the NSR key. Both rows now read observation = not observed. A text check of all scanned rows found no other "not observed" cases.
  - **Wrong mass number.** The ²⁵⁷Sg row said 258Sg (item 66).
  - **Draft slips caught before reporting:**
    - an invented co-author on the ²³⁸Am discovery ("S.G. Thompson"; FRIB says Street et al.);
    - a claim that ²⁶⁸Sg was unobserved (it was found in 2023);
    - an unverified quote of the ¹³F paper title;
    - an unsourced ⁴He monopole claim, now cited to PRL 130, 152502 (2023).
- **Round 10.** Draft slips caught before reporting:
  - an invented sign on the ⁹C magnetic moment, plus an unfetched "mirror puzzle" claim (both removed);
  - an "agree within 1σ" claim for ⁶⁰Fe that was 1.1σ;
  - an unsourced historical claim on ²⁵⁸Md chemistry (removed);
  - a cross-reference to item 51 that it did not contain (now points at the scratch scorer run).
  - **Generator crash.** `theory_sections.py` crashed on a new auxiliary file (`alpha-gas-vbo-curve.json`, which has no `machine` key). It would also have published another session's uncommitted alpha-gas outputs. Fixed: the generator now skips files without a `machine` key and untracked files.
  - **Stale hand notes.** My hand notes saying "no alpha-gas JSON exists" were stale, and are reworded to "no committed".
- **Round 11.**
  - **Wrong author initials.** An audit against FRIB's own reference lines found **36 Sources author entries (rounds 6–11)** whose author initials, and in one case a surname, I had supplied from memory and got wrong. Examples: "T. Sakurai" for H. Sakurai, "R.N. Woods" for C.L. Woods, "Rundstam" for Rudstam, and "E. Rutherford" alone for "E. Rutherford & H. Geiger". All were rewritten from the FRIB reference lines.
  - **Placeholder keys.** Five NSR keys I had left as placeholders ("1904Ru…") are filled from the abstracts.
  - **DOI citations checked.** All 149 DOI-linked citations were checked against Crossref first authors, and none were wrong.
  - **Arithmetic slip.** A Cs n = 286 transition frequency was 33× too high, with an invented "clock coincidence". Caught before writing the conclusion.
- **Round 12** (rule in force: no names, initials, years or titles from memory).
  - **Sources lines from FRIB records.** All Sources author strings are now generated from FRIB reference lines (`fribref.py` in the session scratchpad). Discovery sentences are quoted verbatim.
  - **First key is not always the discovery.** Checking each card's Sources against the name in FRIB's first sentence showed that the first NSR key in the PDF text is not always the discovery paper: for ²⁶¹Rf (1970Gh01, not 2021Ko07) and ²⁸⁴Cn (2004Og07, not a 2007 review) the PDF layout put another key first. Both are fixed.
  - **²⁸⁶Rg.** Its first draft took NUBASE's discovery year as proof of existence (item 76).
  - **Named rule removed.** I removed a named spin-coupling rule I had typed from memory on ²⁴²Np.
- **Round 13.**
  - **Discovery-key selection.** The FRIB helper's choice of discovery key needed two fixes. NSR keys with letter suffixes ("1949KeZZ") were not matched, so ²³⁸Np would have cited a compilation. Selection now uses the discoverer FRIB names in its text and flags ambiguous cases; none were ambiguous this round.
  - **Broken sibling link.** A He Rydberg "sibling" link pointed to a non-existent card; fixed.
- **Round 14.**
  - **Card left out.** I skipped one card (Mo⁹⁺) in the batch script; it was caught by the count check and written.
  - **Named effect removed.** A named effect typed from memory on ¹¹O was removed under the citation rule.
- **Round 15.** Four slips, caught on review before the checks:
  - **Wrong claim from memory (¹⁷⁸Lu).** I called the 1⁺ and 9⁻ states partners of one proton–neutron coupling and attached a named rule from memory. That is wrong (opposite parity) and broke the citation rule; it is rewritten generically.
  - **Unchecked mirror claim (⁴³Ti).** A mirror-isomer claim typed from memory is removed.
  - **Wrong neutron-hole count (²⁰⁵Tl).** I wrote "three neutron holes" for N = 124, which has two; fixed.
  - **Dead link (⁹⁵Nb).** A link to a non-existent ⁹⁵Zr card is now plain text.
- **Round 16.**
  - **Wrong discovery paper.** The FRIB helper chose the wrong paper on two of its five ambiguity flags: ¹²²Sb (1937 paper; FRIB credits 1939Li05) and ²¹³Ra (1952 paper; FRIB credits 1955Mo68, Momyer and Hyde). Both are corrected from FRIB's reference lines. The flag worked as intended.
  - **Memory-typed details removed.** A named moment value (¹⁷O), metre-definition years (⁸⁶Kr) and a specific parent nuclide (²⁷⁹Rg) were all typed from memory. They are removed or replaced with FRIB-sourced wording.
  - **Superheavy titles.** The Z = 122 and 126 card titles first came out garbled; fixed.
- **Round 17.**
  - **Wrong discovery paper, again.** The FRIB helper picked an earlier paper by the same author on two of eight ambiguity flags: ⁶⁹Zn (1936 → FRIB's 1937He05) and ²¹²Bi (1903 Rutherford & Soddy → FRIB's 1905Ru03). Corrected. The helper's tie-break favours the earliest key, so ambiguous cases still need the manual read.
  - **Overreach and memory-typed detail.** I first called ²⁵²Rf the "shortest-lived superheavy nucleus known", which overreads its paper's title; reworded. A memory-typed orbital configuration for ²¹²Bi's 18⁻ isomer was removed.
  - **Truncated quote.** An abbreviated FRIB quote for ¹¹⁶La cut off mid-sentence; replaced with the full sentence.
- **Round 18.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong discovery paper for ²⁵⁶Es: a 1976 conference report instead of FRIB's 1981Lo15. This is the third round running with such an error, all on flagged cases. Corrected.
  - **Memory-typed claims removed.** Three claims were typed from memory: ²⁶⁷Bh "first bohrium chemistry", ¹⁰⁹Pd as a medical source, and ²⁰⁶Bi "among the highest isomers in the deck" (never surveyed). All are removed or replaced with FRIB wording. The ²⁴⁴Np half-life I typed was then checked against NUBASE and is correct.
- **Round 19.**
  - **Discovery flags.** All six ambiguity flags resolved to the paper the FRIB helper had picked; no corrections needed.
  - **Memory-typed claims removed.** Three claims were typed from memory: ²¹⁹Th "fastest α decays among actinides", a forbiddenness assignment for ²⁴⁷Cm's β⁻ decay, and a mislabelled subclass line on ¹³⁰Cd. All are removed or reworded.
- **Round 20.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper on three of eight ambiguity flags: ³He (1933 → FRIB's 1934Ol02), ²⁸⁸Fl (2000 → 2004Og07) and ¹³⁹Ce (1938 → 1948Po01). All are corrected.
  - **Memory-typed details replaced.** Production details for ²⁷⁸Nh (naming claim, cross-section scale) were typed from memory. They are replaced with FRIB's text.
  - **Unchecked claims removed or verified.** Pd's "only element with no s electrons" was not checked and is removed. ³He being the only stable Z > N nuclide besides ¹H was verified by scanning NUBASE. ²⁷¹Sg's "among the longest-lived" was verified and narrowed to "second-longest, after ²⁶⁹Sg".
  - **Wrong holes in my reports.** For several rounds I reported the coverage holes as "Z 0–8 and Z 9–20 far p-rich". `coverage.py` lists Z 104–118 and Z 9–20 far p-rich (Z 0–8 far p-rich has 0.0 % of sampler weight, so it is not counted). I had read the bold zeros in the table instead of the "Biggest undrawn regions" line. This round filled Z 104–118, leaving only Z 9–20.
- **Round 21.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper on two of seven ambiguity flags: ²⁷¹Hs (2006 → FRIB's 2008Dv02) and ¹⁶⁸Tm (1948 → 1949Wi03). Both are corrected.
  - **Memory-typed claims replaced.** "HsO₄ gas-phase chemistry" for ²⁷¹Hs is replaced by FRIB's COMPACT wording. A "third minimum" remark on ²³²Th's fission barrier is removed.
- **Round 22.**
  - **Discovery flags.** All three FRIB ambiguity flags resolved correctly.
  - **Memory-typed claims removed or verified.**
    - "GSI storage ring" for ¹⁸⁴Hf: replaced by FRIB's wording.
    - ¹⁷⁸Hf aside: removed.
    - "Odd–odd superheavies have the longest half-lives": removed.
    - ²⁸⁶Nh as "one of the longest-lived": verified by scanning NUBASE and narrowed to "longest measured".
    - Guessed tag line on ²²⁹Th: fixed.
- **Round 23.**
  - **Card left out.** I skipped one card (²⁵³Cm) in the batch script; caught by the missing-file check and written.
  - **Self-contradictory verdict.** I first called ²⁷⁸Mt "the longest-lived Mt" while listing ²⁷⁷Mt at 9 s; corrected to "one of the two longest".
  - **Overreach softened.** "Rare case of an isomer-only weak decay" (¹⁸⁰ᵐHf) is now a plain energetics statement.
  - **Discovery flags.** All six FRIB ambiguity flags were correct.
  - **Wrong ranking.** I first called ¹²⁹In's gap the "second-largest logged". ¹⁸⁷Ta (4.0σ) ranks above it, so it is third; fixed after rechecking the log.
- **Round 24.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper on three of six ambiguity flags: ²⁸³Cn (1999 → FRIB's 2004Og07), ¹⁹⁷Po (1964 → 1965Br17) and ²¹³Ra's ground-state source on the isomer card (1952 → 1955Mo68, the same fix as round 16). All are corrected.
  - **Unchecked neighbour claims verified.** ²⁵⁷Es as the heaviest Es and ²⁸⁷⁻²⁹⁰Mc as observed were written before checking. Both are now verified against NUBASE.
- **Round 25.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper on one of five ambiguity flags: ¹⁰²Sn (1993 → FRIB's 1994Le27). Corrected.
  - **Memory-typed claims removed.** Three claims were removed:
    - ²²³Fr as "the only Fr isotope in nature";
    - a femtobarn cross-section figure on the Z = 119/120 cards;
    - a vague ²⁰C table row.
- **Round 26.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper on one of nine ambiguity flags: ⁵⁹Fe (1937 → FRIB's 1938Li06). Corrected.
  - **Wrong physics statement.** ¹⁴F: "five protons past ¹⁴N's isospin mirror" made no sense (¹⁴F's mirror is ¹⁴B); removed.
  - **Memory-typed claims removed.** Three claims were removed:
    - ¹⁰⁶Ru: the "2017 European airborne release";
    - ³⁷Cl: the experiment name;
    - ²⁷⁴Bh: the "candidate for chemistry" speculation.
- **Round 27.**
  - **Discovery flags.** All five FRIB ambiguity flags were correct.
  - **Memory-typed details replaced.** "GSI cold fusion" for ²⁶⁶Mt is replaced by FRIB's text, which confirms ⁵⁸Fe + ²⁰⁹Bi. An "s₁/₂–d₃/₂ inversion" remark on ⁴³Cl is removed.
  - **Wrong ordinals.** Since round 17 I had numbered blind-test hits "second", "third" and "fourth" (¹⁴⁷Yb, ⁹⁸Sn, ¹⁹⁰At) without checking the post-2020 list. Seven rows already linked dossiers from earlier rounds. The ordinals are removed from the dossiers, from items 108/127/132 and from the README rows, and item 136 now gives the counted total (13).
- **Round 28.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper for ²⁷¹Ds (1994 GSI-Nachrichten → FRIB's 1995Ho04 refereed paper). Corrected; the other three flags were correct.
  - **Wrong claim.** I called ²⁴¹U "the heaviest uranium known", but ²⁴²U (1979) is heavier. Corrected.
  - **Claim checked.** "Highest Z on any card" for ³³⁰134 was verified by scanning dossier IDs.
- **Round 29.**
  - **Wrong discovery paper.** The FRIB helper picked the wrong paper for ²⁸⁹Fl (1999 → FRIB's 2004Og07). Corrected; ¹²⁴Sn's flag was correct.
  - **Wrong comparison.** I wrote that NIST quotes P II "more precisely than" P I, but P I is more precise (15 µeV vs 40 µeV). Corrected.
  - **Claim checked.** "Second-lowest isomer" for ²³⁵ᵐU was first marked as general knowledge, then verified by scanning NUBASE (item 145). The scan also produced item 144.
