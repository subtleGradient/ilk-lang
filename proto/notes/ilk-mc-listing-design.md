# The machine-code listing (design, 2026-12-09)

Task [task-ilk-mc-design](../../.tasks/task-ilk-mc-design.md), for [task-ilk-mc](../../.tasks/task-ilk-mc.md): each cell's
machine words become a tracked, canonical, exactly round-tripping text listing. C, assembly or any later language
is just one way to produce those words. The listing extends [the multi-file layout](ilk-multifile-design.md) and
takes over its annotation binding (§7). The sample is
[bias.ilk.a64.htm](../mayaz.ilk/impl/aarch64/bias.ilk.a64.htm). The prototype, the measurements and how to rerun
them are in [ilk-mc-listing/](ilk-mc-listing/README.md).

**Changed on 2026-12-11: the body is standard Arm assembly**, not the one-letter syntax this note first chose. §4 has the
rules as they are now, and §13 says why. §5 and §9 to §12 describe the earlier syntax where they quote lines.

## 1. Decisions

| question | decision | one-line reason |
|---|---|---|
| file name | `<col>.ilk.<isa>.htm`, e.g. `bias.ilk.a64.htm` | §1 of the multi-file note says `.ilk.<syntax>`; the subset name goes between them; each ISA has its own field table, so it is a subset of its own |
| where | beside the cell: `impl/<tier>/bias.ilk.a64.htm` | the proof `bias.ilk.lean` and the source `bias.s` already live there |
| C99 cell built for several ISAs | one listing per ISA: `impl/c99/bias.ilk.a64.htm`, `…ilk.x64.htm` | the ISA is the only thing that changes the subset |
| a toolchain that makes other words for the same ISA | `<col>.<os>.ilk.<isa>.htm` (e.g. `bias.macos.ilk.a64.htm`), used in preference when present | explicit and rare. Asm cells give the same words on ELF and Mach-O (one source, no relocations), so they never need one |
| body syntax | standard Arm assembly, one word per line, one canonical spelling per word (§4) | weak models can write it and mostly can't write the denser forms (§13). It costs about 1.4 times the tokens per file |
| emoji / Unicode op glyphs | not used | measured: 1–3 tokens each, the same as a short ASCII mnemonic (§5) |
| HTML shape | the body is plain text inside one `<ilk-mc>`; elements only for notes and annotations | one element per line costs +56% tokens (§5) |
| offset and raw hex | not in the file | both are derivable. The viewer shows them, and leaving them out keeps an insertion to one diff line |
| annotations | live in the listing. A source `//@` is only an import path into it, and the listing wins | the listing outlives a deleted source; binding becomes "the next word" (§7) |
| hashes | the listing is in neither the cell hash nor the unit hash; its words and annotations are in the proof identity | the gate makes its words equal to the build's, and notes are not behaviour (§8) |
| encode/decode | one data table `ilk/mc/a64.toml`; Python and JS interpret it; the Lean decoder is checked against it | the convention is written once, and the trusted base does not grow (§9) |

`ilk/ilk.py` already treats `*.htm` in `impl/<tier>/` as a document (`DOC_EXT`). Without that, the sample breaks
`align` ("no column bias.ilk.a64").

## 2. Words, as `ilk` builds them

`ilk` assembles every `.s` cell inside one unity translation unit: `gcc -O2 -ffp-contract=off -fno-math-errno
-shared -fPIC -Wa,-I<tier dirs> …` (`write_build`). `CELL`/`ENDCELL` in `_abi.inc` give each cell a global symbol
with an ELF `.size`, and `.p2align 6`. A cell's words are the bytes in `[symbol, symbol + size)`. All eight cells
are position-independent, with no relocations and `adr` only to in-cell tables. Each one assembled on its own
(`gcc -c -O2 -Wa,-I…`) is byte-identical to its copy in the published `libmayaz.so`/`libdllm.so`. Code and data
are told apart by the ELF mapping symbols `$x`/`$d`, which survive into the `.so`. Mach-O has no mapping symbols,
so on macOS the gate compares words only.

## 3. The HTML subset

```html
<!doctype html>
<meta charset="utf-8">
<title>ilk_bias__aarch64</title>
<style>…one fixed line…</style>
<script defer src="../../../../ilk/mc/ilk-mc.js" onerror="…append the pinned CDN copy…"></script>
<ilk-mc isa="a64" cell="ilk_bias__aarch64">
<ilk-note>row bytes</ilk-note>
lsl x11, x6, #2
…
L1:
<ilk-inv name="copy">sp + x6 = pre.sp ∧ x7 = sp ∧ x8 = sp + 4 * Lq ∧ x9 &lt; Lq</ilk-inv>
cmp x9, x4
…
</ilk-mc>
```

- **Prologue (lines 1–6).** These lines are fixed. `ilk` computes them for the file's path and requires byte equality.
  `ilk fmt` writes them, so an author starts at `<ilk-mc>`. The only variable parts are the relative script path, the title
  and the `cell` attribute. The HTML parser supplies
  `<html>`, `<head>` and `<body>`.
- **Body lines**, in this canonical order around each word: notes, then its label, then its annotations, then the word.
  - `L<n>:` a label;
  - an instruction line (§4);
  - `.float <decimal>` or `.word 0x<8 hex>`: a data word;
  - `.inst 0x<8 hex>`: a code word the table has no spelling for;
  - `<ilk-note>TEXT</ilk-note>`;
  - `<ilk-inv name="N">TERM</ilk-inv>`;
  - `<ilk-region name="N" access="r|w|rw">LO .. HI</ilk-region>`.

  Each element sits on one line of its own. The file ends with `</ilk-mc>` and one newline.
