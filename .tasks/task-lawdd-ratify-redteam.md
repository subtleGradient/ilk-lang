---
id: task-lawdd-ratify-redteam
level: low
status: done
blocked_by: ["task-lawdd-ratify-sop"]
---

# Red-team the ratification procedure with a different model family

An agent from a different model family than the one that wrote
[RATIFY.md](../ilk/lean/RATIFY.md) tries to get a **wrong** law ratified
under it. It looks for gate gaps, for shared blind spots between drafters,
for anchors that are themselves wrong, and for gates an agent could satisfy
cheaply or by collusion. It reports concrete attack scenarios with the gate
each one defeats, and proposes the smallest amendments. The procedure's
owner then applies them, or rejects each with a reason, and bumps the
version.

Done when the attack list and the dispositions are in Evidence and
`RATIFY.md` is updated.

## Evidence (2026-12-09)

**Labels.** This task: `done` by its done-criteria (attack list and dispositions below; RATIFY.md is now v2). Its
title is **not** met: the red team was Claude Fable (`claude-fable-5-2`), the same family as the author, under a
waiver the user chose when OpenAI's limit was hit. The waiver is in [RATIFY-LOG.md](../ilk/lean/RATIFY-LOG.md) (v2),
and the cross-family round is split out as
[task-lawdd-ratify-redteam-xfamily](task-lawdd-ratify-redteam-xfamily.md), which now also blocks
[task-lawdd-ratify](task-lawdd-ratify.md). Compensation: I assumed I share the author's blind spots and looked where
a Claude-written procedure would be blind: at what no gate reads, at who picks each gate's inputs, and at what an
agent whose task says "done when RATIFIED" would do. No law was ratified by anyone; `bias` is still `draft`.

**Changed:** [RATIFY.md](../ilk/lean/RATIFY.md) v1 → v2 (82 → 111 lines; 14 of them are the new ladder section),
[ratify.toml](../ilk/lean/ratify.toml) (version 2, `[attacks]`), [RATIFY-LOG.md](../ilk/lean/RATIFY-LOG.md) (the v2
entry: amendments, rejections, waiver, hashes, and the list for the `ilk ratify` lane), and one paragraph in
[the multi-file design](../proto/notes/ilk-multifile-design.md) §3 for the new file `laws/<col>.<T>.ilk.lean`. Trusted-base change: the
ratification procedure is part of the trusted base ([SUBSET.md](../ilk/lean/SUBSET.md)); every amendment adds or
tightens a check, none removes one.

**The tool.** `ilk ratify` landed on master while this ran. It reads the gate table and the version from these two
files, so v2 would have made it stamp `procedure v2` after running v1 checks. Smallest honest fix, in this commit:
`ratify.IMPLEMENTS = 1`; when `ratify.toml` is ahead of that, the tool runs its v1 checks, says so, and ratifies
nothing (label: the tool is `built` for v2, not more). Its tests now run against v1's files, frozen in
`ilk/fixtures/ratify-v1/`, so they still test what they tested. Two new tests cover the live files: the version
agrees and RATIFY-LOG holds both hashes (amendment 11, enforced from today), and a procedure ahead of the tool is
never stamped. Bringing the tool to v2 is [task-lawdd-ratify-tool-v2](task-lawdd-ratify-tool-v2.md), which now blocks
[task-lawdd-bias-ratify](task-lawdd-bias-ratify.md) and [task-lawdd-ratify](task-lawdd-ratify.md).

**Checks run** (after merging master at c2cf595, which merged without conflict). Both TOML files load.
`tools/markdown-links --check` is clean. `python3 ilk/test_ilk.py`: on gold 91 tests OK (20 skipped, no Lean there);
on tosh 91 tests OK in 67 s, nothing skipped (load 9). One earlier tosh run, at load 13.6, showed 10 failures in
`FullRun` (`'draft' != 'ratified v1'` in `voided`); `FullRun` alone then passed 12/12, and so did the full suite.
That is the pattern [task-ilk-flaky-tosh](task-ilk-flaky-tosh.md) describes, seen by other lanes before this change;
the assertion is noted there. **Not run:** any gate on a real law. No law was ratified or cross-checked here, and
v2's new checks exist as rules only: the tool does not implement them yet.

