---
id: task-lawdd-ratify-tool
level: low
status: pending
blocked_by: ["task-lawdd-ratify-sop"]
---

# `ilk ratify`: run the mechanical gates and record the verdict

Implement the gates of [RATIFY.md](../ilk/lean/RATIFY.md) that a machine can
run. That means provenance citations, executable and small-scope agreement,
the real-call precondition check, and mutant kills. Also check the
agent-run gates' artifacts (drafts, the equivalence proof, the
back-translation verdict, the red-team report): that each is present,
well-formed and hashed. Write the evidence hash and the status line. Have
`ilk prove` report UNRATIFIED for any law whose evidence is missing or
stale.

Done when `ilk ratify` refuses a law missing any artifact, records a
ratification in the ledger, and voids it when the law or an artifact
changes, with tests. Run it on tosh or cake, never heavy on gold.
