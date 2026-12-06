You are side B (gpt-6.2-astra); the other side is fable.

ROLE: attacker. Below is the QUESTION and the OTHER SIDE'S current plan. Attack it, quads-prep style:
1. Falsification: facts, files or published measurements that contradict it (check them; cite them).
2. Stress test: what-ifs and edge cases that break it (be creative, then judge which are real).
3. Practical and stakeholder audit: will it actually run on the available hardware and budget, and will the intent
   holder accept it? Name unstated fears or trust objections if they would sink it.
Rank objections as BLOCKING (the plan is wrong or unsafe to act on until fixed) or MINOR. Say what the plan gets
right too, briefly. End with exactly one line: VERDICT: BLOCKING  or  VERDICT: NO-BLOCKING-OBJECTIONS

Repository root: /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear. Run directory (read-only for you): /home/tom/Work/tries/2026-12-05-assembly-code-wt/nuclear/log/2026/12/2026-12-06-1520-gan-what-does-solved-mean-for-an-atomic-or-nuclear-p.

Your final message must contain your complete reply; it is saved verbatim.


===== QUESTION =====
# What does "solved" mean for an atomic or nuclear physics problem in this repository?

Task: `.tasks/task-nuclear-define-solved.md` (read it; it holds the intent holder's seed game plan, which they
liked for its progressive shape). The answer becomes the UNRATIFIED working standard for every nuclear task in
`.tasks/task-nuclear-*.md` until the intent holder ratifies or revises it.

## Decision needed

A ratification-ready definition of "solved", short enough that one person can approve or amend it in five minutes,
plus the operating rules that make it checkable by an agent without further judgment calls:

1. Is "solved" a single gate, or separate claims per evidence type (formal derivation, numerical reproduction,
   fit, independent prediction)? What exactly is the unit a label attaches to (case? case × method? observable ×
   domain × accuracy × cost)?
2. The closed label set and the rule for assigning each label. The seed has **reproduced**, **fitted**,
   **predicted and tested**, **open**. Is that set complete and unambiguous? Decide at least these edge cases:
   - a first-principles conventional calculation (e.g. Dirac + recoil + QED for H 1S–2S) whose inputs (Rydberg
     constant, proton radius, alpha) were themselves extracted by CODATA from data that include the very
     transition being "predicted";
   - a calculation that uses a nuclear charge radius measured by a different experiment (muonic atoms, electron
     scattering) to predict an electronic line;
   - a closed-form result checked against an independent numerical solver under the same model (agreement of two
     codes, no measurement involved);
   - a potential model whose parameters were fitted to the deuteron binding energy and then "reproduces" it;
   - a framework formula with zero free parameters that lands outside tolerance (a clean miss);
   - a result inside tolerance where the tolerance was chosen after seeing the number;
   - a Lean theorem that proves an algebraic identity under physical hypotheses, with no number computed;
   - "the measurements cannot distinguish the candidates" in an inverse problem.
3. What "preregistered" means operationally in a git repository worked by agents (what is committed, in what
   order, what counts as a violation, what happens to a result after a violation, whether a re-run after fixing
   a bug is still a prediction).
4. How tolerance is set before comparison: relative to experimental uncertainty, to the method's own stated
   theory uncertainty, or to a declared use-driven accuracy target? What if the reference is 1e-15 relative
   (H 1S–2S) and no portable baseline can get near it?
5. What "independent" means for the reference measurement, and how a dependency audit of inputs is recorded
   (e.g. CODATA Rydberg depends on H 1S–2S; the AME mass of the deuteron depends on the n–p capture gamma).
6. When a *domain* (not a case) may be called solved to a stated accuracy: how many independent cases, what
   holdout rule, what cost (gas and wall-time) condition on available hardware, and what wording prevents a
   handful of passing cells from being read as blanket coverage.
7. How conventional physics and asymmetric-tensor (`repos/asymmetric-tensor/`, subtree of upstream
   `cb149d3ba7d35b41749ba769be4ae56bf76b13db`) are held to the same rule, including when the upstream supplies
   no route to the observable, or supplies one only through parameters tuned on the same data.
8. What relabelling on ratification is allowed to do: it may change labels; it should not force measurements to
   be redone. What must each receipt record now so that any plausible revision of the rule can be applied later
   without re-running?

