"""Collect G35 receipt and compact, directly playable vacuum replays."""
import json
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c


def rank(row):
    return (row["duration"] if row["longest"] else -1,
            max((e[3] for e in row["longest"]), default=row["max_d"]-1))


def replay(row):
    n, case = row["N"], row["case"]
    peak = max(row["longest"], key=lambda z: z[3])
    path = f"g35-{n}-{case}.npz"
    data = dict(peak=np.array(peak), track=np.array(row["longest"]))
    masks = []
    with open(f"{n}-{case}.bin", "rb") as f:
        for k in range(129):
            a = np.fromfile(f, np.float64, n*n*8).reshape(-1, 8)
            d = cKDTree(a[:, :2], boxsize=32).query(c.GRID)[0]
            masks.append(np.packbits((d > 1+c.PAD).reshape(256, 256).T, axis=1))
            # Exact local phase-space cutouts. The inner 10x10 square
            # has a full kernel radius of context on every side.
            if abs(k/8-peak[0]) <= 2 and (k-round(peak[0]*8)) % 4 == 0:
                delta = a[:, :2]-peak[4:6]
                delta -= 32*np.rint(delta/32)
                inside = np.max(abs(delta), axis=1) <= 6
                data[f"frame{k}"] = a[inside, :5]
                data[f"id{k}"] = np.flatnonzero(inside)
    np.savez_compressed(path, masks=np.array(masks), **data)
    row["replay"] = path


if __name__ == "__main__":
    rows = [json.loads(Path(f"{n}-{i}.json").read_text())
            for n, cases in [(96, range(4)), (128, range(3)), (96, range(4, 8))]
            for i in cases]
    for r in rows:
        prefix = Path(f"{r['N']}-{r['case']}")
        speed = prefix.with_suffix(".speed").read_text().splitlines()
        assert float(speed[-1]) == r["post_launch_peak"]
        if len(speed) == 2:
            _, time, parcel, value = speed[0].split()
            r["first_sonic"] = [float(time), int(parcel), float(value)]
        else:
            assert r["post_launch_peak"] < 1
            r["first_sonic"] = None
        if r["case"] in (4, 5, 6):
            r["post_track"] = []
            with prefix.with_suffix(".bin").open("rb") as f:
                for k in (77, 78):
                    f.seek(k*96*96*64)
                    a = np.fromfile(f, np.float64, 96*96*8).reshape(-1, 8)
                    d = cKDTree(a[:, :2], boxsize=32).query(c.GRID)[0]
                    r["post_track"].append([k/8, d.max(), np.sum(d > 1+c.PAD)*c.P**2])
    overall = max(rows, key=rank)
    shear = max((r for r in rows if r["S"] and r["U"]), key=rank)
    replay(overall)
    if shear is not overall:
        replay(shear)
    replay(next(r for r in rows if r["case"] == 5))
    print(json.dumps(rows, indent=2, allow_nan=False))
