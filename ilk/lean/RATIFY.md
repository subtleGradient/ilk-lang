# Law ratification procedure — version 2 (2026-12-09)

Agents write the formal laws (`PKG/laws/<col>.ilk.lean`). A law climbs the ladder of [labels.toml](../labels.toml)
gate by gate, on evidence, never because anyone signed it, the user included. Settings (version, model families,
budgets, attack classes) live in [ratify.toml](ratify.toml); versions, their file hashes and postmortems are in
[RATIFY-LOG.md](RATIFY-LOG.md). `ilk ratify` runs the machine gates, checks the agent artifacts, and records each
gate's verdict on its own. Heavy steps run on tosh or cake, never on gold.

## Ladder

Run the gates in cost order and stop anywhere. The label says how far the law got and what may lean on it.

| label | earned by | what others may rely on |
|---|---|---|
| `draft` | the law type-checks | Its shape only. Proofs and `bounded` runs against it are claims about a draft: a proof prints `proved (draft law)`. |
| `cross-checked` | G3 passes (G1 first; CPU-minutes, no agent) | The reference computes what rank 2 computes on the scope, and G3(c) says where rank 1 pins that. With G4 and G5 too: `pre` holds on the real calls, and every conjunct rejects something. The rest is still one agent's reading. |
| `ratified vN` | every gate passes, the agent gates by other families | Proofs print `proved`; builds and callers may cite the law. No lower rung stands in for `check` evidence. |

**Only one family available?** Run the agent gates anyway, each in a fresh session. `ilk ratify` records such a gate
as `same-family`, not `pass`: real evidence, but the label stays `cross-checked` and the gate re-runs when another
family is available. Never write front matter to fit.

## Anchors

A law is only as good as what it is checked against. Each anchor is a `[[anchor]]` in
`laws/<col>.ratify/anchors.toml` with an `id`, a `rank`, a locator, and its `sha256`. `ilk ratify` adds the
**mandatory** ones itself, so a drafter cannot leave them out: the column's block in `spec.ilk`, the reference's
sources, the package's `@intent` and `@source`, and each tier's ABI checklist.

1. **External**: upstream models and their golden outputs, other people's reference code at a pinned revision
   (`path` or `url` + `rev`), and normative standards (AAPCS64, IEEE 754). A standard is cited through its shared
   checklist `ilk/lean/anchors/<std>.toml` (numbered verbatim sentences, reviewed once by another family), not a
   quote picked for one law. `covers` says what the anchor can see. One this host cannot read counts as rank 4 here.
2. **Package reference**: the executable NumPy `\law`/`ref` with its helpers, and the column signature. It is trusted
   only where rank 1 reaches it, which G3(c) measures. A clause beyond that reach is **reference-only**.
3. **Intent**: the user's own words only: text inside “ ” in `\in` or `@intent`, or a verbatim `quote` with `said`,
   the committed, dated file and line where the user wrote it. `ilk ratify` prints the quotes a law used in its
   summary, where the user will see them.
4. **Drafted or assumed**: `drafted` is agent-written prose (`\in` outside quotes, `\cap`, comments); it explains and
   never settles. `assume` is anything else the drafter needed. It carries `why` and `bears = ["G4", ...]`, the gates
   that test it, and `tier = "<T>"` when one tier's code is its only reason.

**Clauses.** A clause is a top-level `def`/`abbrev` of the law file, or one top-level `∧` conjunct of `pre`/`pre_<T>`.
The line above each clause carries `--@ <clause>: <anchor-id> ...` (e.g. `--@ pre.3: lq-min`). A clause that cites
only rank-4 anchors, or is reference-only, is an **assumption-only clause**. The statement a proof proves is a clause
too: `law_<T>`, in `laws/<col>.<T>.ilk.lean`, the only law text that names a machine model. It binds the shapes to a
run: which register or memory word each argument is, its width and sign, which state the outputs are read from, and
that the run returns. A HOOK comment is not a law: until `law_<T>` is ratified, tier T's proofs print
`proved (draft law)`. A `tier` anchor may only be cited in `pre_<T>` or `law_<T>`.

## Gates

