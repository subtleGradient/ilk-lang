---
id: task-lawdd
level: high
status: pending
blocked_by: ["task-lawdd-subset", "task-ilk-multifile", "task-lawdd-a64", "task-lawdd-bias", "task-lawdd-retro", "task-ilk-mc", "task-lawdd-ratify", "task-ilk-honest-labels"]
---

# Law-driven development for AArch64 cells: prove one real cell

Today ILK's `\law` is an executable NumPy spec and `\ev` is sampled or
exhaustive testing. Bend proves laws, but only about Bend code; its foreign
C and JS sit outside its proofs. This project makes a law about a native ILK
cell hold **for every input**, with a proof a machine checks in seconds.

Principles (decided with the user, 2026-12-09):

- **Verify the bytes, not the source.** The proof is about the machine words
  of the cell that `ilk` built and hashed. C is one way to produce those
  words; there is no "safe C" dialect and no trusted compiler.
- **The machine code is the source of truth** (user, 2026-12-09). Each
  cell's words are tracked in git as a canonical, diff-friendly, exactly
  round-tripping listing ([task-ilk-mc](task-ilk-mc.md)). C, assembly or a
  language invented later are all just ways to produce those words: none
  is required and none is forbidden, and any of them can be thrown away and
  regenerated. Laws and proofs bind to the listing.
- **AArch64 first, depth first.** Support exactly the instructions, Lean
  features and law shapes that the cells we have written need, one cell at a
  time. First cell: `mayaz:bias/aarch64`
  ([bias.s](../proto/mayaz.ilk/impl/aarch64/bias.s)), which is integer-exact
  (`tol abs 0`), 85 lines, ~25 distinct mnemonics, and uses the stack.
- **A strict subset of Lean is the proof kernel.** Package files in that
  subset use the double extension `.ilk.lean`. Anything beyond the starting
  minimum enters through the [admission SOP](task-lawdd-subset-sop.md), which
  makes it pay in written need, pain and fear.
- **Laws are trusted by process, not by a person** (user, 2026-12-09,
  replacing Bend's human-owned LAWS role). Agents draft laws from
  independent sources, and a law is RATIFIED only by passing the
  [ratification procedure](task-lawdd-ratify-sop.md): provenance,
  independent drafts proven equivalent, agreement with the executable
  reference, back-translation, killing mutants, vacuity checks, a red team.
  When a wrong law slips through, the procedure is what gets fixed. The
  user supplies intent in prose and examples, never formal signatures.
  AI-written proofs and the checker gate stay as before.
- **Multiple files, one extension per kind.** `spec.ilk`'s single-file
  syntax is being replaced ([task-ilk-multifile](task-ilk-multifile.md)).
- **Annotations live in comments, not new syntax** (user, 2026-12-09). Any
  metadata a C or assembly cell needs (loop invariants, a pointer's region,
  the cut points where a proof starts) goes in standardised comments, the
  way JSDoc types live inside plain JS: `//@ ...` lines or `/*@ ... @*/`
  blocks. The language stays unchanged and there is no extra compile step.
  An annotation is untrusted: the proof has to discharge it, so a wrong one
  fails rather than lets a false law pass. The assembler's DWARF line table
  (`-g`) ties each annotation to the instruction address it describes. Laws
  stay in the law files, which the ratification procedure owns.
- **Proofs are evidence keyed by hash.** A proof holds for the cell bytes,
  the law, the ISA semantics and the Lean toolchain that produced it, and is
  re-checked only when one of them changes.

Verdict ladder this project grows toward (only L0, L1 and L4 for `bias`):
L0 cage structure (ms) · L1 footprint: every load and store inside the
regions `\cap` names, for every size (seconds) · L2 exhaustive sweeps
(already exist) · L3 bounded symbolic equivalence · L4 full functional law.

Non-goals: decompiling, lifting or editing existing programs, binaries or other projects' code; everything is written new (user, 2026-12-09: rebuild from scratch instead). Also: existing C codebases, GPU/Metal/ANE/AMX tiers, x86-64 (for now),
a complete ISA, float error-bound proofs (until a later cell earns them),
replacing the NumPy `\law` (it stays as the executable reference).

Done when `mayaz:bias/aarch64` has a ratified law and a checked footprint
and functional proof recorded as `proof` evidence in the ledger, a mutated
`bias.s` is rejected, the trusted base is written down, and the
[retro](task-lawdd-retro.md) has picked the next cell under the SOP.
