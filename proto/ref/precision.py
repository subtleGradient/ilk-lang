"""Fidelity of storage precisions against the golden onnxruntime logits (spec.forward, compute in float32).
Run:  .venv-ref/bin/python -I ref/precision.py"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec

w = spec.load_weights()
items = [json.loads(l) for l in (spec.PROTO / "golden" / "items.jsonl").read_text().splitlines()]
def run(wq, label):
    worst, flips, pmax = 0.0, 0, 0.0
    for it in items:
        z = spec.forward(wq, it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                         it["opt_start"], it["opt_end"], dtype=np.float32)
        ref = np.asarray(it["logits"]); t = it["temperature"]
        p = np.exp((z - z.max()) / t); p /= p.sum()
        worst = max(worst, np.abs(z - ref).max()); flips += int(np.argmax(z) != np.argmax(ref))
        pmax = max(pmax, np.abs(p - np.asarray(it["probs"])).max())
    print(f"{label:34s} max |dlogit| {worst:.2e}  max |dprob| {pmax:.2e}  argmax flips {flips}/{len(items)}")
run(w, "fp32 weights, fp32 compute")
run({k: v.astype(np.float16).astype(np.float32) for k, v in w.items()}, "fp16 weights, fp32 compute")
