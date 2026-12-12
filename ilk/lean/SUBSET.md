# The ILK Lean subset (charter)

Proofs that a native cell's machine words obey its law are written in a strict subset of Lean 4 (pinned
v4.34.0). The subset starts at the minimum and grows only through [ADMISSIONS.md](ADMISSIONS.md). The lists
live in one place, [subset.toml](subset.toml), which the subset gate reads; this page says what they mean.

**Scope.** `pkg`: package `.ilk.lean` files (agent-written laws trusted through the
[ratification procedure](RATIFY.md), AI-written proofs). `lib`: ILK's own library
under `ilk/lean/` (ISA semantics, decoder, shared lemmas). Both share one axiom allowlist and one forbidden list,
because a package proof is only as sound as the library it imports. `lib` may also declare `structure` and
`inductive` (machine state, instruction AST); `pkg` may import only the library and defines no new types.

**Starting minimum.** Lean core (implicit `Init`) only: no Std, Lean, Mathlib or Batteries. Axioms: `propext`,
`Quot.sound`. Tactics: none, so the first proofs are term-mode and each tactic enters by entry (nine have:
A-0002 to A-0010). Forbidden: `sorry`,
`axiom`, `unsafe`, `partial`, `opaque`, `noncomputable`, `implemented_by`/`extern`/`csimp`, `native_decide`,
`bv_decide`, `Lean.ofReduceBool`, custom syntax, macros, elaborators, attributes, every `#` command (`#eval`,
`#exit`, ...), and `set_option` unless allowlisted.

**What Lean 4.34 actually does** (measured on tosh, 2026-12-09; corrections to the first draft):

- `funext`, `omega`, `split`, `bv_omega` and `decide` over `∀ x : BitVec n` report `Quot.sound`; `simp` reports
  `propext`. Without both allowed almost nothing passes. `rfl`, `cases`, `induction`, `rw` report none.
- Correction (2026-12-10, [A-0003](ADMISSIONS.md)): `omega` reports `Classical.choice` when a hypothesis in scope or
  the goal contains `↔`, when the goal is a conjunction, and when the goal is not arithmetic. Core's lemmas about
  `~~~` (`BitVec.toNat_not`, `getLsbD_not`, `neg_eq_not_add`, `shiftLeft_ushiftRight`) depend on it too.
- `Classical.choice` arrives through `by_cases` on a Prop without a `Decidable` instance, `classical`,
  `Classical.em`, and **every `bv_decide`** (even one its preprocessing closes without the SAT solver).
- `Lean.ofReduceBool` is deprecated (it depends on the axiom `Lean.trustCompiler`). `native_decide` and
  `bv_decide` now add a fresh axiom per proof, `<thm>._native.<tactic>.ax_N_M`, asserting the compiled
  evaluator's answer (`decide P = true`, `verifyBVExpr … = true`). The allowlist rejects them by name;
  `*._native.*` names the reason. `bv_decide` also needs `import Std.Tactic.BVDecide`.
- `set_option debug.skipKernelTC true` is accepted silently and invisible to `#print axioms`, and `#exit`
  skips the rest of a file with only a warning. Only the static pass catches these, so it is trusted.
- `opaque` constants report no axiom. They are refused statically because they hide meaning.

**The gate.** `ilk prove` runs [subset_gate.py](../subset_gate.py) before Lean: a static pass over every source
file of each proof (scope `pkg`) and over this library (scope `lib`; `[imports].lib`
lists `ilk-lib`, so the library imports its own `IlkLean*` modules and nothing else), then `#print axioms` on each law and `<law>_proof`,
judged against the exact allowlist. Findings print as `file:line:col: rule: message`. The pass is lexical: it
sees every forbidden word, `#` command, option, attribute and import, and tactic heads at block columns, after
`;` `<;>` `·`, `=>` of alternatives and combinators; the axiom audit and kernel back the rest.

**Admission SOP.** An addition (Lean feature, tactic, import, axiom, option, ISA instruction, law helper,
verdict kind) enters only with a dated entry in [ADMISSIONS.md](ADMISSIONS.md), committed with its
`subset.toml` change, giving: **Need** (the real cell or law it blocks; hypothetical cells don't count),
**Pain** (measured cost without it: proof lines, check seconds, or impossible), **Fear** (what it adds to the
trusted base and how it could let a false proof pass), **Cheaper alternative tried** (what, with the result),
**Removal trigger** (when it comes back out). No person signs an admission. `subset.toml` `[authority]` assigns
each kind to a procedure tier, defined in [ADMISSIONS.md](ADMISSIONS.md). **single** covers tactics, options,
commands, and ISA instructions (an instruction also needs a passing diff test against hardware;
for WebAssembly, which has no hardware target, [four engines](difftest/wasm/README.md) stand in for it).
**cross_review**
covers imports, law helpers, and verdict kinds: the single tier plus a review by another model family and a retro
check. **cross_review_attack** covers axioms, unforbidding anything, and trusted-base changes: cross_review plus a
replayable attempt to prove `False` with the addition. `debug.skipKernelTC` is never admissible.

**Trusted base.** A `proof` verdict is believed only as far as these: the Lean v4.34.0 kernel and `Init`'s
definitions (`Nat`, `BitVec`, `UInt64`); the subset gate (static pass and axiom audit); the AArch64
semantics in `lib`, diff-tested against hardware; for WebAssembly, [the model and its assumptions](IlkLean/Wasm/README.md),
including the assumption that engine consensus represents the spec; the Linux system-call contract in `lib` (`IlkLean.Linux`, its
named assumptions K-…, and `IlkLean.Linux.Uring`'s U-…), for laws about programs that call the kernel; the decoder from words to instructions, diff-tested
against an assembler/disassembler; the extractor that takes the cell's bytes from the built object and hashes
them; the ratified law statements and law helpers (they define what is proved), and so the
[ratification procedure](RATIFY.md) and the anchors it checks them against; the hardware matching
the semantics; and the cell's callers meeting its stated preconditions (ABI, `\cap`). `//@` and `/*@ @*/`
annotations in C or assembly are **not** trusted: each is an obligation the proof discharges.
