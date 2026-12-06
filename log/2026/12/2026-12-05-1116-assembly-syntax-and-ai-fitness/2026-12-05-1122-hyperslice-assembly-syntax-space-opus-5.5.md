Source: inline context

# Hyperslice: the latent space of all assembly syntaxes (opus-5.5)

- Date: 2026-12-05 11:22
- Model: claude-opus-5-5 (suffix `opus-5.5`)
- Variant: Junior speed with Pro hooks. The probes in §10 make the slices falsifiable.
- Independence: a sibling run ([`2026-12-05-1116-assembly-syntax-hyperslice-sol-6.2.md`](2026-12-05-1116-assembly-syntax-hyperslice-sol-6.2.md)) was already in this folder. I did **not** read it before writing this note, so the two runs can serve as independent slicers (P7).
- Seed (user): "the latent space of all possibly assembly code syntaxes. some can be 1:1 mapped to machine code back and forth with minimal effort. some are token golfed such that each thing is a single LLM token. some allow reusing the existing ecosystem of LSP servers. some look like normal JS or ruby code or whatever. some use namespaces so you can tell at a glance wtf is going on with minimal context. some require deep expertise already."

## 0. Hyperblob

The blob holds every way a human or a model could write down a machine instruction stream, plus everything that isn't one. It includes Intel/NASM, AT&T/GAS, ARM UAL, RISC-V GNU, Go Plan 9, objdump listings, hex dumps, WAT, eBPF pseudo-C, Hexagon and Blackfin algebraic forms, HLA, embedded builders (xbyak, asmjit, iced CodeAssembler, PeachPy, Metasm, dynasm), Lisp `(inst ...)` assemblers, inline `asm!` strings, Typed Assembly Language, spec languages (Sail, ARM ASL, XED datafiles), LLVM IR/MIR at the edge, hypothetical glyph or token-golfed syntaxes, and projectional or visual editors.

The seed properties are points to locate. They are not razors yet:

- **s1**: round-trips with bytes
- **s2**: one concept per token
- **s3**: reuses LSP
- **s4**: looks like JS/Ruby
- **s5**: namespaced and readable with little context
- **s6**: requires deep expertise

Provisional target **T**: a syntax worth building for agent-plus-human co-authoring and review in 2026. I hold this loosely. Each slice reports where T lands and where the seeds land.

## 1. Slice log

Format: **Razor**, then Blob A | Blob B, then where T lands, then notes.

### S01 Bytes→text→bytes fidelity
- A **Complete**: every byte sequence has a spelling that reassembles to exactly those bytes. | B **Lossy**: the assembler's choices win.
- Seed s1 lives here. Standard x86 syntax is in B. `add eax, ebx` has two encodings (`01 D8` and `03 C3`), and the text can't say which one it means.
- Escape hatches already exist:
  - GAS pseudo-prefixes `{load}`, `{store}`, `{disp8}`, `{disp32}`, `{vex3}`, `{evex}`
  - NASM `strict`
  - ARM UAL `.N` / `.W`
  - RISC-V explicit `c.*` mnemonics plus `.option norvc`
- T → A.

### S02 Text→bytes→text canonicality
- A **Canonical**: one spelling per encoding. | B **Many spellings**: aliases, number bases, optional size keywords, pseudo-ops.
- objdump output is in A here but in B on S01: the text is canonical but doesn't pin encodings. Authoring syntaxes are in B by design.
- T → A **at rest** (after a formatter runs) and B **while typing**. This slice separates the authoring syntax from the storage syntax.

### S03 Bijection grain
- A **Instruction grain** | B **Program grain**
- A program still won't round-trip without metadata, even when every instruction is complete (S01-A) and canonical (S02-A):
  - labels come back as `L_0040`
  - comments vanish
  - on variable-length ISAs, telling code from data is undecidable in general, and instructions can overlap
  - branch relaxation is a global fixpoint: jump size depends on distance, and distance depends on jump sizes
- T → A, with a sidecar for the rest. See W2.

### S04 Token count per instruction
- A **Dense** | B **Sparse**
- This is seed s2. On its own it's a weak razor. Q2 is where it starts to matter.

