---
id: task-dllm-demo
level: low
status: pending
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
  default" above. The oracle lane measured plain completion as unusable (all 6 plain golden prompts degenerate) and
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
