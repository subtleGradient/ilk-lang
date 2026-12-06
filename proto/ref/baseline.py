"""Status-quo latency: onnxruntime CPU on the golden items (median of N runs per item, after warm-up).

Run:  .venv-ref/bin/python -I ref/baseline.py [threads...]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import onnxruntime as ort

PROTO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROTO))
import mayaz_paths  # noqa: E402

MODEL = str(mayaz_paths.onnx_file())


def feed(it):
    n, k = it["n"], it["k"]
    q = np.zeros((1, n), bool)
    q[0, it["q_start"]:it["q_end"]] = True
    return {"input_ids": np.asarray([it["input_ids"]], np.int64), "position_ids": np.asarray([it["position_ids"]], np.int64),
            "segment_ids": np.asarray([it["segment_ids"]], np.int64), "q_mask": q,
            "opt_start": np.asarray([it["opt_start"]], np.int64), "opt_end": np.asarray([it["opt_end"]], np.int64),
            "opt_mask": np.ones((1, k), bool)}


def main():
    items = [json.loads(l) for l in (PROTO / "golden" / "items.jsonl").read_text().splitlines()]
    pick = sorted(items, key=lambda it: it["n"])
    pick = [pick[0], pick[len(pick) // 2], pick[-1]]
    for threads in [int(a) for a in sys.argv[1:]] or [1, 4]:
        so = ort.SessionOptions()
        so.intra_op_num_threads = threads
        so.log_severity_level = 3
        s = ort.InferenceSession(MODEL, so, providers=["CPUExecutionProvider"])
        for it in pick:
            f = feed(it)
            for _ in range(3):
                s.run(["logits"], f)
            ts = []
            for _ in range(20):
                t0 = time.perf_counter_ns()
                s.run(["logits"], f)
                ts.append(time.perf_counter_ns() - t0)
            print(f"ort threads={threads} n={it['n']:4d} k={it['k']:2d} median {np.median(ts) / 1e6:7.2f} ms  "
                  f"min {min(ts) / 1e6:7.2f} ms  ({it['id']})")


if __name__ == "__main__":
    main()