### S05 Token familiarity
- A **Prior-aligned**: tokens the model has seen in this role millions of times. | B **Novel**: invented glyphs, rare unicode, new mnemonics.
- A single token isn't necessarily a well-understood token. Undertrained tokens (the SolidGoldMagikarp class) are cheap to emit and expensive to trust.
- T → A.

### S06 Surface resemblance to a host language
- A **Mimic**: reads like C, JS, or Ruby. | B **Native**: reads like asm.
- This is seed s4. Mimic examples:
  - eBPF LLVM syntax: `r0 = *(u32 *)(r1 + 0)`, `if r1 > r2 goto +3`
  - Hexagon: `r0 = add(r1, r2)`
  - Blackfin: `R0 = R1 + R2;`
  - builder APIs: `a.mov(rax, 1)`

### S07 Parse membership in a host language
- A **Hosted**: the file is valid TS, Ruby, Python, Lisp, or JSON. | B **Sovereign**: the file needs its own parser.
- Seed s3 mostly lives here, not in S06. eBPF syntax looks like C but isn't C, so it gets no free tooling. JSON and S-expression instruction lists look nothing like JS, but they're hosted, so they get free schema and LSP support.
- T → A for the authoring layer (see Q3).

### S08 Information residence, cut 1
- A **Explicit**: the meaning is on the line. | B **Implicit**: the meaning lives somewhere else.
- Seed s5 pushes toward A. Seed s6 is a symptom of B.
- This turned out to be the cardinal slice. S09 and S10 keep cutting inside B.

### S09 Information residence, cut 2 (inside Implicit)
- A **Artifact-resident**: modes and state in this file. Examples: `bits 32`, `.code16`, `.thumb`, `.intel_syntax`, `.option rvc`, a macro defined 400 lines up. | B **Spec-resident**: constant conventions that hold in every file.
- Artifact-resident information makes a line's meaning depend on where you start reading. That breaks "tell at a glance" for humans, and for models that read chunked or retrieved excerpts.
- T → B. The artifact-resident home stays empty.

### S10 Information residence, cut 3 (inside Spec-resident)
- A **Small spec**: a handful of defaults anyone can hold in their head. | B **Large spec**. Examples:
  - x86 implicit operands: `mul` writes `rdx:rax`; `rep movsb` reads `rcx`, `rsi`, `rdi`
  - AT&T suffix inference
  - `ah` vs `al`
  - Go pseudo-registers `FP`, `SB`, `SP`
- Seed s6 is B.
- T → A.
- Together, S08–S10 give four homes for a bit of meaning: **line**, **file**, **spec**, and **the reader's prior**. See §9.

### S11 Reader species
- A **Model-legible** | B **Human-legible**. Crossed with itself this gives four cells: both, either one, or neither.
- "Expertise" means different things for each species. For a model, expertise is corpus frequency. AT&T x86 is expertise-heavy for humans but close to free for models, thanks to decades of GCC `-S` output on the web. A brand-new human-friendly syntax is cheap for humans to learn but starts with zero prior for models.
- T → both. That pins T near the existing mnemonic vocabulary.

### S12 Lowering distance
- A **Literal**: one line = one machine instruction, or one VLIW packet. | B **Lowering**: macros, pseudo-ops (`li`, `la`), HLA `if/while`, Go assembler rewrites. Go's own asm guide says its assembler is not a direct representation of the underlying machine.
- B can't be complete (S01-A) unless the lowering is deterministic and the lowered form can be recovered.
- T → A in the stored form. B is allowed only in a host meta-layer (S21).

### S13 Register allocation resolved: WALL
- A **Physical registers** (aliases such as ARM `.req` are fine) | B **Virtual values** (SSA, `%x`)
- Cutting into B leaves assembly and enters IR (LLVM IR, QBE, Cranelift). I couldn't slice further without changing the topic (W1).
- T → A. This slice marks the boundary of the concept itself.

> Boredom point. S14–S28 are the "do it at least that many more times" pass.

