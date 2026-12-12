---
id: task-tick-nonreturning-gate
level: low
status: done
blocked_by: ["task-tick-loop-productivity", "task-tick-setup-proof"]
---

# Gate whole-program nonreturning evidence separately from returning cells

Apply the [gate review](task-tick-prove-loop.md#nonreturning-gate-review-2026-12-12-0a20677)
to a fixed typed statement for the shipped ELF. Preserve the returning proof criteria.
Bind the checked theorem, executable and assumptions into versioned evidence.

Done when the checker accepts a complete positive control and rejects post-setup
safety alone, stale identities, vacuous premises, stuck execution and silent spin.
Document the label and its scope before using it on the server.

## Evidence (2026-12-12, lane/tick-prove-loop)

- Fast-forwarded to `6d4962c`. `0bb3876`: [TickLinuxA64V1](../proto/tick.ilk/README.md#whole-program-gate-ticklinuxa64v1)
  is an eleven-part conjunction declared before any implementation. [The driver](../ilk/prove.py)
  typechecks the root theorem against it and audits the type and both proofs in
  addition to all 97 draft laws. Cake accepted the complete proof and rejected
  `post-only` at the generated type check with the individual laws still present.
  Final fresh replay 163.75 s; `44f3181` records all ten current proof receipts.
- [The extractor](../proto/tick.ilk/laws/loop_words.py) confirmed the listing,
  embedded cells and ELF `4f4eceb5b313edd67e34a5309abf8f4266e3ff876139be674bb6ffa24844d764`.
  [Gate tests](../ilk/test_labels.py) independently reconstructed all 594 words.
  At the identity gate they rejected changed ELF and Lean words (unsupported,
  exit, self-branch, bad arena and bad HTTP), changed entry/reply relations,
  stuck and stuttering steps, weaker laws, changed proof, listing and ledger,
  and inconsistent newer merge candidates. These are pin checks, not Lean
  refutations of changed laws.
- [Regenerated proof controls](../proto/tick.ilk/laws/loop_mutant.py) run past
  the pin check. Cake rejected the reachable self-branch at 137 in `descent137`
  and `waitArgs_proof`. Tosh rejected word 318 (`aa1003e0` → `17ffff4b`,
  wait again instead of closing the slow client) in exactly `chunkPath_proof`,
  `closeTickArgs_proof`, `line318`, `sweep318` and `visit318`.
- **Trust boundary:** [the checker profile](../ilk/labels.toml) fixes the pairing
  of the ELF, listing, generated contract and Lean model. The checker and local
  ledger are trusted for provenance. The proof hash now covers [labels.py](../ilk/labels.py)
  alongside the driver and subset gate. No new axiom, ISA, Lean admission or
  returning-cell criterion. See [process entry](../proto/tick.ilk/README.md#from-process-entry-to-l5)
  and [syscall assumptions](../proto/tick.ilk/README.md#trace-and-syscall-assumptions):
  Linux mappings, SP, fd allocation, clock success, register/memory effects,
  fd limit and watches, close and nonblocking peer I/O. Setup errors may exit.
  Transition bounds imply no scheduling, readiness, delivery or time bound.
- `ilk checks` matched master `6d4962c`. Cake replayed the nine other records:
  `gather`, `bias`, `parse`, `render`, `slots` retain `proved (draft law)`;
  hello and the three Flight proofs earn no cell rung. The first label suite
  caught the stale bias receipt before refresh and a test editing only stripped
  trailing whitespace. Replayed bias and changed the control to alter assembled text.
  Tosh aligned tick; final [label tests](../ilk/test_labels.py) ran 36 tests
  without failures and [checker suite](../ilk/test_ilk.py) ran 156 with five
  skips and no failures.
- Tosh replayed [Flight Wasm](../proto/flight.ilk/ref/wasm/prove.py), rejecting
  all six mutant groups. Only the gate and labels hashes changed in the
  [receipt](../proto/flight.ilk/ref/results/wasm-lit.json); `--status` matched.
  No general encoder proof.
- **Label:** `lean pass (draft law)`, `earns: []`. The separate
  [verdict admission](task-tick-nonreturning-admission.md) needs another model
  family and a retro check. No whole-server label or law ratification. The
  [parent](task-tick-prove-loop.md) remains pending.
