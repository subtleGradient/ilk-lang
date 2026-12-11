---
id: task-lawdd-bias-crosscheck
level: low
status: in-progress
blocked_by: ["task-lawdd-aapcs64-checklist"]
---

# Earn `cross-checked` for `bias`'s law

The first rung above `draft`, and the first real use of `ilk ratify` on a real law. It needs only gates G1 and G3 of
[the ratification procedure](../ilk/lean/RATIFY.md): `anchors.toml`, `scope.toml`, `xcheck.py` and `reach.toml` in
`proto/mayaz.ilk/laws/bias.ratify/`, and a `--@` anchor line on each clause of
[the law](../proto/mayaz.ilk/laws/bias.ilk.lean). It needs no other model family.

Apply what is already known: the [procedure's dry run](task-lawdd-ratify-sop.md) (which preconditions belong in
`pre_aarch64`), and the [red team's](task-lawdd-ratify-redteam.md) finding that the golden items do not pin the padding
clauses, so those rest on NumPy alone. The law is agent-written and the user has never stated intent for it; say so in
the anchors rather than inventing a quote.

Done when `ilk ratify proto/mayaz.ilk --col bias` on tosh reports the law as `cross-checked` with the remaining gates listed,
a deliberate wrong constant in the law is refused, the reach run's real cost is recorded, and anything awkward about
using the procedure is written down for its next version.

## Evidence (2026-12-10)

**Reached, then lost to a merge.** At commit 5c3de19 `ilk ratify proto/mayaz.ilk --col bias` on tosh reported the law
`cross-checked` (G1 and G3 pass; G2, G4–G7 missing). That tree did not have `law_aarch64`. Master gained it while this
ran, and on the merged tree the law is **`draft`**: G1 refuses, with one finding, "no ABI checklist lists tier aarch64".
Such a checklist needs a reviewer from another model family, so nobody here can supply it honestly. It is split out as
[task-lawdd-aapcs64-checklist](task-lawdd-aapcs64-checklist.md), which is why this task stays open. G3 called on its own
on the merged tree still passes, but that is not a gate verdict, because G3 does not count before G1.

Output at 5c3de19 (41 "artifacts are not here yet" notes and the missing-artifact lines left out):

```
G1: pass
G3: pass
      mayaz:decide/c99@linux-x86_64: at its current hash
      xcheck: 34904 cases equal to rank 2 on 1 scope file(s)
      reach mutates only what reach.toml [[source]] chose: m:ref:hooks.py mask_bias; m:ref:../ref/spec.py masks with WIN
      reach: 38 rank-2 mutants, 29 killed by the golden check, 9 survived, 0 broke the check; 170s, 4 at a time
G4, G5, G2, G6, G7: missing · procedure: not-run (the tool implements v1 in full, not v2)
ratify: mayaz:bias highest label earned: cross-checked (missing G2, G4, G5, G6, G7) · missing: ratified
```

**Wrong constant refused.** The same run with `win := 63`: `G3: fail`, "literal 63: no scope set holds 62..64" and
"xcheck.py: Lean reference and rank 2 disagree" (1,504 differences), label `draft`. `xcheck.py` alone also exits 1 for
`win := 65`, padding segment 0, `−∞` replaced by the largest negative finite value, and the row stride `Lq` for `ld` in
`functional`. It accepts padding segment −2 and padding position 7, which change no mask (G5 will need proofs).

**What G3 compares.** 34,904 cases, 852,510 mask cells, three ways, bit for bit: the Lean `maskBias`, NumPy
`mask_bias`, and **upstream's own mask**. [mask.onnx](../proto/golden/mask.onnx) is 5 KB of nodes cut unchanged out of
`mayaz_fp32.onnx` by [mask_onnx.py](../proto/ref/mask_onnx.py), whose `--check` extracts again and compares bytes.
`functional` is also decided on 326 memory images with `ld ≠ Lq`: true of rank 2's output, false with one word changed.

**Padding is an upstream fact.** The red team measured that the golden items do not see it, and this run confirms that.
But the graph has the self-edge, and upstream's `render.collate` pads with position 0 and segment −1. The note in the
[red team's evidence](task-lawdd-ratify-redteam.md) is corrected. By the letter of G3(c), `padSeg`, `sees` and `near` are
still reference-only, so they cite the `assume` anchor `golden-blind`, which says this.

**Cost on tosh** (load 9 to 21). `xcheck.py` 32 s, after trimming the scope from 85 s. Reach: 67 to 170 s for 38 mutants,
about 3 core-minutes. Reach over all of `ref/spec.py`: 149 mutants, 438 s, 38 survivors, 31 of them in code no clause
of this law states. A whole `ilk ratify` run: about 3.5 minutes.

**The law changed shape** (8e14863, its own commit). G1 allows a `tier` anchor only in `pre_<T>` and `law_<T>`, and these
limits have no other reason than the aarch64 cell: `Lq % 4 = 0`, `4 ≤ Lq`, `sp % 16 = 0`, `8·Lq ≤ sp`, and the scratch
being disjoint from the four buffers. They moved from `pre` to `pre_aarch64`; `footprint` takes the scratch size as an
argument. For aarch64 the meaning is the same: Lean proved old `pre` ↔ `pre ∧ pre_aarch64`, and the footprints equal by
`rfl`, with no axioms. For the other tiers `pre` is weaker, so the law is **stronger**: any `Lq` is allowed, as those cells'
code is. `Lq % 4 = 0` goes beyond the dry run's list: `\cap` itself tags it `(t8103)`, aarch64's old name.
The proof followed in 4b975b9; on cake it is `footprint-proved` again, with 3/3 cell mutants rejected.

**Tool bugs fixed** (none loosens a gate's check; all have tests except `{python}` and mutating `hooks.py`, which only
the bias run exercises). Reach skipped NumPy's `&` and `|`, so it never made
the mutants the red team had found by hand. It dropped the constants a chosen function reads (`WIN = 64`), never mutated
`hooks.py`, where `mask_bias` lives, and gave two mutants one id. G1 refused `@intent`'s second quote because it wraps over
lines. A record made where an anchor was unreadable looked stale on a host that can read it. Commands can say `{python}`.
Tests: 107 OK on tosh on the merged tree (2 skipped).

**No intent.** The user never stated one for this column. [anchors.toml](../proto/mayaz.ilk/laws/bias.ratify/anchors.toml)
says so at the top, no clause cites a rank-3 quote, and `functional`, `footprint`, `returns` and `law_aarch64` cite `no-intent`.

### Friction, for the procedure's next version

1. **A tier statement takes away the neutral law's rung.** The ladder says `cross-checked` needs "no agent", but with a
   `law_<T>` present G1 needs a checklist reviewed by another family. Give `law_<T>` a label of its own, or ask for the
   checklist only for the clauses that cite it.
2. **G3(b) and G3(c) do not know each other.** (b) says to compare with rank 1 directly where it exposes the quantity, but
   the tool never asks whether that was done. (c) then calls a clause reference-only although (b) settled it.
3. **G5 never mutates `sees` and `near`.** The tool mutates only definitions that are not `Prop`, and the mask rules are
   `Prop`s. It makes 27 mutants of constants and wrappers, enough to pass `mutants_min`, and none of the rule itself.
4. **`m:spec` lifts drafted prose to rank 2.** It is the whole column block, `\in` and `\cap` included, which RATIFY.md
   ranks 4. Here clauses cite `m:drafted` for `\cap`, but nothing enforces it.
5. **G2 cannot pass as written.** The brief hides A's helper names, and the tool refuses B unless it defines the same names.
6. **The literal margin is loose.** Any set holding c±1 satisfies it, whatever argument the set is for. Register numbers
   and bit widths need exemptions, which are per literal and so cover every use of that number.
7. **Size separation is checked on the sets, not on use.** The reference has no `ld`. Deciding `functional` was my addition.
8. **Reach is coarse.** A whole source file yields survivors no clause can name, so the drafter must narrow it. A mutant
   that changes nothing counts as a survivor. One survivor marks a whole clause, pinned parts too (`sees`).
9. **Hosts differ.** `brief.md` lists only anchors readable on the host that wrote it, so its hash, which agent files must
   carry, depends on the host. Lane copies on tosh have no `.git`, so a rank-3 `said` quote would be refused there.
10. **Tier numbers have no shared home.** A helper definition may not cite a tier anchor, so `8 * Lq` is written out in
    `pre_aarch64` and `law_aarch64`. RATIFY.md also does not say which file `pre_<T>` goes in. I used `bias.ilk.lean`,
    because it names no machine model.
11. **Standards without a checklist** can only be assumed: AAPCS64, C's alignment rule and IEEE 754 here.
12. **G5 will be slow:** each mutant of the law runs `xcheck.py`, so 27 × 32 s here, more once item 3 is fixed.
13. **Small things.** One `--@` line per conjunct doubles the length of `pre`; a range (`pre.4-7`) would do. The 41 "not here
    yet" notes bury the verdicts. The evidence does not record the onnxruntime, NumPy or tool versions it ran with.
