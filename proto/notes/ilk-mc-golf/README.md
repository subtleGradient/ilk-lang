# The listing-syntax lab

Which spelling of machine-code listings lets the cheapest models succeed with the fewest tokens? This lab renders the
same words in competing syntaxes, gives cheap agents small self-contained tasks, and grades what their code *does*.
Task: [task-ilk-mc-golf-lab](../../../.tasks/task-ilk-mc-golf-lab.md), for
[task-ilk-mc-golf](../../../.tasks/task-ilk-mc-golf.md). New programs only: every starting listing was written in this
repository.

## Launch a wave

```sh
cd proto/notes/ilk-mc-golf
./mcgolf setup                                        # once per host, 10 s: venv in ~/.cache/ilk-mc-golf/venv
./mcgolf selftest                                     # 7 s; add --packets (30 s) after changing the lab

W=~/ilk-golf/w1                                       # OUTSIDE the repository, so no AGENTS.md leaks into an agent
./mcgolf wave $W --variants h0,h1,h2,h3,h4 --tasks add1,max,sumto,twowrites --trials 3 --models haiku --prompt
```

`wave` prints one line per packet: its path, or with `--prompt` the whole prompt to paste into a subagent. Defaults
are all variants, all tasks, one trial. `--models a,b` makes a separate set of packets for each model, and the name
becomes the table's row. Packets are never overwritten; use a new root for each wave. Then:

```sh
./mcgolf usage PACKET TOKENS [SECONDS]                # optional, per agent: the harness's own token count
./mcgolf score $W                                     # regrades everything, writes $W/results.jsonl
./mcgolf table $W                                     # variant x model; --by-task splits it; takes several roots
```

Keep a wave's `results.jsonl` by copying it to `results/<date>-<name>.jsonl` here; `table` reads those files too.

Suggested first wave: 5 variants x `add1,max,zero16,sumto,strlen,greet,twowrites,insert` x 3 trials = 120 packets per model.

## A packet

`TASK.md` (the task, three steps, the syntax card), `listing.*` and `./check`. The checker is one opaque file,
`.mc/check.pyz`, so a packet shows an agent nothing else. `./check` runs locally in 0.12-0.25 s on gold, so no ssh is
needed. It prints parse errors as `listing.s:3: ...` with the line and the forms that would fit, then test results.
It rewrites the listing (canonical form, regenerated blocks) only when everything passes, so an agent's editor never
finds the file changed under it. A packet needs the host's venv; to run agents on another host, run `setup` and `wave` there.

## Variants

Each is exactly 1:1 with the words. `selftest` proves it on the corpus and samples it on 22,500 random words per variant.
All share the repository's table, [ilk/mc/a64.toml](../../../ilk/mc/a64.toml), through `mclist.py`, plus 11 rows
that only the lab's tasks need (`table.py`, `EXTRA`: `svc`, `csel`, `cbnz`, and immediate `sub`/`ldr`/`str`/`ldp`/`stp`...).

| | idea | `a = b + 7` | reader |
|---|---|---|---|
| h0 | today's syntax: one-letter registers, encoding names, raw fields | `add.i a b 7` | strict |
| h1 | h0 with Arm register names | `add.i x0 x1 7` | strict |
| h2 | standard Arm assembly with aliases | `add x0, x1, #7` | lenient, also reads h4 and h1 |
| h3 | golf: one token per concept; the op's case gives the type, numbers glued to the register | `add a b7` | strict |
| h4 | h1 with named or derived fields | `add.i x0 x1 7` | lenient, also reads h2 and h1 |

Tokens on the corpus (the eight cells and the two hello listings: 698 words, 2642 concepts; `./mcgolf tok`,
2026-12-10). A concept is an op with its shape, a field, a label, or a data word, counted the same way for every variant:

| variant | card tokens (o200k) | o200k: tokens, per concept | cl100k: tokens, per concept | qwen3: tokens, per concept | dsv3: tokens, per concept |
|---|--:|--:|--:|--:|--:|
| h0 | 789 | 6243, 2.36 | 6292, 2.38 | 6907, 2.61 | 6374, 2.41 |
| h1 | 810 | 7764, 2.94 | 7912, 2.99 | 8935, 3.38 | 7994, 3.03 |
| h2 | 712 | 10113, 3.83 | 10176, 3.85 | 11086, 4.20 | 10236, 3.87 |
| h3 | 680 | 3748, 1.42 | 3744, 1.42 | 4171, 1.58 | 3843, 1.45 |
| h4 | 726 | 7721, 2.92 | 7807, 2.95 | 8714, 3.30 | 7907, 2.99 |

