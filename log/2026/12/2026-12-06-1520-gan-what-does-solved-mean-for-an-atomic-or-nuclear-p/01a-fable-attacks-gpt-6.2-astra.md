<!-- claude-agent/fable#xhigh · attack · ses_db2f30475ffezYMl1YYovrrbGb · 444 s -->

## Attack on side B's plan (v0.1)

**What I checked.** The plan's repository citations are accurate: `Nuclear Geometry.tex:134`, `trefoil_00_build_step12_bank.py:416,436`, `docs/verification.md`. Its CODATA 2022 citations are accurate too (arXiv:2409.03787 HTML, fetched 2026-12-06): Table 11 items A5/A6/A7, §II.2 neutron mass, eq. 69. I also read CODATA Table 16 and arXiv:2212.13782v5 (RMP 96, 015001). Arithmetic is float64 from CODATA 2022 constants. Not checked: git history (shell denied), He⁺ 1S–2S measurement status and AME2020 rows (web search returned HTTP 402). `repos/AGENTS.md` is empty.

**What the plan gets right.** Receipt as the unit, with derived and cross-checked as flags beside one empirical label. H replay as fitted upstream: CODATA lists A6/A7 as inputs and adjusts additive theory corrections δ_th. Scoring the shift, not the absolute D line. Barring the joint r_d²−r_p² (eq. 69: "mainly" A5). The careful AME wording. Cost kept apart from science.

### BLOCKING

**B1. The pass gate ignores the prediction's own uncertainty, and the first milestone breaks it.** The plan's "worked" D example has no numbers. With them, using the leading size coefficient 1.369 MHz/fm² for 1S–2S and U_r = 30 Hz:

| Target-free radius edition | r_d²−r_p² (fm²) | 1σ input uncertainty on the shift | Residual vs A5-implied 3.82036(41) |
|---|---|---|---|
| μH 2013 + μD 2016: 0.84087(39), 2.12562(78) | 3.8112(34) | 4.6 kHz | 12.5 kHz |
| CODATA 2022 rerun excluding A5: r_d = 2.1266(13), with complete-adjustment r_p | 3.8156(56) | 7.7 kHz | 6.6 kHz |
| RMP 2024 eq. 120: 0.84060(39), 2.12758(78) | 3.8200(7)(30) | 4.6 kHz | 0.5 kHz |

Under `|p−r|+U_r ≤ ε` this gives four failures:

- **The label follows the edition, not the physics.** At ε = 20 kHz all three pass, at 10 kHz two, at 5 kHz one.
- **A pass the inputs cannot support.** At ε = 1 kHz the 2024 edition passes with a 4.6 kHz input uncertainty. That is luck labelled "predicted and tested". The plan guards only the reference side (U_r > ε).
- **The outcome is visible before freezing.** RMP 2024 prints its own comparison with the electronic value ("perfect agreement", eqs. 120–121). One frozen F cannot detect an agent choosing that edition.
- **ε has no anchor.** No downstream use of a hydrogen line exists in this repository. Reduced-mass Rydberg scaling alone misses the shift by 12.7 MHz, so at ε ≥ 13 MHz a method with no nuclear size and no QED earns the top label.

Fix, four lines:

1. F declares U_p (numerical, propagated inputs, named omitted terms). Require U_p + U_r ≤ ε, else `too-uncertain`, decided before reveal. A larger U_p makes passing harder, so "cannot buy a pass" survives.
2. Every target-free edition of a material input is registered and scored; the cell shows each.
3. A declared null predictor must fail at ε, or the label is capped at reproduced.
4. ε comes from a fixed ladder in the standard and attaches to the case, so both theories face the same ε. The plan's unit puts "acceptance test" on the method side.

**B2. "Predicted and tested" requires conditions no agent can meet or verify.**

- **Salted commitments to withheld data.** Every starter reference is a printed table row; A5 appears in CODATA Table 11. Nothing is withheld.
- **"A prediction worker not exposed to A5."** Hosted models have seen it in training, and exposure is invisible to `git log`. The plan concedes its own review "inspected that table".
- **Witness.** `tools/` holds only `gan`, `gold-slot`, `ilk-remote`, `subtree-pull`. `AGENTS.md` leaves pushing to the human, so no external timestamp exists. A second agent's acknowledgement in the same repository adds nothing beyond ancestry.

So either no pilot cell can ever earn the label, or it is granted by waiving conditions, which is a judgment call. The plan itself says public-data tests are "retrospective holdouts, never forecasts", then gives them the forecast label.