### S14 Direction marking
- A **By convention**: operand order. Intel is dest-first; AT&T and Plan 9 are src-first. | B **By syntax**: `=` or `->` carries the direction.
- At first this looked trivial (a paint-color slice). It survived because corpora that mix conventions are a real source of model errors: the same mnemonic means the opposite thing in different files. Algebraic syntax removes the ambiguity as a side effect.
- T → B, or A with one convention enforced everywhere.

### S15 Effect visibility
- A **Honest**: every read and write is printed, including flags, implicit registers, the stack pointer, and memory. | B **Terse**: the opcode implies them.
- This is the strongest single driver of "wtf is going on at a glance."
- Honest effects are redundant because they can be derived from the opcode, so the assembler can **check** them. Redundant but verified annotations are types for asm.
- T → A as an option (a view or annotation), at least for flags and implicit operands.

### S16 Operand typing
- A **Typed**: width, class, and kind are carried and checked. Examples: WAT `i32.add`, TAL, builder APIs with `Reg64` vs `Reg32` host types. | B **Untyped names**.
- Hosted builders get typing nearly free from the host type checker, which links this slice to S07.

### S17 Syntactic Hamming distance
- A **Sparse valid space**: most single-token mutations fail to assemble. | B **Dense valid space**: `rax`→`rbx`, `jl`→`jle`, `0x10`→`0x01` all still assemble.
- Think of it like an error-correcting code: redundancy pushes valid programs apart, so hallucinations fail loudly. S15 and S16 are the mechanisms that create that distance.
- This is in tension with S04 (density). T → A wherever verification can be mechanical.

### S18 Source of truth
- A **Text is the truth; bytes are derived** | B **Bytes are the truth; text is an annotation** (listings, patch files, hex editors)
- B makes completeness (S01) free, but see S19.

### S19 Edit locality / diff stability
- A **Local**: inserting one instruction changes about one line. | B **Cascading**: absolute addresses, offsets, and byte columns all shift.
- This kills naive bijective syntaxes that inline the bytes in the text. Labels and relative references keep a syntax in A. If bytes are shown, they belong in a derived view or a sidecar, never in the diffed source.
- T → A.

### S20 Topology
- A **Sequence**: flat lines, labels, jumps | B **Tree**: WAT folded form, HLA blocks, Forth-style nesting
- Machine code is a sequence with a jump graph. Trees are sugar except on ISAs that are structured themselves (Wasm). Tree forms cut down on label noise but hurt grep (S24).
- T → A in storage, with B available as a lens.

### S21 Meta-language
- A **Host language as the macro layer** (xbyak, asmjit, PeachPy, Lisp assemblers, Zig comptime) | B **Bespoke macro language** (NASM preprocessor, GAS `.macro`, MASM) | C **None**
- Seed s4 pays off more here than at the surface. Loops, functions, constants, and tests come from JS, Ruby, or TS instead of a second, weird language.
- Bijection holds only on a hosted program's **straight-line canonical subset**, the way JSON is a subset of JS. The disassembler emits that subset, and humans or models can write the full language above it.

### S22 ISA scope
- A **One ISA** | B **Uniform across ISAs** (Go Plan 9-ish, a hypothetical universal asm)
- B improves transfer between ISAs but creates false friends: ops that look the same and behave differently, for example with flags. Go's assembler is the cautionary example.
- Namespaces (s5) allow B without the false friends: `x86.add` and `a64.add` share a shape but not a name.

### S23 Namespace axis (slicing seed s5 itself)
- The question is what to namespace by. Options found:
  - operand type (WAT `i32.`)
  - ISA extension (`avx512.`)
  - effect domain (`mem.`, `flags.`, `ctl.`)
  - execution unit
  - encoding form (XED iforms, e.g. `ADD_GPRv_GPRv_01` vs `_03`)
- Binary cut: A **Namespace = semantics** (type or effect) | B **Namespace = encoding** (iform or extension).
- B solves S01 **by naming**: an iform-level name identifies the exact encoding. It costs tokens and familiarity. The fix is "unmarked means canonical," so the common case can drop the suffix.
- T → A visible, with B available on demand.