- **Escaping.** Instruction, label and data lines are drawn from ``[A-Za-z0-9.,:+#{}!\- \[\]]``. They never contain
  `<` or `&`, so they need no escaping. In element text the writer always escapes `<`, `>` and `&`, and the reader
  accepts only `&lt;`, `&gt;` and `&amp;`. Attribute values are always double-quoted and come from
  `[A-Za-z0-9_.-]`. The file is UTF-8 with LF line ends, no blank lines, no indentation and no trailing spaces.
- **What the CLI parses.** It reads lines against this grammar and does not use an HTML parser. Anything else is
  rejected with file:line, even when a browser would accept it: other elements, entities or attributes, or a non-canonical
  spelling (§4). Nothing is silently ignored. `ilk fmt` reads more than this and writes this.
- **Static view.** The `<style>` line gives `ilk-mc` `white-space: pre` and grey notes, so the file reads offline with no script. Headless Chromium on tosh
  rendered the sample this way with its proxy pointed at a dead port: the local script was missing, the CDN fallback
  failed, and the text stayed readable.
- **The viewer script** is `ilk/mc/ilk-mc.js`, one file that defines the custom elements
  ([task-ilk-mc-viewer](../../.tasks/task-ilk-mc-viewer.md)). It loads as a deferred **classic** script, because
  Chromium and Firefox refuse module scripts on `file://`. The file is still written so that it would also run as a
  module. If the local path fails, `onerror` appends
  `https://cdn.jsdelivr.net/gh/subtleGradient/ilk-lang@<tag>/ilk/mc/ilk-mc.js`, so a successful local load never
  contacts the CDN. The sample's `mc-v1` is a placeholder that the viewer task pins. Changing the tag later rewrites
  one prologue line in every listing. `file://` also blocks `fetch`, so the script carries a generated copy of the
  encoding table (§9).

## 4. The instruction syntax (A64)

One word per line, in standard Arm assembly. The canonical spelling of a word is what GNU `objdump -d` prints for it, with
Arm's preferred aliases, except:

| where | objdump prints | the listing has | why |
|---|---|---|---|
| a branch or `adr` target | an address and a symbol | a label `L<n>` if the target is a word boundary in the cell (its end included), else `.+8` or `.-8` | an address changes with every edit; `.+8` is ordinary GNU syntax |
| numbers | hex, then a comment in decimal | decimal, no comment | what people and models type, and one number instead of two |
| a mask in `and`, and a `mov` of a shifted half (`mov w10, #0xff800000`) | hex | hex | the bits are the point |
| an `fmov` number | `#1.000000000000000000e+00` | `#1.0` | the shortest decimal that reads back |
| data | `.word` with the hex | `.float 1.5` for a normal float with no exponent, else `.word 0x…` | constants diff as numbers |
| words that print alike | the same text for each | one of them, and `.inst 0x…` for the others | see below |

**Where an alias hides the encoding.** `mov` is ORR, ADD, MOVZ, MOVN, vector ORR or INS here, but no two of them print the
same text: the operands differ, and Arm's own rules keep the number ranges of MOVZ and MOVN apart. So the aliases stay, each
reads back as its one word, and the viewer names the encoding on hover.

Standard Arm and one-to-one do conflict in two places, because Arm ignores some bits of the word: `dup` from a register ignores
the upper bits of `imm5`, and `and` with a narrow repeating mask ignores the upper bits of `immr`. Several words then print alike.
The rule: **the text belongs to the word an assembler makes from it, and the others are written `.inst`.** An undefined word
(a reserved shift, shape or mask) is `.inst` as well, as objdump has it. So is an unpredictable one, such as `ldr x0, [x0], #8`, which loads over the address
it steps: objdump and GNU `as` let that pass, clang refuses it, and `ilk fmt` does too.

**Labels** are numbered in address order, and only targets get one. A label can stand at the cell's end.

**Reading.** `ilk fmt` takes what an author types and writes the canonical form. It accepts:

- any spacing and letter case, `#` or not, decimal or hex;
- any alias that names the same word (`movz x0, #5`, `orr x0, xzr, x1`, `b.lo`, `lr`);
- any label names, in any order;
- `//` comments, which become notes;
- a file with only `<ilk-mc>` and instructions, or with an old or wrong header.

It never guesses. What two assemblers read differently is an error: `;`, a bare number as a branch target, `#010`, `1f`. So is
more than one word on a line. It reports every error in the file, each with the line and the nearest line that would read, and then
changes nothing. `check`, `build`, `prove` and `words` take the canonical form only.

**One to one.** The table's patterns are disjoint, so a word matches at most one entry, and its first spelling whose conditions
hold is the canonical one. The reader tries every spelling in the table, and two that disagree are an error. The strict reader
also renders the words again and requires the same text. The tests run this on every cell and a million random words, and
[`ascheck.py`](../../ilk/mc/ascheck.py) compares both directions with real assemblers (§13).

## 5. Measurements

The eight non-AMX aarch64 cells (bias, geglu, ln, rope, colscale, expneg, gelu, softmax) hold 671 words: 599 code
and 72 data. They were tokenized on tosh with tiktoken `o200k_base` and `cl100k_base` and the open Qwen3-0.6B and
DeepSeek-V3 tokenizers. Only the tokenizer files were downloaded, and no repository content left the host. The last
column counts `+`/`−` lines in a unified diff after inserting one instruction into bias (in the outer loop) and
into expneg (before its `adr` setup).

| rendering (8 cells, 671 words) | bytes | lines | o200k | cl100k | Qwen3 | DeepSeek-V3 | o200k vs objdump | diff lines: +1 insn in bias / expneg |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| C0 `objdump -d` text | 26425 | 671 | 18130 | 18128 | 20934 | 17918 | +0% | 69 / 109 |
| C1 assembler syntax (objdump aliases), labels | 14171 | 704 | 10050 | 10111 | 10827 | 10174 | -45% | 1 / 1 |
| C2 encoding names, typed regs `x6` | 11556 | 704 | 7603 | 7749 | 8401 | 7811 | -58% | 1 / 1 |
| C3 encoding names, bare reg numbers | 10057 | 704 | 7612 | 7659 | 8425 | 7721 | -58% | 1 / 1 |
| C4 Unicode op glyphs, bare regs | 9096 | 704 | 7624 | 7888 | 7915 | 7622 | -58% | 1 / 1 |
| C5 emoji op glyphs, bare regs | 9721 | 704 | 7405 | 7976 | 7638 | 7408 | -59% | 1 / 1 |
| C6 Unicode ops, Greek-letter regs | 10083 | 704 | 6678 | 7156 | 6662 | 6355 | -63% | 1 / 1 |
| G1 chosen op names `fmla.4s`, typed regs, trailing 0 fields dropped | 11203 | 704 | 7234 | 7380 | 8181 | 7444 | -60% | 1 / 1 |
| G2r G1 with one-letter regs | 9183 | 704 | 5735 | 5782 | 6176 | 5846 | -68% | 1 / 1 |
| G3 G1 with Unicode op glyphs | 10305 | 704 | 7423 | 7786 | 7699 | 7520 | -59% | 1 / 1 |
| G4 G1 with emoji op glyphs | 10930 | 704 | 7204 | 7874 | 7422 | 7306 | -60% | 1 / 1 |
| **G2 chosen: G2r with `.f` float data** | 9251 | 704 | 5725 | 5774 | 6320 | 5832 | -68% | 1 / 1 |
| W1 G2 as the whole .htm file (prologue, `<ilk-mc>`) | 14851 | 760 | 7465 | 7450 | 8060 | 7694 | -59% | 1 / 1 |
| W2 G2 with one element per line `<m-i>…</m-i>` | 22595 | 760 | 11632 | 11447 | 12057 | 11892 | -36% | 1 / 1 |

What the numbers say:

- **The cost sits in the fields, not the opcodes.** A space plus one ASCII letter is 1 token in all four tokenizers.
  ` x6`, ` 6` and ` 15` are 2 tokens each, because a space and a digit split. A Greek letter is 1 token in o200k and
  DeepSeek but 2 in cl100k and Qwen3. An emoji or a math symbol is 1–3 tokens: 1 in Qwen3 and DeepSeek for some,
  and 2–3 in the OpenAI encodings. A short ASCII mnemonic is also 1–3.
- **Glyphs for opcodes don't help.** C3 → C4/C5 and G1 → G3/G4 move between −9% (Qwen3 favours them) and +7%
  (cl100k penalises them). One-letter registers (G1 → G2r) save 21% to 25% on every tokenizer.
- **Dropping offsets and hex** (C0 → C1) saves 45% by itself, and it is also what makes the diff one line instead of
  69 or 109.
- **The prologue costs about 218 o200k tokens per file** (W1 − G2). It is fixed and never shows up in a diff.

Two costs are accepted. Labels are renumbered when a new branch target is inserted ahead of old ones, so those
label references change too; most edits add no target. And letters are harder for a human to read than `x6`. The
user ranked density above human reading, and hover in the viewer and the LSP gives back the conventional view.
Switching to G1 costs +26% tokens and is a single rule change in the table plus a regeneration.

## 6. Stable diffs

There is one word per line, and label lines are position-independent. Constant tables (`$d`) are data lines, one per
word, and in-cell alignment padding would appear the same way, as `.w`/`.i` words. The eight cells have none,
because `.p2align 2` after 4-byte instructions adds nothing. A cell ends at its `.size`, so the `.p2align 6`
padding between cells is not listed. Notes and annotations sit on lines of their own, so editing one never touches
an instruction line. A git `diff` driver is not needed. It is worth adding later only if hunk headers matter, and
that belongs to [task-ilk-mc-track](../../.tasks/task-ilk-mc-track.md).

## 7. Notes and annotations

- **Home.** Notes (`<ilk-note>`) and proof annotations (`<ilk-inv>` and `<ilk-region>`, the multi-file note's only
  two keywords) live in the listing. Each binds to the next word in the listing, which is how the "trivially bound"
  in the user's intent is met. `ilk prove` reads annotations only from the listing, so a proof survives the source
  being regenerated or deleted. The terms are unchanged: Lean terms over `x9`, `sp`, `pre.*` and the signature's
  names. Register letters are a rendering of the words, not names in the proof.
- **Source comments are an import path.** `//@` and `/*@ … @*/` in a `.s` or `.c` still work. `ilk list` binds
  them with the DWARF rule from the multi-file note and inserts each one, unless the listing already has an
  annotation of that name. When both exist and differ, the listing wins and `ilk list` reports the conflict. Once
  imported, a `//@` can be deleted from the source.
- **Carried over when the listing is regenerated.** `ilk list` aligns the old and new instruction lines with a
  line diff and moves each note or annotation along with its word. If that word changed or was deleted, the note
  attaches to the next word that survived, and `ilk list` names it. An annotation is an obligation, so a misplaced
  one makes `prove` fail; it can never make a false law pass.

## 8. Gate and identity

- **Gate.** `check`, `build` and `prove` all do the same thing. They extract each cell's words from the built
  object, plus its `$x`/`$d` marks where the object has them. They parse the committed listing (milliseconds) and
  compare. On any difference they refuse, and print a unified diff between the committed listing and the one
  rendered from the build (with notes carried over), so the drift reads as a listing diff.
  `ilk list --accept PKG [--col C] [--tier T]` writes the new listing for review in `git diff`. A cell with no
  listing counts as drift in every ISA that has a table; for now that is only `a64`.
- **Hashes.** *(Superseded for the cell hash on 2026-12-10, see §12: a listed assembly cell's hash now covers its listing's words.)* The listing file enters neither the cell hash nor the unit hash (`DOC_EXT`). Under the gate its words
  are a function of the hashed source and the build identity, and notes are not behaviour. The proof identity takes
  its words and its annotations, each with the index of the word it binds to, from the listing. This replaces "the
  annotations with their DWARF-bound addresses" in the multi-file note's §6. The key `@words-<16 hex>` is
  unchanged.
- **Cells straight from listings.** This is allowed once the round trip lands. A cell may be only
  `<col>.ilk.a64.htm`, with no source. The unity build emits its words as `.inst 0x…` (code) and `.word 0x…`
  (data) lines between `CELL` and `ENDCELL`, which keeps the mapping symbols, and the cell hash then covers the
  listing's words. This is what "throw away the C and the assembly" needs. Regenerating "the least unfit source"
  from a listing is a separate tool on top of it.

## 9. Who encodes and decodes

- **One table, `ilk/mc/a64.toml`**, written once like `ilk/lean/subset.toml`. Each entry gives its name, its 32-bit
  pattern (fixed bits plus field letters), and its fields with kinds in operand order. The prototype
  `a64_proto.py` has the same shape and 64 entries.
- **Two interpreters with no per-instruction code.** `ilk`'s Python lister and reader, and the JS viewer, which
  carries a generated copy between markers. A test fails when that copy drifts from the TOML. Both load-time checks
  (disjoint entries; each bit fixed or rendered exactly once) run in Python.
- **The Lean decoder stays the trusted one** ([lawdd-a64](../../.tasks/task-lawdd-a64-semantics.md),
  `ilk/lean/IlkLean/A64/`). It is hand-written in the subset. A differential test on tosh or cake runs, for every
  table entry, edge-value and random words through Lean's `decode` (a `#eval` in a test file, outside proof files)
  and compares the instruction and its operands with the table's fields. The `objdump` check (mnemonic family and
  registers; 0 mismatches on the 599 code words) runs beside it.
