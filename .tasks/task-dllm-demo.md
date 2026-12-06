---
id: task-dllm-demo
level: low
status: done
blocked_by: ["task-dllm-c99"]
---

# dllm demo: text completion from the command line

Add `demo/` programs and the `bin/dllm` runner. The runner routes through
the shared runner and platform-folder code, not a copy of Mayaz's.

`bin/dllm complete "PROMPT"` takes these flags:

- `--steps N`
- `--block B`
- `--max-new N`
- `--temperature T --seed S`
- `--chat`, which applies the chat template; it is off by default, and
  plain completion is the point
- `--engine cpu|gpu|auto`
- `--watch`, which redraws the block as masks resolve, so you can see the
  diffusion fill in

It reports tokens per second and the time per step. Reuse the resident
weights and worker pattern from `mayaz_resident`, so repeated completions
don't reload 2.4 GB.

Tokenizing: use the approach Mayaz uses if it generalizes to Qwen's
byte-level BPE. Otherwise write a small BPE in the demo, checked against
`tokenizer.json` on a few thousand strings, including code and non-ASCII
text.

Done when the demo's output for each golden prompt matches the oracle's
tokens on `gold`. The demo README shows the commands, a few plain-
completion and code samples, and the measured speeds.

## Decisions (2026-12-06, overnight; recorded in needs-attention-2026-12-06.md)

- **Chat template on by default.** `--raw` disables it and `--chat` is a no-op alias. This overrides "`--chat`, off by
  default" above. It is settled under [When references disagree](../AGENTS.md#when-references-disagree) and does not wait for ratification. The oracle lane measured plain completion as unusable (all 6 plain golden prompts degenerate) and
  templated prompts as good. The template is `chat_template.jinja` with one system and one user message,
  `add_generation_prompt`, and `enable_thinking=False`: the oracle's `chat_prompt()`. Generation stops after the block
  holding the first `<|im_end|>` or `<|endoftext|>`. Finished blocks never change, so every token up to the stop is
  what the full run gives.
- **Tokenizer.** Mayaz's approach (the `tokenizers` library in the Python demo) carries over, because it reads Qwen's
  `tokenizer.json` as it is. `demo/_bpe.py` is a plain-Python byte-level BPE fall-back for a Python without the
  library (`DLLM_TOKENIZER=bpe` forces it). `python -I demo/_bpe.py --verify` checks it against `tokenizers` 0.23.3
  on 2584 strings and 130,154 tokens: repository code and docs, prose, chat markup, 12 scripts, emoji/ZWJ,
  combining marks (NFC), whitespace and contraction edge cases, and random mixes. All 2584 encode and decode
  identically. It also reproduces all 8 golden `prompt_ids` and texts.
- **Runner.** `proto/common.ilk/runner.sh` is the shared runner body. `bin/mayaz` and `bin/dllm` set their name,
  environment prefix, weights order and Python needs, then source it.

## Status (2026-12-06 ~05:40)

Built and tested:
- `_bpe.py --verify`: 2584/2584 strings identical to `tokenizers` for both encode and decode. All 8 golden
  `prompt_ids` reproduce.
- `bin/mayaz` behaves the same on the shared `runner.sh`, and `ilk/routing_test.py proto/mayaz.ilk` reports 0
  failed. `ilk align proto/dllm.ilk` passes, including its routing lint.
- `complete --engine oracle` works end to end, both in-process and through a `serve` worker, including streamed
  `--watch` steps ("What is 2+2?" gives `4<|im_end|>`; "Say hi" gives `Hello!`).
- `bench` builds against the c99 library in an unofficial scratch folder laid out like `ilk build`'s (ilk's own
  `write_build` and `engine_routes`). `bench route cpu|generate` reaches `ilk_denoise` and `ilk_generate` in
  `libdllm.so`, and refuses `gpu`.

Left:
1. Integrate against the real library once gold has memory to spare. The c99 lane's `ilk check` is using about 4 GB,
   and one model copy at a time is the rule. Run `bench selftest`, `bench step`, and the runner's pick with a
   published (or scratch) folder.
2. Run `bin/dllm complete --golden`: the 8 golden prompts, token for token. On c99 one step takes about 6.3 s
   (L 128), so this is about 15 minutes per prompt and about 2 hours for all 8. A CPU tier will be faster.
3. Fill the README's "Measured on gold" section, and add samples (plain, chat and code).

## Evidence (2026-12-06, after c99 merged to master)

These runs used the real c99 library in an unofficial scratch platform folder laid out like `ilk build`'s, placed
in `bin/` only for the test and never committed. Every model process ran under `/tmp/claude-1000/gold-slot.sh`.
- `bench selftest`: ok (cpu: top 22708, conf 0.298696 against the golden 0.298684). `bench selftest generate`: ok
  (step 0 commits position 17 = 264).
- The runner picks the folder, and `routes` shows `cpu` (`ilk_denoise`) and `generate` (`ilk_generate`) on c99,
  both ok.
- `bin/dllm complete --golden prose-short chat-math` gives `2/2 golden generations reproduced on cpu`. prose-short
  matches all 128 tokens, including the closest tie (conf margin 2.3e-7), in 1441 s (11.3 s/step, contended).
  chat-math matches its 96 tokens through `<|im_end|>` in 647 s (5.1 s/step).
- Left: all 8 prompts on a fast CPU tier once lane/dllm-cpu has one passing, then the README speeds and samples.

## Evidence: done (2026-12-06, official CPU folder)

On gold, `bin/dllm complete --golden` with `bin/linux-aarch64-apple-amx-neon` (unit b3ac4810c03b42a6) prints
`8/8 golden generations reproduced on cpu`. All 8 took 4 min 32 s together, at 232 to 318 ms per step, with gold
shared with other lanes. The worker, `--watch` (terminal and pipe), the timings and the samples are in
[`proto/dllm.ilk/demo/README.md`](../proto/dllm.ilk/demo/README.md).

**Needed after merge:** the published folders hold no `bench`. They were built before `demo/bench.c` existed, and
`ilk build` compiles `demo/*.c` into each folder. Without `bench`, `bin/dllm` cannot self-test a folder, so it
refuses: "no checked platform build works here". For this run I compiled `bench` into the folder the way `ilk build`
does (same flags, rpath `$ORIGIN`) and removed it afterwards; it was never committed. Once this branch is in master,
run `ilk build proto/dllm.ilk` on gold (and tosh for x86_64_v3) so `bench` is published with its sha256.
