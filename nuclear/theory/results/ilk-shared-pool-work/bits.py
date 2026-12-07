#!/usr/bin/env python3
"""Old kernels against new, bit for bit, on one host: before/ holds m04core.ilk and m05core.ilk as of 3f4041b.

    bits.py                 (from the repository root; needs NumPy, SciPy and a C compiler)

Every tier this CPU has, on one thread and on all: the 20 golden projections of m05core, the golden calls of
m04core's five kernels, and the vector exp on 4 million inputs. Prints the number of differing results.
Recreate before/ with: git archive 3f4041b proto/m04core.ilk proto/m05core.ilk | tar x --strip-components=1 -C before
"""
import ctypes
import importlib.util
import json
import platform
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


new5 = load("new5", ROOT / "proto/m05core.ilk/m05core.py")
old5 = load("old5", HERE / "before/m05core.ilk/m05core.py")
new4 = load("new4", ROOT / "proto/m04core.ilk/m04core.py")
old4 = load("old4", HERE / "before/m04core.ilk/m04core.py")
hooks4 = load("hooks4", ROOT / "proto/m04core.ilk/hooks.py")
TIERS = ["c99"] + (["x86_64_v3"] if new5._has_avx2() else [])


def flat(res):
    if isinstance(res, dict):
        return [a for nu in sorted(res) for a in res[nu]]
    return list(res) if isinstance(res, tuple) else [res]


report = {"host": socket.gethostname(), "machine": platform.machine(), "tiers": TIERS}

m05, eng, ie = new5.setup()
n = bad = 0
for tier in TIERS:
    for nthreads in (1, 0):
        old = old5.Kernel(tier=tier, nthreads=nthreads)
        new = new5.Kernel(tier=tier, nthreads=nthreads)
        for label in new5.golden_cases():
            args = new5.case(label)
            (a, sa), (b, sb) = old.run(m05, eng, ie, *args), new.run(m05, eng, ie, *args)
            n += 1
            bad += np.array(a).tobytes() != np.array(b).tobytes() or sa[:6] != sb[:6]
report["m05_projections"] = {"compared": n, "differ": int(bad)}

m04, calls = new4.setup()
n = bad = 0
for tier in TIERS:
    for nthreads in (1, 0):
        old = old4.Kernels(m04, tier=tier, nthreads=nthreads)
        new = new4.Kernels(m04, tier=tier, nthreads=nthreads)
        for column, indices in hooks4.CASES.items():
            for i in indices:
                for a, b in zip(flat(old.call(column, calls[column][i])), flat(new.call(column, calls[column][i])),
                                strict=True):
                    n += 1
                    bad += a.shape != b.shape or a.tobytes() != b.tobytes()
report["m04_arrays"] = {"compared": n, "differ": int(bad)}

rng = np.random.default_rng(1)
x = np.concatenate([rng.uniform(-750, 0, 2_000_000), rng.uniform(-2, 2, 2_000_000),
                    rng.uniform(0, 700, 100_000)]).astype(np.float32)
cc = ["cc", "-O2", "-ffp-contract=off", "-fno-math-errno", "-shared", "-fPIC", "-pthread"]
n = bad = 0
with tempfile.TemporaryDirectory() as tmp:
    for tier in TIERS:
        out = []
        for name, src, inc in (("old", HERE / "before/m05core.ilk/impl" / tier / "vexp.c",
                                [HERE / "before/m05core.ilk/impl/c99"]),
                               ("new", ROOT / "proto/common.ilk/impl" / tier / "vexp.c",
                                [ROOT / "proto/common.ilk/impl/c99", ROOT / "proto/common.ilk/impl/x86_64_v3"])):
            so = Path(tmp) / f"{name}-{tier}.so"
            subprocess.run([*cc, *[f"-I{d}" for d in inc], "-o", so, src, "-lm"], check=True)
            fn = getattr(ctypes.CDLL(str(so)), f"ilk_vexp__{tier}")
            fn.argtypes, fn.restype = [ctypes.c_void_p, ctypes.c_void_p, ctypes.c_long], None
            w = np.empty(len(x))
            fn(w.ctypes.data, x.ctypes.data, len(x))
            out.append(w)
        n += len(x)
        bad += int((out[0].view(np.int64) != out[1].view(np.int64)).sum())
report["vexp_values"] = {"compared": n, "differ": bad}
print(json.dumps(report))
raise SystemExit(any(v["differ"] for v in report.values() if isinstance(v, dict)))
