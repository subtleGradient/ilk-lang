---
id: task-tick-loop-history-induction
level: low
status: done
blocked_by: ["task-tick-loop-indexed"]
---

# Carry the generation history across the loop back edges

Use the [serving transfers](task-tick-loop-serving.md) and [route induction](../proto/tick.ilk/laws/loop_route.py)
to derive `valid (slot t.mem f) (story tr f) lag` from `serviceStart` and distinct setup
descriptors in the [machine binding](../proto/tick.ilk/laws/loop.aarch64.ilk.lean).
`serviceStart` adds the x20 timer identity and actual header payload to `vacantStart`.
No assumption about epoll ADD succeeding, event freshness, earlier slot contents, or
an earlier prefix satisfying the trace law.

- At word 171 derive the packed entry state from earlier reads. At 183 relate it to the
  history **excluding** the read in `parseInput`. Rejoin on pending and EAGAIN, and follow
  all other responses through the whole-header store or close. Frame every other live fd.
- Derive lag zero at 137, 149, 171 and 280, one at 284. At 291 split waiting clients at
  x15: lower fds have been aged, the rest still lag one. Track x16 after the cursor moves.
  Use the age-five and short-send close edges before rejoining the scan.
- At 284 recover the pre-clock waiting relation and apply `pagesOf` and `countClock`.
  Compose with `countLive` for `tickCount`. Keep transient mode/`served` disagreements
  local to their actual instructions.

Done when these reachable facts pass both proof gates and are recorded in the ledger.
Leave scheduler fairness, delivery, and latency outside this induction.

## Evidence

- `31e1b52`, cake: `ilk prove proto/tick.ilk --col loop` checked all 80 draft laws
  through the subset and axiom gates. [Ledger](../proto/ledger.json) proof text
  `32e46f01d78a294c00f873dc936f10ae4914b94ce60147bbbe26bd04326a0170`.
  Tosh reproduced the same record except for the timestamp; cake also ran the
  native AArch64 listing gate that tosh skips.
  [Word extraction](../proto/tick.ilk/laws/loop_words.py) matched the listing, embedded
  cells and ELF `4f4eceb5b313edd67e34a5309abf8f4266e3ff876139be674bb6ffa24844d764`.
  All 187 rows regenerate exactly. No new assumptions, axioms, trusted code or
  proof-limit changes. No ratification or whole-server rung.
- [walkHistory](../proto/tick.ilk/laws/loop_history.lean) extends the executed prefix by
  one step at a time, including the actual `openAfter` and `watchAfter` transitions.
  Each [row](../proto/tick.ilk/laws/loop_history.py) observes one arbitrary fd below
  43064. `observed` starts from no clients. `checkpoint` recovers the physical census,
  grid and route from the past; it assumes no semantic conclusion about the next step.
- `parserHistory` at 183 gives a live pre-read generation, mode 1, its prior waiting
  relation and the exact post-read feed. The positive read witness is carried from
  171. The parse return updates only that client's parser and verdict. An EAGAIN
  rejoins without advancing the parser. Whole-header promotion and whole-chunk
  preservation use the actual send arguments and returned length.
- `waitingFrontier` gives the lag at 137/149/171/280 and on both sides of x15 at 291.
  x16 is the exception after x15 advances. At five the branch goes to close; a short
  chunk also goes to close. Reuse restarts the history even when ADD fails.
- `servingSnapshot` at 284 recovers the pre-clock waiting age and the one-tick lag.
  `pagesOf` and `countClock` identify the filtered **list**, not just its size.
  `countLive` then gives existence and the exact `tickCount` in every first return.
  The [transient examples](task-tick-loop-serving.md#evidence) remain valid; no
  all-PC mode equivalence is asserted.
- [Regenerated mutants](../proto/tick.ilk/laws/loop_mutant.py) on cake: reversing
  the mode-2 read test at 174 (`54000520` → `54000521`) failed in `line174` alone.
  Skipping the slow-client close at 318 (`aa1003e0` → `17ffff4b`) now fails in
  `line318` as well as `chunkPath_proof` and `closeTickArgs_proof`: the back edge
  requires a valid generation again.