- **Implemented (task-ilk-mc-roundtrip, 2026-12-09).** `ilk/mc/mclist.py` is the Python interpreter (and the file-format
  convention, in its docstring). The table gained three optional keys: `arm` (Arm's encoding id or ids: all 64
  entries have one, checked against Arm's XML by `ilk/mc/armcheck.py`), `lean` (the Lean constructor and how its
  arguments map to table fields, for the 34 shared entries) and `where` (values a field may hold, for encodings
  Arm's diagram leaves open that its ids fix: `ld1`/`st1`'s opcode). `ilk/mc/leancheck.py` is the cross-check: masks
  and values against `encodings.txt` and `a64_encodings.py`'s RESTRICT, then Lean's `decode` against the table's
  fields on generated words (`--lean`, on tosh). The prototype's table was wider than Arm's for `movz.w`, `movn.w`,
  `movk.w` (hw bit 1) and for `ld1`/`st1`/`ld1.p`/`st1.p` (any opcode); both are fixed, so such words now render as raw
  `.i`. The table still renders words that Arm's decode pseudocode makes UNDEFINED where the encoding diagram admits
  them (a reserved bitmask immediate, `imm3` above 4, reserved arrangements); Lean's decoder rejects the first two.
- **One admission adds the table row, the Lean case and both passing tests together.** It goes through the
  [admission SOP](../../ilk/lean/SUBSET.md).
