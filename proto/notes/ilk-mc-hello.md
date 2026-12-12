# hello.ilk: writing machine code directly (experiment, 2026-12-09)

Tom asked for an experimental package with no C and no assembly, only Lean laws, machine-code listings and
binaries. The orchestrator (Claude Opus) wrote it by hand. The rules it bends are listed at the end ("Tom says it's
okay").

## What exists

| file | what | label |
|---|---|---|
| [laws/hello.ilk.lean](../hello.ilk/laws/hello.ilk.lean) | the law: the 16 bytes written, return 14, footprint shapes | `draft` |
| [impl/aarch64/hello.ilk.a64.htm](../hello.ilk/impl/aarch64/hello.ilk.a64.htm) | a pure cell `long hello(u8 *buf)`, 5 instructions + data | `sampled` (gold, cake) |
| [demo/hello.linux.ilk.a64.htm](../hello.ilk/demo/hello.linux.ilk.a64.htm) | a whole Linux program: write + exit syscalls | ran on gold (native) and tosh (qemu) |
| `bin/linux-aarch64/hello` | the 192-byte static ELF built from that listing | built |
| [ilk-mc-listing/hello_exp.py](ilk-mc-listing/hello_exp.py) | listing → words, → ELF, → JIT-run a cell; `gen`/`gen-check` | experimental tooling |
| [ilk-mc-listing/gen.js](ilk-mc-listing/gen.js) | generator components (`ascii`, `movzlen`) | experimental |

The cell was run from executable memory: MAP_JIT on cake (M4, macOS) and a file-backed read+exec mapping on gold
(glibc exports no `__clear_cache`). On both it returned 14, wrote `Hello, world!\n\0\0` and left the guard bytes
intact. The cell can't earn `proved` yet, because the Lean model doesn't admit `adr` or the non-post-indexed
`ld1`/`st1` it uses.

## What it was like

*This was written on 2026-12-09, in the one-letter syntax. Since 2026-12-11 listings are standard Arm assembly and `ilk fmt` writes the
header, which answers the complaints about register letters, raw fields and the prologue
([the design](ilk-mc-listing-design.md), §4 and §13).*

- **First try.** Both listings assembled, passed the canonical re-render check, and matched `objdump` word for word
  on the first attempt. 5 and 8 instructions. Edit → gen → ELF → run takes 86 ms.
- **Hex strings hurt.** The greeting had to be written as hand-computed little-endian words (`.w 6c6c6548` = "Hell").
  Fixed by a generator: `<ilk-gen use="ascii" text="…">` wraps the lines it generates.
- **I made a real bug.** I changed the greeting to 38 bytes and typed `movz c 37`, so the newline was silently lost,
  and `time`'s output hid it. A constant that depends on other text is a trap. Fixed by `movzlen reg="x2" ref="msg"`,
  which reads the `ascii` block. Generators see the whole document, not just their own attributes, and that is
  what made the fix possible.
- **Register letters cost mental arithmetic.** x8 → `i`, x9 → `j`, x30 → `E`. One letter is one token, but every
  register costs a lookup and a chance to be off by one.
- **Raw fields leak.** `ld1.16b 7 a j` — the `7` is the encoding's opcode field for "one register". It should be
  named or derived.
- **The prologue is copy-paste.** There are six fixed lines, including a script path that depends on the file's
  depth. A formatter should write them; an author should be able to start at `<ilk-mc>`.
- **Trailing zero fields dropped** (`svc`, `movz a`) read well.

## Generators: DOM as the truth, without a build step

`<ilk-gen use="NAME" attr="…">` … `</ilk-gen>` wraps generated lines. The wrapped lines are what becomes binary.
Turning a listing into words ignores the wrapper, so this is a reformat, not a build. `hello_exp.py gen-check` re-runs
every generator (`gen.js`, pure functions of their attributes and of the document's other blocks) and fails on drift.
`gen` rewrites the lines. Unlike macros, the committed file always holds the expanded words, so diffs and proofs see
exactly what runs.

## Rules bent for this experiment (Tom says it's okay)

- The package has no `spec.ilk` and no C99 tier, so `ilk align`/`check`/`build` don't apply. `ilk prove` does.
- `svc` is in the table for programs only (`use = "program"`): a cell that holds one is refused.
- A `demo/` listing is a whole program. Its platform qualifier (`.linux.`) follows the listing design.
- `demo/hello.wasi.ilk.wasm.htm` is the same program as a WebAssembly module (2026-12-11): one WASI call, `fd_write`. Its platform qualifier is
  `.wasi.`, the host interface it imports. `ilk words … -o bin/wasm32-wasi/hello.wasm` writes it, and [`ilk/mc/wasmcheck.py`](../../ilk/mc/wasmcheck.py)
  runs it in V8, SpiderMonkey and JavaScriptCore ([the listing design, §15](ilk-mc-listing-design.md#15-webassembly-task-flight-wasm-listings-2026-12-11)).
