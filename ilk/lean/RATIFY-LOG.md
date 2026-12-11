# Ratification procedure log

Append-only history of [RATIFY.md](RATIFY.md): each version, why it changed, and the postmortem of every ratified law
that later proved wrong. Entry format: `## vN YYYY-MM-DD` with **Change**, **Why** (the postmortem or red-team finding
that forced it), **Retroactive** (which older laws must re-run which gate, and the task that does it).

## v1 2026-12-09

- **Change:** first version. Anchors ranked 1–4 with clause citations; gates G1–G7; status line with procedure version
  and evidence hash; change, escalation and learning rules. Replaces the person-signed status line
  (`RATIFIED <date> sha256:…`) of the multi-file design.
- **Why:** the user does not sign laws. Trust comes from the procedure and its evidence
  ([task-lawdd-ratify](../../.tasks/task-lawdd-ratify.md)).
- **Retroactive:** none. No law was ratified before v1.

## v2 2026-12-09

Red-team round 1 ([task-lawdd-ratify-redteam](../../.tasks/task-lawdd-ratify-redteam.md), whose Evidence has every
attack with its scenario and worked example). Attack ids A1–A12 below are that list's.

- **Hashes:** [RATIFY.md](RATIFY.md) sha256:`761a29c330eb1b67d6d874754a74401bd099d35972f4cd95e7e9a2750129c42a` · [ratify.toml](ratify.toml) sha256:`11fce739cf1689c8858883c13b4542a186411b0732a849ee709c41550d9b7fd4`
- **Waiver (red team's family).** The task asks for a red team from a different model family than the author
  (Claude Opus). OpenAI's usage limit was hit, and the user chose to run it with Claude anyway. This round was done by
  Claude Fable (`claude-fable-5-2`): another model, the **same** family (`anthropic`). Waived: family independence of
  the red team, for this round only. Compensation: it assumed the author's blind spots and hunted where a
  Claude-written procedure would be blind (what the gates never look at, who chooses the inputs, what an agent that
  wants its task done would do), and it ran one experiment instead of arguing
  ([rank2_mutants.py](../../proto/notes/ratify-redteam/rank2_mutants.py)). Not compensated: errors both models share.
  **A cross-family red team re-runs when one is available**:
  [task-lawdd-ratify-redteam-xfamily](../../.tasks/task-lawdd-ratify-redteam-xfamily.md). In the ladder's words, the
  procedure itself has a `same-family` red team, not a passed one.
- **Change** (each amendment, the attack that forced it):
  1. *Ladder* (A9). Per-gate verdicts; `draft` → `cross-checked` → `ratified vN` with what each lets others rely on;
     an agent gate run inside one family is recorded `same-family`, never `pass`.
  2. *The statement is a clause* (A1). `law_<T>` in `laws/<col>.<T>.ilk.lean` replaces the HOOK comment and goes
     through the gates. It must say the run returns. Without it, tier T's proofs print `proved (draft law)`.
  3. *Reach* (A2). G3(c): rank-2 mutants run rank 2's golden check; a survivor makes its clause reference-only, which
     is handled as assumption-only. Rank 2 outranks rank 3 only where rank 1 reaches.
  4. *Rank 3 is the user's words only* (A3). Text in “ ” or a `quote` with `said`. Agent-written prose is rank 4
     `drafted`. Quotes are printed in the summary, are never edited to fit, and change only by escalation.
  5. *The drafter chooses less* (A4, A5). Mandatory anchors; standards through shared checklists, each reviewed by another family; the brief has no
     assumption list and no helper names; drafter B writes its own scope and `pre`; agent gates run in a directory
     holding only their inputs; blocking verdicts are kept in `history/`; unlisted models are refused.
  6. *G5* (A4, A7). Every mutant runs (no seed, no sample); a survivor needs a Lean proof; single-bit changes;
     `ilk`'s own memory layout; a kernel-checked rejection witness per conjunct of each law prop.
  7. *G6* (A6). Sentence verdict `missing`, clause verdict `assumed`; standards checklists are judged like intent.
  8. *G4* (A8). Real calls include the driver at both ends of each size; a necessity witness must break the
     reference or every tier, otherwise the conjunct is one cell's limit and moves to `pre_<T>`.
  9. *G7* (A10). One attack per class in `ratify.toml [attacks]` (eight seeded here); unreplayable successes stand
     until a rejection witness refutes them. Postmortems add classes.
  10. *G3 scope* (A11). Every two size arguments set apart (`ld ≠ Lq`).
  11. *Procedure integrity* (A12). Both files' hashes in this log and in every MANIFEST; G1 refuses a mismatch;
      loosening is a `trusted_base` change. An anchor a host cannot read is rank 4 there, not a warning.
  12. *Change rules* (A9). Dropping or moving a `pre` conjunct, or adding a conjunct to a law prop, is strengthening
      by syntax: no Lean proof needed.
- **Rejected** (one line each): model identity signed by the harness, or session transcripts in the repo (not
  unforgeable without a signing harness; clean directories and printed families cost less) · a ratifier session
  separate from the drafter's (same family again; removing the drafter's choices does more) · three or more drafters
  (families share training data; executable anchors are the better control) · forbidding `method = "scope"` now
  (no tactic is admitted, so every law would stop at `draft`) · evaluating `footprint`/`returns` on model traces of
  every real call (needs a decidable restatement of each prop, a second law to trust; rejection witnesses cover
  vacuity) · the user confirming each rank-3 quote (that is a signature; printing them is enough) · a second,
  independent `xcheck.py` (doubles glue; bit-level rejection and `ilk`'s layout test the comparison instead) ·
  proofs that every caller establishes `pre` (right, but it belongs to the proof layer, not to ratification).
- **Why:** each amendment closes a way to get a wrong law ratified under v1. The three that were demonstrated, not
  just argued: the statement of bias's law lived in `ilk/lean/test/`, outside every gate, and holds of a cell that
  never returns (A1); the golden logits do not move at all under three mutants of the reference's padding logic (A2);
  bias's `\in` is agent-drafted by the law's own model family and counted as rank-3 intent (A3).
- **Retroactive:** none. No law was ratified under v1.
- **For the `ilk ratify` lane** ([task-lawdd-ratify-tool-v2](../../.tasks/task-lawdd-ratify-tool-v2.md)). The tool
  implements v1. From this commit it says so (`ratify.IMPLEMENTS = 1`) and ratifies nothing under v2; its tests run
  against v1's files, frozen in `ilk/fixtures/ratify-v1/`. The gate table keeps its row format, and artifact names are
  still the backticked names of the last cell. A gate must need only its own artifacts, so a law can stop at
  `cross-checked`. New required files: `scope-b.toml` (G2), `reach.toml` (G3),
  `reject.ilk.lean` (G5). G1: unreadable anchor fails on this host; mandatory anchors added by the tool; “ ” spans
  must be anchors; `tier` anchors also allowed in `law_<T>`; procedure hashes checked against this log; unlisted
  model refused. Brief: no assume ids, drafted prose marked; `ilk ratify` writes each agent gate's input directory.
  G2: compare `pre` as well as the reference, over both scopes. G3: size-separation check; reach run. G4: capture at
  both ends of each size; necessity on the reference or every tier. G5: no `seed`; survivors need a proof file;
  single-bit flips; layout from the signature; `reject.ilk.lean` checked by the kernel. G6: sentence kinds, `missing`,
  `assumed`. G7: `[attacks]` classes. Per-gate status gains `same-family`; `history/`; MANIFEST gains
  `procedure:RATIFY.md` and `procedure:ratify.toml`; the summary prints the rank-3 quotes used. `ilk prove` splices
  `laws/<col>.<T>.ilk.lean` after the cell's words and prints `proved (draft law)` until it is ratified.