- **Rejected alternatives:**
  - a hand-written Python mirror: two decoders drift, while a table makes the mirror data;
  - a compiled Lean executable: it needs the Lean toolchain plus `IO` and `main` outside the subset on every
    building host, gold included, against "nearly instant";
  - generating the Lean decoder from the table: that would make the generator trusted.
- **Trusted base: unchanged.** The words a proof sees are checked equal to the object's words. A wrong table row can
  mislabel an instruction for a reviewer, which the difftests catch. It cannot change the bytes that are proved. A
  wrong annotation binding can only make a proof fail.

## 10. Follow-on tasks

- [task-ilk-mc-roundtrip](../../.tasks/task-ilk-mc-roundtrip.md): `ilk/mc/a64.toml`, `ilk list`, the reader, and
  the 1M-random-word round trip. Start from the prototype.
- [task-ilk-mc-track](../../.tasks/task-ilk-mc-track.md): the gate, `--accept`, and listings for all eight cells.
- [task-ilk-mc-viewer](../../.tasks/task-ilk-mc-viewer.md): `ilk/mc/ilk-mc.js` and the pinned tag.
- [task-ilk-mc-lsp](../../.tasks/task-ilk-mc-lsp.md): later.

Only one step here needs the user: publishing the viewer's release tag to the public repository, because pushing
is theirs. Everything else above is decided.

## 11. The viewer as built (task-ilk-mc-viewer, 2026-12-09)

[`ilk/mc/ilk-mc.js`](../../ilk/mc/ilk-mc.js) is the viewer: one classic script, no build step, no dependencies, no `fetch`.

- **Table copy.** `file://` cannot `fetch` the TOML, so the script carries a generated JSON copy of
  [`ilk/mc/a64.toml`](../../ilk/mc/a64.toml) between `ilk-mc:table:begin/end` markers. `python3 ilk/mc/mkjs.py`
  regenerates it and `--check` fails on drift; [`ilk/mc/test_mc.py`](../../ilk/mc/test_mc.py) runs the check. Decided:
  a generated copy inside the one script, not a second `.js` twin file, because a copied folder then needs only one
  file and the CDN fallback has only one URL to serve.
