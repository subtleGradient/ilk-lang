"""Why does a start end elsewhere than its v2 receipt?  usage: fastsearch_basin.py COUNT SEED OUT.json

Runs the start in grad mode (v2's identity Hessian at every grid) and warm mode with the exact CPU adjoint, and
evaluates, in double, the gradient and the BFGS descent from the v2 receipt's own accepted point.
"""
import json
import os
import sys

import numpy as np
from scipy.linalg import helmert

import fastsearch as fs
import fastsearch_report as report
import fastsearch_run as fr

count, seed, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
fs.setup()
old = report.receipt(count, seed)
points = np.array(old["points"])
basis = helmert(count)
result = dict(count=count, seed=seed, host=os.uname().nodename, receipt_E=old["E"], receipt_grid=old["grid"], runs={})
for order in (20, 28, 40):
    e, g, _ = fs.value_and_gradient(points, (order,) * 3)
    result["runs"][f"v2 point, grid {order}"] = dict(E=e, max_gradient=float(abs(basis @ g).max()))
    print(order, result["runs"][f"v2 point, grid {order}"], flush=True)
moved, fit, _ = fr.search(points, (28,) * 3, 100, None, "cpu")
result["runs"]["BFGS from the v2 point, grid 28"] = dict(fit, E=fs.energy(moved, (28,) * 3))
print(result["runs"]["BFGS from the v2 point, grid 28"], flush=True)
for mode in ("grad", "warm"):
    levels = []
    best = fr.run_start(count, seed, mode, "cpu", lambda **row: levels.append(row))
    trace = [dict(orders=r["orders"], iterations=r["fit"]["iterations"], E=r["evaluation"]["E_LOCV4"])
             for r in levels if "fit" in r]
    result["runs"][mode] = dict(E=best and best["E_LOCV4"], levels=trace)
    print(mode, result["runs"][mode], flush=True)
    json.dump(result, open(out, "w"), indent=1)
