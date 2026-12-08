#!/usr/bin/env python3
"""Time and dump the A = 7 mirror block of upstream M04 (OURS; upstream file read-only).

Runs M04's own main() source truncated at runtime (no edits under repos/):
  cut A: just before `cfgs_7li, cfgs_7be = [], []`   (checks, 8Be/Hoyle, 2H/3H/3He)
  cut B: just before `cfgs_6_int, cfgs_6_ext = [], []` (cut A + the 7Li/7Be GCM + B(M1) formulas)
Marginal A = 7 cost = wall(B) - wall(A). Both truncations return main()'s locals.
"""
import argparse
import importlib.util
import inspect
import json
import platform
import resource
import sys
import textwrap
import time

import numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from m04_two_revision import UPSTREAM  # noqa: E402


def truncated_main(mod, marker):
    src = inspect.getsource(mod.main)
    i = src.index(marker)
    body = src[:i] + "    return locals()\n"
    ns = {}
    exec(compile(textwrap.dedent(body), mod.__file__ + f"<truncated:{marker.strip()}>", "exec"),
         mod.__dict__, ns)
    return ns["main"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--m04", default=UPSTREAM)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    spec = importlib.util.spec_from_file_location("m04", a.m04)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    res = {"host": platform.node(), "machine": platform.machine(), "python": platform.python_version(),
           "numpy": np.__version__,
           "upstream_sha256": __import__("hashlib").sha256(open(a.m04, "rb").read()).hexdigest(),
           "started_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    for tag, marker in (("A", "    cfgs_7li, cfgs_7be = [], []"), ("B", "    cfgs_6_int, cfgs_6_ext = [], []")):
        f = truncated_main(mod, marker)
        t0 = time.time()
        L = f()
        res[f"wall_{tag}_s"] = time.time() - t0
        if tag == "B":
            keys = ["e_4he", "e_3h", "e_3he", "e_2h", "e7li", "e7li_x", "e7be", "e7be_x", "re7li", "re7be",
                    "bm1_7li", "bm1_7be", "tau_7li_fs", "mu_7li_emp", "mu_7be_emp"]
            res["values"] = {k: float(np.real(L[k])) for k in keys}
            res["n_cfgs_7li"] = len(L["cfgs_7li"])
    res["wall_a7_marginal_s"] = res["wall_B_s"] - res["wall_A_s"]
    ru = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    res["peak_rss_MiB"] = ru / (1024.0 * (1024 if sys.platform == "darwin" else 1))
    json.dump(res, open(a.out, "w"), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
