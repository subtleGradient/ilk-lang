<!-- openai/gpt-6.2-astra#high · revise · ses_db2d18d7dffe07NmBLnzOoSvh3 · 60 s -->

### Objection ledger

- **Resource test — conceded.** An unknown wall result stays unknown when a trial is deleted. Add an authored six-row fixture that yields a known median before deletion and no admissible median afterward. The reviewer checks the rows; `score.py` only scores the audited facts.
- **Missing output commit — conceded.** Validate a disposition for a non-run, a log for a failed run, and authored bytes for a fixture. None needs a fictitious solver output.
- **Shared blob — conceded.** Compare by contract **snapshot**, not Markdown blob. Resolve siblings in that snapshot and require the same realized reference for both methods.
- **Relabelling — conceded.** The test is whether preserved evidence suffices for the new assessment, not whether *any* code changed.

### V1 decision

Put one Markdown template with two sections in `nuclear/solutions/v1/template.md`: fill out **contract** once and **receipt** once per case × method × attempt. Keep receipts in a case directory, including failures and superseded attempts. A comparison links them; it does not duplicate their artifacts. Version the format separately from `nuclear/working-decisions.md` (**UNRATIFIED**). No new registry, checker framework or domain threshold.

| Blank section | Required fields |
|---|---|
| **Contract: question** | ID/revision, intended use, system/states, enumerated domain cells, observable, accepted output form and comparator. Name canonical units, conversions/constants, sign and operand order, and component or centroid definition with weights. Mark inapplicable conventions explicitly. |
| **Contract: evidence** | Permitted inputs and forbidden target uses; fit/holdout and selection rules; reference source, edition, locator, reduction and shared observation groups, or a sealed acquisition rule. Freeze use tolerance, uncertainty rule, workload, gas schedule/scope, wall protocol, deciding statistic, eligible host and caps. Distinguish `uncapped` from missing evidence. |
| **Receipt: identity and disposition** | Format/policy revision, contract snapshot, cell, method/source revision, attempt and predecessor, registration pointer, model, assumptions, derivation or algorithm, limitations, route and reason. For `no-route`, cite the inspected source and missing mapping to the observable. Distinguish not run, failed execution, absent reference and incompatible output. Preserve partial evidence; none of these alone is an accuracy miss. |
| **Receipt: ancestry and assessment** | Trace actual inputs **and reference** as `item ← parents [role, edition, evidence locator]` through reductions and fitted parameters to observations, exact definitions, synthetic leaves or unknowns. Include data seen in choosing model, cases, cutoffs, tolerance and reported attempts. Record adjustment, overlap, exposure and first-disclosure evidence separately. Exact cancellation needs proof. Report derivation, independent same-model check, accuracy and each cap separately; link evidence or give a reason for absence. ILK checks implementation, not agreement with nature. |

**Conditional on execution:** link retrievable raw input, output, failure log and resource artifacts as applicable. Record exit status, cwd, exact build/run/check commands, executable, dependencies, flags, precision, seeds, threads, hardware and OS. Use `full-commit:path` or a retrievable location plus SHA-256; manifest file sets.

**Conditional on comparison:** preserve unrounded \(p,r\), signed \(d=p-r\) and units. Link uncertainty components, sensitivities and covariance or justified absolute bounds. For scalars \(u_d^2=u_p^2+u_r^2-2\operatorname{cov}(p,r)\); \(U=2u_d+\sum b_i\), without double counting. With intact registration and verified replay, pass if \(|d|+U\le\epsilon\), miss if \(|d|-U>\epsilon\), otherwise unresolved; unknown margin is not zero. Keep non-scalar outputs and apply their frozen comparator. Report enumerated cells, precision, caps, failed/missing cells and shared groups, counting each observation once.

**Conditional on resource credit:** link executed counts by primitive, precision and phase, including setup/tables, weights, exclusions and charged total; opaque unaccounted work precludes an exact total. Link every ordered unmetered cold/warm trial, units, boundaries, warmup, failures/timeouts and statistic. Bind metered and timed builds to the same workload and verify matching outputs. Withhold the affected cap credit for broken identity or missing required evidence.

