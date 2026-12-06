#!/usr/bin/env python3
# demo: text in, probability distribution out. ARGS: QUESTION OPTION... [--state TEXT] [--type T] [--engine E]
"""decide: one decision from text, on the primitive this machine's platform folder holds.

    bin/mayaz decide                                       a worked example
    bin/mayaz decide "Which team should handle this?" billing="charges, refunds" technical="bugs, outages" \\
        --state "Charged twice after the plan upgrade"
    bin/mayaz decide "Is it safe to tag the release?" true false --type noul --state "All 412 tests pass"

An option is KEY or KEY=DESCRIPTION. --type is choice (default), noul (true/false questions) or score (an ordinal
scale, keys 0..n). --engine is cpu, gpu, auto or npu (default: auto where the GPU tier works here, else cpu; npu is
the fp16 Neural Engine path, opt-in, logits within about 1e-2 of the others). The time is
end to end: tokenizing, rendering, the primitive and the calibrated softmax, median of 20 calls.
When a worker (`bin/mayaz serve`) keeps this engine's model loaded with the same weights, decide uses it ("via
worker"; the time then includes the socket round trip); --no-worker loads a model in this process instead.
"""
import os
import sys

if "MAYAZ_BIN" not in os.environ:       # not started by bin/mayaz: let it pick the binaries and the Python
    runner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "mayaz")
    os.execv(runner, [runner, "decide", *sys.argv[1:]])

import argparse
import json
import statistics
import time
from pathlib import Path

sys.path.insert(0, str(Path(os.environ["MAYAZ_PKG"]).parent))
import mayaz_ctypes as mz  # noqa: E402

EXAMPLE = ("Which team should handle this ticket?",
           ["billing=charges, invoices, refunds", "technical=bugs, outages, integrations",
            "sales=upgrades, quotes, new contracts", "security=account takeover, suspicious access"],
           "Customer says the invoice total is wrong after the plan upgrade; they were charged twice.")

ap = argparse.ArgumentParser(prog="decide", description=__doc__.split("\n")[0],
                             formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__.split("\n", 1)[1])
ap.add_argument("question", nargs="?")
ap.add_argument("options", nargs="*", help="KEY or KEY=DESCRIPTION, at least two")
ap.add_argument("--state", help="the context the question is about")
ap.add_argument("--type", default="choice", choices=["choice", "noul", "score"])
ap.add_argument("--engine", choices=["cpu", "gpu", "auto", "npu"])
ap.add_argument("--json", action="store_true", help="emit one JSON decision without benchmarking")
ap.add_argument("--no-worker", action="store_true", help="don't use a running `serve` worker")
a = ap.parse_args()
if a.question is None:
    a.question, a.options, a.state = EXAMPLE
    if not a.json:
        print("(no question given: a worked example; `decide --help` for your own)\n")
if len(a.options) < 2:
    ap.error("give at least two options")
gpu, npu = os.environ.get("MAYAZ_GPU"), os.environ.get("MAYAZ_NPU")
engine = a.engine or ("auto" if gpu else "cpu")
tier = {"cpu": None, "gpu": gpu, "auto": gpu, "npu": npu}[engine]
if engine != "cpu" and not tier:
    ap.error(f"no usable {'NPU' if engine == 'npu' else 'GPU'} tier on this machine, so no {engine} engine")

options = [(key, desc if sep else None) for key, sep, desc in (o.partition("=") for o in a.options)]
keys = {key for key, _ in options}
if "" in keys or len(keys) != len(options):
    ap.error("option keys must be nonempty and unique")

import mayaz_resident  # noqa: E402

m = None if a.no_worker else mayaz_resident.connect(engine)
via = " · via worker" if m else ""
m = m or mz.Model(engine=engine)
try:
    res = m.decide(a.type, a.state, a.question, options)
    if a.json:
        print(json.dumps(res, allow_nan=False))
        sys.exit(0)
    for _ in range(3):
        m.decide(a.type, a.state, a.question, options)
    ts = []
    for _ in range(20):
        t = time.perf_counter()
        m.decide(a.type, a.state, a.question, options)
        ts.append(time.perf_counter() - t)
finally:
    m.close()

platform = Path(os.environ["MAYAZ_BIN"]).name
print(f"{a.question}   [{a.type} · engine {engine}{' (' + tier + ')' if tier else ''} · {platform}{via}]")
if a.state:
    print(f"   given: {a.state}")
width = max(len(k) for k, _ in options)
for k, p in sorted(res["probabilities"].items(), key=lambda kv: -kv[1]):
    print(f"   {k:<{width}}  {p:6.4f}  {'█' * round(p * 40)}")
print(f"   → {res['choice']} (confidence {res['confidence']:.2f}) · {statistics.median(ts) * 1e3:.2f} ms end to end, "
      f"median of 20, tokenizing included")