- **The TOML is seeded.** `a64.toml` did not exist yet (the roundtrip task owns it). It is seeded from the
  prototype's 64 encodings with three viewer columns the roundtrip task keeps: `class` (colour), `asm` (the conventional
  spelling) and optional `alias` (`COND => asm`, what `objdump` prints for `mov`/`cmp`/`lsl`/`mul`/`csetm`). A
  `[kind.K]` table lists which pattern letters a multi-letter kind reads. The format is written at the top of the file.
- **One interpreter, no per-instruction code.** It reads a listing line (op name, shape suffix, fields, labels as
  byte offsets, trailing zero fields restored), packs the word from the table, and renders the hover from `asm`.
  Filters (`{i:tgt}`, `{N:bm}`, `{i:dupT}`…) are per field *kind of computation*, not per instruction.
- **Checked.** In node, `test_mc.js` gives the same words as the prototype assembler for the 8 cells (671 words)
  and 3 x 5000 random decodable words; the hover mnemonic matches `objdump` on all 599 code words.
- **What it shows.** Colour by class with legend chips that focus one class; a branch is a link to its label and a
  label lights its branches (`back` returns); hover shows offset, hex, the conventional spelling and, for an alias,
  the encoding's own spelling; notes and `inv`/`region` annotations inline; a registers toggle (`g` / `x6`, also
  `xzr`, `sp`, `w10`, `v5`, remembered in `localStorage`) and an offset+hex gutter. A line the table cannot
  spell is drawn with a wavy underline and its error in the hover; a spelling that is not the canonical one gets a
  warning there.
- **Load order.** The relative script is tried first. Its `onerror` appends the CDN copy, so a successful local load
  never touches the network. The page needs no `ilk/` next to it only when the CDN copy resolves.
- **Offline fallback.** Without the script, or with both loads failing, `<ilk-mc>` stays the static,
  `white-space: pre` text from the prologue style. Checked in headless Chromium on tosh with its proxy on a dead
  port: a checkout is enhanced; a copied folder is plain text (evidence in
  [the task](../../.tasks/task-ilk-mc-viewer.md)).
- **Pinned tag: `mc-v1`.** The prologue keeps `mc-v1` from the design. It resolves only after the user pushes that
  tag to the public repository, once this lane is merged:
  `git tag mc-v1 <commit containing ilk/mc/ilk-mc.js> && git push origin mc-v1`. jsDelivr caches a tag forever,
  so a later viewer change takes a new tag (`mc-v2`) and one rewritten prologue line per listing.
- **Not done here:** a hover for a branch target's address, side-by-side diff view, the LSP. A word the table does
  not know shows as raw hex with no mnemonic until the roundtrip task grows the table.

## 12. The gate and listing-only cells as built (task-ilk-mc-track, task-ilk-mc-source, 2026-12-10)

- **Where.** [`ilk/mcgate.py`](../../ilk/mcgate.py) is the gate. `ilk check` and `ilk build` call it right after
  `write_build`, `ilk prove` before Lean (`prove.listing_gate`, only for packages with a `spec.ilk`), and `ilk list PKG`
  without flags runs it by hand. It gates the assembly cells of the ISA-table tiers in this host's CPU chain, so an
  x86-64 host gates nothing. On a refusal it prints the listing diff (committed vs rendered from the build, notes
  carried) and exits 1.
- **Accept.** `ilk list PKG [--col C] --accept` writes the listings. It is the old `ilk list`, which still needs an
  AArch64 Linux host, because only the ELF has the `$x`/`$d` marks. Plain `ilk list` now only compares.
- **Mach-O.** Mach-O has no symbol sizes and no mapping symbols. The gate takes the words from the cell's symbol to the
  next symbol of its section. It requires the listing's words as a prefix, and the rest must be alignment fill: `nop`
  (`d503201f`) or zero. Measured on cake: all eight cells' Mach-O words equal their ELF-made listings, followed only
  by `nop` fill (1 to 15 words, up to the next 64-byte cell). So §1's claim that ELF and Mach-O words are identical
  holds for every cell, and no `<col>.macos.ilk.a64.htm` is needed. Kinds are not checked on Mach-O.
- **Hash rule 2.** A listed assembly cell (a `.s` with a listing, or a listing-only cell) hashes its listing's
  words and code/data kinds, plus the shared `_abi.inc`, in place of its source closure. Notes and annotations are
  left out. The gate guarantees that these are the built words. So a comment edit no longer voids evidence, and a
  `.s` cell and a listing-only cell with the same words have the same hash: `ee1a314d7a73f1d1` for
  `mayaz:bias/aarch64@darwin-arm64` both ways, on cake. The unit hash still reads the `.s` bytes; it stays as it was.
  Cost: every listed cell's earlier records are stale until rechecked. That includes the `bounded` record of
  bias/aarch64 on darwin (513M cases, recorded under the old hash `ade5b4c46ffb9b9e`).
- **Listing-only cells.** `discover` takes `<col>.ilk.<isa>.htm` with no `<col>.s`/`.c` as `Impl(kind="asm",
  listing=True)`. It reads the listing at once, so a bad line stops `align` with file:line. `write_build` generates
  `gen/listing/<col>.<tier>.s` (`.include "_abi.inc"`, `CELL`, `.inst` per code word, `.long` per data word,
  `ENDCELL`). `.long` keeps the `$d` marks, so `ilk list` would read the same kinds back.
- **Prologue path.** It is relative to the nearest folder above the listing that holds `ilk/mc/ilk-mc.js`
  (`mclist.viewer_root`), not to the running tool. ilk packaged in the nix store (cake) otherwise refused every
  listing. A copied package's listings have to be re-rendered for their new path; the `ilk/test_mcgate.py` fixture
  does that.
- **`<ilk-gen>`.** The reader skips `<ilk-gen use="…" …>` and `</ilk-gen>` lines, as `hello_exp.py` does. It does
  not run generators or check their nesting, and the writer never emits them. Running generators belongs to the golf
  lab lane.
