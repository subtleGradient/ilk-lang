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