### S24 Borrowed ecosystem kind
- A **Semantic**: LSP, type checker, go-to-definition | B **Lexical**: grep, diff, sed, tree-sitter, `git blame`
- Seed s3 only names A. For agents, B matters at least as much. Line-oriented, self-describing lines work best with grep and diff. Fluent builder chains and prettier reflow hurt B.
- See Q4: a hosted canonical form with one call per line gets both.

### S25 Temporal explicitness
- A **Sequential fiction**: text order = semantic order, and timing is hidden. | B **Honest schedule**: VLIW packets (Hexagon `{ }`), explicit stall or latency hints, phases.
- This matters little for x86 authoring and a lot for DSPs and GPUs. I kept it as an orthogonal axis, not part of T's core.

### S26 Trivia preservation
- A **Lossless CST**: comments, blank lines, and label names survive tooling round-trips. | B **AST-only**
- This is what actually decides whether a program-grain round-trip (S03) *feels* lossless to a human. Compare the trivia handling in rust-analyzer and Roslyn.
- T → A.

### S27 Spec provenance
- A **Derived from a machine-readable spec** (XED datafiles, ARM ASL/XML, RISC-V Sail) | B **Folklore / hand-maintained tables**
- A makes namespacing, typing, effect lists, and bijection systematic across the whole ISA instead of the popular 5%.
- T → A.

### S28 Grammar class
- A **Line-regular**: each line parses on its own with a small grammar. | B **Context-sensitive**: macro expansion, parsing that depends on modes.
- A enables grammar-constrained decoding for models, a trivial tree-sitter grammar, and grep. It overlaps S09: modal state is what makes a grammar context-sensitive.

### Rejected or merged
- **R1** Diagnostic quality: a property of the tool, not the syntax. Moved out of this blob.
- **R2** Column or whitespace significance: trivial at scale. What's left of it folds into S24.
- **R3** Who types it (a human at a keyboard, a generator, or a model): merged into S11 and S04.
- **R4** Stateful vs random-access reading: duplicates S09.

## 2. Squares

### Q1 S01 × S02 (fidelity × canonicality)

| | Canonical | Many spellings |
|---|---|---|
| **Complete** | true bijection: hex, or iform-named syntax plus a formatter | GAS with pseudo-prefixes; authoring forms with encoding pins |
| **Lossy** | objdump-style output | NASM, GAS default, HLA, Go asm |

Finding: s1 is really two properties. Most "1:1" claims describe either canonical-but-lossy text (disassembler output) or complete-but-unformatted text.

### Q2 S04 × S05 (count × familiarity)

| | Prior-aligned | Novel |
|---|---|---|
| **Dense** | Intel mnemonics and register names (`mov rax, 1`) | glyph or APL-style golfed asm |
| **Sparse** | builder APIs, iform names, JSON instruction lists | an invented verbose DSL |

Finding: classic Intel syntax probably already sits near the dense, familiar corner (to be measured by P2). Golfing past it moves you toward Novel, not toward Dense.

### Q3 S06 × S07 (looks like a host language × is valid in one)

| | Hosted | Sovereign |
|---|---|---|
| **Mimic** | builder APIs `a.mov(rax, 1)` | eBPF pseudo-C, Hexagon, Blackfin |
| **Native** | JSON or S-expression lists, a tagged template `` asm`mov rax, 1` ``, inline `asm!` strings | NASM, GAS, WAT |

Findings:
- s3 and s4 are different seeds.
- Mimic + Sovereign is the uncanny valley. It imports host priors (overflow semantics, arbitrary expressions) without the host tooling that would catch those mistaken assumptions.
- Native + Hosted (tagged templates, embedded strings) gets tooling for the container and needs LSP language injection for what's inside.

### Q4 S24 (semantic tooling × lexical tooling)

| | Lexical-friendly | Lexical-hostile |
|---|---|---|
| **Semantic tooling** | a hosted canonical subset with one call per line | fluent multi-line builder chains |
| **No semantic tooling** | NASM or GAS plus grep | binaries, folded tree forms of sovereign syntaxes |

### Q5 S01 × S07 (the two heaviest seeds)

| | Hosted | Sovereign |
|---|---|---|
| **Complete** | sparsely occupied (E1) | GAS with pseudo-prefixes, iform syntax, hex |
| **Lossy** | builder APIs as used today | most assemblers |

