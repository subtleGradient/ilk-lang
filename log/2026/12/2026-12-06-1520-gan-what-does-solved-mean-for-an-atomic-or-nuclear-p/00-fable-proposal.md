<!-- claude-agent/fable#xhigh · propose · ses_db2fbe13affe3BEpm9mcAGQiBg · 581 s -->

# Proposal (side A): "solved" standard v0, UNRATIFIED

**What I checked.** Task files; upstream `README.md`, `docs/equation-coverage.md`, `Nuclear Geometry/*.py` and `.tex` (read, not run: shell was denied, so no `git log` either). Values fetched 2026-12-06 from NIST CODATA 2022 pages, arXiv:1107.3101, arXiv:2409.03787 and arXiv:2212.13782v5; web search was down. Arithmetic is my own float64. Items marked † are from memory and must be pinned before use.

## 1. Definition (about 140 words)

> Nothing is "solved" per case. The unit is a **receipt**: one frozen method, run once on one case (observable × system × stated domain) against one pinned reference, with inputs, uncertainty budget, accuracy target and cost budget committed before the comparison. A receipt stores facts only (value, uncertainties, pull, cost, input provenance, commit hashes). Its **label is computed** from those facts by a versioned rule, so ratification can change labels without re-running anything. Evidence types are separate columns, never summed and never promoted: derivation, code cross-check, fit, reproduction, retrodiction, prediction. A preregistered miss is a permanent result, not a gap. The word "solved" is reserved for one sentence form about a **domain**: a named frozen method met a stated accuracy and cost on a stated number of independent holdout cases as of a date, listing what was fitted, missed and left open.

| Label | Necessary conditions | Does NOT claim |
|---|---|---|
| `derived` | Formal proof or closed form; hypotheses and axioms listed | Any number; anything about nature |
| `cross-checked` | Two implementations sharing no code agree under one model to δ_num | That the model is right |
| `fitted` | A method parameter was tuned on this reference or its closure | Any test; the residual measures the optimizer |
| `reproduced` | Inside tolerance, but a material input is contaminated, or method/knobs/tolerance were fixed after this reference was compared, or the null baseline also passes | Predictive credit |
| `retrodicted` | Preregistered (§3); clean inputs (§4); method hash already frozen on another case; null fails; inside tolerance; reference published before the freeze | That the method's builders were blind |
| `predicted` | As above, but reference published after an externally timestamped freeze | Coverage beyond this cell |
| `missed` | Preregistered, outside tolerance; permanent | That the theory fails elsewhere |
| `open:<reason>` | `not-run`, `no-route`, `unmeasured`, `too-uncertain`, `underdetermined`, `not-reproduced` | Pass or failure |

The seed's "predicted and tested" becomes `retrodicted` ∪ `predicted`. A cell shows every live label; `missed` is never hidden by a later pass.

**Where I depart from the orchestrator's prior:**
- Labels are computed, not stored.
- `missed` is a top-level label; under `open` it invites re-running until it passes.
- `prereg-violated` is a demotion to `reproduced`, not a reason code.
- Cost is a separate column (`within_budget`), not part of the evidence label.
- `max(k·u_ref, u_theory)` lets a method buy a pass by declaring a large u_theory (§4).
- "H 1S–2S can only ever be reproduced" holds only near R∞'s own precision (§4).

## 2. Edge cases

1. **QED for H 1S–2S with CODATA inputs:** `reproduced` wherever R∞ or r_p is material (roughly ≤1e-11). At coarser rungs the contamination is immaterial and preregistration plus the null test decide; never `predicted`.
2. **Muonic or scattering radius → electronic line:** eligible for `retrodicted` or `missed`. The radius's source edition is a frozen input, and the radius itself earns no credit.
3. **Closed form vs independent solver:** `cross-checked`; required before any comparison.
4. **Potential fitted to B_d reproducing B_d:** `fitted`.
5. **Zero-parameter clean miss:** `missed`. A repaired method earns at most `reproduced` on that reference cluster.
6. **Tolerance chosen after the number:** `reproduced` at best, and not upgradable.
7. **Lean identity, no number:** `derived`; the empirical cell is unchanged (often `open:no-route`).
8. **Indistinguishable candidates:** the answer is the candidate set and the identification cell is `open:underdetermined`. The inference method is scored separately on whether its reported set contains the truth on fixtures.

## 3. Preregistration checklist

Agents already know famous values, so references are not hidden. The protection is structural. Paths are provisional until `task-nuclear-solution-standard` fixes them.

