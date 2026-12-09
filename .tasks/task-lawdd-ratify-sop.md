---
id: task-lawdd-ratify-sop
level: low
status: done
blocked_by: []
---

# Write the law ratification procedure (v1)

Write [`ilk/lean/RATIFY.md`](../ilk/lean/RATIFY.md): a versioned, step-by-step procedure that lets
agents' laws be trusted without a human signature. Read
[task-lawdd-ratify](task-lawdd-ratify.md) for the intent and
[AGENTS.md](../AGENTS.md) ("Convention, made explicit"). The idea to
develop, sharpen and cut where a step isn't worth its cost:

**Anchors.** A law is only as good as what it is checked against. Rank the
sources:
1. External executable artifacts: upstream models, golden outputs, other
   people's reference implementations.
2. The package's executable reference (NumPy `\law`).
3. The user's prose and examples (`\in`, task text, conversation).
4. The drafter's assumptions.

Every clause of a law cites its anchor. Clauses anchored only in drafter
assumptions are listed, and each needs a gate below that bears on it.

**Gates** (each leaves an artifact or a ledger record):
1. **Provenance:** each clause maps to an anchor, checked by a script that
   reads the citations.
2. **N-version drafting:** at least two drafters from different model
   families write the law in isolation from the same anchors. Their drafts
   are proven equivalent in Lean, or the procedure produces a
   distinguishing input, which is then settled against anchors 1–2 (never by
   opinion).