Mirror-quad check: the anti-T corner of Q5 (Lossy + Sovereign) is where nearly all existing practice lives.

## 3. Walls and the hallways behind them

- **W1 Allocation (S13).** Below physical registers there's no more assembly to slice. The hallway leads into IR space. This marks the boundary of the concept: assembly comes after register allocation and instruction selection, and before encoding.
- **W2 Program-grain bijection (S03).** Instruction-grain bijection doesn't extend to whole programs without metadata. The hallway leads into sidecar space: symbols, labels, comments, the code/data map, relocations.
  - Suppose the canonical store is bytes plus a sidecar, and every syntax is bijective with that store. Then every syntax is bijective with every other.
  - At that point syntax stops being a commitment and becomes a **lens**. An Intel view, an algebraic view, a hosted-TS view, and an effect-honest view can all coexist over one store.
- **W3 Density floor (S04).** Tokens can't carry fewer bits than the instruction's information content. Past that floor, the only way to gain density is to move bits into the reader's prior. The hallway is the prior itself: a resource you can align to but can't design.

## 4. Value inversions

- **s1 bijective → bad?** Bijection forbids sugar. A bijective syntax is a disassembly format and can be miserable to author. Repair: surjective authoring plus a canonicalizing formatter gives bijection at rest (the gofmt pattern).
- **s2 token-golfed → bad?** Cheap tokens, expensive errors. Golfing shrinks the Hamming distance between valid programs (S17) and drifts toward undertrained tokens (S05). For a model writer, tokens aren't the scarce resource; correctness and reviewer attention are.
- **s3 LSP reuse → bad?** Borrowed LSP gives host-shaped help (method completion), not asm-shaped help (flag liveness, clobbers, port pressure, latency). It stays shallow unless the type layer encodes register classes and effects.
- **s4 looks like JS → bad?** False friends. `r0 = r1 + r2` invites `r0 = r1 * r2 + r3`, which may not be a single instruction. Mimicry raises the rate of hallucinated affordances (P6).
- **s5 namespaces → bad?** They're noise for experts, and the namespace taxonomy itself can be wrong (where does `cmov` go?). S23 shows that choosing the right axis matters more than having namespaces at all.
- **s6 expertise required → good?** Expertise is compression. Large-spec syntaxes with huge corpora are close to free for models, and expertise gating also filters authors. The cost falls on human reviewers and newcomers, and in agent workflows those are exactly the people doing review.

## 5. Adversarial pass

| Slice | Attack | Verdict |
|---|---|---|
| S01 | Only x86 has redundant encodings. | Fails. Wasm LEB128 allows padded encodings, Thumb has `.N`/`.W`, RISC-V has RVC. The slice survives and is cardinal. |
| S02 | A formatter makes everything canonical, so the slice is trivial. | Survives. The formatter is the *mechanism* that moves a syntax across the cut; the cut is real at rest. |
| S03 | Instruction grain is enough in practice. | Wobbles. That's true for patches and snippets, false for whole binaries. Kept, with the grain stated. |
| S05 | Familiarity can't be measured. | Died, then revived as P2 and P4 (token audit plus no-context explanation accuracy). |
| S06/S07 | These are the same slice. | Survives: all four cells of Q3 are inhabited. |
| S08–S10 | Information residence is a continuum, not binary. | Wobbles. Each cut is binary, and the chain of three is the structure. Two raters should place `bits 64` (file), `mul`→`rdx:rax` (large spec), and `i32.add` (line) the same way, so it's repeatable. |
| S11 | Models and humans will converge over time. | Survives for now. The slice may collapse as priors spread, so it's date-stamped. |
| S14 | It's a trivial paint-color slice. | Survives narrowly on the model-error argument. Lowest cardinality of the survivors. |
| S15 | Effects are in the manual; printing them is noise. | Survives. As a verified *view* it's cheap; as mandatory text it runs into S04. |
| S17 | Hamming distance applies to any language. | Survives. That's the point: asm has an unusually dense valid space. |
| S18/S19 | Bytes as truth with relative display avoids the cascade. | Only partly. The bytes include relative offsets, which change when the code between them moves. The cascade is smaller, not gone. |
| S20 | Trees lower to the same bytes, so they're only sugar. | Survives as a lens slice, not a storage slice. |
| S22 | Namespacing solves false friends completely. | Wobbles. A shared shape still invites people to transfer semantics. |
| S23 | Iform naming is unreadable. | Survives with the "unmarked means canonical" repair. |
| S25 | This isn't about syntax. | Wobbles. On VLIW it changes what you can write. Kept as orthogonal. |