## My prior (the orchestrator's; attack it)

- Not a single gate. A label attaches to a **receipt**: (case = observable × system × stated domain, method,
  frozen inputs, tolerance, reference). Coverage is reported as a matrix of cells, never as a count of passes.
- Evidence types are tracked as separate columns, never summed: `derivation` (formal or closed-form, conditional
  on stated hypotheses), `cross-check` (two independent codes agree under one model; says nothing about nature),
  `reproduced` (agrees with a reference that the inputs or method selection could have seen), `fitted`
  (a parameter was tuned to this target or to data that determine it), `predicted and tested` (inputs, method,
  tolerance and reference frozen in a commit that precedes the comparison commit; reference not in the
  dependency closure of the inputs; inside tolerance), `open` with a mandatory reason code (`missed`,
  `too-uncertain`, `unmeasured`, `no-route`, `not-run`, `prereg-violated`).
- I expect the hardest part to be the dependency audit: nearly every "first-principles" atomic calculation uses
  CODATA constants adjusted against hydrogen spectroscopy. My prior is that H 1S–2S can therefore only ever be
  **reproduced** with CODATA inputs, and the genuine tests are differences and transfers (H→D isotope shift using
  a radius difference from muonic atoms, or predicting D 1S–2S from H 1S–2S plus mass ratios from Penning traps).
