"""Collect matched diagnostics; check orientation and compare last safe rim."""
import json
from pathlib import Path

import numpy as np

import g35rim as g


def collect(n, i):
    prefix = f"{n}-{i}"
    row = json.loads(Path(prefix+".json").read_text())
    a = g.frames(n, i)
    prev = np.fromfile(prefix+".hit", count=n*n*8).reshape(-1, 8)
    _, loops = g.boundaries(prev)
    for loop in loops:
        ids, _, _, chord, area = g.geometry(loop, prev)
        assert area > 0
        # Constant field around the oriented rim has zero circulation.
        np.testing.assert_allclose(chord.sum(axis=0), 0, atol=1e-11)
        row["hit"]["safe_dA_dt"] = float(np.sum(prev[ids, 2]*chord[:, 1]-prev[ids, 3]*chord[:, 0]))
        for p in row["hit"]["parcels"]:
            select = ids == p["id"]
            if select.any():
                vx, vy = p["v"]
                p["outward_normal_speed"] = float(np.sum(vx*chord[select, 1]-vy*chord[select, 0])/p["arc_length"])
    if n == 96:
        orig = next(r for r in json.loads(Path("g35.json").read_text())
                    if r["N"] == n and r["case"] == i)
        assert orig["first_sonic"] == [row["hit"][k] for k in ("t", "first_id", "speed")]
        np.testing.assert_allclose([r["t"] for r in row["samples"]], [r[0] for r in orig["longest"]])
        if i != 4:
            np.testing.assert_allclose([r["annulus"]["actual"] for r in row["samples"]],
                                       [r[2] for r in orig["longest"]], atol=1e-12, rtol=0)
    # Independently differentiate geometric area under instantaneous velocities.
    # This epsilon is only the time increment for a convergence check.
    peak = next(r for r in row["samples"] if r["t"] == row["peak"])
    state = a[round(8*row["peak"])]
    slopes = []
    for h in (.001, .0001):
        areas = []
        for sign in (-1, 1):
            test = state.copy()
            test[:, :2] = (state[:, :2]+sign*h*state[:, 2:4]) % 32
            _, loops = g.boundaries(test)
            areas.append(sum(g.geometry(loop, test)[-1] for loop in loops))
        slopes.append((areas[1]-areas[0])/(2*h))
    row["peak_area_slopes"] = slopes
    return row


if __name__ == "__main__":
    print(json.dumps([collect(n, i) for n, i in [(96, 4), (96, 5), (96, 6), (128, 4), (128, 5)]],
                     allow_nan=False, indent=2))