## 6. Robustness ranking (most cardinal first)

1. S08–S10 Information residence (line / file / spec / prior)
2. S01 + S02 Fidelity × canonicality
3. S07 Hosted vs sovereign
4. S17 Syntactic Hamming distance
5. S15 Effect visibility
6. S05 Token familiarity
7. S13 Allocation boundary (defines the concept)
8. S03 Bijection grain
9. S19 Edit locality
10. S24 Semantic vs lexical ecosystem
11. S21 Meta-language
12. S23 Namespace axis
13. S06 Surface mimicry
14. S16 Operand typing (mostly a mechanism for 4 and 5)
15. S22 ISA scope
16. S12 Lowering distance (mostly implied by 2)
17. S20 Topology
18. S28 Grammar class (implied by 1)
19. S26 Trivia
20. S27 Spec provenance (an enabler, not a property)
21. S25 Temporal
22. S04 Token count (weak on its own; Q2 is what matters)
23. S14 Direction marking

## 7. Exemplar placement (anti-hyperslice)

Legend: ● yes, ◐ partial, ○ no, ? unverified. These are first-pass judgment calls, not measurements.

| Exemplar | Complete S01 | Canonical S02 | Hosted S07 | Mimic S06 | Line-explicit S08 | No modal state S09 | Effects shown S15 | Typed S16 | Grep-friendly S24 |
|---|---|---|---|---|---|---|---|---|---|
| NASM (Intel) | ◐ | ○ | ○ | ○ | ◐ | ○ | ○ | ◐ | ● |
| GAS AT&T | ◐ | ○ | ○ | ○ | ◐ | ○ | ○ | ◐ | ● |
| objdump listing | ○ | ● | ○ | ○ | ◐ | ◐ | ○ | ○ | ● |
| ARM UAL | ◐ | ○ | ○ | ○ | ◐ | ○ | ○ | ○ | ● |
| RISC-V GNU | ◐ | ○ | ○ | ○ | ◐ | ○ | ○ | ○ | ● |
| Go Plan 9 | ○ | ○ | ○ | ○ | ○ | ◐ | ○ | ◐ | ● |
| WAT | ◐ | ◐ | ○ | ○ | ● | ● | ◐ | ● | ◐ |
| eBPF (LLVM syntax) | ? | ◐ | ○ | ● | ● | ● | ◐ | ◐ | ● |
| Hexagon | ? | ○ | ○ | ● | ● | ◐ | ◐ | ○ | ◐ |
| xbyak / asmjit / iced CodeAssembler | ◐ | ○ | ● | ● | ◐ | ◐ | ○ | ● | ◐ |
| Lisp `(inst ...)` | ◐ | ○ | ● | ○ | ◐ | ● | ○ | ◐ | ◐ |
| Rust `asm!` / GCC inline | ◐ | ○ | ◐ | ○ | ◐ | ○ | ◐ | ○ | ◐ |
| HLA | ○ | ○ | ○ | ◐ | ○ | ○ | ○ | ◐ | ◐ |
| TAL | ? | ? | ○ | ○ | ● | ? | ◐ | ● | ? |
| raw hex | ● | ● | ○ | ○ | ○ | ● | ○ | ○ | ◐ |
| glyph-golfed (hypothetical) | ? | ? | ○ | ○ | ? | ? | ? | ? | ? |

Note on the Rust `asm!` / GCC inline row: clobber lists and `options(nomem, nostack, preserves_flags)` are effect declarations at the asm↔host boundary. They're trusted, not checked, and a wrong one is UB. That's S15 without S17: visible effects with no verification, which adds a channel that can lie.

## 8. Empty cells → hypotheses