- Tolerance: declared per receipt as max(k × reference uncertainty, method's declared theory uncertainty), with a
  separate, also preregistered, "use" accuracy target; a result can be "inside method uncertainty but short of the
  use target", which is reported as such rather than as solved.
- A domain is "solved to accuracy ε at cost C" only when a method frozen before seeing the holdout meets ε and C
  on every case of a declared holdout drawn by a stated rule, and the statement always carries its ε, C, roster
  and date. I would not use the bare word "solved" anywhere without those qualifiers.
- Both theories go through the same receipt template; "no route" is a first-class outcome for either.

## Hard constraints

- Agents do the work; the human ratifies. Rules must be mechanically checkable from git history and receipts.
- Available hardware: cake (M4 mac mini), tosh (i7-7700K, GTX 1080, 32 GB), gold (M1 Air, last resort). No
  cluster. Portable C99/NumPy baselines; gas (abstract operation count) and wall time both recorded.
- Never invent a measurement or citation. Published values carry source, edition, uncertainty.
- Keep conditional mathematics, fitted numbers and independent tests apart for both theories.
- The definition must not need rework of measurements if the human later changes labels or thresholds.
- Starter roster and order are in the task file (¹H, ²H, ³He, ⁴He; one-electron line → isotope differences →
  second electron → nuclear properties). The first milestone is: replay H 1S–2S, freeze inputs and tolerance for
  D without using its line or a radius extracted from it, predict it, report the isotope shift.

## Evidence available

- `.tasks/task-nuclear-define-solved.md` (seed rule and game plan), the other `.tasks/task-nuclear-*.md`.
- `repos/asymmetric-tensor/README.md` and `docs/` (the upstream's own separation of formal results from physical
  claims), `repos/asymmetric-tensor/Nuclear Geometry/` (a manuscript and Python scripts for nuclear binding
  energies and radii; check what is fitted there before answering item 7).
- Published practice you can cite: CODATA adjustment (which data determine R∞ and r_p), AME2020 mass evaluation,
  preregistration practice in other fields, blind analyses in particle physics.

## The answer must contain

1. The definition (≤ 150 words) and the label table (label, necessary conditions, what it does NOT claim).
2. A decision for each edge case in item 2, one line each.
3. The preregistration protocol as a numbered checklist an agent can follow and a reviewer can verify with
   `git log`.
4. The tolerance rule and the independence/dependency-audit rule, with the H 1S–2S and D 1S–2S examples worked.
5. The domain-level rule and the exact sentence template for a coverage claim.
6. The list of fields every receipt must record so later relabelling needs no re-run.
7. A five-line ratification proposal for the human: the choices they are actually making, with the recommended
   option first.
8. What would falsify this standard (signs, after the pilots, that it is too strict, too lax or unworkable).



===== CONTEXT FILE .tasks/task-nuclear-define-solved.md =====
---
id: task-nuclear-define-solved
level: low
status: in-progress
blocked_by: ["task-needs-attention-2026-12-06"]
---

# Define what “solved” means for an atomic or nuclear problem

Proposed acceptance rule to ratify: a case is solved for a declared observable,
input domain and use when its answer is reproducible, meets a tolerance or
uncertainty criterion fixed in advance against independent evidence, and has
documented assumptions and failure modes. Accepted answers may be a value, a
range, several equivalent solutions, or a distribution, as appropriate.

Track formal derivation, numerical agreement, and independent prediction as
separate evidence. A lookup or fit can pass a reproduction case. Predictive
credit requires measurements excluded from fitting and method selection.
“Underdetermined” is a valid reported outcome if the measurements cannot
distinguish candidates. Track coverage by observable and domain so a handful
of passing examples cannot be read as blanket coverage.

## Seed game plan (from the 2026-12-06 planning conversation; the intent holder liked the progressive shape)

Solve one aspect of a small "starter" set at a time, then widen: one case to get a calculation working, the same
observable across the roster to test transfer, then a new observable on the same familiar cases.

Starter roster: ¹H, ²H, ³He, ⁴He (as atoms, ions or bare nuclei, to vary one piece of physics at a time).

1. One electron, one line: 1S–2S in H, then D, then ³He⁺/⁴He⁺ where an independent measurement exists.
2. Isotope differences: the H–D shift, and the helium isotope shift where data permit (absolutes can agree while
   the much smaller difference is wrong).
3. Second electron: first ionization energy of neutral ⁴He, then the ³He–⁴He difference.
4. Properties of the nucleus itself: deuteron binding energy, then ³He/⁴He binding energies and charge radii.

Cells with no meaningful observable or no independent measurement are recorded as open tests, not passes or
failures. Before each run, freeze the exact quantity, permitted inputs, reference and uncertainty, accuracy target
and compute budget (gas and wall time). Labels: **reproduced**, **fitted** (no predictive credit for that target),
**predicted and tested** (inputs and tolerance fixed before comparison, independent measurement, inside tolerance),
**open** (missed, too uncertain, unmeasured, or no applicable prediction; say which). Run the conventional model and
asymmetric-tensor on the same observable and reference; an input taken from measurement (e.g. a radius) earns no
credit for predicting it. A round is complete when every applicable starter cell has a replayable result or a
documented gap; a domain is solved to a stated accuracy only when a frozen method meets preregistered accuracy and
cost targets on independent cases. Then: one well-measured unstable light nuclide; blind inverse tests; and, for
new stable nuclides, a historical blind test with a frozen data cutoff, defining "stable against what" first.
First milestone: replay hydrogen 1S–2S, freeze inputs and tolerance for deuterium without using its line or a
radius extracted from it, predict it, and report the isotope shift (related evidence, not two independent wins).

Done when the intent holder ratifies or revises this rule, including whether
`solved` is a single gate or separate claims for those evidence types. Record
the decision in the solution-document standard.



===== OTHER SIDE'S PLAN =====
## Ledger

| # | Objection | Result |
|---|---|---|
| 1 | A pass does not imply the advertised accuracy | **Conceded, fixed.** I reproduced the counter-example (threshold 2.0001 Hz, error 1.9 Hz, target 1 Hz). The outcome is now the observed error against a frozen ε. The z-score is reported, never gating. No rule edit can turn a frozen miss into a hit. |
| 2 | Independence waiver tests the wrong quantity | **Conceded, fixed.** Credited runs use target-excluded direct inputs, audited by measurement ID and equation. Wrong facts withdrawn: A8 is 2S–4P and is not an R∞ on its own; Eq. 69 is 3.82036(41) fm²; recoil α uses R∞; RMP 2024 reduces its data with CODATA 2018 constants (§II, verified). My two edition rows were sensitivities, not receipts. **Kept:** a bound for indirect edges, now on actual displacement; with no bound at all, every constant in a joint adjustment is barred. |
| 3 | Git protocol cannot implement its classes | **Conceded, fixed.** CASE holds a reference rule, not a value; prospective runs are witnessed before disclosure; "frozen on another case" is dropped; the post-run bug-fix exception is withdrawn. **Rebutted in part:** "cap target-directed development" needs a mechanical proxy, so I use knob inventory, lineage and recorded exposure facts. |
| 4 | Receipts cannot support re-scoring | **Conceded, fixed.** Receipts store covariance, unrounded joint values, signed sensitivities and uncertainty types. Inverse tests are scored on a frozen universe with abstention. The no-re-run promise covers recorded evidence only. |
| 5 | Domain confidence bound | **Conceded.** The bound is dropped, clusters are formed before the split, and replacements are forbidden. **Kept:** ten clusters as a policy floor for the word "solved". |
| 6 | Null result inside the label | **Conceded.** Null skill is reported beside the label. Provenance and outcome are separate, so a fitted method can miss. |
| 7 | Mandatory duplicate solver | **Conceded.** `trefoil_03:34–36` does import SciPy. |

# Proposal (side A): "solved" standard v1, UNRATIFIED

**What I checked.** I read the task files, `nuclear/refs/codata22-hydrogen-theory.md` (C22 below; Table XI rows A5–A9, r(A6,A7) = 0.7069, Eq. 69), arXiv:2212.13782v5 §II, Table 1 and Eqs. 120–121 (fetched 2026-12-06), and the upstream files cited in §7. Arithmetic is my own, from C22 Eqs. 30, 31, 50 and 55.

**Not checked.**
- AME2020 rows.
- C22 Table XIII beyond r(A6,A7): the local transcription has `@@TABLE_XIII_A@@` placeholders there.
- Any timing on cake or tosh.
- Items marked †, which are from memory and must be pinned before use.

## 1. Definition (about 140 words)

> Nothing is "solved" per case. The unit is a **receipt**: one frozen method run on one case (observable × system × domain) against one reference measurement, with inputs, accuracy rungs, uncertainty budget and cost budget committed before the run. A receipt stores facts only. Three things are computed from those facts and reported side by side, never merged: **provenance** (was the target fitted, exposed or held out), **outcome** (did the observed error meet each frozen accuracy rung) and **cost**. Formal derivations and code cross-checks are separate flags that say nothing about nature. A preregistered miss is permanent. A rule change may re-read stored facts but can never turn a frozen-threshold miss into a hit. "Solved" appears only in one sentence form about a **domain**: a named frozen method met a stated accuracy and cost on every enumerated held-out case, as of a date.

**Provenance** is the first of these that applies:
- `fit`: a parameter of the method or of a direct input was estimated from a measurement in the target cluster, locally or upstream. Joint adjustments count.
- `exposed`: any of a direct input that is not target-excluded, an incomplete audit, an unexplained knob, a lineage already run on this cluster, or a failed check in §3.
- `retro`: none of the above, and the reference was public at freeze.
- `prospective`: as `retro`, but the reference did not exist publicly when the run was externally witnessed.

**Outcome** is computed per frozen rung ε, with U = 2u:
- `hit` if |v − r| + U_ref ≤ ε;
- `miss` if |v − r| − U_ref > ε;
- `unresolved` otherwise.

| Label | Conditions | Does NOT claim |
|---|---|---|
| `derived` (flag) | Proof or closed form, with hypotheses listed | Any number; anything about nature |
| `cross-checked` (flag) | Independent implementations agree under one model | That the model is right |
| `fitted` / `fit-failed` | `fit` with hit / miss | Any test |
| `reproduced` / `not-reproduced` | `exposed` with hit / miss | Predictive credit |
| `retrodicted` / `missed` | `retro` with hit / miss | That anyone was blind to the reference |
| `predicted` / `missed` | `prospective` with hit / miss | Coverage beyond this cell |
| `open:<reason>` | `not-run`, `no-route`, `unmeasured`, `unresolved`, `unsupported`, `underdetermined` | Pass or failure |

## 2. Edge cases

1. **QED H 1S–2S with CODATA inputs:** `fitted` or `fit-failed` at every rung, because R∞'s closure contains A6 and A7. Test credit needs the ratio form in §4.
2. **Muonic or scattering radius → electronic line:** eligible for `retrodicted` or `missed`, conditional on the radius edition. Every published edition is registered and scored, and the radius earns no credit.
3. **Closed form vs independent solver:** `cross-checked`.
4. **Potential fitted to B_d:** `fitted`, or `fit-failed` if it somehow misses.
5. **Zero-parameter clean miss:** `missed`, permanently. Later variants of that lineage are `exposed` on that cluster.
6. **Tolerance chosen after the number:** `exposed`, so `reproduced` at best.
7. **Lean identity, no number:** `derived`. The empirical cell is unchanged.
8. **Indistinguishable candidates:** the answer is the candidate set and the identification cell is `open:underdetermined`. The inference method is its own case, scored by a frozen rule over a frozen candidate universe. Fixtures include ambiguous and out-of-model ones, with set-size and abstention penalties, so "list everything" scores worst.

## 3. Preregistration checklist

Paths are provisional until `task-nuclear-solution-standard`. Commits carry `Nuclear-Stage:` and `Nuclear-Case:` trailers.

1. **CASE:** observable, units, output form, ε rungs (the same for every method), null predictor, cluster id, and a reference **rule** (quantity, admissible source, tie-break). A public benchmark names its measurement ID and sets `reference_public_at_freeze`.
2. **METHOD:** code, a knob inventory and a reference-free validation suite (limits, convergence, and a second implementation where one exists). Every literal and discrete choice in the inventory is classed as derived, sourced, convergence, tuned-on-X or unexplained.
3. **FREEZE**, touching only `contract.toml`: case hash, method tree hash, input measurement IDs and audit, registered input editions, U_pred budget with types and correlations, k, gas and wall budgets, host, command. The validation suite must be green at this hash.
4. **RUN:** unrounded outputs for every registered edition, with sensitivities, from a checkout of FREEZE. The runner copies only manifest inputs. From here the result is known.
5. **WITNESS** (prospective only): the human pushes RUN, or its hash is timestamped externally, before the measurement is published. A REFERENCE commit then fetches the value under the CASE rule.
6. **COMPARE:** the receipt is written by the shared comparer, never by method code.
7. **Reviewer checks:**
   - `git merge-base --is-ancestor` FREEZE → RUN → COMPARE.
   - `git diff FREEZE COMPARE -- <method> <inputs> <contract>` is empty.
   - `git show --stat FREEZE` touches one file.
   - `git log --grep 'Nuclear-Case: X'` shows no earlier RUN of this lineage on this cluster.
   - Replay from FREEZE reproduces the RUN hash.
8. **Violation:** provenance becomes `exposed`, and the receipt stays.
9. **Bug found after RUN:** attempt 1 stands. The fix is a new hash and contract with `supersedes`. It is `exposed` on this cluster and eligible on untouched ones. Bugs caught by the validation suite before RUN cost nothing.
10. **Limit:** ancestry proves order, not blindness. Exposure facts (§6) are recorded separately.

## 4. Tolerance and independence

**Tolerance.**
- ε is absolute, in physical units, on a ladder attached to the case. It is chosen for what each rung physically tests, never from the method's own uncertainty.
- A rung with U_pred > ε is `open:unsupported`, decided at freeze. U_pred combines numerical, input and omitted-term parts with recorded correlations; deterministic bounds add linearly.
- z = (v − r)/σ, with σ² = Var(v) + Var(r) − 2Cov(v, r), is reported beside the outcome. A hit with |z| > k is tagged `overconfident`.
- The null predictor's error is printed beside every outcome. A rung the null also hits is tagged `non-discriminating`; the label is unchanged.
- No rung has to reach the reference. The claim is "to ε", with ε/U_ref printed.

**Independence.**
- Edges are recorded by measurement ID and observational equation (`C22:A5 = ν_D − ν_H`). The target cluster is the reference, earlier measurements of the same quantity, and anything built linearly from them.
- Direct inputs in a credited run must have a closure that excludes the cluster. An adjusted compilation inherits every datum of its adjustment. The same method run on compilation values is kept as a companion receipt.
- An indirect edge is a constant used inside a cited source's own reduction. It is closed by |∂v/∂x|·|∂x/∂c|·(|c_used − c_free| + 2u_free), added linearly to U_pred. With no bound available, provenance is `exposed`.
- A cell counts as passed at a rung only if every registered edition hits. "Latest edition only" would be a relabel, because all outputs are stored.

**Worked example: H 1S–2S.** Reference A6 = 2 466 061 413 187 035(10) Hz; A7 is in the same cluster. Proposed rungs: 25, 5 and 1 GHz. The method is Dirac plus reduced mass (C22 Eq. 30).

| Receipt | Form | v − r | Null error | Provenance |
|---|---|---|---|---|
| H-a | Absolute, CODATA 2022 R∞ | +7.128 GHz (2.89e-6) | — | `fit` |
| H-b | ν(A8, 2S–4P) × theory ratio | +2.951 GHz (1.20e-6) | +22.3 GHz | eligible `retro` |
| H-c | ν(A9, 1S–3S) × theory ratio | +0.495 GHz (2.0e-7) | +3.23 GHz | eligible `retro` |

- H-a is `fitted` at 25 GHz and `fit-failed` at 5 GHz. It calibrates the pipeline and nothing else.
- In H-b and H-c, R∞ cancels. The 25 GHz rung is non-discriminating for both.
- I computed these numbers in this debate, so the pilot must register both anchors and all rungs.
- The A8–A6 correlation must be pinned from C22 Table XIII before freeze.

**Worked example: D.** Reference A5 = 670 994 334 606(15) Hz. The output is the pair (Δ̂, f̂_D = ν(A6) + Δ̂). It is scored once, on Δ; f̂_D is reported as conditional on A6. Proposed rungs: 10 MHz, 1 MHz, 100 kHz and 10 kHz.

- **Null** (reduced-mass scaling of A6): +18.951 MHz.
- **Dirac plus reduced mass** (Eqs. 30–31, ratio form): +7.808 MHz. It hits 10 MHz, where the null misses.
- **Size term:** −1.3706 MHz/fm², so about −5.24 MHz.
- **Deuteron polarizability** (Eq. 55): +19.06 kHz. A baseline without it cannot support the 10 kHz rung.
- **Forbidden direct inputs:** every CODATA-adjusted value, since A5 is in the adjustment. That covers R∞, r_p, r_d, the mass ratios, and Eq. 69, which C22 says is determined "mainly" by A5. Recoil α is also out.
- **Direct inputs to pin:** A6; the μH and μD Lamb shifts (C22 rows C1 and C3) with a frozen theory edition; single-experiment Penning-trap masses†; an a_e-based α†.
- **Indirect edge:** the RMP 2024 reduction uses CODATA 2018 constants.
- **Registered editions:** 2013/2016 radii give 3.8112 fm²; RMP 2024 Eq. 120 gives 3.8200(7)(30) fm². They differ by 12.1 kHz on Δ and each has U_pred of about 9 kHz, so at most one can hit 10 kHz. The first rung both can hit is 100 kHz.
- **Exposure:** Eqs. 120–121 print the comparison with the electronic value, recorded as `source_compares_with_target`.
- **Status:** these are sensitivities. No label exists until a frozen forward run does.

**Binding energies.** C22 §II.2 derives the neutron mass from the deuteron binding energy, so "B_d from masses" and "B_d from the capture γ" are one cluster.

## 5. Domain rule

1. Freeze an enumerated eligible roster by predicate.
2. Cluster cases by shared measurement IDs, then split clusters into development and holdout with seed = roster commit SHA. No replacements and no post-run exclusions.
3. Freeze one method hash and one input policy before any holdout RUN.
4. Every holdout cluster must be `retrodicted` or `predicted` at the domain ε, within both budgets on the named host.
5. Below ten holdout clusters the verb is "passed on". Ten is a policy floor, not a statistical claim. No population bound is printed unless the roster was a committed random draw from an enumerated population.

> "As of ⟨date⟩ (rule v⟨N⟩), ⟨method⟩@⟨hash⟩ with inputs ⟨policy⟩@⟨hash⟩ ⟨solved | passed on⟩ ⟨observable, domain⟩ to ε = ⟨ε⟩ at ≤ ⟨G⟩ gas (schedule v⟨S⟩) and ≤ ⟨T⟩ s on ⟨host⟩, meaning exactly: ⟨n⟩ of ⟨n⟩ held-out clusters of roster ⟨R⟩@⟨hash⟩ ⟨retrodicted | predicted⟩; the null baseline hit ⟨m⟩ of ⟨n⟩. Fitted: ⟨…⟩. Missed: ⟨…⟩. Open: ⟨…⟩. Nothing outside this roster is claimed."

A lint fails any "solved" outside this template. The four-nuclide starter roster can only support "passed on".

## 6. Receipt fields

- **Identity:** case id and hash, method id and tree hash, `supersedes`, attempt, upstream revision and cited lines.
- **Commits:** case, method, freeze, run, witness, reference and compare SHAs.
- **Inputs**, each with: unrounded value, unit, u and its type (standard deviation, bound or estimate), source, edition, date, measurement IDs and equations, audit depth, signed ∂v/∂x, correlations with other inputs.
- **Indirect edges:** c_used, c_free, u_free, ∂x/∂c, bound.
- **Knob inventory.**
- **Outputs:** unrounded values per registered edition, covariance or joint samples. For inverse cases: candidate universe, ranking or set or distribution, score.
- **Reference:** rule, value, u, source, publication date, measurement ID, cluster id, Cov(v, r).
- **Frozen thresholds:** ε rungs, k, budgets.
- **Comparison facts:** v − r, z, null value and null error.
- **Exposure facts,** as booleans with evidence: reference public at freeze, source compares with target, lineage run on cluster, validation suite, cross-check.
- **Cost:** gas vector and schedule version, cold and warm wall time, host, compiler, precision, threads.
- **Replay:** command, environment lock, raw-output hash.
- **Cached labels and rule version** (never authoritative).

## 7. Conventional and asymmetric-tensor, same rule

A route is upstream's only if each step cites cb149d3. Local additions make it `at+local`, credited to neither side.

- **H 1S–2S:** `derived` plus `open:no-route`. `FutureTargets.lean:589–594` concludes v_n = v_0/n and a 1/n² pressure scaling under supplied hypotheses. It produces no frequency.
- **Deuteron B:** `fitted`. `trefoil_00:416` root-finds G_S on −2.22457 MeV and `:436` finds C_FB on a_np. `.tex:134` says Part I calibrates four strengths on (E_d, Q_d, r_d, a_np), so those are fitted too. Conventional NN potentials fit B_d†, so they get the same label.
- **A ≥ 3:** transfer tests for both theories. A replay of upstream's printed comparisons is `exposed`. Each solver gets its own receipt.
- **Hardware:** the scripts import SciPy. If cake or tosh lacks it, the cell is `open:not-run` with that reason. A NumPy or C99 port is `at+local`.

## 8. Ratification: five choices, recommended first

1. Receipts with three computed columns and four provenance classes, versus a single "solved" gate per case.
2. Pass means observed error within a case-level ε rung, with z and null reported beside, versus a z-test gate.
3. Upstream joint adjustments count as fits and credited runs need target-excluded direct inputs, versus a materiality waiver.
4. After RUN any fix is diagnostic on that cluster, versus one disclosed re-run for a defect proven without the reference.
5. "Solved" needs at least ten enumerated held-out clusters (otherwise "passed on"), versus two clusters or banning the word.

## 9. Falsifiers, first step, success check

**The standard is wrong if, after the pilots:**
- **Too strict:** target-excluded direct inputs for the D case cannot be assembled within a day, or an audit costs more than its calculation.
- **Too lax:** a `retrodicted` receipt still hits its rung after the physics that rung tests is deleted, or a fitted number reaches `retro`.
- **Not mechanical:** two agents compute different columns from the same receipt.
- **Unworkable:** ordering cannot be verified from `git log` in five minutes, or a rule change on recorded evidence needs a re-run.
- **Miscalibrated:** across at least ten receipts all |z| < 0.3, or more than 30 % exceed 2.
- **Biased:** the knob inventory demotes upstream code but not equally post-hoc conventional code.

**Cheapest first step.** Write `label.py` as a pure function from receipt and rule to columns. Give it one fixture per §2 edge case, plus the attacker's synthetic case and a 13 kHz error on a 5 kHz rung.

**Success check.** The fixtures give the §2 labels, and both extra fixtures are `missed`. Changing k from 2 to 3 alters only z annotations. Loosening ε in `rule.toml` promotes nothing.

VERDICT: REVISED