1. **CASE commit** (`Nuclear-Stage: case`): observable, output form, reference (value, u, source, edition, date), null predictor, reference-cluster id.
2. **METHOD commit:** code, knob inventory and a `cross-checked` receipt at δ_num ≤ tol/10. Every literal and discrete choice in the inventory is one of derived, sourced, convergence, tuned-on-X or unexplained; unexplained counts as tuned. Method hash = git tree hash.
3. **FREEZE commit**, touching only `contract.toml`: case hash, method hash, input ids with dependency audit, u_th with its omitted-terms formula, ε_use, k, gas and wall budgets, host, run command, declared sensitivity variants.
4. **RUN commit:** raw output from a checkout of FREEZE, with the runner copying only manifest inputs (no reference files).
5. **COMPARE commit:** receipt written by the shared comparer, never by method code.
6. **Reviewer checks:**
   - `git merge-base --is-ancestor FREEZE RUN` and likewise RUN → COMPARE (ancestry, not dates).
   - `git diff FREEZE COMPARE -- <method> <inputs> <contract>` is empty.
   - `git show --stat FREEZE` touches one file.
   - `git log --grep 'Nuclear-Case: X'` shows no earlier compare for this lineage or cluster.
   - Replay from FREEZE reproduces RUN.
7. **Violation:** any failed check, or a reference edited after freeze. The receipt is demoted to `reproduced` or `open:not-reproduced` and stays in history.
8. **After a miss:** the new method hash carries `supersedes` and can earn retrodiction only on clusters its lineage has not compared.
9. **One exception:** a defect proven by a reference-free failing test committed with the fix, with a byte-identical contract, keeps its class as `attempt: 2`. Both attempts are shown.
10. **`predicted`** additionally needs the freeze pushed by the human (or otherwise externally timestamped) before the measurement is published.

## 4. Tolerance and independence

**Tolerance.** The contract declares u_num, u_in (propagated clean inputs) and u_th (size of named omitted terms). u_pred is their quadrature sum.
- **Consistency:** |v − r| ≤ k·√(u_pred² + u_ref²), with k = 2. The pull is stored, so any k can be applied later.
- **Sharpness:** u_pred ≤ ε_use, quoted on the part of the observable not carried in by measured inputs. Otherwise `open:too-uncertain`.
- **Skill:** the null predictor must fail the same test, or the label is capped at `reproduced`.
- **When u_ref ≪ u_pred:** the claim is "to ε" with `gap = u_pred/u_ref` printed. No rung has to reach the reference.

**Independence.** Each input lists `determined_by` quantities from its source's published input table. Adjusted compilations (CODATA, AME) inherit their whole table, and unknown provenance counts as contaminated. Closure is at quantity level and includes linear relatives (isotope shift ↔ the two lines; mass difference ↔ binding energy). A contaminated input is immaterial only if a cited clean determination exists with |∂v/∂x|·u_clean ≤ tol/10. References linked by a shared measurement form one cluster, which counts as one test.

**Worked example: H 1S–2S.** Reference 2 466 061 413 187 035(10) Hz (Parthey 2011).
- Dirac + reduced mass with CODATA 2022 R∞, α and m_p/m_e gives +7.105 GHz (+2.88e-6); the gap is about 7e8.
- CODATA 2022 lists this line as an input, so R∞ is contaminated.
- Clean R∞ values from other transitions exist near 1e-11 (Beyer 2017†), so at ε = 3e-6 the contamination is immaterial.
- As the method's first case it is `reproduced` to 3e-6. Had ε been declared as 1e-6 it would be `open:not-reproduced`.
- At a 1e-12 rung R∞ and r_p are material, and the prior's "reproduced only" is right there.

**Worked example: D.** The observable is Δ = f_D − f_H = 670 994 334 606(15) Hz, which is a listed CODATA 2022 input.
- **Why not the absolute line:** f_H × μ_D/μ_H hits f_D to 7.7e-9 while missing Δ by 18.95 MHz (2.8e-5). So accuracy is quoted on Δ and that scaling is the null.
- **Forbidden inputs:** CODATA R∞, r_p and r_d. CODATA 2022 gives r_d² − r_p² = 3.8206 fm², which restates the electronic 3.8207(3).
- **Allowed inputs:** f_H, single-experiment Penning-trap masses, non-hydrogen α, and muonic r_p and r_d.
- **Rungs:** Dirac + reduced mass misses Δ by +20.9 MHz, no better than the null. A 100 kHz rung tests the 5.23 MHz size term. A 5 kHz rung separates the muonic editions:

| Muonic radii edition | r_d² − r_p² (fm²) | Error on Δ | Pull | Label at k = 2 |
|---|---|---|---|---|
| 2013/2016: 0.84087(39), 2.12562(78) | 3.8112(34) | −13.0 kHz | −2.8 | `missed` |
| 2024 (RMP 96, 015001): 0.84060(39), 2.12758(78) | 3.8200(7)(30) | −1.0 kHz | −0.2 | `retrodicted` |

The edition alone flips the label. So it must be frozen and both declared as a sensitivity pair. The 2024 pass is `retrodicted` because that paper compares itself with the electronic value.

**AME†.** The neutron mass derives from the ¹H(n,γ) γ ray, so "B_d from masses" and "from the γ ray" are one cluster. m_n is contaminated by B_d but immaterial inside a kinetic-energy operator.

## 5. Domain rule

