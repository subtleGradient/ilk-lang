"""Collect the frozen matrix and make a G35-viewable pre-hit event replay."""
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c
from g35rim import frames, boundaries, geometry
from graze import diagnose, stats


def rank(r):
    return (len(r["longest"]), max((s[3] for s in r["longest"]), default=r["max_d_txy"][0]-1))


def subthreshold(row):
    """Descriptive only: include every loop at the sampled clearance maximum."""
    n, i = row["N"], row["case"]
    a = frames(n, i)
    k = round(8*row["max_d_txy"][1])
    d, loops = boundaries(a[k])
    assert d.max() == row["max_d_txy"][0]
    row["posthoc"] = []
    for loop in loops:
        p = diagnose(n, i, a, k, loop)
        owner = np.asarray(p["ids"])
        p["owner_centre"] = a[k, owner, :2].mean(axis=0).tolist()
        p["cohort"] = p["cohort"][:1]
        row["posthoc"].append(p)
    row["posthoc_area"] = []
    bounds = []
    for j, state in enumerate(a):
        grid, edges = boundaries(state)
        if edges:
            assert all(not span for _, span in c.components(grid >= 1-c.PAD, c.EIGHT))
            row["posthoc_area"].append([j/8, *[geometry(loop, state)[-1] for loop in edges]])
            for loop in edges:
                budget = stats(state, np.unique([arc[0] for arc in loop]))
                if budget["force"] < 0:
                    bounds.append([-budget["force"]/budget["ceiling_at_cm"],
                                   -budget["force"]/budget["ceiling_any_cm"], j/8])
    row["inward_loop_samples"] = len(bounds)
    row["max_demand_over_bound"] = max(bounds) if bounds else None
    row["infeasible_at_cm"] = sum(1 for b in bounds if b[0] >= 1)
    row["infeasible_any_cm"] = sum(1 for b in bounds if b[1] >= 1)


def save(row):
    a = frames(row["N"], row["case"])
    peak = max(row["longest"], key=lambda e: e[3]) if row["longest"] else None
    t, x, y = (peak[0], *peak[4:]) if peak else row["max_d_txy"][1:]
    data = dict(track=np.asarray(row["longest"]), N=row["N"], case=row["case"],
                centre_time=[16, 16, t], clearance_peak=[x, y])
    masks = []
    for k, frame in enumerate(a):
        d = cKDTree(frame[:, :2], boxsize=32).query(c.GRID)[0]
        masks.append(np.packbits((d > 1+c.PAD).reshape(256, 256).T, axis=1))
        if abs(k/8-t) <= 1:
            local = (np.indices((256, 256)).reshape(2, -1).T+.5)/32+12
            clear = cKDTree(frame[:, :2], boxsize=32).query(local)[0]-1
            data[f"zoom{k}"] = np.packbits(clear.reshape(256, 256).T > np.sqrt(2)/64, axis=1)
        if abs(k/8-t) <= 2 and (k-round(t*8)) % 4 == 0:
            z = frame[:, :2]-16
            z -= 32*np.rint(z/32)
            ids = np.flatnonzero(np.abs(z).max(axis=1) <= 6)
            data[f"id{k}"] = ids
            data[f"frame{k}"] = frame[ids, :7]
    np.savez_compressed("graze.npz", masks=np.asarray(masks), **data)
    row["replay"] = "graze.npz"


if __name__ == "__main__":
    rows = [json.loads(Path(f"{n}-{i}.json").read_text())
            for n, count in [(96, 7), (128, 4)] for i in range(count)]
    combined = [r for r in rows if r["case"] in (2, 3, 5, 6)]
    for row in combined:
        subthreshold(row)
    save(max(combined, key=rank))
    print(json.dumps(rows, indent=2, allow_nan=False))
