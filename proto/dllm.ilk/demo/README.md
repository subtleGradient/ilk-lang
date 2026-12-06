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

M1 Air, Linux aarch64, 16 GB. Gold was shared with several other lanes throughout, so the times are upper bounds.
The folder is `bin/linux-aarch64-apple-amx-neon`: the AMX gemm and vocabulary head, NEON cells, and 4 worker
threads (`routes` lists the drivers' own tier, c99, because `denoise` and `generate` are c99 loops over those cells).

| what | result |
|---|---|
| `bench selftest` | ok: top 22708, conf 0.298697 (golden 0.298684, tol 1e-3); open 0.6 s |
| `bench step cpu 128 512` | L 128: median 182 ms; L 512: median 636 ms per denoising step (64 masks) |
| `bench gen generate 256` | 256 tokens, steps 256, block 64: 101.7 s, 397 ms/step, 2.52 tokens/s |
| `complete --golden` | **8/8 golden generations reproduced token for token**, 4 min 32 s for all 8 (30 to 41 s each, 232 to 318 ms/step), including prose-short's near-tie (conf margin 2.3e-7) |
| `complete` alone vs via worker | the model opens in 0.8 to 1.0 s; via `serve` the client process uses 0.6 s CPU and loads nothing (one load for 7 calls; worker RSS 3.4 GB) |

The portable c99 build (one core) also reproduced prose-short and chat-math, at 5 to 11 s per step.

### The Coder weights (`--model coder`)

`bin/dllm ... --model coder`, or `DLLM_MODEL=coder`, runs Qwen2.5-Coder-0.5B-Instruct MDLM through the same libraries.
It uses its model dir and weights, its tokenizer, its chat template (Qwen2.5: no `<think>` block), its mask id (the
engine checks it against the weights) and `proto/dllm/golden/coder/` for `--golden`. `bench` recognizes the Coder
weights by their mask id and self-tests them against the Coder's own golden row and step. Measured on the same
folder, on 2026-12-06 13:45, with gold shared:

| what | Qwen3-0.6B | Coder-0.5B |
|---|---|---|
| `bench selftest` (denoise / generate) | ok / ok | ok (top 220, conf 0.094691 vs 0.094688) / ok |
| `bench step cpu 128 512` | 222 / 798 ms | 179 / 642 ms |
| `bench gen generate 256` | 109.4 s, 2.34 tokens/s | 89.3 s, 2.87 tokens/s |
| `complete --golden` | 3/3 run here (prose-short, chat-math, chat-dfs; 8/8 earlier) | **10/10**, 25 to 37 s each (196 to 292 ms/step) |

**Neither model is good for code completion without the chat template.** Every raw prompt in both golden sets
degenerates into repetition: function bodies from a signature, the next lines of a Python or C file, and plain code.
Qwen3 on the Coder's prompts is in `golden/coder/qwen3-code.jsonl`. With the template, both write usable short code,
but neither is reliable:
- The Coder's chat-pytest asserts `fibonacci(2) == 2`.
- Its chat-bfs answer is only comments.
- Its merge_intervals assigns into a tuple.
- Qwen3's BFS has no visited set, and its pytest is a list of contradictory asserts.

At 128 new tokens, longer answers get cut off: the Coder's `is_prime` below stops before `return True`. Use
`--max-new 256` for code.

`complete --model coder "Complete this Python function and output only code: def is_prime(n):"` (106 tokens, 3.6
tokens/s; Qwen3's answer to the same prompt is above)

````
Here is the Python function that checks if a number is prime:

```python
def is_prime(n):
    if n <= 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    if n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0:
            return False
        i += 6
```
````

`complete --model coder --raw 'def is_prime(n):\n    """Return True if n is a prime number."""\n'` (raw: degenerate)

```
 1

def ordered_list(n):
    """Returns a list of numbers in the ordered list order."""
    if [10, 1, 2, 3, 4, 5, 6, 7, 8, 9, 7, 8, 9, 9, 9, 9, 9, 9, 8, 8, 8, 9, 9, 9, 9, 9, 8, 8, 8, 8, 8, 8, 8, 5, 8
```

Qwen3 with the same raw prompt repeats fragments of the docstring (`` `n`, `n`, `defdef is_prime(n): ``).

## Samples

All of these are temperature 0 with the default 128 positions, steps 128 and block 64. The chat ones are verbatim
golden outputs, which `complete --golden` reproduced.

`complete "Lily can run 12 kilometers per hour for 4 hours. After that, she runs 10 kilometers per hour. How many kilometers can she run in 10 hours?"`

```
Lily can run 12 kilometers per hour for 4 hours, so she can run 12 * 4 = 48 kilometers in the first 4 hours.

After that, she runs 10 kilometers per hour. So she can run 10 * 6 = 60 kilometers in the next 6 hours.

Therefore, she can run 48 + 60 = 108 kilometers in 10 hours.
```

`complete "Complete this Python function and output only code: def is_prime(n):"` (96 tokens)

````
Here is the code for the `is_prime` function:

```python
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True
```

This function checks if a number `n` is prime by testing divisibility from 2 to the square root of `n`.
````

`complete "Implement a DFS traversal in Python with clear inline comments."` (golden chat-dfs; note that the recursive
call drops `graph`)

```python
def dfs(graph, start):
    """..."""
    visited = set()
    visited.add(start)
    for node in graph[start]:
        if node not in visited:
            dfs(node)
    return visited
```

Plain completion through the template: `complete "Continue this text with two more sentences: The printing press was invented by Johannes Gutenberg around 1440. It"`
gives `revolutionized the way books were printed and distributed. The printing press was designed to reduce the cost
of printing ...`, four sentences rather than two.

Plain completion without it: `complete --raw "The quick brown fox" --max-new 32 --block 32 --steps 32` gives
`TheTheOfThe quick brown foxTheTheOfThe quick brown fox...`. The golden plain rows are the same kind of thing
(`' was a press that,, in the, of,, 1, 1, 1, ...'`).

Small-model limits show up: `complete "Write a haiku about rain."` gives a three-line poem, then repeats it until
its 128 positions are used up. `--max-new 64` stops sooner.

`--watch` in a terminal redraws the block in place, with `░` for each mask still open, then prints the answer. In a
pipe it prints one line per step (`step 14 block 0: 38='<|im_end|>'`), which shows the order the masks resolve in:
the end of the answer often resolves before its middle.
