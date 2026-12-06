# AOP interview pilot: a LoRA adapter for one Mayaz decision

Task: [`.tasks/task-mayaz-aop-interview-finetune.md`](../../../.tasks/task-mayaz-aop-interview-finetune.md) (pre-registration, audit, results).
Mechanism: `../mayaz_torch.py` (trainable MayaZ-17M, LoRA), `../lora.py` (adapter format and in-memory merge),
`mayaz_ctypes.Model(adapter=DIR)` (the normal entry point).

The dataset has no stated license. Keep the data, windows, per-window predictions and the trained `lora.npz` out of
git; this folder commits only code and aggregate results.

## Reproduce

On a host with a PyTorch venv (`torch numpy pandas pyarrow tokenizers`; tosh used torch 2.14.1+cu126 on the
GTX 1080):

```sh
R=425686a02827b3de1f30c72a510baebf3f4f7453
B=https://huggingface.co/datasets/ThingsThatDoStuff/aop-dataset-2022-11-10-interview-lines-by-youtube/resolve/$R
for f in data/{train-00000-of-00001-081dae9cfe1de9d4,valid-00000-of-00001-2c4b9cc6836aacaa,test-00000-of-00001-e8d03809be0db7fb}.parquet; do
  curl -sL --create-dirs -o ds/$f $B/$f; done
mkdir -p golden && cp proto/golden/weights.{f32,toml} proto/golden/items.jsonl golden/
cp /var/lib/shared-models/decision/MayaZ-17M/{tokenizer,temperatures}.json golden/
python -I proto/adapters/parity.py golden cuda                  # torch port vs onnxruntime golden logits
python -I proto/adapters/aop/data.py ds run                       # split + windows (sha256 in split_manifest.json)
python -I proto/adapters/aop/run.py run golden proto/refs/mayaz-src/src --epochs 6        # ~3 min on a GTX 1080
python -I proto/adapters/aop/entry_check.py run run/adapter-lora 64                        # through mayaz_ctypes
```

`run/windows.jsonl` must hash to `windows_sha256` in `results/split_manifest.json`. Training is seeded; a rerun on the
same host (GTX 1080, torch 2.14.1+cu126) gave a byte-identical `lora.npz`. Other GPUs or torch versions may differ slightly.

## Use

```python
import mayaz_ctypes
base = mayaz_ctypes.Model()                                   # unmodified MayaZ-17M, the default
aop = mayaz_ctypes.Model(adapter="run/adapter-lora")          # refuses a base whose sha256 differs
aop.decide("choice", window_text, aop.adapter["task"]["question"],
           [(k, d) for k, d in aop.adapter["task"]["options"].items()])
```

The adapter retunes the whole encoder for this one question (golden logits move by up to 9.6), so use it only
for its task; the base stays callable beside it. `decide()` uses the adapter's own temperature.

## Files in results/

| File | What |
|---|---|
| `split_manifest.json` | dataset revision and parquet hashes, people per split, window counts, leakage audit |
| `results-lora.json` | all four arms on valid and test: macro-F1 (+ person-bootstrap CI), per class, ECE, Brier, confidence buckets, person level, paired deltas |
| `adapter-lora.json` | the adapter manifest (base identity, rank, targets, temperature, task, training) |
| `entry_check.json` | entry-point parity, mismatch rejection, load time, latency |
