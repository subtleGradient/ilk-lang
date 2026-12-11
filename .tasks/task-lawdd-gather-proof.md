---
id: task-lawdd-gather-proof
level: low
status: done
blocked_by: ["task-lawdd-gather-cell", "task-lawdd-gather-law", "task-ilk-mc-source-prove"]
---

# Prove `gather/aarch64` for every input, and record what it cost

Prove footprint, functional and return together, following [the `bias` proof](../proto/mayaz.ilk/impl/aarch64/bias.ilk.lean) and
[the model's README](../ilk/lean/IlkLean/A64/README.md). The cell has no `.s`, so its Lean words come from the listing
([task-ilk-mc-source-prove](task-ilk-mc-source-prove.md)).

The new part is the load from `x[r, cols t]`: its address depends on memory, so the invariant must say `x` and `cols` still hold
their entry values while `y` is being written.

**Measure honestly.** [Retro 1](../proto/notes/lawdd-retro-1.md) predicts 500 proof lines, 5 new library lemmas, no admissions and
45 minutes. Don't trim the proof to fit, and don't hide lemmas in the proof file: anything the next cell could use goes in
the library and counts as new. If a limit in the retro's last column is crossed, record it and stop to think before going on.

Done when `ilk prove` passes under the gate on tosh and cake, the axioms are `propext` and `Quot.sound`, the four mutants of the
cell task are rejected, and Evidence gives each number in the prediction table, with start and end times.

## Note from the law lane (2026-12-11)

Replace the placeholder `proto/dllm.ilk/impl/aarch64/gather.ilk.lean`; `ilk prove` fails on it by design. The cell's words are generated
and committed. The proof is the first test of the binding in `law_aarch64` and of `footprint`
([what the cross-check leaves out](task-lawdd-gather-law.md)), so if one of those conjuncts won't go through, suspect the law too.

## Evidence (2026-12-11)

**Started 01:35:35, first `lean-ok` 01:50:18, ended 02:04 (EST).** Times are `date` on gold. No token count was recorded.

**Reached: `proved (draft law)`** for `dllm:gather/aarch64`: footprint, functional, return and stack together, for every input
that meets `pre`. Missing: `swept`, `golden`; the law is still `draft`, so the label can't be `proved`. No limit of the retro's
last column was crossed, and the law was not changed.

- `ilk prove proto/dllm.ilk --col gather --fresh`: `lean-ok`, `earns: proved (draft law)`, on cake (2.6 s) and on tosh (6.2 s),
  under the subset gate, with no finding. `ilk status`: `lean pass · earns proof-footprint, proof-functional`.
- `#print axioms law_aarch64_proof`: `propext`, `Quot.sound`.
- `ilk prove proto/mayaz.ilk --col bias --fresh` on cake on the final tree: `lean-ok` (12.5 s with cake at load 14; 10.3 s earlier). The library was only added to, so its record
  was void and is refreshed in the ledger. `ilk/lean/test/run.sh` on tosh: pass. `bias_mutants.py` on tosh: 8 of 8 rejected as before.
- [The proof](../proto/dllm.ilk/impl/aarch64/gather.ilk.lean), [the mutant test](../ilk/lean/test/gather_mutants.py).

### Prediction against actual

| | `bias` | predicted | actual | does not scale if |
|---|---:|---:|---:|---:|
| proof lines (`wc -l`, comments included) | 1,152 | 500 (400 to 650) | **688** | > 800 |
| proof lines per block | 89 (13 blocks) | 50 (10 blocks) | **69** (10 blocks) | > 80 |
| new library lemmas | 197 | 5 (0 to 10) | **9**, and 1 definition (87 lines) | > 20 |
| admissions (encodings, tactics) | 34, 9 | 0, 0 | **0, 0** | any |
| proof time | at least 96 min | 45 min | **15 min** to the first `lean-ok`, 1 of them waiting; 29 min to this text, 5 of them waiting | > 90 min |
| whole cell: listing, law, bounded run, proof | about 120 min | 75 min | **about 52 min** (16 + 7 + 29, from the three tasks) | > 120 min |
| check on an idle cake | 10 s | 5 s | **2.7 s** (load 2.5 on 10 cores; 2.6 s at load 9) | > 10 s |

The line count is over the predicted range and under the limit. Of the 688 lines, 98 are comment and 70 blank, which leaves 520;
31 theorems, 16 definitions. The ten blocks' rule lists, which the subset gives no way to name, are 80 of those lines, and each
block's statement repeats nine sizes. The proof was written once and not trimmed; the only later edit wrapped four lines
longer than 120 characters, which added four.

### Where the time went

| step | time |
|---|---|
| read the task, law, listing, README, the library files, `bias`'s proof, the rules and the retro | 01:35:35 to 01:37:36 |
| **waiting:** the placeholder on cake, to see the tool work | 01:37:40 to 01:38:06 |
| the rest of `bias`'s proof (its loops and loads); design the cuts, the invariants and the case split on R | to 01:45:06 |
| library additions, then the proof's first draft (682 lines) | to 01:48:40 |
| **waiting:** a run lost to `timeout`, which cake does not have | 01:48:40 to 01:48:48 |
| first run on cake: one error, an `omega` goal in `row_head`; `row_starts` added; second run passes | 01:48:51 to 01:50:18 |
| mutant test written and run, 4 of 4 as expected on the first run | to 01:53:23 |
| `bias` on cake, `gather` fresh on tosh, axioms, library tests | to 01:56:18 |
| README, follow-up tasks, this text; four long lines wrapped and every check run again on the final tree | to the end |

Waiting on remote runs, all told: about 5 minutes (each run 10 to 50 s), not counting `bias`'s mutants, which ran for
6 minutes on tosh beside the other work. Lean ran the proof twice before it passed.

### The mutants

`ilk-python ilk/lean/test/gather_mutants.py` on cake, 27 s: 4 of 4 rejected. The committed proof fails first at `insts_ok` on
each. A proof repaired for the mutant (what was repaired is in the script) fails exactly where the mutant's claim is false:

| mutant (the cell task's) | `\ev` | bounded | repaired proof fails in |
|---|---|---|---|
| `pad-one-too-many` | caught | caught | `pad_step`, `pad_done`: no rule decides `b.gt`; `pad_done`'s claim is the false one |
| `no-empty-guard` | slips | caught | `entry_skip` only: with R = 0 it writes a row |
| `t-in-register-t` | slips | caught | `keeps_x` only: every block goes through with x19; the return clause does not |
| `cols-low-12-bits` | slips | slips | `copy_step` only: the second load's address is not the one `pre` bounds |

So the proof alone catches `cols-low-12-bits`, as the cell task predicted. For `pad-one-too-many` the rejection is weaker than
it looks: the proof stops because it has no lemma for `b.gt`, before it reaches the store that is wrong.

### What the library gave, and what it lacked

**Used as it stood:** `Runs`, `Reaches` and their three composition lemmas, `returns_of_run`, `fetch_none_of_far`, `log_events`,
`respectsStack_of_fixed` (Run); all ten `exec_*` lemmas and the rule sets (Sym); `cmp_ge`, `cmp_lt`, `toInt_of_lt`, `toInt_cases`
(Bits); `run_mem`, `returnsAapcs64_of_run`, `keepsX`, `keepsV`, `byteAt_eq` (Frame); `read32_write32_at`, `read32_write32_off`,
`wordAt_eq` (Mem); `getW_eq`, `setWidth_32_64_32`, `eq_ofNat_of_toNat` (Vec). The README's recipe and `bias`'s blocks were enough
to write every block without running Lean; the documentation never left me stuck.

**Lacked, now added** (9 theorems and 1 definition):

- [Rows.lean](../ilk/lean/IlkLean/A64/Rows.lean), new: `row_fits`, `row_starts`, `cell_before`, `before_succ`, `before_next_row`.
  Three of them restate lemmas that are in `bias`'s proof file (`row_bound`, `cell_far`, the step inside `rowM_next`).
- Frame: `Access.inside`, `touches_inside`, `inside_above`. `bias` has the second half as `region_above`, in its proof file.
- Mem: `read32_write32_apart`, the new part the task named: inputs keep their values while the output is written.
- Bits: `toNat_toInt_of_nonneg32`: the law's signed index is the zero-extended one the cell uses.

The retro assumed the reusable parts of `bias`'s proof had moved to the library. They had not, which is about half of the nine.
`bias` still has its own copies ([follow-up](task-lawdd-bias-use-library.md)).

**Friction, written into [the README](../ilk/lean/IlkLean/A64/README.md)** (five bullets under "Proving a law about a cell"):
a failed run prints an "unused simp argument" warning of about a dozen lines for every rule a block did not need (the first
120 lines of the first run were one block's), so the one error has to be searched for
([follow-up](task-lawdd-prove-quiet-warnings.md)); a passing record is reused on the second host unless `--fresh` is given;
cake has no `timeout`.

### What the proof found

- **No bug in the cell.** The bounded run had passed.
- **No fault in the law.** Every conjunct of `law_aarch64` went through as stated, `footprint` and the binding included, which
  nothing had tested before. All seven conjuncts of `pre` are used. Of the binding's hypotheses, `stackRoom limit sp 0` and the
  three `untagged` are not: a cell with no frame needs only `outsideStack` for the stack clause, and the model has no tags.
- **The row compare is signed.** For R ≥ 2^63 the cell returns at once and writes nothing. The law holds there only because
  `pre`'s no-wrap conjuncts then force `ldy = 0` (and `ldx = 0`, `n = 0`), so it asks nothing of `y`. Nobody had written that down.
- **The one failed goal was real arithmetic, not a slip:** with `ldy = 0` a row pointer `y + 4·(ldy·r)` stays `y`, and
  `row_fits` alone does not tell `omega` so.

### Would a third exact cell be cheaper still?

A little, not much. For a cell of the same kind (scalar loops over row-major buffers that are apart), nothing new should be
needed from the library, and what is left is what this proof spent its lines on: the invariants, and about 60 lines of
statement and rule list per block that the subset cannot abbreviate. `dllm:mask` would add the lane lemmas, which exist.
The basis is thin: one small cell with textbook loops, which Lean accepted on the second run. This says nothing about a cell
that rounds; that question is the model's, as the retro says.
