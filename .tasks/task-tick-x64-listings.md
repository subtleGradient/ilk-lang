---
id: task-tick-x64-listings
level: low
status: paused
blocked_by: []
---

> Paused (2026-12-11): the user paused all x86 work until it is actually needed. AArch64 on renegade comes first.
> Work so far is on branch `lane/tick-x64-listings` (`54267df`, unmerged): a 129-row table and an interpreter that has never run. Its Evidence
> there says where to pick up.

# Machine-code listings for x86-64

Today listings exist for AArch64 only ([design](../proto/notes/ilk-mc-listing-design.md), `ilk/mc/`). Add x86-64: `.ilk.x64.htm`, standard AT&T or
Intel spelling as GNU `objdump` prints it (choose one and say why), the same HTML, annotations, generators, `ilk fmt`, `ilk words`, viewer.

x86 instructions vary in length and one instruction has several encodings, so the hard part is keeping one word sequence ↔ one text: choose a
canonical encoding per spelling (what GNU `as` emits), and render other byte sequences as raw bytes. Table only the instructions `tick` needs plus
the everyday integer set, checked against GNU `as`, `objdump` and a million random byte strings round-tripped.

Done when round trip, assembler agreement and teaching errors hold as they do for AArch64, and a hand-written x86-64 `hello` program runs on tosh.

## Evidence

**2026-12-11, stopped when x86 work was paused. Status: not done; nothing below has run.** Lane `lane/tick-x64-listings`, started
20:59Z, stopped 21:20Z. Generated tokens: not available to the worker, so not recorded.

**What exists**

- [`ilk/mc/x64.toml`](../ilk/mc/x64.toml): the table, 129 rows in the Intel manual's notation (`enc`, `args`, `sizes`). It loads as TOML. No row has
  been checked against an assembler.
- [`ilk/mc/x64.py`](../ilk/mc/x64.py): the interpreter (read a line, write a unit, lay out jumps, take bytes apart, teaching errors). It compiles.
  **It has never been run**, and it can't be yet: it calls `mclist.plain_line`, `Ctx.wide` and `Ctx.used`, which don't exist.
- `mclist.py`, `ilk.py`, the viewer, the tests and every AArch64 listing are untouched. `ilk checks` printed the same before and after.

**Not started:** wiring into `mclist.py`, `ilk fmt` and `ilk words` for `.ilk.x64.htm`, the viewer, `mkjs.py`, tests, the assembler check, the
million-string round trip, the hello program, the ELF writer, the design note's section 15, AUTHORING.

**Decided, with reasons** (in `x64.py`'s docstring; not yet in the design note)

- Spelling: Intel, as `objdump -M intel` prints it. The destination comes first, as in the Arm listings beside it and in the manual the table
  cites. It has no `%` or `$`, so AT&T's slip of a missing `$` (which silently becomes a memory access) can't happen.
- Canonical encoding: a line means the bytes GNU `as` makes from it. In the table that is the shortest row that reads the line, the earlier row on
  a tie. Jumps start short and grow until all reach. Any other encoding of a table instruction is one `.byte` line; so are bytes outside the table.
- "Words" become units: one byte string per line, with a kind: `x` instruction, `d` `.byte`, `s` `.ascii`. Data is never read as code.
- Build, gate, hash (a proposal, not wired): a listing-only cell is emitted as `.byte` lines; the gate compares flat bytes, since x86 objects have
  no code/data marks; the cell hash covers the flat bytes and which bytes are code.
- `x86_64` must not go into `mclist.TIER_ISA`: the gate would then demand listings of every x86 assembly cell. `ilk fmt` needs its own map.

**Measured on tosh (GNU as and objdump 2.47), one probe file**

- `mov rax, rbx` is `48 89 d8`; `mov rax, 1` is `48 c7 c0 …`; `mov eax, 1` is `b8 …`; `mov rax, 0x80000000` becomes `movabs` (10 bytes).
- `add eax, 1` is `83 c0 01`; `add eax, 1000` is `05 …`; `add ebx, 1000` is `81 c3 …`; `add al, 1` is `04 01`; `shl rax, 1` is `48 d1 e0`.
- `[rbp]` and `[r13]` take a zero 8-bit offset; `[rsp]` and `[r12]` take a SIB byte; `imul rax, 10` is `imul rax, rax, 10`.
- `mov byte [rdi], 5` (NASM's form, no `ptr`) is refused as ambiguous. GNU `as` reads `byte` as the number 1 there, hence the planned error.

**Where to pick up**

1. In `mclist.py`: take the ISA from the file's extension; let an ISA object supply `offsets`, `labels`, `line`, `assemble`, `lint`; record a label
   by unit index, not `4 * i`. `mclist.py` is a check input, so its edits don't change check versions; `ilk.py`'s `cmd_words` may.
2. Run `x64.py` for the first time and fix it. Expect bugs: it is about 950 untested lines.
3. Then, on tosh: every row against `as` and `objdump -M intel`, the million byte strings, hello as a listing and an ELF.

No lane directory was made on tosh (only `/tmp/x64probe.{s,o}`, removed). Master was not touched by this lane.
