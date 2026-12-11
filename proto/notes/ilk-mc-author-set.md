# The authors' instruction set (2026-12-11)

[The encoding table](../../ilk/mc/a64.toml) held what the repository's own listings use: 64 encodings, and `svc`. A new program
could not load a byte, subtract, or pick between two values. [The task](../../.tasks/task-ilk-mc-author-set.md) asked for the everyday integer set,
about 40 instructions, each with a reason. This is the list.

**The rule for adding one:** the syntax lab's tasks needed it, or a person who uses the one beside it would expect it. An instruction
that only compilers pick (`bfi`, `extr`, `ccmp`) or that has an easy pair of lines instead (`adds`, `cmn`) stays out.

**For writing only.** The Lean model decodes 38 encodings and did not grow. A cell that uses an instruction it lacks can be tested but not proved.
`ilk fmt` and `ilk status` say so and name the instructions.

Unless it says otherwise, a row works on `x` and on `w` registers. "Lab" names a task whose reference uses it.

| # | instructions | why |
|--:|---|---|
| 1-2 | `sub` (register, number), `neg` | lab: strlen, memcmp, sumto, sort, utoa; every count-down |
| 3 | `msub`, `mneg` | lab: utoa; the remainder after `udiv` |
| 4-5 | `udiv`, `sdiv` | lab: utoa; signed beside unsigned |
| 6-8 | `and`, `eor`, `orn` with registers, `mvn` | bit work; only `orr` existed. `mvn` is how to flip bits |
| 9 | `ands` with registers, `tst` | test bits without a spare register |
| 10-12 | `ands`, `orr`, `eor` with a number, `tst`, and `mov` of a mask | only `and` existed. `mov x0, #0xffffffff` is ORR |
| 13-15 | `lsl`, `lsr`, `asr` by a register | shift by a computed amount |
| 16 | `asr` by a number, `sxtb`, `sxth`, `sxtw` (SBFM) | `lsr` and `lsl` existed. Extending a sign is everyday with 32-bit data |
| 17 | `csel` | lab: max |
| 18 | `cset`, `cinc`, `csinc` | the result of a comparison as 0 or 1 |
| 19 | `cneg`, `csneg` | absolute value |
| 20 | `cbnz` | lab: strlen, sumto, sumwords, sort, axpy; `cbz` existed |
| 21-22 | `tbz`, `tbnz` | branch on one bit: odd or even, a flag, the sign |
| 23 | `bl` | a program's own helper functions. Programs only: a cell is a leaf, and one with `bl` is refused |
| 24-25 | `movn`, `movk` on `x` | `mov x0, #-1`, and numbers above 16 bits |
| 26-27 | `ldr`, `str` with a number offset | lab: sumwords, debug; only the register offset existed, and only 32 bits |
| 28-29 | `ldr`, `str` that also step the address (`[x0], #8` and `[x0, #8]!`), `ldur`, `stur` | how people write array loops, and how to save a register on the stack. `ldr x0, [x1, #-8]` is LDUR |
| 30-35 | `ldrb`, `strb`: number offset, stepping, register offset | lab: strlen, memcmp, reverse, utoa; text |
| 36-37 | `ldrh`, `strh` with a number offset | 16-bit data, beside bytes and words |
| 38 | `ldrsw` with a number offset | 32-bit integers in 64-bit arithmetic |
| 39-40 | `ldp`, `stp`, all three address forms | lab: memcpy16, zero16, sort; saving registers |

These gained the `w` width they lacked, or the `x` one: `add`, `cmp`, `mov`, `orr`, `and` with a number, `lsl`, `lsr`, `ubfx`, `uxtb`, `uxth`, `mul`, `madd`,
`csinv`, `csetm`, `cbz`, and `ldr` and `str` with a register offset.

`ld1r` without a step was added after the first model round: all three of Haiku's `axpy` runs wrote it.

In the table that is 111 entries, up from 65. One entry covers both widths where Arm's two diagrams differ only in the width bit (kinds `R`
and `RS`, field `F`). Masks and wide moves have one entry per width, because their diagrams differ more.

**Left out on purpose:** `adds`, `cmn`, `ccmp`, `bic`, `ror`, `rev`, `clz`, `umulh`, `smull`, `ldrsb`, `ldrsh`, halfwords with a register offset, scalar floating point, and
moves between vector and general registers. `nop` does nothing, and `br` and `blr` go to computed addresses.

## How it went with two weak models

[The lab's README](ilk-mc-golf/README.md#the-real-tool-2026-12-11-ilk-fmt-as-check-before-and-after-its-errors-were-fixed) has both rounds. Haiku solved all 36 packets
both times, at about the cost of the lab's own checker. Qwen3.5-4B solved 9 of 18 both times. The fixed errors stopped misleading it, but on the harder tasks it fails with
programs that read and are wrong, not with refused lines.
