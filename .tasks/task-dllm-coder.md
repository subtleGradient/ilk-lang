---
id: task-dllm-coder
level: low
status: pending
blocked_by: ["task-dllm-c99"]
---

# Second weight set: Qwen2.5-Coder-0.5B-Instruct MDLM

Run the dllm-hub Qwen2.5-Coder MDLM through the same package. It differs
from Qwen3 in these ways:

- width 896
- 24 layers
- GQA 14/2 with head_dim 64
- q/k/v projection biases
- no q/k norm
- SwiGLU 4864

These should be parameters and optional inputs in the existing columns,
not new columns. Extend the oracle with these differences and cross-check
it as `task-dllm-oracle` did, then add golden items. Add code-completion
prompts: function bodies from a signature, and the next lines of a file.

Done when `check` passes for the Coder weights on c99 and on every tier
already verified for Qwen3 on `gold`, and `bin/dllm complete --model
coder` reproduces its golden tokens. Record samples and speed next to
Qwen3's, and say whether either model is good for code completion without
a chat template.

## Evidence (2026-12-06, lane/dllm-coder; gold + tosh)

**Model facts (config.json, safetensors, modeling_qwen2.py).** The task text lists the shape differences. Two more
were found that it does not mention. First, `<|mask|>` is **151665**, not Qwen3's 151669, because the Coder has its
own tokenizer.json. Second, the chat template is Qwen2.5's: it has no `<think>` block, and its default system message
is "You are Qwen, ...". The README passes "You are a helpful AI assistant.", so that is what we use. The head is
tied: `lm_head.weight` is byte-identical to the embedding, as in Qwen3. There is no o_proj bias. The modeling file has
the same padding-only bidirectional mask and the same `BlockMask = torch.Tensor` fallback as Qwen3's.

**Oracle as parameters.** `ref/spec.py` has `Cfg` with `QWEN3` and `CODER`. `Weights` and `Packed` carry their cfg,
`layer_forward` adds the q/k/v biases after the projection and skips the q/k norm by cfg, and RoPE takes the head
size from the data.
- `dllm_paths` has a model key: `--model`, `$DLLM_MODEL`, or the model_type of `$DLLM_MODEL_DIR`. It also has
  per-model default dirs and `golden_dir("coder")` = `golden/coder/`. An explicit model skips an env dir or weights
  file that holds the other set.
- Qwen3 is unchanged bit for bit. With the same BLAS thread count, the new code rebuilds master's Qwen3 rows.jsonl,
  logits.npz and taps.npz byte for byte (on tosh).
- The committed Qwen3 rows still check at 4.4e-14, from both the safetensors and the packed file. A rebuild with a
  different OpenBLAS thread count differs by about 1e-14 in float64 lse/conf at L 69 and 200. That is BLAS reduction
  order, not the code.
- The Qwen3 quick check (`prose-short`) is still token-exact.

**Independent check (tosh, `golden/coder/xcheck.json`).** This used torch 2.15.0+cu132 and transformers 4.57.6 with
the model dir's `modeling_qwen2.py` (A2DQwen2LMHeadModel).
- The mask is 4-D and all zeros at every layer. Changing the last token moves position 0 by 6.37, and the causal
  control moves it by 0.
- `spec.chat_prompt` gives the same ids as `apply_chat_template`, and `mask_token_id` = 151665.
- Over the full vocabulary at every masked position of the 8 rows, the max |Δlogit| is **1.9e-4** in stock fp32,
  with top-1 identical everywhere. In float64, with RMSNorm and RoPE patched to float64, it is **2.6e-13**.
- The README `generate()`, run verbatim, reproduced **10/10** golden generations in fp32 and 10/10 in float64.

**Export.** `spec.py --model coder --export` has the same layout as Qwen3's. There are no q/k norm tensors, and each
layer adds `layers.N.attn.bqkv.bias` [896 | 128 | 128]. The `[config]` gains `model`, `qk_norm` and `qkv_bias`. The
file is 494,032,768 floats (1.98 GB), sha256 `2bdbf49de02c3dbd…`, and gold and tosh produce identical bytes. On gold
it is in the model dir. `golden/coder/weights.sha256` pins it, and `spec.py --model coder --packed --rows` reproduces
the rows from it at 1.1e-13.