3. **Executable agreement:** the law's reference agrees with anchors 1–2 on
   the `\ev` cases and exhaustively on a small scope (every input up to
   small sizes, Jackson's small-scope hypothesis).
4. **Real-call vacuity:** every precondition is satisfiable (a witness is
   proven) and holds for every real call seen in golden or driver runs, so
   the law covers how the cell is actually used.
5. **Strength:** the law implies what the evidence it supersedes checked
   (for example `tol 0` → bit-exact), and kills a mutant set: plausible
   wrong references (off-by-one, swapped predicates, wrong constants).
6. **Back-translation:** a fresh agent sees only the law and writes plain
   English. A judge from another family compares it with the prose intent
   (anchor 3). Mismatches are findings.
7. **Red team:** an agent gets a fixed budget to write an implementation
   that satisfies the law but contradicts anchors 1–2. A success means the
   law is too weak.

**Status and change rules.** The status line is
`-- status: RATIFIED procedure v<N> <date> evidence:<hash>`, a hash of
the gate artifacts. Any edit voids it. Strengthening a ratified law only
needs the gates re-run on the changed clauses. Weakening it needs the full
procedure plus a written reason.

**Escalation.** Only when anchors genuinely conflict and no evidence settles
it. Then the user is asked for intent in prose, never to read Lean.

**Learning.** When a ratified law later proves wrong, write a postmortem and
add or strengthen the gate that would have caught it. Bump the procedure
version; laws ratified under older versions say which version they passed.

Also replace person-based authority elsewhere with process. `ilk/lean/subset.toml`
`[authority]` and `ADMISSIONS.md` currently route axioms, imports and
trusted-base changes to the "intent holder". Rewrite that as tiers of
procedure, for example single-agent admission versus admission plus
independent cross-family review plus a retro check. Also update `SUBSET.md`,
the status-line handling `ilk/prove.py` documents, and
[`proto/notes/ilk-multifile-design.md`](../proto/notes/ilk-multifile-design.md) (the human-owned `laws/` wording).
Keep the code changes to the docs and the data. `ilk ratify` is
[a separate task](task-lawdd-ratify-tool.md).

Done when `RATIFY.md` fits on about two screens, every gate says exactly what
artifact it leaves and where, the authority tiers are process-based, and the
docs above are consistent.

## Evidence (2026-12-09)

Wrote [RATIFY.md](../ilk/lean/RATIFY.md) (v1; 82 lines), [ratify.toml](../ilk/lean/ratify.toml) (version, model
families, budgets: the data `ilk ratify` will read), and [RATIFY-LOG.md](../ilk/lean/RATIFY-LOG.md) (append-only
versions and postmortems). Checks: `python3 ilk/test_ilk.py` passes (42 tests, 7 skipped for no Lean on this host).
Both TOML files load with `tomllib`. Nothing reads `[authority]` in code (grep), so renaming its keys breaks nothing.
`tools/markdown-links --check` is clean on every doc touched.

**Changes to the sketch, each with a one-line reason.**
- Anchors are pinned, not just cited. Each one has a `sha256`, and rank-3 anchors carry a verbatim `quote` that G1
  finds in a committed file, so an agent's paraphrase can't pass as the user's intent. Normative standards
  (AAPCS64, IEEE 754) count as rank 1 with a section and a quote. Rank 2 counts only while its `golden` record passes.
- Clauses get an exact definition (a top-level def, or one `∧` conjunct of `pre`) and an inline `--@ clause: anchors`
  tag, so G1 is a lexical script. A tier-only assumption must live in `pre_<T>`, which keeps the law hardware-neutral.
- Artifact rule: machine gates write verdicts to the ledger (`<pkg>:<col>/law@ratify`) and can be regenerated. Agent
  gates leave files in `laws/<col>.ratify/` with front matter (`model`, `family`, `session`, `date`, `brief` hash).
  The `MANIFEST` is in `sha256sum` format, so anyone can re-check it with coreutils and no hidden hashing.
- G2: the blind drafter gets a generated `brief.md` (anchors plus interface skeleton, never a draft) so that its
  isolation can be checked. Disagreements between true-of-anchor drafts go to "the stronger law wins", not a vote.
  Lean equivalence is preferred; `method = "scope"` is allowed in v1 because no tactics are admitted yet.
- G3: "small scope" is made concrete. The value sets must include c−1, c, c+1 for every literal in the law, which
  targets off-by-one errors at the boundary (e.g. `win = 64`). G3 also compares directly with rank 1 when the
  upstream exposes the quantity (an ONNX node turned into a graph output, or upstream preprocessing code), because
  end-to-end logits can hide a rare mask error.
- G4 adds a **necessity witness** per assumption-only conjunct. Real calls only catch preconditions that are too
  strong for today's callers; the witness also drops conjuncts that nothing needs. A conjunct with no witness and
  no reason is removed.
- G5 merges "supersedes" into one generic check: flip one output element and the law must fail.
- G6 strips comments before back-translation (the law's docstrings would otherwise leak the intent) and needs three
  families (drafter, back-translator, judge). The judge rules per numbered intent sentence and per clause, so the
  verdict can be checked.
- G7 is narrowed to finding an input or output the law permits but the anchors forbid. Attacks must be replayable,
  with a minimum count, so an empty "found nothing" report doesn't pass.
- Cut: re-running the agent gates for comment-only changes or anchor-byte churn. A change table says what re-runs.
- Added: a no-upstream path (user examples become closed `ex_<n>` laws, and G6 runs with two judges), retroactive
  re-runs when the version bumps, and escalation that always carries a distinguishing input.

**Authority, person → process** (trusted-base change, reported here as AGENTS.md asks). `subset.toml` `[authority]`
is now `single` / `cross_review` / `cross_review_attack`. Axioms, unforbids and trusted-base changes need a
cross-family review, a retro check, and a replayable attempt to prove `False`. [ADMISSIONS.md](../ilk/lean/ADMISSIONS.md)
defines the tiers, adds a `confirm` verb for retro checks, and leaves A-0000 as written (append-only).
[SUBSET.md](../ilk/lean/SUBSET.md) now names the ratification procedure as part of the trusted base. The `ilk/prove.py`
docstring describes the v1 status line and states honestly that the current reader still accepts only the interim
form (display only). The tool change belongs to [task-lawdd-ratify-tool](task-lawdd-ratify-tool.md).
[The multi-file design](../proto/notes/ilk-multifile-design.md) §2–§4 no longer say "human", and neither does
[task-lawdd](task-lawdd.md). Remaining "intent holder" mentions are in closed tasks and the separate sharing design,
so they were left alone.

**Dry run against `bias`'s nine assumption-only preconditions** (input for
[task-lawdd-bias-ratify](task-lawdd-bias-ratify.md); nothing changed in the law here):
- `4 ≤ Lq`: tier-only (both aarch64 loops test at the bottom) → move to `pre_aarch64`. G4 necessity: `Lq = 0`, run
  guarded. Real calls have `Lq` a multiple of 16, ≥ 16.
- `L ≤ Lq`: rank 2, because NumPy `mask_bias` raises. Cite `ref`; this is not an assumption.
- `Lq ≤ ld`: G4 necessity (overlapping rows make `functional` false). Real calls have `ld = Lq`.
- `pos` bound only for `i < L`: rank 2 (padding positions are defined as 0). Cite `ref`.
- 4-byte alignment: rank 1 (C element alignment). G2's "stronger law wins" drops it if the proof survives unaligned.
- `sp % 16 = 0`: rank 1 (AAPCS64), and tier-only → `pre_aarch64`.
- Scratch usable: tier-only → `pre_aarch64`; the HOOK models it.
- No wrap and `8·Lq ≤ sp`: G4 reason (addresses are modelled as `Nat`), plus real calls.
- Pairwise disjointness: G4 necessity (`bg = bl` makes the `bl` writes clobber `bg`), plus real calls.
- Also found: `\cap pre (t8103)` names a retired tier, and G3's literal margin requires the scope to include
  position differences 63, 64 and 65 and positions near `2^30`. `bias_xcheck.py` already covers some of these;
  that lane will move it to `laws/bias.ratify/xcheck.py`.