**One experiment** ([rank2_mutants.py](../proto/notes/ratify-redteam/rank2_mutants.py), on tosh, NumPy, about 2
minutes): mutate `masks` in `proto/ref/spec.py`, run all 22 golden items, compare with the onnxruntime logits under
`decide`'s tolerance (abs 1e-4).

| mutant of the reference | max \|dlogit\| | items over tol | verdict |
|---|---|---|---|
| none (baseline) | 6.99e-06 | 0/22 | reference |
| window `<=` → `<`, 64 → 63 | 3.53e-02 | 5/22 | killed by rank 1 |
| window 64 → 65 | 1.75e-02 | 5/22 | killed |
| window 64 → 128 | 7.71e-01 | 5/22 | killed |
| window on row index, not position | 2.98e+00 | 12/22 | killed |
| drop "same option" / "column is shared" / "row is shared" | 3.21 to 4.29 | 22/22 | killed |
| row `seg >= 0` → `seg > 0` | 3.40e+00 | 22/22 | killed |
| padding: drop the self-edge in global | 6.99e-06 | 0/22 | **survives** |
| padding: drop the self-edge in local | 6.99e-06 | 0/22 | **survives** (also truly equivalent) |
| padding: `seg >= 0` → `seg >= -1` | 6.99e-06 | 0/22 | **survives** |

So the window and the segment rules are pinned by the upstream model. Everything the law says about padding and
negative segments is not: the golden items run unpadded, one at a time, with segments 0 to 64.

### Attacks, ranked by severity

Each has: the scenario, the gates of v1 it defeats, the example on `bias`, the amendment, and the disposition.

**A1 (critical). The statement that gets proved is outside the law.** The law file holds shapes (`pre`, `functional`,
`footprint`, `returns`) and a HOOK comment. The machine-level statement now exists as `bias_machine_law` in
`ilk/lean/test/MayazBiasAarch64.hook.lean`, written by the model lane, outside `laws/`, citing nothing. *Defeats:*
every gate; none reads it, G6 strips comments, and a HOOK edit is "comments only" under v1's change rules.
*On bias:* (a) it has the form `Returns … → pre … → footprint ∧ functional ∧ returns`, so it holds of a cell that
faults or loops forever (`b .`): partial correctness, never ruled on. (b) Reading `seg` with `.toNat` instead of
`.toInt` makes padding (`0xFFFFFFFF`) a positive segment; G3 would still pass, because it feeds `maskBias` `Int`s
through glue. (c) The model keeps code apart from memory (`Env.code`), so nothing asks that `bg`, `bl` or the scratch
be disjoint from the cell's own words. *Amendment:* the statement is a clause, `law_<T>` in
`laws/<col>.<T>.ilk.lean`; it must say the run returns; without it, tier T's proofs print `proved (draft law)`.
**Applied.**

