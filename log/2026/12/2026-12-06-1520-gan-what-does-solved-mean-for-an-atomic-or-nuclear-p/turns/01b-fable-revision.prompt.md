You are side A (fable); the other side is gpt-6.2-astra.

ROLE: reviser. Below is the QUESTION, YOUR current plan, and the OTHER SIDE'S attack on it. Produce your
complete revised plan (it must stand alone; it replaces your previous one). Before it, a short ledger: each
objection -> conceded / rebutted (why) / fixed (how). You may adopt the other side's ideas. End with the line:
VERDICT: REVISED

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



===== YOUR PLAN =====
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


===== OTHER SIDE'S ATTACK ON YOUR PLAN =====
**Do not ratify v0 as written.** Keep the receipt as the unit, the distinction between formal and empirical evidence, and the permanent record of misses. The blockers are specific: the proposed checker can certify the wrong accuracy, award predictive credit after seeing the answer, and reject a genuine prospective prediction.

1. **BLOCKING — passing the test does not imply the advertised accuracy.** Take a synthetic scalar receipt with \(\epsilon_{\rm use}=1\) Hz, \(u_{\rm pred}=1\) Hz, \(u_{\rm ref}=0.01\) Hz, error \(1.9\) Hz, and a failing null. It passes sharpness and the two-sigma threshold (2.0001 Hz), yet misses the 1 Hz target. The proposal’s own success fixture is worse: changing \(k\) to 3 would promote a **13 kHz error on a 5 kHz rung**. Record three separate predicates: statistical consistency, observed error within the frozen use target, and whether the reference can resolve that target. Require the latter two for an accuracy claim. Changing policy can yield “consistent under v2”; it cannot make \(k=3\) preregistered for that attempt.

2. **BLOCKING — the independence waiver tests the wrong quantity.** A precise clean substitute can be arbitrarily far from the contaminated input actually used. \(|\partial v/\partial x|u_{\rm clean}\) bounds neither that displacement nor target leakage. Use the clean input in the credited run; keep the contaminated run as reproduction. Record *measurement IDs and equations*, not just quantity names: an independently measured H anchor is not the same datum as the H contribution to a differential experiment. Concrete corrections:
   - [CODATA 2022, arXiv:2409.03787v1](https://arxiv.org/html/2409.03787v1), Table 11, lists the H–D shift (A5), two H absolute measurements (A6–7), and Beyer’s **2S–4P** measurement (A8). A8 is not by itself a determination of both \(R_\infty\) and \(r_p\); the proposal has not established a target-excluded substitute. Eq. 69 gives \(r_d^2-r_p^2=3.82036(41)\ \mathrm{fm}^2\), not 3.8206. §I.2.6 also shows why “non-hydrogen \(\alpha\)” is insufficient: an \(\alpha\) inferred from Rb or Cs recoil uses \(R_\infty\).
   - [Pachucki et al., RMP 96, 015001, v5 (2024)](https://arxiv.org/html/2212.13782v5), Table 1 and §II, use CODATA 2018 constants in reducing the muonic data. Eqs. 120–121 already compare the muonic and electronic squared-radius differences. This does **not** establish a fit to the electronic shift; neither does it certify clean ancestry or a preregistered D frequency run. The two edition rows are sensitivity illustrations, not `missed`/`retrodicted` receipts. Freeze an actual electronic forward calculation, return both \(f_D=f_H+\widehat\Delta\) and \(\widehat\Delta\), and score one transfer, as `.tasks/task-nuclear-define-solved.md:46–47` requests.

3. **BLOCKING — the Git protocol cannot implement its own classes.** CASE must contain the reference **value and uncertainty** before FREEZE; `predicted` requires publication *after* FREEZE. A genuinely unknown value cannot satisfy both. For prospective tests freeze a reference acquisition/selection rule, then externally witness the prediction artifact before disclosure. For published benchmarks, CASE before METHOD gives the method builder the answer; ancestry and a reference-free runner prove execution order, not exclusion from method selection. Record selection/exposure separately and cap known target-directed development at reproduction. Likewise a post-comparison bug fix cannot leave both the method hash and its containing contract byte-identical. Keep attempt 1; register the corrected hash as attempt 2, diagnostic on that target, eligible on untouched targets. Remove “already frozen on another case” as a necessity: a first-ever prediction can be genuine.

4. **BLOCKING — the receipts cannot yet support the promised re-scoring.** Quadrature silently assumes zero covariance. CODATA Table 13 gives correlation **0.7069** for A6 and A7; Pachucki Eq. 120 explicitly takes advantage of uncertainty cancellation. Preserve unrounded joint inputs and outputs, units, signed sensitivities and covariance or joint samples, uncertainty types, and shared reference/calibration components. For a difference use \(\mathrm{Var}(v-r)=\mathrm{Var}(v)+\mathrm{Var}(r)-2\mathrm{Cov}(v,r)\); distinguish deterministic bounds from standard deviations. For inverse tests, “reported set contains truth” lets **every candidate every time** pass, and cannot score an out-of-model fixture. Freeze the candidate universe, scoring rule for discrimination and abstention, and store rankings/sets or distributions. `.tasks/task-nuclear-measurement-inference.md` explicitly requires these fixtures. Promise no rerun for changing predicates on *recorded evidence*, not for arbitrary future observables.

5. **BLOCKING — the domain confidence sentence outruns the design.** \(0.05^{1/10}=0.7411\) is correct for ten successes under the binomial model. Ten disjoint measurement clusters are not ten randomly sampled, identically distributed trials from a specified population of physics problems. Hashing human-selected case IDs gives no such guarantee; splitting by case before clustering can also put related evidence on both sides. Freeze the complete eligible roster, group dependencies **before** splitting, forbid replacements, require an eligible pass and both costs for **every** holdout cluster, and report the enumerated result. Drop the population bound absent a defensible sampling design. Ten may be a policy minimum, not a physical or statistical justification for extrapolation.

6. **BLOCKING — “null also passes” answers a different question.** If two frozen methods independently predict a later measurement within tolerance, both predicted successfully; the measurement did not discriminate. Calling both `reproduced` erases that distinction and rewards choosing a weak null. Report null skill alongside, not inside, the evidence label. Similarly, record fit provenance independently of residual: a fitted method can miss. Use explicit, separately checkable fields for provenance, test outcome, and use/cost acceptance.

**Practical audit — MINOR once the gates are fixed.** The atomic pilot calls for an independent solver to calibrate the checker; it does not require duplicating every future method before recording any comparison. Mandatory duplication would particularly burden the nuclear pilot: the vendored `trefoil_03_part2_fewbody_quantum_a1_to_a5.py:34–36` imports SciPy solvers, not just NumPy. I did not benchmark cake or tosh. Time one scoped calculation on a primary worker first; record an unavailable dependency or exceeded budget rather than silently escalating to gold. The likely trust objection is not slow execution but telling the human that a published comparison became a fresh win through a label change.

**What side A gets right:** at `cb149d3`, `trefoil_00_build_step12_bank.py:416,436` really does fit the two dynamic couplings; `Nuclear Geometry.tex:134` separately identifies the four static calibration targets. And `AsymmetricTensor/FutureTargets.lean:589–594` concludes velocity and pressure scaling under supplied hypotheses, not a line frequency in hertz. Keep both distinctions, and demand exactly the same provenance from conventional methods.

VERDICT: BLOCKING