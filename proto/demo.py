"""Text in, probability distribution out: the interlinear MayaZ-17M primitive next to the onnxruntime reference.
Run: taskset -c 4 .venv-ref/bin/python -I demo.py"""
import sys, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE / "refs" / "mayaz-src" / "src"))
import numpy as np
import mayaz_ctypes as mz
from mayaz.inference import Model as Reference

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
fast = mz.Model()
ref = Reference("/var/lib/shared-models/decision/MayaZ-17M/mayaz_fp32.onnx",
                tokenizer_path="/var/lib/shared-models/decision/MayaZ-17M/tokenizer.json",
                temperatures_path="/var/lib/shared-models/decision/MayaZ-17M/temperatures.json")
for qtype, state, question, options in cases:
    for _ in range(3):
        fast.decide(qtype, state, question, options); ref.decide(qtype, state, question, options)
    t = time.perf_counter(); a = fast.decide(qtype, state, question, options); ta = time.perf_counter() - t
    t = time.perf_counter(); b = ref.decide(qtype, state, question, options); tb = time.perf_counter() - t
    pa = np.array(list(a["probabilities"].values())); pb = np.array(list(b["probabilities"].values()))
    print(f"\n{question}  [{qtype}]")
    for k in a["probabilities"]:
        print(f"   {k:10s} {a['probabilities'][k]:.4f}   (onnxruntime {b['probabilities'][k]:.4f})")
    print(f"   choice {a['choice']!r} · max |dprob| {np.abs(pa - pb).max():.1e} · "
          f"end to end incl. tokenizing: {ta * 1e3:.2f} ms here vs {tb * 1e3:.2f} ms onnxruntime (1 thread)")
