---
id: task-ilk-mc-golf-lab
level: low
status: done
blocked_by: []
---

# Build the syntax lab: variants, tasks, graders, packets, scoring

Build `proto/notes/ilk-mc-golf/` so that the orchestrator can launch many
cheap-model agents at once, each on one (variant, task, trial) packet, and
score them mechanically.

- **Variants** (`variants/<name>.py`): `render(words, kinds, …) → text` and
  `parse(text) → words`, sharing one encoding table. Each must round-trip
  the corpus: the eight non-AMX aarch64 cells plus the hello listings.
  Start with competing hypotheses:
  - **H0:** today's syntax (one-letter registers, encoding names, raw
    fields).
  - **H1:** H0 with `x8`/`w8`/`v0` register names.
  - **H2:** close to standard Arm assembly (aliases, commas, `#`).
    Strongest pretraining prior, more tokens.
  - **H3:** maximal golf. Spellings chosen so that each concept (op,
    register, field) is a single token in the common tokenizers, measured
    with local tokenizers (tiktoken o200k/cl100k and an open BPE).
  - **H4:** H1 plus named or derived fields (no raw opcode numbers such as
    `ld1.16b 7`) and a lenient reader whose formatter canonicalises.

  Add more as results suggest. Each variant has a syntax card of at most
  about 40 lines: all a packet's agent gets.
- **Tasks** (`tasks/*.toml`), each with an automatic grader. They are mostly about writing *new* programs. Edits only ever touch listings written in this lab: decompiling or editing existing binaries is a non-goal.
  - mutations: change the greeting, the exit code, the window constant
    `64` in bias, the return value; insert or delete an instruction; add a
    second string and a second write;
  - small authoring: from a one-paragraph contract, for example
    `add1(x0)`, `zero16(buf)`, `sum(a, b)`, `max(a, b)`, `memcpy16`.

  Grade by behaviour, not by exact words, wherever several encodings are
  valid. Run the cell or program in an emulator (for example Python
  `unicorn` on tosh, or qemu-user) on test inputs, with guard bytes. Fall
  back to exact words only where behaviour can't tell.
- **Packets:**
  - `mcgolf pack VARIANT TASK TRIAL DIR` writes a self-contained directory
    with the syntax card, the starting listing, the task text and a
    `./check` script. `./check` gives instant feedback: parse errors with
    file:line, then grader results. It must be runnable by a weak model with
    no other knowledge, and send nothing heavy to gold (the emulator is
    light, or `./check` ssh's to tosh).
  - Packets hold no repository context beyond the syntax card and the
    listing.
- **Scoring:**
  - `mcgolf score DIR` records success, `./check` iterations, tokens of
    the final file, and the diff size;
  - `mcgolf table` aggregates by variant × model: success rate,
    iterations, tokens per concept.

Done when every variant round-trips the corpus, every task has a grader
that passes its reference solution in every variant and fails an
untouched start, a packet can be completed by hand in under a minute, and
the README says how the orchestrator launches a wave.

## Evidence (2026-12-09)

Finished 2026-12-10, after a usage-limit pause. The lab is [proto/notes/ilk-mc-golf](../proto/notes/ilk-mc-golf/README.md).

- **Variants h0-h4** round-trip the 10 corpus listings (8 cells, 2 hello listings) and 22,500 random table words
  each: `mcgolf selftest`, on gold. h0's text equals `ilk/mc/mclist.py`'s on the 8 cells. The variants share the real table
  `ilk/mc/a64.toml`, not the prototype's as first briefed, plus 11 lab-only rows checked against GNU `as`/`objdump`.
- **15 tasks** (7 mutations, 8 authoring). In every variant the reference passes and the untouched start fails,
  in process and through all 75 real packets' `./check` (`selftest --packets`). Grades are `sampled`.
- **Packets** check locally in 0.12-0.25 s on gold (Unicorn from pip), so nothing goes to tosh. Several were solved by hand
  in one to three checks. No one timed a person; "under a minute" rests on that check time and solutions of 2 to 10 lines.
- **Tokens per concept** (o200k, corpus): h3 1.42, h0 2.36, h4 2.92, h1 2.94, h2 3.83.
- **Wave commands** are in the README. `score` and `table` ran only on a hand-made mini wave of 3 finished packets.

Missing: no model has run a packet yet, so nothing here says which syntax is better. That is
[task-ilk-mc-golf](task-ilk-mc-golf.md).

## Evidence (2026-12-10, after wave 1)

Follow-up work asked for after wave 1 (120/120 solved). No model was run; `selftest --packets` passes on gold.

- **Variants:** `h2s` (strict h2), `h3l` (lenient h3), `h5` (type Arm, the file stays h3 text, `./check` rewrites and prints each
  new line beside what was typed). All eight round-trip the corpus and 23,100 random words; h5 also reads h2's text of
  all of them as the same words. h0-h4 render as before, so waves 1 and 2 stay comparable. One reader fix: `#07` in h2 or h4
  used to crash the checker.
- **Six harder tasks:** `memcmp`, `reverse`, `utoa`, `sort`, `axpy`, `debug`. In all eight variants the reference passes and
  the start fails, through 168 real packets. Whether they separate the variants is unmeasured until wave 3. New
  lab-only rows: `udiv`, `msub`, checked with GNU `as`/`objdump`.
- **Packets** no longer contain the checker or its state (`WAVE/.state/`).
- **`first try`** ignores checks of an untouched listing. Wave 1 rescored: h2 and h4 24/24, h1 and h3 21/24, h0 15/24.
- **Isolation:** `run_wave.py --isolated`. `prove_isolation.py` ran a probing mock model against it on gold: 10 requests, none
  with any of the host's identifying strings, four tools, about 1,300 tokens in the first request. No real third-party
  provider was contacted, so a real endpoint's quirks are untested.
