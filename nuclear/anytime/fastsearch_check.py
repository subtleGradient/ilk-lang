"""Gradient fidelity: adjoint vs central differences of the unmodified m05core energy, and its cost."""
import json
import os
import sys
import time

import numpy as np

import fastsearch as fs
from alpha_shape_gen_v2 import start_points

records = []
for count, seed, orders in [(4, 1, (10, 10, 10)), (6, 0, (10, 10, 10)), (6, 3, (9, 14, 11)), (8, 2, (9, 14, 11)),
                            (8, 5, (10, 10, 10)), (7, 1, (9, 14, 11))]:
    p = start_points(count, seed)
    p = p - p.mean(0)
    t = time.perf_counter()
    e0 = fs.energy(p, orders)
    te = time.perf_counter() - t
    t = time.perf_counter()
    e1, g, reps = fs.value_and_gradient(p, orders)
    tg = time.perf_counter() - t
    num = np.zeros_like(p)
    h = 1e-5
    for i in range(count):
        for k in range(3):
            a, b = p.copy(), p.copy()
            a[i, k] += h
            b[i, k] -= h
            num[i, k] = (fs.energy(a, orders) - fs.energy(b, orders)) / (2 * h)
    num -= num.mean(0)
    g -= g.mean(0)
    rec = dict(count=count, seed=seed, orders=orders, E=e0, dE_value=e1 - e0, max_grad=float(abs(num).max()),
               max_error=float(abs(g - num).max()), energy_s=te, gradient_s=tg, cost_ratio=tg / te, reps=reps)
    print(json.dumps(rec), flush=True)
    records.append(rec)
if len(sys.argv) > 1:
    json.dump(dict(host=os.uname().nodename, threads=os.getenv("M05CORE_THREADS"), cases=records),
              open(sys.argv[1], "w"), indent=1)
