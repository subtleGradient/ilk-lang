# The multi-file package layout (design, 2026-12-09)

Task [task-ilk-multifile-design](../../.tasks/task-ilk-multifile-design.md), for [task-ilk-multifile](../../.tasks/task-ilk-multifile.md)
and first for [law-driven development](../../.tasks/task-lawdd.md). It replaces the single `spec.ilk` and its
eight-character tier markers. It keeps the [sharing design](ilk-sharing-design.md) (UNRATIFIED) and the reading goals of the
stale [HTML spec](../../.tasks/task-ilk-html-spec.md). **Status: UNRATIFIED design.** The paths for `bias` (§4) are decided
so that [task-lawdd-bias-law](../../.tasks/task-lawdd-bias-law.md) can start now.

## 1. Naming rule

`<kind>.ilk.<syntax>`: the last extension is a real language that editors already highlight (TOML, Markdown, Lean). The
`.ilk` infix means "ILK reads this, in a restricted use of that language". The base name says the kind. Per-package
contract text is one file per kind, and each column is a `## <col>` section in it. Formal laws are one file per
column, and proofs are one file per column and tier. Why per package for the text kinds: `view --tier` becomes "open
the file", a review stays within one owner's file, and 25 columns × 5 kinds would mean 125 tiny files. Hashing never
needed per-column files, because the hash is taken over each parsed section (§5).

## 2. Old constructs → new files

| `spec.ilk` today | new home (in `NAME.ilk/`) | syntax | owner | in cell hash |
|---|---|---|---|---|
| `#!`, `#` comments | prose before the first `##` of the matching file | Markdown | — | no |
| `@generator @source @intent @ratified @layout` | `package.ilk.toml`, top-level keys | TOML | — | no |
| `@uses common.ilk gemm softmax` | `package.ilk.toml`: `[uses]` `common = ["gemm", "softmax"]` | TOML | — | through the imported columns |
| `-- col X : <sig>` | `package.ilk.toml`: `[sig]` `X = "<sig>"`, in column order | TOML string, sig syntax unchanged | — | yes (parsed) |
| `== S` and its `\in` | `intent.ilk.md`: `# S` and its paragraph | Markdown | human | no |
| `\in` | `intent.ilk.md`: `## X` body | Markdown | the user's intent (a rank-3 anchor of the ratification procedure) | no |
| `\law` (NumPy, executable reference) | `law.ilk.md`: `## X`, one ` ```python ` fence | lines unchanged | AI; trusted through its `golden` evidence | yes |
| `\ev` | `ev.ilk.md`: `## X`, one fence | ev DSL unchanged | AI | yes |
| `\bud` | `bud.ilk.md`: `## X`, one fence | unchanged | AI | no (as today) |
| `\cap` | `cap.ilk.md`: `## X`, one fence | unchanged | AI; checked by `ilk cap` and the ratification procedure's G4 | yes |
| `-- col X` with no signature (tightening an import) | `## X` in `ev.ilk.md` or `bud.ilk.md` only | — | consumer | ev: yes |
| *(new)* formal law | `laws/X.ilk.lean`, shared defs in `laws/_*.ilk.lean` | Lean subset | AI; trusted through the [ratification procedure](../../ilk/lean/RATIFY.md) | no, but in the proof identity |
| *(new)* proof about a tier's bytes | `impl/T/X.ilk.lean` beside `X.s`/`X.c`, lemmas in `impl/T/_*.ilk.lean` | Lean subset | **AI** (PROOF role) | no, but in the proof identity |
| *(new)* invariants, regions | `//@` / `/*@ … @*/` inside `impl/T/X.{s,S,c}` | comments, Lean terms | AI | stripped before hashing; in the proof identity |

`.ilk.md` rules: only `#`/`##` headings and the first fenced block of each `##` section are semantic. Prose around a
fence is commentary: it is not hashed, so a law can be explained in place for free. A fence's content is the tier
text byte for byte as the old parser stored it: lines right-stripped, blank lines kept. The `##` sections of every kind
file follow the `[sig]` order. A `##` for an imported column is allowed only in `ev` and `bud`, which gives the old
"tighten, never loosen" rule. GitHub, Obsidian and every editor render these files with heading anchors and an outline,
and that covers the stale HTML viewer's reading goal without a JS viewer or a build step.

## 3. Formal laws and proofs (Bend's split)

