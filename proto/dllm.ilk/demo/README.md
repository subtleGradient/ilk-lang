# demo: text by masked diffusion from the command line

`bin/dllm complete` runs Qwen3-0.6B MDLM (dllm-hub, Apache-2.0) on this machine's checked platform build. It starts
the answer as a block of `<|mask|>` tokens. Every step runs the whole bidirectional encoder over the row and commits
the masked position the model is most confident about. Blocks of 64 fill left to right.

```sh
proto/dllm.ilk/bin/dllm complete "Implement a DFS traversal in Python with clear inline comments."
proto/dllm.ilk/bin/dllm complete --watch "Lily can run 12 kilometers per hour for 4 hours. After that, she runs 10 kilometers per hour. How many kilometers can she run in 10 hours?"
proto/dllm.ilk/bin/dllm complete --raw "def fibonacci(n):"        # plain completion: no chat template
echo "Write a haiku about rain." | proto/dllm.ilk/bin/dllm complete -
proto/dllm.ilk/bin/dllm complete --golden                         # the oracle's 8 golden prompts, token for token
```

| flag | default | meaning |
|---|---|---|
| `--max-new N` | 128 | new positions, a multiple of `--block` |
| `--block B` | 64 | positions per block; blocks fill left to right |
| `--steps N` | `--max-new` | denoising steps in all, split evenly over the blocks (the default commits one token per step) |
| `--raw` | off | the prompt as it is, with no chat template (`--chat`, the default, is accepted) |
| `--system TEXT` | `You are a helpful AI assistant.` | the chat system message; `""` leaves the system turn out |
| `--engine E` | `auto`, else `cpu` | an engine the platform folder routes and its self-test admitted, or `oracle` (the float64 NumPy reference: minutes per answer) |
| `--watch` | off | redraw the block as its masks (`░`) resolve; in a pipe, one line per step |
| `--temperature T --seed S` | 0 | T > 0 only on the oracle for now: the C sampler is temperature 0 (the Gumbel step is not a column yet) |
| `--no-stop` | off | fill every block, even after the answer's `<|im_end|>` |
| `--ids` | off | print the prompt and answer token ids as JSON |
| `--no-worker` | off | load a model here even when a `bin/dllm serve` worker is running |

It reports the answer's tokens per second (the tokens through `<|im_end|>`), the time per step, the engine and its
tier. The answer stops after the block that holds the first `<|im_end|>` (or `<|endoftext|>`). A finished block never
changes, so every token up to the stop is exactly what a full run gives.

## Chat template on by default

This differs from `task-dllm-demo`'s original text ("`--chat`, off by default; plain completion is the point", 2026-12-06). That text guessed before anyone had measured. The measurement below is why the default changed (decided under AGENTS.md's "When references disagree"; `--raw` keeps the plain behavior reachable for comparison).

The checkpoints are chat fine-tunes. Without the template, the oracle's six plain golden prompts all degenerate, into
runs of `,` and `1,`, ` the itself`, or a repeated line. With it, the answers are good. So `complete` wraps the
prompt the way `chat_template.jinja` does for one system and one user message, with `add_generation_prompt` and
`enable_thinking=False`, as the model card recommends:

```
<|im_start|>system\nYou are a helpful AI assistant.<|im_end|>\n<|im_start|>user\n{prompt}<|im_end|>\n<|im_start|>assistant\n<think>\n\n</think>\n\n
```

`--raw` turns the template off. It is how `--golden` reproduces the plain golden rows. To get plain-completion
behavior that works, ask for it in the template instead: `complete "Continue this text with two more sentences: ..."`.

## Keeping the weights loaded

Opening the model packs 2.4 GB of fp32 weights. A worker keeps one copy loaded for every later `complete`:

```sh
proto/dllm.ilk/bin/dllm serve &                 # --engine E, --idle SECONDS (default 600) or --keep
proto/dllm.ilk/bin/dllm complete "..."          # says "via worker"; --watch streams through it too
proto/dllm.ilk/bin/dllm serve status            # loaded?, tier, loads/evictions, RSS
proto/dllm.ilk/bin/dllm serve stop
```

A `complete` uses the worker only when it serves the same engine, platform folder and weights file (its path, size,
mtime and inode). Otherwise it loads its own model. The worker follows Mayaz's resident pattern: `proto/dllm/dllm_resident.py`.
Each worker holds its own copy of the model, so on a 16 GB machine run one at a time.

## Tokenizer

The demo uses the `tokenizers` library when it is installed, as Mayaz's demos do. Otherwise it uses `_bpe.py`, a
byte-level BPE in plain Python that reads the same `tokenizer.json`. `python -I _bpe.py --verify` compares the two
on 2584 strings (130,154 tokens): repository code and docs, chat markup, twelve scripts, emoji and ZWJ sequences,
combining marks, whitespace edge cases and random mixes. All 2584 strings encode and decode identically.
`DLLM_TOKENIZER=bpe` forces `_bpe`.

## bench

`bench` is built into each platform folder by `ilk build`. The runner admits a folder with `bench selftest`, which
runs one golden denoising step. `bench step [ENGINE] [L...]` times warm denoising steps, and `bench gen [ENGINE] [N]`
times a generation without Python. The engines come in two driver families: `cpu` (and `gpu`, ...) run `denoise`,
and `generate` (and `generate_gpu`, ...) run the whole sampler. `bin/dllm routes` lists them.

## Measured on gold

M1 Air, Linux aarch64, 16 GB. Gold was shared with other lanes while these ran, so the times are upper bounds.

| engine | what | result |
|---|---|---|
| c99 (portable, one core) | `bench selftest` (golden prose-32 step) | ok: top 22708, conf 0.298696 vs 0.298684; open 2.3 to 4.1 s |
| c99 | `complete --max-new 8 --steps 8 --block 8 "What is 2+2? ..."` | `4`; 3.7 s/step |
| c99 | `complete --golden prose-short chat-math` | both match the oracle token for token. prose-short: 128 tokens, 11.3 s/step (contended). chat-math: 96 tokens through `<|im_end|>`, 5.1 s/step |

The fast CPU tiers (aarch64, aarch64_amx) come from the dllm-cpu lane; their speeds and the full 8-prompt run go here.
