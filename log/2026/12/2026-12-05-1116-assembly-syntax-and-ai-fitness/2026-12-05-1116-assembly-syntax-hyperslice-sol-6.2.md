Source: inline context

# Hyperslice: the space of assembly syntaxes

**Hyperblob:** every possible way to write machine-level programs, plus the neighboring things we might mistake for assembly: hex dumps, object listings, embedded DSLs, macro languages, compiler IRs, and ordinary code that happens to emit instructions.

**Question:** Which properties travel together, which can be chosen independently, and which only look like syntax choices because the file header, tokenizer, assembler, or editor is doing invisible work?

**Unit of observation:** a concrete notation with a declared ISA/mode, artifact stage, and tooling, tested on a named fragment. Classify instruction forms separately from whole files. An assembler can have exact instruction forms, semantic aliases, macros, and raw data in the same file. Record those forms separately rather than giving the whole dialect one label.

## First cuts: what does this line commit to?

| Razor | Halves | Where the seeds land; what breaks the cut |
|---|---|---|
| **Instruction count** | **Single-form:** denotes exactly one ISA instruction / **Expansion-capable:** can denote zero or multiple instructions | This is about the source form after parsing and before lowering. A mnemonic alias can still be single-form. A one-line call can emit a sequence. A complex instruction that performs several architectural actions is still one instruction. Keep directives and data out of this slice. |
| **Encoding choice** | **Encoding-bound:** selects a particular encoding form / **Encoder-chosen:** delegates that choice among equivalent forms | `mov eax, ebx` can leave a choice even though it denotes one instruction. An explicit encoding can select the form without fixing every bit: relocation might still fill in a field. |
| **Assembly dependencies** | **Line-local:** determines the bytes from the line and fixed target alone / **Nonlocal:** needs symbols, layout, origin, expansion state, or other context | A fully specified arithmetic instruction may be line-local. An address-bearing instruction can require a relocation even when its encoding form is fixed. Independently test whether a surrounding edit can change instruction *size*, not just its bytes. |
| **Reverse fidelity** | **Byte-lossless:** disassemble and reassemble to identical bytes / **Normalizing:** some supported encodings collapse or change | Byte-lossless needs an exact way back for every encoding in its declared domain. Deterministic assembly of the preferred spelling does not establish it. Declare whether the domain is a single instruction, a marked code region, or an object including relocation records. |
| **Representation of effects** | **Exposed:** the syntax names or mechanically shows the architectural state touched / **Implicit:** the reader must supply implicit effects from ISA knowledge | Visible destination and source registers do not imply visible flags, stack changes, or mode dependencies. Score against a declared list of effects. A generated effect view can expose them without requiring the author to type them. |
| **Opcode identity** | **Locally qualified:** the unit carries a meaningful identifier for its operation’s vocabulary / **Inherited:** resolving the operation needs a header, import, scope, or mode | `x86_64.mov` can name the operation family right where it appears; bare `mov` inherits it. `cpu.mov` only looks qualified if `cpu` is an unresolved alias. A qualified mnemonic can still leave operand width, encoding, or flag effects implicit. |

### Try to break “1:1 with minimal effort”

These are separate contracts. Let `A` assemble, `D` disassemble, `b` be bytes, and `s` be source.

- **`A(D(b)) = b`** is the byte round trip. Local LLVM disassembly printed both `89 d8` and `8b c3` as `mov eax, ebx` in x86-64 mode. One deterministic assembler cannot reconstruct both originals from that text. Distinct encoding names, an explicit selector, or carried bytes can recover the missing distinction.
- **`D(A(s)) = canonical(s)`** is a canonical-text round trip. Locally, GNU `as` assembled AArch64 `mov x0, x1` and `orr x0, xzr, x1` to the same word, `aa0103e0`. GNU `objdump` printed either the alias or the underlying form depending on its options. Preserving the exact original text would need more information, including any comments, labels, and whitespace erased by the build.
- **“In isolation” needs its own test.** GNU `as` emitted an AArch64 `adr x0, external_value` with an `R_AARCH64_ADR_PREL_LO21` relocation. The instruction and its relocation exist in the object before its linked field value is known. Exact linked bytes and exact relocatable objects are different promises.
- **Effort is separate again.** A hex listing can be byte-lossless with a trivial parser while offering little help identifying, authoring, or reviewing instructions. A field-explicit form may cost more keystrokes but make a byte mismatch easy to locate. Measure conversion and review separately.