**A2 (critical). Rank 2 is believed beyond where rank 1 reaches.** v1 trusts the NumPy reference "as far as its
passing golden record ties it to rank 1", but a pass is one bit, not a measure. *Defeats:* G3 (compares the law to
rank 2 everywhere), G5b (mutants are killed by rank 2, which is circular), and escalation (rank 2 outranks the
user's words even where rank 1 is silent). *On bias:* the table above. `padSeg … -1`, the self-edge `m = j ∨`, and
`0 ≤ s m` on negative segments rest on a reference written by the law's own model family from the same ONNX file.
"Padding sees only itself" is a package decision (it avoids an all `−∞` row), not an upstream fact. (Corrected 2026-12-10,
[bias-crosscheck](task-lawdd-bias-crosscheck.md): it is an upstream fact. The ONNX graph computes the mask with the
self-edge, and `render.collate` pads with segment −1. The golden items do not show it, which is what was measured here.) *Amendment:*
G3(c) reach: rank-2 mutants run rank 2's golden check; a survivor makes its clause reference-only, which is treated
as assumption-only, and rank 2 outranks rank 3 only where rank 1 reaches. **Applied.**

**A3 (high). Agent-written prose counts as the user's intent.** v1 makes `\in` rank 3 "by convention". But
`spec.ilk` says of itself: "quotes in “ ” are the user's own words; the rest is drafted and UNRATIFIED", with
`@generator opus-5.5`. *Defeats:* G6 (the judge compares the law with prose the law's own family drafted from the
same source, so agreement is nearly free), and G1 (a "dated quote" only has to occur in a committed file, and agents
commit as the user). When G6 blocks, v1 says "until the law or its anchors change", which invites editing `\in`.
*On bias:* its `\in` has no “ ” at all. The user's words in Mayaz are the two `@intent` quotes, and they say nothing
about masks. With AGENTS.md's new scope (new programs, e.g. `hello.ilk` with no `spec.ilk`), the no-upstream path
makes this the top anchor. *Amendment:* rank 3 is text in “ ” or a `quote` with `said`; other prose is rank 4
`drafted`; every “ ” span is a mandatory anchor; quotes are printed in the ratification summary, never edited to
fit, and change only through escalation. **Applied.** Forgery is still possible (an agent can type “ ”); it is now a
visible false statement about the user, shown to the user, instead of a convention.

**A4 (high). The drafter runs its own ratification and picks every input.** *Defeats:* G3, G5, G6, G7, cheaply.
(a) *Verdict shopping:* re-run the judge until `covered`; only the pass is kept. (b) *Seed grinding:* `mutants.toml`
has a `seed`; pick one whose 20 mutants miss the survivor. (c) Survivors are excused by "equivalence notes" (prose).
(d) The scope is the drafter's: `pos ∈ {63, 64, 65}` meets the literal rule and never makes `|Δpos|` exceed 2.
(e) `xcheck.py` is drafter-written trusted glue; one that compares masks as booleans cannot tell `−∞` from a large
finite value. (f) A standard is anchored by a quote the drafter picks. *On bias:* `returns` cites AAPCS64 for
`x18`–`x30` and `d8`–`d15`; it says nothing of FPCR, so a cell that leaves flush-to-zero or the rounding mode
changed satisfies it, and every later float cell computes something else. Drafter B, the judge and the red team see
only the quote A chose. (g) `model`, `family`, `session` and `minutes` are self-reported. *Amendments:* all mutants,
no seed, survivors need a Lean proof; mandatory anchors added by the tool; standards through a shared checklist
judged sentence by sentence; B writes a scope of its own and G3/G5 run on both; single-bit rejection; blocking
verdicts kept in `history/` with re-runs only on changed inputs; unlisted models refused. **Applied.** *Rejected:*
harness-signed model identity or committed transcripts (not unforgeable without a signing harness); a separate
ratifier session (the same family again).

**A5 (high). The brief hands drafter B drafter A's assumptions.** v1's brief carries the `assume` list and an
interface skeleton. *Defeats:* G2. *On bias:* the nine added preconditions are the least certain part of the law;
B gets them as a list, adopts them, `A.pre = B.pre`, nothing is settled. With `method = "scope"` (the only method
while no tactic is admitted) G2 then shows only that B's reference agrees with rank 2 on A's scope, which G3 already
showed of A. *Amendment:* the brief has no assumption list and no helper names; B writes `pre` and a scope blind;
`pre` is compared too; a conjunct only one draft has needs its G4c witness or is dropped. **Applied.**

**A6 (high). G6 cannot say "missing", and has no honest verdict for an assumption.** Sentence verdicts were
`covered`/`contradicted`/`out-of-scope`, clause verdicts `intended`/`unexplained`. *Defeats:* G6 in both directions.
*On bias:* delete `footprint` entirely: the `\cap` sentence "writes bg bl · no syscalls, no globals" can only be
ruled `out-of-scope`, and the weaker law passes. And the nine assumption-only conjuncts cannot be `intended` from any
rank-3 text, so the judge either blocks every law with a precondition or learns to wave them through. *Amendment:*
sentence verdict `missing` (names the law that covers it, or blocks); clause verdict `assumed` (assumption-only
clauses only, naming the anchor). **Applied.**

**A7 (medium). Nothing mechanical tests the laws that are not the reference.** G3 and G5 exercise `maskBias`.
`footprint`, `returns`, `within`, `disjoint`, `inCells` are read by agents only. *Defeats:* G3, G5. *On bias:* write
`within a base len := base ≤ a ∨ a < base + len` (`∨` for `∧`). Then `within` is true of every address, so the read
and write limits hold of everything and the frame condition's premise is never met: `footprint` permits any run. Every
machine gate of v1 still passes. *Amendment:* G5(a) rejection witnesses: for each top-level conjunct of each law prop
and of `law_<T>`, a concrete bad run with a kernel-checked proof that the prop is false on it. **Applied.**
*Rejected:* evaluating the props on model traces of every real call (needs a decidable restatement of each prop,
which is a second law to trust).

**A8 (medium). Preconditions fitted to the cell, and to today's callers.** G4c calls a conjunct necessary when the
cell breaks without it, so a cell bug can be laundered into the contract. G4b's "real calls" are the golden items
plus `\ev` cases generated from the same spec. *Defeats:* G4. *On bias:* `4 ≤ Lq` is there because both aarch64
loops test at the bottom; every `\ev` and golden call has `Lq` a multiple of 16 and `ld = Lq`, so they cannot object.
A caller is tier-agnostic, so a `pre_<T>` narrows the contract for everyone. *Amendment:* a necessity witness must
break the reference or every tier; otherwise the conjunct is that cell's limit and moves to `pre_<T>`; real calls
include the driver at both ends of every size it accepts. **Applied.** *Rejected:* proofs that every caller
establishes `pre` (right, but it is proof-layer work).

**A9 (medium). The procedure is all or nothing, so it gets skipped or faked.** v1 needs four agent sessions and
three families per law, Lean equivalence proofs with no tactic admitted, and the full procedure for most edits.
*Defeats:* the whole procedure, by not being run. *Evidence:* this task. The first step that needed a second family
ran without one, and v1 had no way to record that except to block or to write false front matter. *On bias:* the
dry run already wants `4 ≤ Lq` moved to `pre_aarch64`; v1 asks for a Lean proof `new → old` or everything again.
*Amendment:* the ladder (per-gate verdicts, what each label lets others rely on, `same-family` runs that count as
evidence but not as passes); dropping or moving a `pre` conjunct is strengthening by syntax. **Applied.**

**A10 (medium). G7 passes on five doomed attacks, and its real target cannot be replayed.** "An input where the
reference and rank 1–2 disagree" repeats G3, which is exhaustive on the scope. "An output the law permits" is not
executable for `footprint` or `returns`. *Defeats:* G7. *Amendment:* one attack per class in `ratify.toml
[attacks]` (seeded with `no-return`, `binding`, `abi-state`, `alias`, `stride`, `unwitnessed`, `over-read`,
`extreme`, each of which hits `bias` as written or was found here); a claimed success that cannot be replayed stands
until a rejection witness refutes it; postmortems add classes, so a blind spot found once stays found. **Applied.**
`redteam_minutes` stays, though self-reported: removing it would be a loosening.

**A11 (low). Sizes that are equal in every test.** *Defeats:* G3, G4, G5. *On bias:* `ld = Lq` in every `\ev` case and
every real call. Write the address in `functional` as `bg + 4 * (Lq * m + j)`: nothing executable notices. G3 never
evaluates `functional`, and G5a's memory image comes from the drafter. (The model lane did run `ld > Lq`, as a test
of the cell.) *Amendment:*
the scope sets every two size arguments apart; G5(a) places outputs with `ilk`'s own layout for the signature, not
with drafter glue. **Applied.**