## Tasks

`tasks/*.toml`: text, a start and a reference (H2 text, re-rendered for each variant) and a grade spec for `graders.py`.

- **Mutations:** `greet`, `exitcode`, `retval`, `window` (64 to 100 in bias), `insert`, `delete`, `twowrites`.
- **Authoring from a bare `ret`:** `add1`, `sum3`, `max`, `zero16`, `memcpy16`, `sumto`, `sumwords`, `strlen`.

The grader runs the words in Unicorn on up to 24 inputs. It puts garbage in unset registers and guard bytes around
every buffer, and checks the preserved registers and a step limit. Programs get emulated `write` and `exit` only. A
pass is `sampled`, no more.

## Reading the table honestly

- *tokens/concept* and the *diff* columns cover solved packets only, so compare variants that solved the same tasks
  (`--by-task`). The 95% column is a Wilson interval: three trials say very little on their own.
- h2 and h4 differ from h0, h1 and h3 in two ways, spelling and leniency. If one of them wins, a lenient h3 or a strict h2
  is the next hypothesis to add.
- `first try` counts packets whose first `./check` passed.
- `check` logs live in the packet and an agent could edit them. Success does not depend on them: `score` regrades the
  listing with the lab's own code and spec.

## Adding a variant or task

A variant is `variants/<name>.py` (templates per table row; `h1.py` is the smallest example), a card of at most 40
lines in `cards/<name>.md`, and its name in `VARIANT_NAMES` in `engine.py`. A task is one TOML file, plus a case
function in `graders.py` when it needs a new behaviour. `selftest` checks both, including every example line on a card.

## Results

### Wave 1 (2026-12-10): Haiku 5.5, 5 variants x 8 tasks x 3 trials

Raw scores: [results/2026-12-10-w1-haiku.jsonl](results/2026-12-10-w1-haiku.jsonl). Made with `run_wave.py`.

- **Every variant solved 24/24**, so success rate says nothing here: the tasks are too easy for this model.
- **Cost separates them.** Mean output + reasoning tokens per solved task: h2 794, h4 958, h1 983, h3 1115, h0 1270.
  Extra tokens over h2, 95% bootstrap interval over trials within tasks: h4 +165 [95, 237], h1 +189 [118, 261],
  h3 +322 [248, 400], h0 +477 [377, 586].
- The gap is in **writing loops and new code** (sumto, strlen, zero16, max). On small edits (greet, insert) the variants
  are about level.
- h3 has the smallest files (1.90 tokens per concept) and costs 40% more to work in. File golf and agent effort pull in
  opposite directions: the thinking it takes costs more than the characters it saves.
- **Not settled:** h2 and h4 also have lenient readers, so spelling and leniency are confounded. One model family, three
  trials. `first try` undercounts: most agents run `./check` once before editing. Agent tokens exclude input (reading).
- One agent of 120 (h0.twowrites.1) dumped the `.mc/` checker folder; the tasks allow it, the checker should not be there.

### Wave 2 (2026-12-10): Haiku 4.5 (older, weaker), same packets

Raw scores: [results/2026-12-10-w2-haiku45.jsonl](results/2026-12-10-w2-haiku45.jsonl).

- 120/120 solved again. Mean agent tokens: h2 1566, h0 1878, h1 2217, h4 2286, h3 2469.
- Extra over h2, 95% bootstrap: h0 +309 [-29, 608], h1 +650 [278, 1014], h4 +719 [196, 1224], h3 +908 [443, 1357].
- **Holds in both waves:** h2 is cheapest, and maximal golf (h3) costs clearly more (+40%, +58%).
- **Does not hold:** the order of the rest. h0 was worst in wave 1 and second here, not separable from h2. Don't rank
  h0, h1 and h4 on this evidence.
- h4 is as lenient as h2 and still cost more in both waves, which points to spelling rather than leniency. A strict h2
  is the direct test.