- **E1 Hosted + Complete + Canonical** (Q5, top-left). A TS or Ruby file whose canonical subset is one typed call per line. Calls are iform-precise when needed and canonical by default. The disassembler emits it, the assembler accepts it, and the full host language sits above it as the macro layer. It would deliver s1, s3, s4, and s5 at once, plus both columns of S24. Status: sparsely occupied as far as I know. Builder libraries already have the API, but it's unclear whether any of them emits its own source from bytes. Verify before building.
- **E2 Algebraic + Complete for a CISC ISA.** eBPF-style pseudo-C covers a tiny RISC ISA. x86's operand richness makes algebraic forms combinatorial. This cell is probably empty because it's hard, not because it's useless.
- **E3 Effect-honest + verified.** Flags and implicit operands are printed as a checked annotation, and the assembler rejects annotations that lie. Inline-asm clobber lists come closest but aren't checked (see §7). Inversion: unverified effect text is worse than none.
- **E4 Model-native golfed + Complete.** Dense, novel tokens with full fidelity. The inversions predict this cell should stay empty unless P2, P3, and P6 say otherwise.
- **E5 Lens store.** A canonical store of bytes plus a sidecar. The Intel, algebraic, hosted, and effect-honest syntaxes are generated projections that all round-trip. In effect, projectional editing for asm. This follows from W2.
- **E6 Spec-derived namespaced syntax.** Names and effect lists are generated from XED, ASL, or Sail data, so coverage is the whole ISA rather than the popular subset. This enables E1, E3, and E5.

## 9. Emerging definition (provisional)

A bit of meaning in an assembly line lives in one of four homes: **the line, the file, the spec, or the reader's prior**. The T-cell syntax:

- keeps the **file** home empty. There's no modal state, and every line parses and means the same thing wherever it appears.
- keeps the **spec** home small and constant. Its main rule: *unmarked means the canonical (shortest or standard) encoding*.
- spends **line** tokens only on deviations: encoding pins, unusual effects, and namespaces where false friends exist.
- leans on the **prior** only where the prior is huge and correct for both humans and models: Intel-style mnemonics and register names, with one global operand direction.
- holds bijection **at rest**, at instruction grain, through a canonicalizing formatter. Labels, comments, and data layout go in a sidecar.

Once all of that holds, the surface style (native, algebraic, or hosted TS) is a choice of lens, not a choice of language.

Unresolved tension: **familiar vs honest** (S05 × S15). Familiar mnemonics hide effects, and showing effects needs a new surface or a second view. Current best answer: honest effects as a verified view, not as the stored text.

## 10. Pro-variant probes (falsifiers)

- **P1 Round-trip.** Take random valid encodings (e.g. one per XED iform), convert to text, convert back to bytes, and measure the byte-exact rate for each syntax. Tests the S01 placements.
- **P2 Token audit.** Write the same program in each syntax and count tokens per instruction under the available tokenizers. Tests Q2's claim that Intel syntax is already dense and familiar.
- **P3 Mutation loudness.** Apply single-token mutations and measure the fraction that still assembles. Measures S17.
- **P4 No-context read.** Show one line with no surrounding file, then ask a model and a human what it reads and writes. Measures S08–S10 locality for each species.
- **P5 Diff stability.** Insert one instruction mid-function and count the changed lines in each syntax. Measures S19.
- **P6 Hallucinated affordances.** Ask a model to write N routines in each mimic syntax and count the forms that don't map to a single instruction. Measures the s4 inversion.
- **P7 Inter-rater.** Compare this note against sibling runs in this folder with other model suffixes (e.g. `sol-6.2`). Slices that were independently rediscovered get Pro credit; slices found only here are suspect.

## 11. Open threads

- Which namespace axis (S23) suits E1? Default answer: semantics visible, iform on demand. Needs a 20-instruction mock in each axis to compare.
- Does any existing disassembler emit builder-API source (iced, asmjit, Metasm)? Check before claiming E1 is empty.
- Where do relocations live in the lens store (E5)?
- Does S11 (reader species) collapse once models are trained on whatever T turns out to be? If so, S05 familiarity is a bootstrapping cost, not a permanent one.
