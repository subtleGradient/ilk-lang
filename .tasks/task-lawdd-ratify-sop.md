---
id: task-lawdd-ratify-sop
level: low
status: pending
blocked_by: []
---

# Write the law ratification procedure (v1)

Write `ilk/lean/RATIFY.md`: a versioned, step-by-step procedure that lets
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
