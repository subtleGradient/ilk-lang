# The listing-syntax lab

Which spelling of machine-code listings lets the cheapest models succeed with the fewest tokens? This lab renders the
same words in competing syntaxes, gives cheap agents small self-contained tasks, and grades what their code *does*.
Task: [task-ilk-mc-golf-lab](../../../.tasks/task-ilk-mc-golf-lab.md), for
[task-ilk-mc-golf](../../../.tasks/task-ilk-mc-golf.md). New programs only: every starting listing was written in this
repository.

**Adopted on 2026-12-11:** the repository's listings are now standard Arm, close to h2
([design](../ilk-mc-listing-design.md), §4 and §13). h0 is the syntax they had before. [realtool.py](realtool.py) does `add1`, `max` and `strlen` with the real
tool and table.

## Launch a wave

```sh
cd proto/notes/ilk-mc-golf
./mcgolf setup                                        # once per host, 10 s: venv in ~/.cache/ilk-mc-golf/venv
./mcgolf selftest                                     # 15 s; add --packets (1 min) after changing the lab

W=~/ilk-golf/w3                                       # OUTSIDE the repository, so no AGENTS.md leaks into an agent
./mcgolf wave $W --variants h2,h2s,h3,h3l,h5 --tasks memcmp,reverse,utoa,sort,axpy,debug --trials 3 --models haiku
python3 run_wave.py $W PROVIDER/MODEL -j 5 --timeout 600     # one headless opencode per packet; records token use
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

### Free or third-party models: `--isolated`

A plain `opencode run` sends about 25k tokens of system prompt, with the user's global instructions and skill list. A
provider that may see only the packet gets this instead:

```sh
python3 prove_isolation.py                            # 6 s, localhost only: checks everything below on this host
GOLF_KEY=... python3 run_wave.py $W MODEL_ID --isolated --base-url https://HOST/v1 --key-env GOLF_KEY -j 3 --timeout 600
```

It needs the provider's OpenAI-compatible base URL, its model ID, and an API key in an environment variable of your
choice. No opencode login is read or copied. How it works ([isolate.py](isolate.py)):

- **Sandbox.** Bubblewrap with no network, host name `sandbox`, user `agent`, an empty home, none of the host's
  environment, `/usr` read-only, and one packet staged at `/work/wave/task`.
- **Agent.** A one-line system prompt and four tools (read, edit, write, shell). No skills, AGENTS.md, MCP or title request.
- **Relay.** The only way out. It runs outside the sandbox, forwards to that one provider, drops opencode's own headers
  (they carry project and session IDs), and adds the key, which the sandbox never holds. It keeps every request in
  `WAVE/requests/` and refuses any that contains this user's or host's name, e-mail or home path. Such a packet is
  reported as `LEAK` and gets no score. The match is on whole words, so a host named after an ordinary word can refuse a
  harmless request; the log's `refused` field says which word it was. Add words with `GOLF_LEAK_WORDS=a,b`.

The first request is about 1,300 tokens; [results/isolated-first-request.json](results/isolated-first-request.json) is one
as the mock provider received it. What a provider can still learn: today's date, the prompt and TASK.md, whatever the agent
prints, and, if a nosy agent looks, the kernel and CPU model, RAM size, disk layout and the software in `/usr`.
An isolated agent has a much smaller prompt than a plain one, so compare token counts only within one mode.

## A packet

`TASK.md` (the task, three steps, the syntax card, and card lines only that task needs), `listing.*` and `./check`.
The checker and each packet's state (start, grade spec, check log) live in `WAVE/.state/`, packed so that `cat` shows
noise; `./check` only holds an ID. Move or delete a wave as a whole. Packets of waves 1 and 2, which kept these in
`.mc/`, still score.

`./check` runs locally in 0.12-0.25 s on gold, so no ssh is needed. It prints parse errors as `listing.s:3: ...` with the
line and the forms that would fit, then test results. It rewrites the listing (canonical form, regenerated blocks) only when
everything passes, so an agent's editor never finds the file changed under it. h5 is the exception: it rewrites
whenever the file parses, and prints each new line with its number beside what was typed:

```
listing.txt is now in short form. New lines (edit these, not what you typed):
  2: mov b0              (you wrote: mov x1, #0)
  3: G:                  (you wrote: loop:)
```

A packet needs the host's venv; to run agents on another host, run `setup` and `wave` there.

## Variants

Each is exactly 1:1 with the words. `selftest` proves it on the corpus and samples it on 23,100 random words per variant.
All share one table, frozen on 2026-12-11 as [table-2026-12-11.toml](table-2026-12-11.toml) so that these variants stay what the waves ran on,
plus 13 rows that only the lab's tasks need (`table.py`, `EXTRA`: `svc`, `csel`, `cbnz`, and `udiv`, `msub`, and immediate `sub`/`ldr`/`str`/`ldp`/`stp`...).

| | idea | `a = b + 7` | reader |
|---|---|---|---|
| h0 | the listings' syntax until 2026-12-11: one-letter registers, encoding names, raw fields | `add.i a b 7` | strict |
| h1 | h0 with Arm register names | `add.i x0 x1 7` | strict |
| h2 | standard Arm assembly with aliases | `add x0, x1, #7` | lenient, also reads h4 and h1 |
| h2s | h2's text exactly | `add x0, x1, #7` | strict |
| h3 | golf: one token per concept; the op's case gives the type, numbers glued to the register | `add a b7` | strict |
| h3l | h3's text exactly | `add a b7` | lenient: spacing, commas, `#`, any label names; case still counts |
| h4 | h1 with named or derived fields | `add.i x0 x1 7` | lenient, also reads h2 and h1 |
| h5 | type Arm, keep golf: the file is h3 text, `./check` rewrites Arm lines into it and shows them | `add a b7` | lenient, reads h3l and h2 |

**`arm` is the real tool**, not a variant of this engine ([real.py](real.py)): `./check` runs `ilk fmt` itself with the repository's current table, then the
grader. The card is [AUTHORING.md](../../../ilk/mc/AUTHORING.md), and the listing starts as `<ilk-mc ...>` and instructions. `ilk fmt` rewrites the file whenever it reads, so
unlike the others an agent sees it change. The header's script addresses are neutral in a packet, so that it doesn't name the repository. The four tasks with generator
blocks are not available, because `ilk fmt` runs no generators. Ask for it with `--variants arm`; the default is the eight above.

h2 against h2s, and h3 against h3l, differ only in the reader. `selftest` also checks that h5 reads h2
text as the same words.

Tokens on the corpus (the eight cells and the two hello listings: 698 words, 2642 concepts; `./mcgolf tok`,
2026-12-10; h2s has h2's text, h3l and h5 have h3's). A concept is an op with its shape, a field, a label, or a data word, counted the same way for every variant:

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
- **Harder, for wave 3** (10 to 20 instructions): `memcmp`, `reverse` (bytes, in place), `utoa` (unsigned decimal), `sort`
  (nested loops), `axpy` (NEON), and `debug` (a binary search with one planted bug, and only the contract).

The grader runs the words in Unicorn on up to 24 inputs. It puts garbage in unset registers and guard bytes around
every buffer, and checks the preserved registers and a step limit. Programs get emulated `write` and `exit` only. A
pass is `sampled`, no more.

## Reading the table honestly

- *tokens/concept* and the *diff* columns cover solved packets only, so compare variants that solved the same tasks
  (`--by-task`). The 95% column is a Wilson interval: three trials say very little on their own.
- h4 differs from h1 in two ways, named fields and leniency. h2/h2s and h3/h3l separate the two for the Arm and golfed spellings.
- `first try` counts packets whose first `./check` *of an edited listing* passed. `checks` leaves out looks at the untouched
  start too; the results file counts those as `looks`.
- An agent could edit its check log. Success does not depend on them: `score` regrades the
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
  trials. Agent tokens exclude input (reading).
- One agent of 120 (h0.twowrites.1) dumped the `.mc/` checker folder; it has since
  moved out of the packet.
- **Rescored** with the corrected `first try`: h2 and h4 24/24, h1 and h3 21/24, h0 15/24.

### Wave 2 (2026-12-10): Haiku 4.5 (older, weaker), same packets

Raw scores: [results/2026-12-10-w2-haiku45.jsonl](results/2026-12-10-w2-haiku45.jsonl).

- 120/120 solved again. Mean agent tokens: h2 1566, h0 1878, h1 2217, h4 2286, h3 2469.
- Extra over h2, 95% bootstrap: h0 +309 [-29, 608], h1 +650 [278, 1014], h4 +719 [196, 1224], h3 +908 [443, 1357].
- **Holds in both waves:** h2 is cheapest, and maximal golf (h3) costs clearly more (+40%, +58%).
- **Does not hold:** the order of the rest. h0 was worst in wave 1 and second here, not separable from h2. Don't rank
  h0, h1 and h4 on this evidence.
- h4 is as lenient as h2 and still cost more in both waves, which points to spelling rather than leniency. A strict h2
  is the direct test.
- `first try`: h2 21/24, h4 20, h0 18, h1 17, h3 15.

### Wave 3 (2026-12-10): Haiku 4.5, 6 harder tasks, spelling vs leniency, and the hybrid

Raw scores: [results/2026-12-10-w3-haiku45.jsonl](results/2026-12-10-w3-haiku45.jsonl). 5 variants x 6 tasks x 3 trials.

- 89/90 solved (h5 lost one `utoa`), so success rate still does not separate variants. Cost does, by more than before.
- Mean agent tokens: h2 4650, h2s 5933, h3l 9705, h3 12096, h5 13155. Differences, 95% bootstrap:

| compare | what it isolates | extra tokens |
|---|---|--:|
| h3 - h2s | spelling, both strict | +6174 [3359, 9242] |
| h3l - h2 | spelling, both lenient | +5045 [1932, 8865] |
| h2s - h2 | strictness, Arm spelling | +1284 [43, 2518] |
| h3 - h3l | strictness, golf spelling | +2453 [-2197, 6847] |
| h5 - h2 | storing the file compact | +8458 [3376, 14303] |

- **Spelling is the main effect:** compact spelling costs about twice as much as Arm under either reader. Leniency helps
  Arm a little; for golf it is not established.
- **The hybrid (type Arm, store compact) failed:** it costs as much as plain golf. Reading the compact file back is
  enough to lose the benefit of typing Arm.
- The gap grows with difficulty: +40% to +58% on the easy waves, about +100% to +180% here.
- Limits: three trials, one model family (both Haikus), output + reasoning tokens only.

### Local wave (2026-12-11): small open models on cake, isolated, nothing off the LAN

Raw scores: [Qwen3.5-4B](results/2026-12-11-local-qwen35-4b.jsonl), [LFM3-1.7B](results/2026-12-11-local-lfm3-1.7b.jsonl),
[Qwen3.5-4B, stopped 600 s run, h0 only](results/2026-12-11-local-qwen35-4b-t600-partial.jsonl) (model label
`qwen3.5-4b-t600`, kept apart), [LFM2.5-1.2B pilot](results/2026-12-11-local-lfm25-1.2b-pilot.jsonl).

**Setup.** One server at a time on cake (M4 mini, 24 GB, shared with other lanes' checks), bound to 127.0.0.1:11500 and
reached from gold through `ssh -L`; agents ran on gold under `run_wave.py --isolated --base-url http://127.0.0.1:11500/v1`
with a dummy key. The relay already handled a plain-http localhost URL (the mock-provider proof uses one), so nothing in
the lab changed. No request was refused for a leak. Servers from nixpkgs, run in the foreground of a nohup shell and
stopped afterwards; `OLLAMA_NOPRUNE=1`, and nothing in either model store changed.

| model | family | served by | file (sha256) | quant |
|---|---|---|---|---|
| `qwen3.5:4b` (4.7B) | Qwen | ollama 0.40.21, 3 slots, ctx 32k | ollama blob `81fb60c7…0490`, 3,389,971,840 B | Q4_K_M |
| `LiquidAI/LFM3-1.7B-GGUF` rev `b3f2ae5d`, `LFM3-1.7B-Q4_K_M.gguf` | Liquid | llama.cpp (nixpkgs `llama-cpp` 1.1.1) `--jinja`, 3 slots, 16k each | `3793e1e6…93c4`, 1,099,627,808 B | Q4_K_M |
| `hf.co/LiquidAI/LFM2.5-1.2B-Instruct-GGUF:Q4_K_M` (pilot only) | Liquid | ollama | ollama blob `b1b3de11…f4b5`, 730,895,168 B | Q4_K_M |

`qwen3.5:9b` (blob `dec52a44…d37c`) solved the h2/add1 pilot but was not run in a wave, for time. Underdog-Saluki-27B
lives on an external volume, about 9 GB at IQ2, and was skipped: it would not fit comfortably beside the other lanes' work.
Nothing was downloaded.

**Pilot (h2, add1).** All three made valid OpenAI tool calls. LFM2.5-1.2B made exactly one call (almost always a
directory listing) and then claimed `ALL TESTS PASSED` in 9 of 9 packets: it cannot hold an agent loop, which is a
harness limit, not a syntax result. Only one model needed it, so the single-turn fallback (TASK.md + listing in, whole
listing out, `./check` fed back) was not built. LFM3-1.7B drove the loop properly (read, edit, `./check`, react to
errors) but solved 0 of 4 add1 packets in 600 s, so it got the easier mutation tasks instead.

**What ran, and what was cut.** Both waves used all 8 variants and 3 trials; tasks were cut, not trials.

- *Qwen3.5-4B:* add1, insert, max; timeout 1500 s. A first try at the full six tasks with a 600 s timeout was stopped after
  17 h0 packets: at about 8 tok/s per stream on the shared host, 14 of 17 timed out, so the wall clock was deciding the
  result. At 1500 s, 58 of 72 packets finished on their own. The other 14 timed out, and they are exactly the 14
  failures: agents still cycling through parse errors (h0 and h1 on max ran 16-19 checks, past the 15 they were told to
  stop at). So a failure here means "not solved in 25 minutes of flailing", not "gave up". zero16, sumto and strlen were cut.
- *LFM3-1.7B:* retval, exitcode; timeout 600 s, at about 10 tok/s per slot. 31 of 48 packets hit the timeout, so for
  this model success also measures speed.

Qwen3.5-4B, 9 packets per variant (3 tasks x 3 trials); 95% Wilson interval; *agent tokens* is output + reasoning,
averaged over **all** packets, failures included (they run to the limit), so it is not comparable with waves 1-2:

| variant | solved | 95% | first try | checks | parse errors | agent tokens |
|---|--:|--:|--:|--:|--:|--:|
| h2 | 9/9 | 70-100% | 8 | 1.1 | 0.0 | 661 |
| h2s | 9/9 | 70-100% | 6 | 1.6 | 0.2 | 684 |
| h4 | 9/9 | 70-100% | 1 | 3.7 | 1.6 | 2859 |
| h3l | 8/9 | 56-98% | 3 | 2.9 | 1.3 | 2785 |
| h5 | 7/9 | 45-94% | 5 | 7.1 | 3.1 | 4737 |
| h1 | 6/9 | 35-88% | 0 | 6.7 | 4.9 | 4271 |
| h0 | 5/9 | 27-81% | 3 | 11.6 | 9.9 | 5977 |
| h3 | 5/9 | 27-81% | 2 | 9.0 | 5.9 | 7748 |

By task: every miss is on add1 or max. h0 and h1 solved max 0/3 each (16 and 13 parse errors per packet on
average); h4, which is h1 with named fields and a lenient reader, solved it 3/3.

LFM3-1.7B, 6 packets per variant (2 tasks x 3 trials), counting the 5 untouched packets (no edit, no `./check`)
as failures, which `table` leaves out:

| variant | h0 | h1 | h2 | h2s | h3 | h3l | h4 | h5 |
|---|--:|--:|--:|--:|--:|--:|--:|--:|
| solved | 1/6 | 3/6 | 3/6 | 1/6 | 1/6 | 3/6 | 3/6 | 3/6 |

retval was 17 of 24 and exitcode 1 of 24 (h2). 95% intervals for 3/6 are 19-81%, so no LFM3 variant is separable from another.

- **Holds, Qwen3.5-4B:** Arm syntax is the one a weak model can use. h2 and h2s together solved 18/18, against 16/27 for the
  strict non-Arm spellings h0, h1 and h3 (Fisher exact, two-sided, p = 0.001), with far fewer checks and parse errors.
  The strict reader cost nothing in Arm: h2s matched h2.
- **Holds, Qwen3.5-4B:** leniency rescues the golfed and field spellings. h3l, h4 and h5 together solved 24/27 against 16/27 for strict
  h0, h1 and h3 (p = 0.03). The pairwise steps are each too small to settle alone: h3l 8/9 against h3 5/9 (p = 0.29), h4 9/9
  against h1 6/9 (p = 0.21).
- **What h3 failures look like** (from the h3.add1.2 log): register letters confused with Arm numbering (`add a0 a0 1`), invented forms
  (`.add`, `add a b c7`), and strict-reader stops on trailing blank lines or a missing final newline; then the agent
  wanders until it runs out of checks or time.
- **h5 did not beat h3l** (7/9, 8/9), despite reading Arm. In both failed logs the agent saw the golfed file and
  wrote hybrids that neither reader takes: Arm with golf registers (`mov x1, b`, `add x0, #9`), or golf with Arm habits
  (`add a a 1`, `ADD a b 1`).
- **Agrees with waves 1 and 2:** h2 is the cheapest, and strict h3 costs the most. With weak models, the cost becomes failure.
- **Does not hold, or is unknown:** any ordering within LFM3-1.7B; anything about zero16, sumto or strlen for these models; a second
  Qwen size (9B, piloted only); a model family outside Qwen, Liquid and Claude.
- **Confounds:** one Qwen model, 9 packets per cell; a host shared with other lanes, so timeouts depend partly on their load; the two
  Qwen batches (h2, h2s, h3, h3l, h5 first, then h0, h1, h4) ran about 2 h apart; tokens per concept here are o200k,
  not each model's own tokenizer; Qwen3.5 thinks by default, and was left so.

### The real tool (2026-12-11): `ilk fmt` as `./check`, before and after its errors were fixed

Task: [task-ilk-mc-author-set](../../../.tasks/task-ilk-mc-author-set.md). Variant `arm` ([real.py](real.py)) uses the repository's `ilk fmt` with its new
authors' set ([the list](../ilk-mc-author-set.md)), the card [AUTHORING.md](../../../ilk/mc/AUTHORING.md), and the lab's grader. Raw scores:
[Haiku round 1](results/2026-12-11-arm-round1-haiku.jsonl), [round 2](results/2026-12-11-arm-round2-haiku.jsonl),
[Qwen round 1](results/2026-12-11-arm-round1-qwen35-4b.jsonl), [round 2](results/2026-12-11-arm-round2-qwen35-4b.jsonl).

**Setup.**

- *Haiku:* `claude-agent/haiku` through `run_wave.py`, 4 at a time, 600 s each.
- *Qwen3.5-4B:* the Ollama store's `qwen3.5:4b` (blob `2a654d98e6fb`), served by nixpkgs' ollama 0.40.21 on cake at 127.0.0.1:11500 with 2 slots. It was reached through
  an SSH tunnel, with `--isolated` and a dummy key, 2 at a time, 2,400 s each. No request was refused for a leak, and the server and the tunnel were stopped afterwards.
  Other lanes shared cake throughout (load 5 to 66). Qwen made 6.9 tokens a second per stream in round 1 and 6.8 in round 2.
- *Round 2* used the same tasks and trials, in new packets built after the fixes below.

**Cut.**

- *Haiku:* 12 tasks × 3 trials. These are the six easy tasks of wave 1 that need no generator (add1, insert, max, strlen, sumto, zero16), and the six hard ones of wave 3.
- *Qwen:* 6 tasks × 3 trials: add1, insert and max, as in the local wave, plus strlen, memcmp and reverse. The other hard tasks were cut for time; trials were not cut.
- *Neither:* the four tasks with generator blocks (greet, exitcode, retval, twowrites), because `ilk fmt` runs no generators.

| model | round | solved | first try | checks | parse errors | agent tokens |
|---|--:|--:|--:|--:|--:|--:|
| Haiku | 1 | 36/36 | 33 | 1.1 | 0.1 | 1,051 |
| Haiku | 2 | 36/36 | 36 | 1.0 | 0.0 | 1,126 |
| Qwen3.5-4B | 1 | 9/18 | 5 | 7.7 | 5.4 | 8,250 |
| Qwen3.5-4B | 2 | 9/18 | 4 | 8.6 | 4.9 | 9,006 |

Values are per packet, failures included. Qwen's failures ran to the 2,400 s limit, so its token means are mostly timeouts.

- **Haiku solves all of it.** In round 1, the only lines refused were `ld1r {v1.4s}, [x3]`, in all three axpy packets. With that instruction added, round 2 had no refused
  lines, and every packet passed at its first check. Round 2 cost 76 more tokens per packet (95% bootstrap over trials within tasks: 4 to 145).
- **Against wave 1, with the same model and tasks** (add1, insert, max, strlen, sumto, zero16, with h2 and the lab's checker): 18/18 both times. h2 took 677 agent tokens,
  the real tool 730 in round 1. They are level: the real tool is no harder for Haiku than the lab's best variant.
- **Qwen gained nothing overall: 9/18 both times.** The fixes worked where they apply. In insert, one packet went from 22 refused lines to none, and the task from
  3,480 to 804 agent tokens. strlen went from 0/3 to 1/3 and max from 3/3 to 2/3; one max packet wrote, deleted and rewrote `ret` 26 times. memcmp and reverse stayed
  at 0/3. In those the lines read, but the program is wrong: a counter that never moves, a pointer overwritten by its own byte, the ends of the block swapped in the wrong order.
- **Against the local wave, with the same model and tasks** (add1, insert, max at 1,500 s, with the lab's h2 checker): 9/9 there, with 661 agent tokens. Here: 9/9 with
  2,003 in round 1, and 8/9 with 2,638 in round 2. More than the tool differs between these runs (the card, the start file, the rewrites, the host's load). So this shows
  that the real tool costs Qwen more than the lab's h2 did, not why. One likely part: `ilk fmt` rewrites the file whenever it reads, and Qwen's next edit then often fails to match.
- **Limits.** There were three trials, and one model per family. The errors were fixed on the same tasks they were measured on, so round 2 is not a fresh test of them.

**What round 1 changed** (between the rounds). Each row is a line a model typed, the old error, and the new one. `test_mclist.py` (`SLIPS`) keeps them.

| typed (packets) | round 1 said | now |
|---|---|---|
| `add x0, x0, x1, #9` (insert.3, four times) | `9` is not an extension of an x register | one operand too many; use two lines: `add x0, x0, x1`, then `add x0, x0, #9` |
| `add x0, x0, x1, uxtx #9` (insert.3) | `9` is not in 0..7 | the number after an extension is a shift, 0..4, not something to add |
| `movi x2, #0` (strlen.1, strlen.3, reverse.1) | not written like this; nearest `movi v2.4s, #0`. The model then counted in a vector register, "as workaround for scalar" | `movi` is for vector registers here: write `mov x2, #0` |
| `addi`, `subi`, `bne` (insert.3, strlen, reverse) | nearest: `add`, `madd`, `fadd` | the whole line, rewritten: write `add x0, x0, #1` |
| `cmp w0, #0   # compare` (max.3, strlen.1, memcmp.2) | `cmp` is not written like this | accepted: `#` followed by a word can only be a comment |
| `b L2     loop again` (strlen.2, five times) | put a comma between operands. The model then wrote `b, L2` | `loop again` is not part of the instruction; a comment starts with `//` |
| `b, L2` and `mov, x0, x3` (strlen.2) | not written like this | no comma after the instruction's name: `b L2` |
| `;` comments (65 lines in 5 packets) | the full explanation on every line | once in full, then "`;` again: write `//` for a comment" |
| `sxtw w0, w0`, `uxtb x0, x0` (insert.3) | these operands don't go together, and no suggestion | the registers are mixed up: `sxtw x0, w0` |
| `uxtw w0, w0` (insert.3) | nearest: `uxth`, `uxtb`, `sxtw` | writing a w register already clears the upper half: `mov w0, w1` |
| `sub x4, w0, #256`, `mov w0, x1`, `cmp x2, wzr` (memcmp.3, reverse.2) | this operand is an x register; nearest `sub x4, x0, x2`, which lost the number | the same line with the widths fixed: `sub x4, x0, #256` |
| `ldrb w5, [x0, w3]` (reverse.2, 13 times) | `w3` is not a number; nearest `[x0, #1]` | an index in a w register needs `uxtw`: `ldrb w5, [x0, w3, uxtw]` |
| `ldrb w31, [x1]` (memcmp.2) | nearest: `ldrb wzr, [x1]`, which throws the byte away | there is no `w31`; pick a free one, like w9 |
| `b.eq .Lone_byte`, to a label never written (reverse.2, 39 times) | nearest: some other label | add the line `.Lone_byte:` where the jump should land |
| `sub x4, x1, -4` (reverse.3, 12 times) | below 0, use `add` with 4 | the line: write `add x4, x1, #4` |
| no `ret` at the end (strlen.2, 7 test runs) | nothing from `ilk fmt` | a remark: the code runs on past this line, so end it with `ret` |
| `ldrb w0, [x0]` in a loop (strlen.2, strlen.3, memcmp.1) | nothing | a remark: w0 is the low half of x0, so this load destroys the address |
| `ld1r {v1.4s}, [x3]` (Haiku, all three axpy) | not written like this | the instruction was added |
| `ldr x0, [x0], #8` (clang refused it while the table was checked) | accepted | refused: Arm leaves the result unpredictable |

The card gained one line that shows a comment, and now says that `w0` and `x0` are one register.

**Fixed after round 2, not run again:**

- `ldrb w0, [x0], #1` (strlen.1, reverse.3) got "Arm leaves the result ... undefined". The message now names the register.
- `b .hi L1` (reverse.3) got "put a comma between operands", and the model added commas. It now gets "no space in the instruction's name: `b.hi L1`".
- A trailing comma (reverse.3) is now named as such.