Fix: split the label.

- `retrodicted`: public reference. Protection is structural: clean material inputs, a knob inventory, the method hash frozen before any comparison on that reference cluster, null fails, all editions scored.
- `predicted`: reference unavailable to every agent at freeze (human-held, synthetic-blind, or published after a human-pushed freeze).

Checks reduce to `git merge-base --is-ancestor`, an empty `git diff F R -- method inputs contract`, and no earlier compare commit for that lineage and cluster. Keep commitments only for genuinely withheld data, such as blind inverse tests.

**B3. The dependency audit is binary, with no materiality threshold.** The plan says "constants excluding D-line/shift information" and "unknown ancestry blocks predictive credit", yet also "common nuisance calibrations require covariance, not automatic disqualification". Nothing separates the two. In a joint least-squares adjustment every constant is formally downstream of A5; CODATA says A5 links the μH and μD theory. Strictly applied, CODATA R∞, α and m_e/m_p are barred and the agent rebuilds constants from primary papers. Otherwise the rule is waived by judgment.

The leaks are tiny:

- R∞ (1.1e-12) moves the shift by 0.7 Hz.
- CODATA's own no-muonic-data R∞ differs by 1.1e-11, which is 7 Hz.
- m_e/m_p (1.7e-11) moves it by 11 Hz.

The same binary rule makes the H replay "fitted" at every tolerance. At rungs far coarser than R∞'s precision that contamination is immaterial, and the replay could be a genuine retrospective test of the Lamb-shift terms (it needs a pinned clean R∞ from other transitions; unverified here).

Fix: a contaminated input is admissible only if a cited target-free determination exists with |∂p/∂x|·2u_free ≤ ε/10. The test must use u_free, not the adjusted uncertainty. CODATA's r_d²−r_p² uncertainty of 0.00041 fm² maps to 0.56 kHz, which looks immaterial at ε = 10 kHz, yet that number is the target itself.

**B4. Receipts omit the facts the likeliest revisions need.** The plan says a newly required unrecorded fact is "unknown, never retroactively preregistered". Its field list lacks:

- per-input ∂p/∂x, with the target-free alternative and u_free;
- U_p components frozen in F;
- the null value;
- outputs for each registered input edition;
- publication dates of the reference and the inputs;
- a classified inventory of literals and discrete choices.

Adopting any of B1–B3 after the pilots would therefore force re-runs, and a re-run cannot be preregistered again. That breaks the hard constraint that relabelling must not redo measurements. Recording these now costs a few finite-difference runs.

### MINOR

- **M1. Domain rule at n = 2.** Two passes with zero failures bound the pass rate only above 0.05^(1/2) = 0.22. The template's main verb is still "solved", which is the "handful" the task fears. Use "passed on" below about ten independent clusters and print the bound. "Family" is also undefined: A5, A6 and A7 are all MPQ, and CODATA gives r(A6,A7) = 0.7069. Define a cluster as references sharing a primary measurement or campaign.
- **M2. The item-7 audit stops at A = 2.** The "untuned A ≥ 3" results carry selection exposure without fitting:
  - two ⁴He solvers, −25.951 MeV (−8.3 %) and −28.262 MeV (−0.19 %), at `.tex:1451`;
  - Π⁺ "restored" because pure Wigner attraction "falsely binds" ⁵He, at `.tex:1452`;
  - empirical literals `MU_P_EMP`/`MU_N_EMP` (`trefoil_00:53`, used at `:446`) and `RE2_N = -0.11699` (`:52`, used at `:420`, provenance unstated).

  Add a `selection-exposed` flag distinct from `fitted`, and give each solver its own receipt.
- **M3. Misses are filed under `open`.** A preregistered miss sits beside `unmeasured` and `not-run`, which invites re-running until it passes. Make `missed` top-level and permanent. Also state that a lineage is burned for that reference cluster: "a fresh holdout" does not exist on a four-nuclide roster.
- **M4. Ratification line 2 bundles two decisions.** Upstream-fit counting and the witness requirement should be separate choices.
- **M5. No rung is named for the conventional baseline.** A portable code omitting deuteron polarizability carries a bias of roughly 19 kHz on the shift (from memory, unverified). The first honest rung is probably near 100 kHz, where the 5.23 MHz size term is tested at about 2 %. The plan should say this instead of leaving ε open.

VERDICT: BLOCKING