- **`laws/<col>.ilk.lean`** is hardware-neutral. It holds the reference function, `pre`, and named laws (`footprint`,
  `functional`), with no proof machinery. Agents write it. Its first line is the status, defined by the
  [ratification procedure](../../ilk/lean/RATIFY.md): `-- status: UNRATIFIED`, or
  `-- status: RATIFIED procedure v<N> <date> evidence:<16 hex>`. The evidence hash covers the law, its anchors and the
  gate artifacts in `laws/<col>.ratify/`, so any edit voids it. A tier-only precondition (today's `\cap pre (T): …`)
  is an optional `pre_<T>` in the same file, under the same procedure. Its `tier` anchors may be cited only there, which
  keeps `pre` hardware-neutral.
- **`impl/<T>/<col>.ilk.lean`** is the proof about the bytes of the cell in that folder. It is AI-owned and may be
  rewritten freely.
- **No imports in package files.** A double extension is not a Lake module name. `ilk prove` therefore assembles one
  Lean file per proof, in this order: `import Ilk` (the `ilk/lean` library, still to be written), the package's
  `laws/_*.ilk.lean`, `laws/<col>.ilk.lean` (wrapped in `namespace <Pkg>.<Col>`), the loader's generated cell term
  (its words, plus each annotation as a Lean term bound to its address), `impl/<T>/_*.ilk.lean`, then the proof. For every
  law `L` in the law file it appends `example : Ilk.Holds cell (pre ∧ pre_<T>) L := L`. The AI cannot weaken the
  statement it proves, because the statement is taken from the law file and the AI's file can only fill it. Errors are
  mapped back to file:line. The subset gate runs on each part. (The exact `Ilk.*` names belong to the
  [a64 semantics task](../../.tasks/task-lawdd-a64-semantics.md).)
- **`ilk align`** checks placement only and never runs Lean:
  - `laws/X.ilk.lean` must name a column this package declares. Imported columns keep their laws with their owner.
  - `impl/T/X.ilk.lean` needs a cell `X.{s,S,c}` in the same folder and a law `laws/X.ilk.lean` in the column's
    owning package.
  - Annotations must parse, and their names must be unique per cell.
  - `.ilk.lean` files are never sources. They are not compiled, not followed by the include closure, and not part of
    the cell hash or the unit hash.

## 4. Decided paths for the first cell

| what | path |
|---|---|
| `mayaz:bias` formal law (agents, ratified by procedure) | `proto/mayaz.ilk/laws/bias.ilk.lean`, artifacts in `proto/mayaz.ilk/laws/bias.ratify/` |
| `mayaz:bias/aarch64` proof (AI; footprint L1 and functional L4 in one file) | `proto/mayaz.ilk/impl/aarch64/bias.ilk.lean` |
| its annotations | inside `proto/mayaz.ilk/impl/aarch64/bias.s` |
| ILK Lean library, subset charter | `ilk/lean/` (`Ilk/…`, `SUBSET.md`, `ADMISSIONS.md`), as the lawdd tasks say |

These paths do not wait for the migration. Step 0 of §6 lets them coexist with `spec.ilk`.

## 5. Cell annotations

An annotation is either a run of consecutive `//@` lines or one `/*@ … @*/` block, and it stands on lines of its own.
`/*@ @*/` works in every GAS target and in C. `//@` works where `//` is a comment: C, and GAS on AArch64. Grammar:

```
block  := item+
item   := "inv" NAME ":" TERM            -- a cut point with its invariant
        | "region" NAME ":" TERM ".." TERM ACCESS   -- names memory the cell uses, [lo, hi)
ACCESS := "r" | "w" | "rw"
```

A line that does not start with a keyword continues the previous item. `NAME` is a Lean identifier. `TERM` is a Lean
term in the subset, elaborated in this scope:

- the machine state at the bound address: `x0`–`x30`, `w0`–`w30`, `sp`, `v0`–`v31`, `mem`;
- `pre.*`, the state at the cell's entry;
- the signature's names (`L`, `Lq`, `bg`, …), which stand for the argument values at entry, assigned to registers by the
  ABI that `ilk.h` already generates;
- regions declared earlier in the cell;
- the vocabulary of `ilk/lean`.

**There are only these two keywords.** A cut point is exactly an `inv` site. The cell's entry and exit are implicit
cuts, carrying `pre` and the law. There is no `law`, `pre`, `assume` or `axiom`: annotations can't state laws or
facts. Each annotation is an obligation:

- An `inv` must hold on every path into its address, and the proof may assume it only there.
- A `region` must fit inside the law's footprint.

A wrong annotation therefore makes `ilk prove` fail. It can never make a false law pass. Every loop must contain an
`inv` (prove rejects a CFG cycle without a cut point). New keywords enter only through the
[admission SOP](../../.tasks/task-lawdd-subset-sop.md).

**Binding to addresses** uses the DWARF line table, not labels:

- `ilk prove` reassembles the cell with the checked build's flags plus `-g` and asserts that its `.text` words equal the
  checked object's.
- An annotation that ends at line *n* of file *F* binds to the lowest address of the first line after *n* in *F* that
  has a line-table row inside the cell's `CELL…ENDCELL` symbol range.
- Labels are rejected as the anchor: GAS numeric labels (`1:`, `5:`) never reach the object, and named ones would add
  symbols and constrain style.
- For C at `-O2`, a line can map to several ranges. A binding that is not exactly one address is an error. Settling C
  binding waits for the first C cell to be proven.

**Hash.** Annotations are stripped (whole `//@` lines and `/*@…@*/` spans) before a file enters the cell hash. All
other comments still count, as today. So iterating on invariants never stales `check` evidence or `build` bindings. The
annotations do enter the proof identity. `bias.s`, at footprint level (the functional proof strengthens these
invariants in place):

```asm
        sub     sp, sp, x6
        //@ region pad: sp .. sp + 8 * Lq rw
        mov     x7, sp
        ...
        mov     x9, #0
        //@ inv copy: sp + x6 = pre.sp ∧ x7 = sp ∧ x8 = sp + 4 * Lq ∧ x9 < Lq
1:      cmp     x9, x4
        ...
        mov     x9, #0
        //@ inv row: sp + x6 = pre.sp ∧ x7 = sp ∧ x8 = sp + 4 * Lq ∧ x9 < Lq ∧ x11 = 4 * ld
4:      ldr     w10, [x8, x9, lsl #2]
        ...
        mov     x17, #0
        //@ inv col: row ∧ x17 < Lq ∧ x17 % 4 = 0 ∧ x15 = x7 + 4 * x17 ∧ x16 = x8 + 4 * x17
        //@   ∧ x13 = bg + x9 * 4 * ld + 4 * x17 ∧ x14 = bl + x9 * 4 * ld + 4 * x17
5:      ld1     {v4.4s}, [x16], #16
```

For the law task: writing these showed that both loops are do-while loops. With `Lq = 0` (a multiple of 4, which
`\cap` allows), the cell stores 8 bytes at the caller's `[sp]` and 16 bytes into `bg`/`bl` row 0. So `Lq ≥ 4` (with
`L ≤ Lq`) is an implicit precondition. Also, `\cap`'s `pre (t8103)` names the retired tier: the cell now lives in
`aarch64`.