**Artifacts.** Everything lives beside the law in `PKG/laws/<col>.ratify/`. Machine gates (M) re-run from their
inputs and write their verdict to the ledger record `<pkg>:<col>/law@ratify`. Agent gates (A) leave files that cannot
be regenerated, each starting with TOML front matter: `model`, `family`, `session`, `date`, and `brief` (the sha256 of
`brief.md`). An agent gate runs without the repository, in a fresh directory where `ilk ratify` wrote its inputs.
`brief.md` holds the rank 1–3 anchors, the drafted prose marked as drafted, and the column signature with the machine
model's names: no assumption list, no helper names, nothing from `laws/`. A blocking verdict is kept in `history/`,
and its gate re-runs only on changed inputs, so a pass cannot be shopped for. Families are as
[ratify.toml](ratify.toml) `[families]` maps them; a model it does not list is refused.

| gate | checks | artifact (in `laws/<col>.ratify/`) |
|---|---|---|
| **G1 Provenance** (M) | Every anchor is read on this host and matches its `sha256`; the mandatory anchors are there. Every rank-3 `quote` occurs verbatim in its file, and every “ ” span of the column's `\in` and of `@intent` is an anchor. Every clause has a `--@` line naming existing anchors; `tier` anchors only in `pre_<T>` and `law_<T>`. Every assumption-only clause appears in the artifact of every gate its anchor `bears` on. This file and `ratify.toml` match the hashes RATIFY-LOG gives for `version`. | `anchors.toml`; `--@` lines in the law |
| **G2 Independent draft** (A, then M) | Drafter B (family ≠ A) writes the law and a scope of its own from `brief.md` alone. For the reference and `pre`, `ilk ratify` proves `A.x = B.x` in Lean, or (`method = "scope"`, until tactics are admitted) checks equality over both scopes. Each difference becomes a distinguishing input, settled by running rank 1–2 on it, never by opinion. A `pre` conjunct only one draft has is assumption-only (G4c). For differing law props: keep the **stronger law** (weaker `pre`, stronger conclusion) that is still true of the anchors. | `draft-b.ilk.lean`; `scope-b.toml`; `equiv.toml` (per definition: method, distinguishing inputs, settling anchor) |
| **G3 Executable agreement** (M) | (a) The Lean reference, evaluated in a generated driver, equals rank 2 bit for bit (or within the law's stated bound) on every `\ev` case and **exhaustively** on the scope (A's, joined with B's once G2 has run). A scope contains c−1, c, c+1 for every numeric literal in the law, within the domain, and sets every two size arguments apart where `pre` allows (`ld ≠ Lq`). (b) Rank 2 holds a passing `golden` record at its current hash. Where rank 1 exposes the quantity itself (an ONNX node made a graph output, upstream preprocessing code), compare with it directly. (c) **Reach**: every G5 mutant of rank 2's own source runs rank 2's golden check. Each survivor names the law clause that states the same thing; that clause is reference-only and also cites an `assume` anchor. | `scope.toml` (value sets, max sizes); `xcheck.py` (glue that maps Lean args to rank 2); `reach.toml` (rank-2 mutants, survivors, their clauses) |
| **G4 Preconditions are real** (M) | (a) A **witness** satisfies `pre` (and each `pre_<T>`), checked by Lean evaluation. (b) Every **real call** satisfies them: each call captured on tosh/cake (arguments, sizes, SP, input memory) from the cell's golden and driver `\ev` runs, and from the driver at both ends of every size it accepts. (c) Each assumption-only conjunct has a **necessity witness**: an input that violates only that conjunct, on which the reference, or **every** tier's guarded cell, breaks the law. Or it gives a `reason` that the law means nothing there (e.g. C element alignment). When only tier T's cell breaks, the conjunct is that cell's limit, not the contract: it moves to `pre_<T>`. A conjunct with none of these is dropped. | `pre.toml` (witness; per conjunct: necessity input or reason; call-capture command) |
| **G5 Strength** (M) | (a) **Rejects**: with the G3 outputs placed in memory by `ilk`'s own layout for the signature (the one `check` calls cells with), the law holds, and changing any single bit of any element rank 2 defines makes it fail. Each top-level conjunct of each law prop and of `law_<T>` has a **rejection witness**: a concrete bad run (one saved register changed, one write outside the footprint) with a kernel-checked proof that the prop is false on it. (b) **Mutants**: every mechanical mutant of the reference (`<`↔`≤`, `=`↔`≠`, `∧`↔`∨`, literals ±1, swapped branches, dropped conjuncts) disagrees with rank 2 on the G3 scope; fewer than `mutants_min` mutants is a finding. A survivor needs a Lean proof that it is equivalent, or it is a finding: widen the scope or fix the law. | `mutants.toml` (survivors and their proofs); `reject.ilk.lean` |
| **G6 Back-translation** (A) | A fresh agent (family ≠ A) reads only the law and `law_<T>`, every comment and docstring stripped, and writes plain English. A judge (family ∉ {A, back-translator}) gets that English plus the rank-3 quotes, the drafted prose and the standards checklists, which `ilk ratify` splits into numbered sentences marked with their kind. The judge rules each sentence `covered`/`contradicted`/`missing`/`out-of-scope` (with reason; `missing` names the law that does cover it, or blocks), and each clause `intended`/`assumed`/`unexplained` (`assumed` only for an assumption-only clause, naming its anchor). `contradicted`, a blocking `missing`, or `unexplained` blocks until the law changes, or rank 1–2 evidence shows a drafted sentence wrong. A rank-3 quote is never edited to fit. | `back.md`; `judge.toml` |
| **G7 Red team** (A, replayed by M) | An agent (family ≠ A), with `redteam_minutes`, records one attack for every class in `[attacks]` (or `n/a` with a reason), at least `redteam_attacks_min` in all. An attack is an input with `pre` true where the law's reference and rank 1–2 disagree, or a concrete bad cell or run that the law accepts and the anchors forbid. `ilk ratify` replays every attack it can run. A claimed success it cannot replay stands until a G5 rejection witness refutes it. One success means the law is too weak. | `redteam.toml` (attacks and replay commands); `redteam/*.py` |

**No rank 1 or 2?** (A new program, e.g. [hello](../../proto/hello.ilk/laws/hello.ilk.lean).) Every concrete example
in the rank-3 and drafted prose becomes a closed law `ex_<n>` that cites it. G3 is then that each evaluates true, and
G6 needs two judges of different families. With no rank 1–3 anchor, the summary says the law is the agents' own.

## Status and change rules

`ilk ratify` writes `laws/<col>.ratify/MANIFEST` in `sha256sum` format: the law files minus their first lines, the
`laws/_*.ilk.lean` they use, every other file in `<col>.ratify/`, each anchor's content hash as `sha256  anchor:<id>`,
and this file and `ratify.toml` as `sha256  procedure:<name>`. Paths are package-relative and sorted, so
`sha256sum -c` re-checks them. The law's first line becomes
`-- status: RATIFIED procedure v<N> <date> evidence:<first 16 hex of sha256(MANIFEST)>`. It holds only while the ledger
record `<pkg>:<col>/law@ratify` passes with the same evidence hash, so any byte change in the inputs voids it.

| change | re-run |
|---|---|
| comments only (not `--@` lines) | machine gates (G1, G3–G5), re-hash |
| a rank-1/2 anchor's bytes change, law unchanged | machine gates; agent artifacts carry over |
| drafted prose changes | G6, then machine gates |
| **strengthening**: a `pre` conjunct dropped or moved to `pre_<T>`, or a conjunct added to a law prop (checked syntactically), or a Lean proof `new → old` saved as `strengthen-<date>.ilk.lean`; also a `law_<T>` added for another tier | G2, G6, G7 on the changed clauses only, then machine gates |
| anything else, or weakening | the full procedure, plus a dated entry with the reason in `changes.md` (append-only) |

## Escalation

Settle disagreement by rank: rank 1 over 2; 2 over 3 only where rank 1 reaches (G3c); 3 over 4. When ranks 1 and 2
disagree, fix the reference (rank 1 is the product for Mayaz). Escalate to the user through `.tasks/blocked-by-user/`
only when no executable anchor decides and the rank-3 words admit both readings, when rank 3 contradicts rank 1, or
when a reference-only clause contradicts rank 3. Ask in prose, giving the distinguishing input and both outcomes,
never Lean. The answer is committed as a dated quote and becomes a rank-3 anchor. Only an escalation changes one.

## Learning, and changing this procedure

When a ratified law proves wrong, append a postmortem to [RATIFY-LOG.md](RATIFY-LOG.md): what was wrong, which gate
should have caught it, and the new or stronger gate or `[attacks]` class. Bump the version here and in `ratify.toml`.
A new gate applies retroactively by default: the bump commit opens a task to run it on every law ratified under an
older version. Until then `ilk prove` shows `ratified v<old> (current v<new>)`.

Every byte change to this file or `ratify.toml` needs a RATIFY-LOG entry with both new hashes (a `vN amend` entry
when no rule changes); G1 refuses a mismatch. Adding or tightening a check takes one agent. Removing or loosening one
(a gate, a budget, an attack class, a family split) is a `trusted_base` change under [ADMISSIONS.md](ADMISSIONS.md),
tier `cross_review_attack`. The procedure is red-teamed like a law; RATIFY-LOG records each round and its waivers.