## Second cuts: what work does the surface outsource?

| Razor | Halves | Disconfirmation probe |
|---|---|---|
| **Host grammar** | **Structural host syntax:** instructions are actual host AST nodes with structured operands / **Separate grammar:** instructions need a separate parser | Compare `x86_64.mov(eax, ebx)` with `` asm`mov eax, ebx` `` in JS. Both files can parse, but the latter hides assembly operands from the ordinary JS AST. A JS-looking assignment in a custom parser also fails the host-grammar test. |
| **Host execution** | **Ordinary host evaluation accepted:** the supported program can emit by running as host code / **Static extraction required:** meaning comes from interpreting or constraining the host AST | Valid JS syntax does not force a JS backend or JS execution. A call can build a buffer when evaluated, or be an instruction node recognized by a static translator. Probe with a loop or computed operand and ask when it runs and what it can change. |
| **Tool reuse** | **Existing server answers:** an unmodified server supplies a named editor operation / **New domain logic needed:** the operation needs an assembly-aware adapter, plug-in, or server | Test each operation separately. A JS/TS server with declarations can know `mov`’s signature and resolve a register binding; that alone says nothing about exact encoding previews, relocation diagnostics, or completion inside a raw string. Sharing the LSP protocol alone doesn't pass. |
| **Tokenizer commitment** | **Bound to a tokenizer:** a specified version/framing is part of the notation’s density claim / **Tokenizer-agnostic:** density is an observed property, not a format guarantee | A terse name might be one token alone and merge or split differently beside a space, comma, or newline. Pin tokenizer and framing; verify that atom boundaries actually coincide with token boundaries in context. |
| **Counting unit** | **Atom budget:** only declared opcodes/registers/etc. are required to be one token / **Instruction budget:** each complete instruction must serialize as one token | A single-token opcode says nothing about operand, delimiter, or selector costs. In a fixed decoding context, a one-token-per-instruction code has at most as many distinct instructions as eligible token IDs. When the domain is larger, exactness requires more tokens, a narrower domain, or additional context. |
| **Operand vocabulary** | **Self-contained values:** register, width, address form, and operand role are readable from the unit and its grammar / **Vocabulary lookup:** a form needs a register/mode table, key, or external state to recover those facts | Test with a deliberately opaque short alphabet and a verbose namespace whose distinctions are unfamiliar. Extra characters do not necessarily carry more usable information. |
| **Reader prerequisite** | **Cold-readable:** the specified reader can complete a named task with the shown context / **Expert-dependent:** the reader needs prior ISA/ABI knowledge or more context | Ask separately for operand direction, architectural effects, and exact bytes. A JS expert may read the call structure and still mispredict the CPU behavior. An ISA expert may prefer a terse native form. This classifies a reader/task pairing, not a language in the abstract. |

**Value inversion.** Inherited context makes detached snippets worse but amortizes repetitive qualification across a coherent file. Encoder choice loses byte identity but can keep layout and instruction selection out of ordinary edits. Strict encodings preserve binary identity but can burden someone writing a fresh routine. Familiar host syntax gets readers to a plausible interpretation quickly; that becomes a liability if `+=` silently invites assumptions about arithmetic or flags that the ISA does not share. Fewer tokens could also make a notation harder for a model to use reliably if its symbols lose familiar cues.

## Eight cells: exact form × host grammar × local identity

The examples are possible dialects illustrating the cells. Assume a resolved register-to-register move, fixed x86-64 mode, and operand widths supplied by the register names. An `rm32_r32` form below is assumed by the proposed grammar to fix the entire encoding for the specimen; that does not establish byte-lossless coverage for a full ISA.

