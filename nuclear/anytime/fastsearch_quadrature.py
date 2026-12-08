"""Euler-quadrature error of E_LOCV4 against frame and orders, on the v2 best shapes (label-free). Writes JSON."""
import json
import os
import sys

import numpy as np
from scipy.spatial.transform import Rotation

import fastsearch as fs
from fastsearch_run import RESULTS_DIR, evaluate_orders, long_axis_z

rows = []
for core in ("magnesium", "sulfur"):
    best = json.loads((RESULTS_DIR / f"alpha-shape-gen-v2-{core}/checkpoint-08.json").read_text())["cores"][0]["best"]
    points = np.array(best["points"])
    fs.setup()
    reference = evaluate_orders(long_axis_z(points), (32, 32, 32))["E_LOCV4"]
    frames = {"random": Rotation.random(random_state=1).apply(points - points.mean(0)), "long-axis-z": long_axis_z(points)}
    for frame, p in frames.items():
        for orders in [(10, 10, 10), (7, 14, 9), (14, 14, 14), (9, 14, 16), (20, 20, 20)]:
            r = evaluate_orders(p, orders)
            rows.append(dict(core=core, frame=frame, orders=orders, error_MeV=r["E_LOCV4"] - reference,
                             representatives=r["reps"]))
            print(rows[-1], flush=True)
    rows.append(dict(core=core, reference_orders=[32, 32, 32], E_LOCV4=reference))
json.dump(dict(host=os.uname().nodename, rows=rows), open(sys.argv[1], "w"), indent=1)
