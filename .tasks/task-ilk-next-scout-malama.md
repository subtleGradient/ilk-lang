---
id: task-ilk-next-scout-malama
level: low
status: stale
blocked_by: ["task-ilk-next-rubric"]
---

# Scout Malama Base: KDA hybrid for code and text completion

`/var/lib/shared-models/research/jfrick/malama-base/tokens-099999547392`
holds a 0.93B-parameter bf16 base model (1.86 GB) trained on 100B tokens of
web text, code, and math. It continues text and is not a chat model, and
code autocomplete is its stated purpose. Each four-layer group is three
Kimi Delta Attention (KDA) layers and one full-attention layer (GQA 12/4,
head_dim 128, RoPE base 1e6), for 24 layers at width 1536 with MLP 4096 and
a 4096-token context. The released weights drop the MTP head.

Known friction to resolve first:

- **Tokenizer missing.** The GLM tokenizer is not in the zoo. The config
  pins `zai-org/GLM-4.7-Flash` at rev `7dd20894…` (`tokenizer.json`, MIT,
  sha256 `19e77364…`). Fetch it into the shared library with the zoo's own
  acquisition tooling and verify the hash. Ask the user in that day's
  needs-attention file if the fetch should not happen from here.
- **Model code not local.** The model code lives in `koogle/lm-exploration`
  (`training/hybrid/`) and decoding is documented as CUDA-only. A CPU fp32
  reference for KDA must be written or ported. Find out whether the
  chunked delta-rule recurrence is specified clearly enough to write from
  the paper and the tensor names.
- **License.** CC BY-NC 4.0. Record what that means for publishing ILK
  binaries or demos built on it.

For ILK this is recurrent fixed-size state in 18 layers plus a KV cache in
6. The primitive is prefill(prompt) → state, then step(state, token) →
logits. It pairs naturally with `mayaz_resident`'s keep-loaded worker.

Measure fp32 and bf16 memory on the 16 GB M1 and the speed of one decode
step. If the tokenizer and reference come together, reproduce at least one
of the card's `samples/base-samples.json` greedy continuations, or record
why not, because the samples file may not be local.

Done when the rubric row, the status of the tokenizer and reference, the
license note, and any samples or timings are in this task's Evidence
section.

Stale (2026-12-06): the intent holder chose the dllm-hub Qwen MDLM family
directly (`task-dllm`), so this scouting step is superseded.