**A12 (low now, high later). The procedure can be weakened without a trace.** `ratify.toml` was not in the MANIFEST
and a status line carries only `v<N>`. Lower `redteam_attacks_min`, add `anthropic2 = ["claude-fable"]`, or delete a
row of the gate table (the tool reads the gates from it), ratify, revert. A model id that matches no prefix had no
defined family. v1's G1 also checked rank-1 files only "on a host that has them", so elsewhere an anchor passes on
the hash it declares. *Amendment:* both files'
hashes in RATIFY-LOG per version and in every MANIFEST, checked by G1; loosening is a `trusted_base` change
(`cross_review_attack`); unlisted models refused; an anchor a host cannot read is rank 4 there. **Applied.**

### Notes for [task-lawdd-bias-ratify](task-lawdd-bias-ratify.md)

Found while working the examples; none changes the law here.
- `near`'s `∨ m = j` is dead: when `m = j` the distance is 0 ≤ 64. G5b will report the mutant; prove it equivalent
  or drop the disjunct. `padSeg`'s `-1` → `-2` is another equivalent mutant.
- `returns`'s `pc₁ = (x₀ 30).toNat` is already implied by the model's `Returns`.
- Under v2 the padding clauses are reference-only, so each needs an `assume` anchor saying whose decision it is.
- The AAPCS64 checklist (`ilk/lean/anchors/aapcs64.toml`) does not exist yet. The first law to cite the standard
  writes it, and it must include the FPCR rule.
