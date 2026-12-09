---
id: task-ilk-mc-author
level: low
status: pending
blocked_by: ["task-ilk-mc-source"]
---

# Experiment: write machine code directly, and reshape the syntax for agents

The user (2026-12-09): once listings build, have agents hand-write new cells
directly in the listing syntax, with no C and no assembly, and tune the
syntax until it is as ergonomic as possible for an agent to write. If it
works, listings become a source language in their own right and the C and
assembly indirection can be skipped.

Run this as an experiment with measurements, not a rewrite:

- **Subjects.** Two or three columns that have a C99 cell but no AArch64
  cell yet, written fresh as AArch64 listings. Integer-exact columns first,
  for example `dllm:mask`, `maskcols` or `gather` (check
  `proto/dllm.ilk/impl/`). AGENTS.md still requires the complete C99 tier.
  Also one hand-tuning task: make an existing cell (for example `bias`)
  faster by editing its listing, measured with `ilk bud`.
- **Protocol.** Each authoring run is a fresh agent session that gets the
  column's contract, the syntax doc and the encoding table, and nothing
  else. Record:
  - tokens written;
  - assemble errors;
  - `ilk check` failures, and how many iterations until it reaches
    `sampled`;
  - wall time;
  - the kinds of mistakes made (wrong field order, register naming, label
    arithmetic, encoding not in the table, ABI slips).
- **Syntax variants.** A/B at least one ergonomic question the listing
  design left open: one-letter registers vs `x9`, operand order, how
  immediates and shifts are written, and whether a loose input form plus a
  formatter beats writing canonical form directly. Each variant gets its own
  fresh sessions. The canonical, committed form stays exactly 1:1 with the
  words. Convenience lives only in a formatter that canonicalises, never in
  macros that hide encodings.
- **Encodings.** New cells will need encodings outside the table. Admit
  each through the SOP ([`ilk/lean/ADMISSIONS.md`](../ilk/lean/ADMISSIONS.md)), with the hardware diff
  test where the Lean model also takes it. Cells using encodings the Lean
  model lacks are labelled honestly (`sampled`/`bounded`, never `proved`).

Done when at least two listing-only cells reach `sampled` (or better) under
`ilk check` on cake, the measurements and the A/B results are in
`proto/notes/ilk-mc-authoring.md`, the winning syntax changes are folded
into the design and the table (with listings regenerated), and the note
recommends, with the numbers, whether listings should become a first-class
source language and what that would still need.