### Validate on the controller

1. Key a comparison by `(contract commit C, path, cell)`. Resolve contract-relative files at **C**, pin external bytes by digest, and bind any later sealed-reference realization by common identity and reduction before comparing residuals.
2. Freeze implementation, inputs, recipe and selection in `F` at or descending from `C`. For execution require strict `F → O → R`: `O` commits output or failure evidence (or digest and locator); `R` introduces the receipt and assessment. Check distinct IDs and `git merge-base --is-ancestor` on each strict edge; inspect registered bytes with `git show "$F:$path"`. For `not-run`/`no-route`, verify `F → R` and disposition evidence; output order, residual and measured caps are inapplicable. For fixtures verify authored blobs only. History establishes recorded order, not blindness; blind credit needs external evidence binding output before first disclosure.
3. `tools/README.md:28–34` documents dirty rsync, omitted `.git` and retained builds. Export allowlisted registered bytes, verify the controller manifest **before use** on the host, and build in a fresh isolated directory with pinned dependencies. Record the built and executed identities; fetch and rehash artifacts. Do not ask the host for a Git revision. Mismatch breaks replay; missing verification is unknown.

### Filled example to publish: `nuclear/solutions/v1/examples/toy-centroid/`

**Authored fixture only.** One positive toy-frequency cell; exact `in.txt` bytes `2 6\n`, component weights 1:3; target scalar centroid in the same units. `ref.txt` is separately stipulated `5.25\n`, standard uncertainty `0.125`, one synthetic group. No fits, holdout or real observations; all selections exposed. Toy \(\epsilon=0.5\). Gas cap 12 under the pinned working schedule. Wall cap 1000 ms, one thread on tosh for any future timing: time the kernel on loaded inputs, first call in a fresh process cold, then five consecutive warm calls without other warmup; require all six successful, decide by warm median.

| Separate receipt | Recipe from fixture directory | Authored expected artifact and interpretation |
|---|---|---|
| `weighted-00.md` | Not run: implementation not yet supplied at registration. | Disposition only; no output, residual or measured delivery. |
| `weighted-01.md` | `python3 -c 'a,b=map(float,input().split());print((a+3*b)/4)' < in.txt` | `expected/weighted.txt`: `5.0\n`; exact contracted weights, \(d=-0.25\). Successor to `weighted-00`. |
| `midpoint-01.md` | `python3 -c 'a,b=map(float,input().split());print((a+b)/2)' < in.txt` | `expected/midpoint.txt`: `4.0\n`; equal-weight approximation to the **same** centroid, \(d=-1.25\). |

Both fixture predictions are deterministic, with zero covariance and no additional bounds by construction. \(U=0.25\): the first vector tests the inclusive accuracy boundary; the second tests strict miss. For the weighted receipt link `fixture/wall.tsv`: columns `phase,index,ms,status`; cold row `(cold,0,1400,ok)`, warm rows indexed 1–5 with durations `800,900,1000,1100,1200`, all `ok`. These are authored checker inputs, **not timings**. Neither numeric receipt has measured gas, timing, a witnessed execution or empirical credit.

**Acceptance:** diff recipe stdout against expected bytes. Under stipulated fixture integrity recover median 1000 and inclusive cap pass; delete one warm row while retaining the claimed median and require wall `unknown`, with residual and gas evidence unchanged. Audit *before* passing `used` to `nuclear/policy/score.py score` (`policy/README.md:24`). Reject a paired comparison after changing only the second reference; reject execution credit after an input-byte mismatch or reversed strict edge. All three receipts must remain discoverable. I checked the residuals and median with local Python, not a host benchmark.

**After ratification:** append a retrospective assessment with its policy and evidence revision; preserve the original. Reporting-sign fixes, revised covariance with surviving sensitivities, cap changes and reweighting recorded counts need no solver rerun. Changed solver inputs or implementation need a new attempt; absent operations, trials or host evidence need new collection. No reassessment makes a post-hoc tolerance preregistered or an exposed target blind.

VERDICT: REVISED