## 6. Identity, ledger, migration

- **Cell hash:** its shape is unchanged. It covers the checker identity, the build identity, the parsed `law`/`ev`/`cap`
  text and the signature, plus the closure of the cell's files (minus annotations). Because fences hold the text byte
  for byte, the converted packages keep **identical cell hashes**, and `check` evidence survives the migration.
- **Unit hash** (driver evidence): `unit 3` covers `package.ilk.toml`, `law.ilk.md`, `ev.ilk.md` and `cap.ilk.md`. It
  no longer covers intent, budgets, laws or proofs. This is a deliberate one-time re-key: re-run the drivers' golden
  evidence after conversion.
- **Proof identity:** the sha256 of
  - the cell's extracted `.text` words, plus its annotations with their bound addresses;
  - the law file and `laws/_*`;
  - the proof file and `impl/T/_*.ilk.lean`;
  - `ilk/lean` (semantics, decoder, loader), `SUBSET.md` and `ADMISSIONS.md`;
  - the Lean toolchain.

  The key is `<pkg>:<col>/<tier>@words-<16 hex of the words>`. Here `@` names what the evidence is about: a platform
  for `check`, a byte image for a proof. A record from tosh therefore serves gold whenever the words match, and ELF and
  Mach-O images get separate records if they differ. A consumer's build of an imported cell reuses the owner's record
  when the words are the same.
- **Migration** ([task-ilk-multifile-migration](../../.tasks/task-ilk-multifile-migration.md)):
  0. *Now, a few lines, lands with the Lean toolchain task:* the `spec.ilk` reader skips `laws/` and `*.ilk.lean` in
     `impl/` (today `bias.ilk.lean` would fail as a file naming no column). Lawdd is unblocked from here on.
  1. The reader dispatches per package. `package.ilk.toml` means the new layout. Having both it and `spec.ilk` is an
     `align` error. `[uses]` resolves the sibling folder whatever its layout, so packages convert one at a time.
  2. `ilk convert PKG` writes the new files. It parses both layouts, asserts equal models (columns, text, uses,
     tightenings) and equal cell hashes for every column and tier, then `git rm`s `spec.ilk`. Order: `common`, `mayaz`,
     `dllm`, `hatom`, `hlike`, `m04core`, `m05core`. It does **not** edit the cells' "contract is in ../../spec.ilk"
     comments, because that would re-key every cell. Those wait for a separate sweep paired with a fresh `check`.
  3. Remove the `spec.ilk` reader and `MARK`. Update the `ilk.py` docstring and AGENTS.md's package conventions.

## Decisions (2026-12-09, orchestrator, under AGENTS.md "Convention, made explicit; decide it yourself")

These were the open questions; they are routine conventions, so they are decided here rather than escalated.

1. Text kinds are **per package** (`ev.ilk.md` with `## col` sections). That means the fewest files, every column of a
   kind in one diff, and a fixed rule with no option.
2. The NumPy tier is renamed **`ref`** (`ref.ilk.md`), so "law" means only the formal `laws/*.ilk.lean`. The migration
   applies the rename.
3. Proofs stay **additional** evidence for `build` until the [first retro](../../.tasks/task-lawdd-retro.md) has data to
   decide otherwise.
4. Laws are no longer human-owned. Agents write them and the [ratification procedure](../../ilk/lean/RATIFY.md) makes them
   trusted (user, 2026-12-09). The status line carries the procedure version and an evidence hash; there is no commit
   hook. §2–§4 now say so directly.