| Encoding | Grammar | Identity | Specimen |
|---|---|---|---|
| Bound | Separate | Inherited | `mov.rm32_r32 eax, ebx` under an x86-64 file header |
| Bound | Separate | Local | `x86_64::mov.rm32_r32 eax, ebx` in a custom grammar |
| Bound | Host | Inherited | `mov(eax, ebx, { form: "rm32_r32" })` from a known x86 import |
| Bound | Host | Local | `x86_64.mov(x86_64.reg.eax, x86_64.reg.ebx, { encoding: "8bc3" })` with the byte string checked against the operands |
| Chosen | Separate | Inherited | `mov eax, ebx` under a conventional target declaration |
| Chosen | Separate | Local | `x86_64::mov eax, ebx` with normal encoding selection |
| Chosen | Host | Inherited | `mov(eax, ebx)` from a known x86 import |
| Chosen | Host | Local | `x86_64.mov(x86_64.reg.eax, x86_64.reg.ebx)` with normal encoding selection |

Node accepted the syntax of the byte-bearing JS call in `--check` mode. This checks host parsing only; there are no implemented bindings, encoder, or language server here. Local identity for the host rows assumes the DSL reserves the qualifier; ordinary JS property names have no such guarantee.

### Mirror square: familiar tooling × machine knowledge

| | No ISA-aware answer for the chosen editor query | ISA-aware answer for the chosen editor query |
|---|---|---|
| **Existing host tooling usable** | JS calls with declarations for names and signatures | The same calls plus an ISA-aware overlay; host rename still works, and a separate provider verifies encodings |
| **Existing host tooling absent** | Private terse syntax in a plain text buffer | Custom assembly grammar with a server that reports encodings and relocations |

**Empty-cell hunt.** Nothing prevents the exact, host-native, locally qualified cell. The harder candidate is an exact, qualified, **one-token complete instruction** in a stock tokenizer, across a broad operand space. A per-instruction codebook can fill it for a small fixed vocabulary; it stops scaling when the counting bound is exceeded. An alternate cell worth testing is **compact exact transport plus a qualified structural authoring view**. The condition is that an edit through either view preserves untouched encoding choices, symbol identity, and source mapping. If saving regenerates all instructions canonically, the second view has silently weakened the first contract.

## Where the cuts stop working

**The split that survived best:** instruction identity, encoding fidelity, and artifact stage are three axes. A small amount of encoding metadata can determine whether a large, readable program round-trips. Conversely, a fully exact instruction stream says nothing about the preservation of relocation records or source authorship.

**The orthogonal hallway is what travels with the text.** On an isolated `mov` line the answer to “What ISA is this?” can reside in the line, a block header, a file extension, a session, or attached metadata. Encoding choice and tokenizer vocabulary can move the same way. For a file reader, a header is often cheap; for an assistant given selected lines, it may be absent. Judge copied line, copied block, and complete file separately. Apparent conflicts between terseness and local legibility can be trades about which unit has to travel.

**Working boundary:** An instruction-assembly form directly denotes a target ISA instruction or a bounded expansion specified by the dialect. A byte literal can sit beside it as an exact escape, and a host language can construct it. A generic expression passed to an optimizer has a different contract when the implementer is free to choose arbitrary equivalent instruction sequences. “Assembly syntax” alone promises neither byte reversibility nor familiarity, compactness, or editor support.

### Repeatable probes for a second slicer

Use the same small corpus across candidates: the x86 move pair above, an AArch64 alias pair, flag-setting and non-flag-setting arithmetic, an instruction with a large immediate, a forward local label, and the external relocation above.

1. **Exactness:** record the target, artifact stage, accepted byte domain, and whether unknown words use a raw escape. Compare exact artifacts after each round trip. Score semantic instruction coverage separately from raw preservation.
2. **Erasure:** give each rater a line, then its block, then its file. At each reveal, ask for ISA, operand roles, effects, encoding choices, and what remains unresolved. Record accuracy, lookup count, and time. Classify slips by missing context versus missing expertise.
3. **Host/LSP:** parse and inspect the actual host nodes. Use the unchanged server to request definition, rename, completion, and diagnostics inside operands and across a symbol reference. Record which answers require new tooling.
4. **Token golf:** pin the tokenizer, compare equal payloads, and count serialized tokens across beginning-of-line, indented, and adjacent forms. Include target headers, labels, selectors, and any prompt legend in total cost. Compare tokens per instruction and exact-assembly error rate independently; no tokenizer measurement was run here.

The reliable early sort is **what the source fixes, what a copied fragment carries, and which outside system is needed to recover the rest**. “Looks like JS,” “fits in one token,” and “can round-trip the bytes” can then be tested instead of treated as mutually exclusive design camps.
