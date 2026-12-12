"""Collect compact JSONL, validate selection and print late comparisons."""
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree


def microstructure(path):
    """Post-screen diagnostic: compare nearest parcel spacing with initial pitch."""
    n = int(path.parent.name.split("-")[0])
    with (path.parent/"frames").open("rb") as f:
        start = np.fromfile(f, dtype=np.float64, count=8*n*n).reshape(-1, 8)
        f.seek(-64*n*n, 2)
        end = np.fromfile(f, dtype=np.float64).reshape(-1, 8)
    xy = end[:, :2]
    spacing = cKDTree(xy, boxsize=20).query(xy, k=2)[0][:, 1]*n/20
    return dict(initial_acceleration_max=np.linalg.norm(start[:, 5:7], axis=1).max(),
                median_nn_pitch=np.median(spacing), fraction_nn_below_half=np.mean(spacing<.5))


def rank(row):
    _, _, rho, u, _ = row["name"].split("-")
    return bool(row["best"]), row["longest"], row["dmax"], -float(u), -float(rho)


def validate(rows, drives, densities, optional=False):
    screen = [rows[f"60-3-{rho}-{u}-32"] for u in drives for rho in densities]
    eligible = [r for r in screen if not optional or r["longest"] >= 12]
    if not eligible:
        print("No late block triggered", drives)
        return
    win = max(eligible, key=rank)
    _, _, rho, u, _ = win["name"].split("-")
    pairs, controls = [], []
    for n in (60, 80):
        for mode in (3, 4, 1, 2, 0):
            row = rows[f"{n}-{mode}-{rho}-{u}-48"]
            (pairs if mode >= 3 else controls).append(row)
        controls.append(rows[f"{n}-3-1-{u}-48"])
    areas = [r["best"] for r in pairs]
    print(win["name"], "late areas", areas, "controls", [r["best"] for r in controls])
    print("collision-specific pass", all(r["books"] for r in pairs+controls)
          and min(areas)>0 and max(areas)<=2*min(areas) and not any(r["best"] for r in controls))


rows = {}
with Path("dilate2.jsonl").open("w") as out:
    for path in sorted(Path(".").glob("*-*/score.json")):
        row = json.loads(path.read_text())
        row.update(microstructure(path))
        rows[row["name"]] = row
        print(json.dumps(row, separators=(",", ":"), allow_nan=False), file=out)
        print(row["name"], *(round(row[k], 5) for k in
              ("dmax", "tmax", "dend", "dlate_min", "witness", "longest", "best")),
              round(row["final"]["bulk"], 4), row["books"])
validate(rows, [".65", "1.15"], [".49", ".55", ".59"])
validate(rows, [".12", ".30"], [".49", ".52", ".55"], True)