- **Git.** `.gitattributes` marks listings `diff=ilk-mc`. With
  `git config diff.ilk-mc.xfuncname '^(L[0-9]+:|<ilk-(note|inv|region)[ >].*)$'` a hunk header names the nearest
  label or note. Without that config git diffs them as plain text, which is already one line per word.

## 13. Standard Arm (task-ilk-mc-arm-spelling, 2026-12-11)

**Why.** This note ranked density above all and chose one-letter registers with raw fields. [The syntax lab](ilk-mc-golf/README.md)
then measured what writing costs. Standard Arm was the cheapest for both Haikus. Qwen3.5-4B solved 18 of 18 tasks in it, against
16 of 27 in the strict other spellings, today's included. That is two model families, not three, but the change is cheap to undo: the
words don't move.

**What it costs.** The eleven listings went from 9,124 to 12,876 o200k tokens (1.41 times). Without headers, notes and annotations
it is 6,078 to 10,236 (1.68 times). In cl100k, the files went from 9,058 to 12,850.

**What changed.**

- [`a64.toml`](../../ilk/mc/a64.toml): each entry has an ordered list `asm` of spellings with conditions, in place of `op`, `asm` and
  `alias`. Both interpreters render and read from it. `undef` lists the operand combinations Arm leaves undefined.
- `[missing]` in the same file says what to write instead of an instruction the table lacks, and the error quotes it. The only
  new encoding is `svc`, which the hello program uses. It is marked `use = "program"`, and a cell that holds one is refused.
- [`mclist.py`](../../ilk/mc/mclist.py): the lenient reader, `ilk fmt`, and errors that suggest only lines that read.
- `<ilk-gen>` wrappers survive a rewrite by `ilk fmt`. `movzlen` takes `reg="x2"`.
- The viewer has no register toggle any more. Hover shows the offset, the word, Arm's encoding id and the raw fields. The lines inside
  an `<ilk-gen>` are now drawn and counted as words; before, they were skipped, so offsets after them were wrong.
- Every listing kept its words, its kinds and its line numbers, so no cell hash, proof input or Lean file changed.

**Checked against real assemblers.** [`ascheck.py`](../../ilk/mc/ascheck.py) writes every spelling of every entry the way a careless author would and
gives the lines to GNU `as` 2.46 (gold) and Apple clang (cake): no line differs. One random typing slip per line never reads as
another word than the assembler's. objdump's text, with the differences in §4's table removed, equals the canonical line for
every word that has one.

**Limits, as of that change.** The table held only what the repository's listings used, so `ldrb`, `csel`, `cbnz` and `sub` were refused, and nobody had
measured a weak model working with `ilk fmt` itself. §14 covers both.

## 14. The authors' set (task-ilk-mc-author-set, 2026-12-11)