**Golden (`golden/coder/`).**
- The same 8 rows as Qwen3's, re-tokenized: chat-tail is L 65. Logits and taps are included.
- 10 temperature-0 generations (128 new tokens, 128 steps, block 64) with traces. The minimum conf margin is
  8.3e-7 (chat-fn-body-py).
- Plain code completion (6): code-python, code-c, fn-body-py and fn-body-js (a body from a signature and docstring),
  and next-lines-py and next-lines-c (the next lines of a file).
- Chat (4): the README's chat-bfs and chat-pytest, plus chat-fn-body-py and chat-next-lines-py, which wrap the same
  code in "Complete this ... output only code".
- `seeded.jsonl`.
- `qwen3-code.jsonl`: Qwen3 on the 8 new code prompts. These are oracle-only samples.

**ilk (UNRATIFIED, noted in spec.ilk).** The Coder rides on the existing columns. No ilk.py change was needed.
- `denoise` and `generate` gained `\ev` lines that say `model coder`. `hooks.py` resolves them to `golden/coder/` and
  the Coder's weights, and refuses weights whose sha256 differs from `golden/coder/weights.sha256` (a unit source).
- gemm gained K 896/4864/64 shapes, and rope_heads gained hd 64.
- The c99 code paths for biases, no q/k norm and head_dim 64 needed no change.

**Checks.**
- gold, full `ilk check proto/dllm.ilk` (bound chain aarch64_amx > aarch64 > c99): every cell passes.
  - denoise: Coder golden 8 and poisoned 8 at max |Δ top-1 logit| 1.5e-4, |Δlse| 8.4e-5 and |Δconf| 2.8e-5;
    Qwen3 at 1.0e-4.
  - generate: Qwen3 8/8 + poisoned and Coder **10/10 + poisoned (chat-fn-body-py)**, all exact with 0 near-tie
    replays, 23 to 40 s each.
- gold, pure c99 (`--target c99`): denoise 44 cases pass (Coder 1.17e-4). The pure-c99 generate on gold reached
  Qwen3 8/8 exact and was then stopped, because its ledger record is the same as the chain run's and gold is the
  last stop.
- tosh, pure c99: gemm, rope_heads and denoise pass (Coder 1.17e-4). For generate, see below.
- Published `bin/linux-aarch64-apple-amx-neon` (with the model-aware bench).
- **`bin/dllm complete --model coder --golden`: 10/10 golden generations reproduced** (gold). Qwen3's prose-short,
  chat-math and chat-dfs still match.

**Speed on gold** (published folder, 4 threads, gold shared):

| | Qwen3 | Coder |
| --- | --- | --- |
| one step, L 128 | 222 ms | 179 ms |
| one step, L 512 | 798 ms | 642 ms |
| 256-token generation | 2.34 tok/s | 2.87 tok/s |
| golden 128-token generations | 30–40 s | 23–37 s |

Reference: the float64 oracle for the Coder on tosh took 3.3 s per step at L 192 (2 threads).

**Code completion.** Neither model is good for code completion without a chat template. All raw prompts of both
sets degenerate: runs of `6, 6, 6`, `1, 1,`, `options.append("a")` repeated, ` the end of the list` repeated, and
Qwen3 echoing the docstring. With the template, both are usable but unreliable:
- Coder:
  - chat-pytest asserts `fibonacci(2) == 2`.
  - chat-bfs is only comments.
  - merge_intervals assigns into a tuple.
  - chat-next-lines-py calls `parser.parse()`.
  - is_prime (demo README) is cut off at 128 tokens.
- Qwen3: correct is_prime and DFS-like code, but its BFS has no visited set and its pytest is contradictory asserts.

The Coder is not clearly better than Qwen3 at this size; it is about 20% faster. `complete` keeps the template on
by default for both. The demo README has the samples.

**Demo.** `bin/dllm ... --model coder` (or `DLLM_MODEL=coder`) selects the model. The dllm_engine mask id and
`_text.chat` follow the model, and `complete --golden` reads `golden_dir()`. `bench` recognizes the Coder weights by
their mask id: the self-test uses the Coder's golden row and step 0, and step/gen use the code-python prompt.

**Operations note.** Gold rebooted at about 11:00, which killed a check and lost /tmp, including
`/tmp/claude-1000/gold-slot.sh`. The lane recreated the script. After the SOP landed, the lane used
`tools/gold-slot`.