The roster and a holdout rule (`sha256(roster_id‖case_id)` below a threshold) are committed before the method freeze. A domain sentence needs all of:
- one method hash and one input policy frozen before any holdout comparison;
- n ≥ 10 holdout **clusters**, not cells;
- zero `missed`;
- every holdout within gas and wall budgets on a named host.

The four-nuclide starter roster can therefore support only enumerated claims.

> "As of ⟨date⟩ (rule v⟨N⟩), ⟨domain⟩ is solved to ε = ⟨ε⟩ (k = ⟨k⟩) at ≤ ⟨G⟩ gas (schedule v⟨S⟩) and ≤ ⟨T⟩ s on ⟨host⟩ by ⟨method⟩@⟨hash⟩ with inputs ⟨policy⟩@⟨hash⟩, meaning exactly: ⟨n⟩ of ⟨n⟩ independent holdout cases of roster ⟨R⟩@⟨hash⟩ ⟨retrodicted|predicted⟩; 95 % lower bound on the pass rate ⟨0.05^(1/n)⟩. Fitted: ⟨…⟩. Missed: ⟨…⟩. Open: ⟨…⟩."

The bound is 0.74 for n = 10, 0.90 for 29 and 0.95 for 59. A lint fails any "solved" outside this template.

## 6. Receipt fields

- **Identity:** case id and hash, method id and tree hash, `supersedes`, attempt, upstream revision and cited equation or script lines.
- **Commits:** case, method, freeze, run and compare SHAs; external timestamp.
- **Inputs**, each with: value, u, source, edition, date, `determined_by[]`, clean/contaminated, clean substitute, ∂v/∂x·u.
- **Knob inventory.**
- **Result:** v, output form, u_num, u_in, u_th and its formula, ε_use, k.
- **Reference:** value, u, source, edition, publication date, quantity id, cluster id, alternates.
- **Comparison facts:** v − r, pull, null value and null pull, gap.
- **Exposure facts,** as booleans with evidence.
- **Cost:** gas counter vector and schedule version, modelled fraction, cold and warm wall time, host, compiler, precision, threads, budgets.
- **Replay:** command, environment lock, raw-output hash.
- **Cached label and rule version** (never authoritative).

## 7. asymmetric-tensor, same rule

A route is "upstream's" only if each step cites cb149d3. Local additions make it `at+local`, credited to neither side.

- **H 1S–2S:** no route. `rydberg_energy_quantization` is a conditional implication with real-valued n and no binding energy (`docs/equation-coverage.md:480`). That gives `derived` plus `open:no-route`.
- **Deuteron B:** `fitted`. `trefoil_00_build_step12_bank.py:416` root-finds G_S on −2.22457 MeV and `:436` finds C_FB on a_np. Conventional realistic NN potentials fit B_d too†, so they are `fitted` as well.
- **³H, ³He, ⁴He:** transfer tests for both theories. Upstream reports ⁴He at −25.95 MeV (CG, −8.3 %) and −28.24 MeV (GCM/LOCV, −0.19 %) (`.tex:1451,1478`). That is two receipts, and a replay is at most `reproduced`.
- **Literals to classify:** `R_EP`, `RE2_N`, `MU_*_EMP` (`trefoil_00:51–53`), `trefoil_04:3493–3498`, and the embedded base85 banks.

## 8. Ratification: five choices, recommended first

1. Per-receipt computed labels with no case-level "solved", versus a single gate.
2. Split "predicted and tested" into `retrodicted` and `predicted`, versus one label with a mandatory qualifier.
3. Pass means |pull| ≤ 2 plus sharpness plus null baseline, versus k = 3 or no null test.
4. One disclosed re-run after a reference-free-proven defect, versus every re-run demoted.
5. Domain sentence needs ≥ 10 passing independent clusters with the bound printed, versus banning "solved" outright.

## 9. Falsifiers, first step, success check

**Assumptions.** Git ancestry is trusted and dates are not. The runner can sandbox reference files. Clean single-experiment inputs exist for the starter roster.

**The standard is wrong if, after the pilots:**
- **Too strict:** no receipt above `reproduced` for either theory despite clean inputs, or an audit costs more than its calculation.
- **Too lax:** a `retrodicted` receipt survives deleting the physics it claims to test (for example the size term).
- **Not mechanical:** two agents compute different labels from the same receipt.
- **Unworkable:** ordering cannot be verified from `git log` in five minutes, or any rule change needs a re-run.
- **Miscalibrated:** across ≥ 10 receipts all |z| < 0.3, or more than 30 % exceed 2.
- **Biased:** the knob inventory demotes upstream but not equally post-hoc conventional code.

**Cheapest first step.** Write `label.py` as a pure function from receipt and rule to label, with one hand-written fixture per §2 edge case plus the two muonic-edition receipts.

**Success check.** The fixtures yield the §2 labels. Editing only `rule.toml` from k = 2 to k = 3 flips exactly the pull-2.8 fixture from `missed` to `retrodicted`, with no receipt touched.

VERDICT: PROPOSAL