The table now has [the everyday integer instructions](ilk-mc-author-set.md), 111 entries instead of 65. It is for writing: the Lean model
stays at 38 encodings, and `ilk fmt` and `ilk status` name the instructions of a cell that it lacks. One entry can cover `x` and `w`
registers (kinds `R` and `RS`, field `F`). [AUTHORING.md](../../ilk/mc/AUTHORING.md) is the one page an author needs.
Two weak models worked with `ilk fmt` itself: [the lab's results](ilk-mc-golf/README.md).

## 15. WebAssembly (task-flight-wasm-listings, 2026-12-11)

[Task](../../.tasks/task-flight-wasm-listings.md). A third ISA through the same tool: `<name>.ilk.wasm.htm`. The extension names the ISA
(`mclist.isa_of`). The header, `<ilk-mc>`, notes and annotations, `ilk fmt`, `ilk words`, the errors' `file:line` shape and the viewer are the
ones above. Only the body differs, and [`wasm.py`](../../ilk/mc/wasm.py) holds it: its docstring is the convention, written once. Its table is
[`wasm.toml`](../../ilk/mc/wasm.toml), one row per opcode, and both interpreters read it. The sample is the hello program,
[hello.wasi.ilk.wasm.htm](../hello.ilk/demo/hello.wasi.ilk.wasm.htm).

| question | decision | one-line reason |
|---|---|---|
| what a listing covers | a whole module | a function body means nothing without its module's types, imports, locals and tables, and engines take modules. A "fixed frame" would be a second format for the same bytes |
| body | the text format (WAT) as `wasm-tools print` 1.264.0 prints it, one field or instruction per line, indented two spaces a level | the standard spelling won the syntax lab ([golf](ilk-mc-golf/README.md)). wasm-tools is the reference printer: it is current, knows every proposal, and is the only tool that reads its own output back exactly (§15.3) |
| indentation | kept, as printed | structure is WebAssembly's only control flow, and counting `end`s without indentation is where readers slip. Wrapping a range in a block re-indents it, and `git diff -w` hides that |
| comments the printer adds | dropped: `(;3;)`, `;; label = @1`, `(;=1;)` | derived, and an index comment changes on every later line when one definition is inserted (Arm's listings drop objdump's comments for the same reason) |
| branch targets | a block that some branch names gets `$L<n>`, numbered per function in opening order; a branch names it. A branch to the function body is its depth | as Arm's `L<n>`: wrapping a branch in a new block changes its depth but not its label. The function body has no label in the text format |
| names | indices only; the `name` section is a custom section like any other | rendering `$ids` from a name section is exact only when the section has the one form wasm-tools writes; that is a later step (§15.4) |
| numbers | integers signed decimal; floats the shortest decimal that reads back to the same bits, rounded once (ties to even), else `inf`, `nan`, `nan:0x…` | what people type; wasm-tools prints hex floats, which no one reads |
| strings | printable ASCII as is; other bytes and `" \ < > &` as `\hh`; long strings split one piece per line (after a byte `0a`, or at 80 characters) | a body line then never holds HTML markup, so the file needs no entities in code; one-line diffs in long data |
| "words" | units: a line that owns bytes. A field owns its entry in its section; `(func` owns its type index in the function section; `(local …)` owns the local declarations; an instruction owns its opcode and immediates | no line owns a contiguous run of the module (a function's type index and its body are in different sections), so a unit is "the bytes this line decides". `ilk words` prints every span of the module in byte order with a kind letter, and `-o` writes the module |
| non-canonical bytes in a unit | kept: the line ends with `(@bytes "\hh…")`, the unit's own bytes, checked to read as the line | padded LEB128s are real: clang `-O0` output has 150 padded calls and constants in hello. Tools that don't know the annotation ignore it, so for them the line is the canonical bytes. The locals' `(@bytes)` goes after the paren, because WABT refuses one inside it |
| non-canonical framing | refused, with the byte offset: section sizes, vector counts, body sizes, empty sections | no linked module that any tool produced has it. A relocatable object (`clang -c`) does, and is refused; its padded slots are the linker's, not code |
| the data count section | `(@datacount)` at its place when no `memory.init` or `data.drop` needs it (wasm-tools leaves it out then); nothing when one does | clang writes it whenever bulk memory is on, which is now its default |
| what the table can't read | from that instruction to the body's end, one line `(@raw "\hh…")`; a field outside the subset (GC types, a table initializer, an element segment of expressions, a memory other than 0) refuses the module | an unknown opcode has no known length, so the rest of the body can't be split. Arm's `.inst` is per word for the same reason that this is per tail |
| reading (`ilk fmt`) | lenient: folded or flat, `$names` everywhere, inline exports and imports, type uses by params and results, `;;` comments (they become notes), wasm-tools' and WABT's own output. Never guesses: `//`, an undefined or twice-defined name, a name from before 2019 (`get_local`) are errors naming what to write | as for Arm |
| validation | not done by `ilk fmt`: a listing may hold a module that does not type-check | the round trip does not depend on types, and engines validate (`wasm-tools validate` in [`wasmcheck.py`](../../ilk/mc/wasmcheck.py)) |

### 15.1 Measured (tosh, 2026-12-11)

- **Every module the tools make for the hello program round-trips exactly**: 25 of 25, from the listing itself, `wasm-tools parse`, `wat2wasm`,
  `wasm-tools print | parse`, `wasm2wat | wat2wasm --debug-names`, `wasm-opt -O0`…`-Oz`, `wasm-as`, and a C hello through clang `-O0`…`-Oz`, `-g`,
  `--strip-all`, `--emit-relocs`, `-flto` and `-nostdlib`. These are 168 bytes to 242,616 bytes, and all are valid. `clang -c` is refused for its framing.
- **A million random instruction sequences round-trip** (`WASM_SEQS=1000000 python3 ilk/mc/test_wasm.py Random`). See [the task's Evidence](../../.tasks/task-flight-wasm-listings.md) for the run.
- **Tool agreement**: every one of the 201 table rows, and 5,000 random modules, both ways against wasm-tools (text → bytes equal, bytes → `print` equal
  after its comments are dropped) and text → bytes against WABT. The differences that remain are the tools' own, set aside with the reason in
  `wasmcheck.py` (§15.3).
- **The viewer** computes every instruction line's bytes from the same table and agrees with `wasm.py` on 14,918 lines (`test_mc.py`).
- **The hello runs** in Node 26 (V8, `node:wasi`), headless Chromium 158 (V8), SpiderMonkey 162's shell and WebKitGTK's JavaScriptCore shell.

### 15.2 Gate, hashes, build (as built, 2026-12-11, task-flight-wasm)

`ilk wasm` ([`wasmgate.py`](../../ilk/mc/wasmgate.py), whose docstring is the convention) is the gate for a WebAssembly cell,
`PKG/impl/wasm/<col>.ilk.wasm.htm`. Its optional source `<col>.wat` plays the part a `.s` plays beside an Arm listing, and
`PKG/bin/wasm32/<col>.wasm` is the published module. All three must hold the same bytes. `--accept` writes the listing from the source,
whose `;;` comments become notes, and `ilk wasm LISTING` writes the module. The identity is `wasm:` + 16 hex digits of the module's sha256:
words only, as hash rule 2 has it, so a comment changes nothing. Results files record it, and `--check` reports those that name another
identity as stale. It sits beside `ilk elf`, not inside `ilk check`: the first user, `proto/flight.ilk`, has no `spec.ilk`, and `ilk check`
calls cells through the C ABI. So `discover`, `cell_hash` and the ledger are unchanged, and no check version moved.

### 15.3 What the tools disagree on, and who is right

These were found by `wasmcheck.py` and kept in it as "known", with the reason:

- WABT 1.0.42 puts every custom section last whatever `(after …)` says. It refuses `(before first)` and `(after func)`, which wasm-tools requires.
- WABT writes a table index of 64–127 as a two-byte LEB128, and `block (type N)` as the short block type when type N has at most one
  result and no params. It also drops an `else` whose branch is empty. wasm-tools writes what the text says, and so does the listing.
- WABT's `--enable-all` turns on the compact import section proposal, which changes how imports are encoded; the check uses WABT's defaults.
- wasm-tools prints a custom section that follows the data count section as `(after <the section before>)`, which its parser puts before the
  data count. No tool has a name for that place; the listing writes `(before code)`, which wasm-tools parses to the right place.
- wasm-tools writes `(data (memory 0) …)` in the short form, so the explicit form with memory 0 is non-canonical (`(@bytes)`), while it keeps
  `(elem (table 0) …)` explicit. The listing follows both.

### 15.4 Next

Names (`$ids` from a name section of the one form wasm-tools writes), `<ilk-gen>` in a WebAssembly listing, the gate and hash of §15.2 once a tier
exists, and a lint for what `ilk fmt` reads but surely isn't meant (a `br` to the function body inside a loop, say).

## 16. For someone who doesn't read machine code (task-ilk-mc-people, 2026-12-24)

Asked for by the user: "I want ILK to let product designers wield the power of CPU GPU and NPU machine code without needless
indirection."

**The scene that failed.** A product designer opens `bias`, points at its first line, `lsl x11, x6, #2`, and reads
`UBFM_32M_bitfield … F=3 r=62 k=61 n=6 d=11`. Everything on the page was true. Nothing on it said what the line does, what the
program is for, or what would happen if a number changed. More colour or a faster page wouldn't have helped: the reader already
had every byte. What was missing was the meaning of one line, the reason it is there, and a result to look at. Those are the
three repairs below. (Method: the design-goodly skill, with design-execution as the route and design-feedback beside it.)

| what was missing | what is there now | where |
|---|---|---|
| what this line does | `x11 = x6 × 4`: on hover, on a tap, with the arrow keys, or beside every line with `in words` | [say.toml](../../ilk/mc/say.toml) |
| what the program is for, and which lines do which part of it | a story of three to seven beats with no code in it, and comments between the lines; a beat lights its lines, a line its beat | [gloss.py](../../ilk/mc/gloss.py), its guide [gloss.md](../../ilk/mc/gloss.md) |
| a result to look at while changing the code | [dusk](../dusk.ilk/README.md): a page that edits real listings and runs them on a photo | [proto/dusk.ilk](../dusk.ilk/web/index.html) |

- **Words are rows, not a model.** What one line does can be looked up, so it is: a pattern over the printed line, and the words
  for it, with the line's own registers and numbers put in. `test_mc.py` fails when a line that a table can print has no words.
  They have a file of their own because an edit there must change no byte, hash or evidence.
- **Stories are a model's, and say so.** Why a line is there can't be looked up. `ilk gloss` asks a language model, refuses an
  answer that breaks its rules (every line covered in order, every beat tied to lines, no registers in the story, no name the
  listing lacks), has a second reader look for contradictions, and keeps the answer beside the listing until the machine words
  change. A story is evidence for nothing, whatever it says.
- **The encoding is still there**, in small print under the words. The words replace nothing that the tools read.
- **The closest words speak.** Several rows of say.toml can fit one line, and the first one wins. `i32.load8_u` was once told as "put the 4 bytes there",
  because the row for `i32.load…` stood before its own, and 86,000 lines with words had not shown it. [test_say.js](../../ilk/mc/test_say.js) now fails
  when a row further down leaves less of the line unread.
- **The viewer's own labels are plain too**: "arithmetic", "vector (decimal)", "bytes" and "watch out", where it used to say "alu", "simd fp",
  "offset + hex" and "bites".
- **A story longer than the window says "more below".** Its end used to fade, and a reader took that for a page that was cut off.
- **A module that no engine takes is refused** (section 15.2 has the gate). dusk's first module passed every table here and did not
  load: a packing line needs two inputs and had one. Two language models read it and noticed nothing. Now the gate, `ilk fmt`,
  `ilk gloss` and the viewer all hand the module to a real engine and put its complaint on the listing's line.
- **`save .wasm`** on a WebAssembly listing writes the module from the page itself, the same bytes as `ilk words -o`.
- **What dusk's readers taught**, for the next page like it. All were language models playing a product designer. *Ask what the screen can answer*: "which step
  flattens the clouds?" could only be solved by comparing two places, so there are two rings now. *Show the consequence, not the measurement*: a chapter of
  milliseconds is where the third of them would have left; now a film stutters one way and runs the other. *Nothing moves under the hand*: a sentence that grew
  pushed the squares away from the finger that was painting them, and the second would have left there. *A picture that needs explaining is folded away*,
  however handsome it is. *A question must survive what the reader did before it*: a light turned down in chapter 1 had left chapter 3 without an answer.
- **In Safari's engine a line beside a button couldn't be tapped.** It moves a tap to the nearest thing that listens to clicks itself, and the lines left that
  to the list around them. Each line now has a click handler of its own, an empty one. Chromium never showed it, so `tools/browser.js` can now drive WebKit
  and Firefox as well ([how](../../tools/README.md#pages-in-a-browser-toolsbrowserjs)).

**Checked** (`python3 ilk/mc/test_mc.py`, `test_gloss.py`, `test_wasm.py`; [shoot.js](ilk-mc-listing/shoot.js) in headless Chromium on
tosh, and in Chrome, Firefox and WebKit on cake): 69,096 Arm words and 17,367 WebAssembly lines read back, and every line has words. Every committed listing opens without an
error, offline. The 22 comments on `bias` were read against its 79 lines by hand, and none is wrong; the other 17 stories have had
only the model's second reading. The same first step on the viewer as it was before and as it is now:

| step | before | now |
|---|---|---|
| what is this for? | nothing on the page says | "Who may look at whom" |
| point at line 1 | `UBFM_32M_bitfield … F=3 r=62 k=61 n=6 d=11` | `x11 = x6 × 4` |
| arrow keys to line 2 | nothing happens | `x6 = x5 × 8` |

**Not known.** That this is enough for a product designer is a prediction. None has used it yet
([task](../../.tasks/task-dusk-first-reader.md)). No screen reader has been tried.

**Not done.** The big listings have no story: Flight's encoder (3,869 Arm lines, 2,037 WebAssembly lines), its number and string cells, its
demo, and `tick`'s server. One story of seven beats can't carry a program that size; it needs chapters
([task](../../.tasks/task-ilk-gloss-large.md)).
