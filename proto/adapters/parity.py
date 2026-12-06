"""Check that adapters/mayaz_torch.py (no adapter) reproduces the golden onnxruntime logits, batched with padding.

    python -I adapters/parity.py GOLDEN_DIR [cpu|cuda]
"""
import json
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mayaz_torch import MayazTorch, load_f32  # noqa: E402


def collate(items):
    b, L, K = len(items), max(len(i["input_ids"]) for i in items), max(len(i["opt_start"]) for i in items)
    out = {"input_ids": np.full((b, L), 50283, np.int64), "position_ids": np.zeros((b, L), np.int64),
           "segment_ids": np.full((b, L), -1, np.int64), "q_mask": np.zeros((b, L), bool),
           "opt_start": np.zeros((b, K), np.int64), "opt_end": np.zeros((b, K), np.int64), "opt_mask": np.zeros((b, K), bool)}
    for i, r in enumerate(items):
        n, k = len(r["input_ids"]), len(r["opt_start"])
        out["input_ids"][i, :n], out["position_ids"][i, :n], out["segment_ids"][i, :n] = r["input_ids"], r["position_ids"], r["segment_ids"]
        out["q_mask"][i, r["q_start"]:r["q_end"]] = True
        out["opt_start"][i, :k], out["opt_end"][i, :k], out["opt_mask"][i, :k] = r["opt_start"], r["opt_end"], True
    return out


def main():
    g, dev = Path(sys.argv[1]), (sys.argv[2] if len(sys.argv) > 2 else "cpu")
    items = [json.loads(l) for l in (g / "items.jsonl").read_text().splitlines()]
    m = MayazTorch(load_f32(g / "weights.f32")).to(dev).eval()
    with torch.no_grad():
        batched = m(collate(items)).cpu().numpy()
        single = [m(collate([it])).cpu().numpy()[0] for it in items]
    worst_b = worst_s = 0.0
    flips = 0
    for i, it in enumerate(items):
        ref, k = np.asarray(it["logits"]), len(it["opt_start"])
        worst_b = max(worst_b, np.abs(batched[i, :k] - ref).max())
        worst_s = max(worst_s, np.abs(single[i][:k] - ref).max())
        flips += int(np.argmax(batched[i, :k]) != np.argmax(ref))
    print(f"torch ({dev}) vs onnxruntime golden, {len(items)} items: max |dlogit| batched {worst_b:.2e}, "
          f"single {worst_s:.2e}; argmax flips {flips}")


if __name__ == "__main__":
    main()
