#!/usr/bin/env python3
# demo: three text decisions next to the onnxruntime reference: probabilities and end-to-end time (needs onnxruntime)
"""compare: text in, probability distribution out, on this platform's primitive and on the MayaZ reference
(onnxruntime fp32, the reference server's session settings: one thread, memory arena off). Times are end to end,
tokenizing included, median of 20 calls each."""
import os
import sys

if "MAYAZ_BIN" not in os.environ:       # not started by bin/mayaz: let it pick the binaries and the Python
    runner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "mayaz")
    os.execv(runner, [runner, "compare", *sys.argv[1:]])

import statistics
import time
from pathlib import Path

root = Path(os.environ["MAYAZ_PKG"]).parent
sys.path[:0] = [str(root), str(root / "refs" / "mayaz-src" / "src")]
import numpy as np  # noqa: E402
import mayaz_ctypes as mz  # noqa: E402

try:
    from mayaz.inference import Model as Reference
except ImportError as e:
    raise SystemExit(f"compare: the reference needs onnxruntime ({e}); `decide` runs without it")

cases = [
    ("choice", {"ticket": "Customer says the invoice total is wrong after the plan upgrade; they were charged twice.",
                "plan": "pro", "tenure_months": 14},
     "Which team should handle this ticket?",
     [("billing", "charges, invoices, refunds"), ("technical", "bugs, outages, integrations"),
      ("sales", "upgrades, quotes, new contracts"), ("security", "account takeover, suspicious access")]),
    ("noul", "The build passed on the main branch, all 412 tests are green, and the release checklist is signed.",
     "Is it safe to tag the release?", [("true", None), ("false", None)]),
    ("score", "Server CPU at 97% for 40 minutes, error rate rising from 0.1% to 4%, checkout requests timing out.",
     "How urgent is this incident?", [("0", "Routine"), ("1", "Soon"), ("2", "Urgent"), ("3", "Critical, page now")]),
]


def median_ms(f, n=20):
    for _ in range(3):
        f()
    ts = []
    for _ in range(n):
        t = time.perf_counter()
        f()
        ts.append(time.perf_counter() - t)
    return statistics.median(ts) * 1e3


fast = mz.Model()
ref = Reference(str(mz.MODEL_DIR / "mayaz_fp32.onnx"), tokenizer_path=str(mz.MODEL_DIR / "tokenizer.json"),
                temperatures_path=str(mz.MODEL_DIR / "temperatures.json"))
print(f"platform {Path(os.environ['MAYAZ_BIN']).name}, engine cpu")
for qtype, state, question, options in cases:
    a = fast.decide(qtype, state, question, options)
    b = ref.decide(qtype, state, question, options)
    ta = median_ms(lambda: fast.decide(qtype, state, question, options))
    tb = median_ms(lambda: ref.decide(qtype, state, question, options))
    pa = np.array(list(a["probabilities"].values()))
    pb = np.array(list(b["probabilities"].values()))
    print(f"\n{question}  [{qtype}]")
    for k in a["probabilities"]:
        print(f"   {k:10s} {a['probabilities'][k]:.4f}   (onnxruntime {b['probabilities'][k]:.4f})")
    print(f"   choice {a['choice']!r} · max |dprob| {np.abs(pa - pb).max():.1e} · "
          f"{ta:.2f} ms here vs {tb:.2f} ms for the reference")
fast.close()
