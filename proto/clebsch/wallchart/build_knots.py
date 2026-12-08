"""Build data/knots.json: the vortex lines of the clebsch knot solutions, for the wall chart.

    uv run --no-project --with numpy python proto/clebsch/wallchart/build_knots.py     # a few seconds; light

The only shapes the chart draws come from here: steady states of the asymmetric-metric-tensor (Clebsch) fluid,
Lagrangian energy, zeta = 0.04, gamma = 0 (see ../README.md for the changes we made to the paper to get it).
No quantum-mechanical or cluster model contributes.

In this fluid lambda and beta are coordinates on a sphere (the unit field n), so a curve on which n is constant is
a vortex line. Two such curves are traced for each state, with marching tetrahedra on the stored lattice field:
  core  n = -e3, the point opposite the vacuum
  link  n = +e1
The two sets of lines link each other Q times (Q = Hopf charge). That number is recomputed here from the traced
curves (Gauss integral) and written beside the lattice charge, as a check on the tracing.
"""
import hashlib
import json
import math
from itertools import permutations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
RUN = "20261208-011343"
THEORY = "z0.04-g0"
OUT = HERE / "data" / "knots.json"

# the six tetrahedra of a cube that share its main diagonal
TETS = []
for axes in permutations(range(3)):
    corner, tet = [0, 0, 0], [(0, 0, 0)]
    for a in axes:
        corner[a] = 1
        tet.append(tuple(corner))
    TETS.append(tet)


def trace(n, target):
    """Closed, oriented polylines (lattice index units) on which the field n (3, N, N, N) points along `target`."""
    p = np.array(target, float)
    p /= np.linalg.norm(p)
    e1 = np.cross(p, [0.0, 0.0, 1.0] if abs(p[2]) < 0.9 else [1.0, 0.0, 0.0])
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(p, e1)
    u, v, w = (np.einsum("i,ixyz->xyz", e, n) for e in (e1, e2, p))
    N = u.shape[0]

    def spread(f, op):
        out = f[:-1, :-1, :-1]
        for dx in (0, 1):
            for dy in (0, 1):
                for dz in (0, 1):
                    out = op(out, f[dx:N - 1 + dx, dy:N - 1 + dy, dz:N - 1 + dz])
        return out

    wanted = (spread(u, np.minimum) < 0) & (spread(u, np.maximum) > 0) & (spread(v, np.minimum) < 0) \
        & (spread(v, np.maximum) > 0) & (spread(w, np.maximum) > 0.3)
    points, nxt = {}, {}
    for cell in np.argwhere(wanted):
        for tet in TETS:
            idx = [tuple(cell + np.array(o)) for o in tet]
            if max(w[i] for i in idx) <= 0:
                continue
            hits = []
            for skip in range(4):
                face = [idx[k] for k in range(4) if k != skip]
                m = np.array([[u[i] for i in face], [v[i] for i in face], [1.0, 1.0, 1.0]])
                if abs(np.linalg.det(m)) < 1e-14:
                    continue
                bary = np.linalg.solve(m, [0.0, 0.0, 1.0])
                if bary.min() < -1e-10 or sum(bary[k] * w[face[k]] for k in range(3)) <= 0:
                    continue
                key = tuple(sorted(tuple(int(c) for c in i) for i in face))
                points[key] = sum(bary[k] * np.array(face[k], float) for k in range(3))
                hits.append(key)
            if len(hits) != 2:
                continue
            # orient along grad u x grad v, so every line carries the same sense (needed for the linking number)
            edges = np.array([np.subtract(idx[k], idx[0]) for k in (1, 2, 3)], float)
            gu = np.linalg.solve(edges, [u[idx[k]] - u[idx[0]] for k in (1, 2, 3)])
            gv = np.linalg.solve(edges, [v[idx[k]] - v[idx[0]] for k in (1, 2, 3)])
            a, b = hits
            if np.dot(points[b] - points[a], np.cross(gu, gv)) < 0:
                a, b = b, a
            nxt[a] = b
    loops, used = [], set()
    for start in nxt:
        if start in used:
            continue
        loop, k = [], start
        while k in nxt and k not in used:
            used.add(k)
            loop.append(points[k])
            k = nxt[k]
        if k == start and len(loop) > 8:
            loops.append(np.array(loop))
    return loops


def resample(loop, spacing):
    """Light smoothing, then points evenly spaced by arc length."""
    for _ in range(4):
        loop = 0.5 * loop + 0.25 * (np.roll(loop, 1, axis=0) + np.roll(loop, -1, axis=0))
    closed = np.vstack([loop, loop[:1]])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(closed, axis=0), axis=1))])
    count = max(24, int(round(s[-1] / spacing)))
    at = np.linspace(0, s[-1], count, endpoint=False)
    return np.stack([np.interp(at, s, closed[:, k]) for k in range(3)], axis=1)


def linking(a_loops, b_loops):
    """Gauss linking number of two sets of closed polylines."""
    total = 0.0
    for a in a_loops:
        da, ma = np.roll(a, -1, axis=0) - a, 0.5 * (np.roll(a, -1, axis=0) + a)
        for b in b_loops:
            db, mb = np.roll(b, -1, axis=0) - b, 0.5 * (np.roll(b, -1, axis=0) + b)
            r = ma[:, None, :] - mb[None, :, :]
            cross = np.cross(da[:, None, :], db[None, :, :])
            total += float((np.einsum("ijk,ijk->ij", r, cross) / np.linalg.norm(r, axis=2) ** 3).sum())
    return total / (4 * math.pi)


def main():
    run = json.loads((HERE.parent / "runs" / f"{RUN}.json").read_text())
    path = HERE.parent / "runs" / f"{RUN}-fields.npz"
    fields = np.load(path)["fields"]
    h = run["args"]["hq"] / 1024
    states = {}
    for i, r in enumerate(run["rows"]):
        if r["theory"] != THEORY or r["A"] in states:
            continue
        if not all(math.isfinite(r[k]) for k in ("E", "Q", "r_rms", "edge")) or abs(r["Q"] - r["A"]) > 0.35 * r["A"] or r["edge"] > 0.01:
            continue
        n = fields[i].astype(float)
        core = [resample(l, 1.5) for l in trace(n, (0.021, 0.013, -1.0))]   # a hair off the axis: no exact zeros
        link = [resample(l, 1.5) for l in trace(n, (1.0, 0.017, 0.011))]
        if not core or not link:
            print(f"A={r['A']}: no closed vortex line found, skipped")
            continue
        number = linking(core, link)
        # principal frame of the core line, its flattest direction upright; a rotation only, so handedness is kept
        pts = np.vstack(core)
        centre = pts.mean(axis=0)
        _, _, axes = np.linalg.svd(pts - centre, full_matrices=False)
        if np.linalg.det(axes) < 0:
            axes[0] *= -1
        turn = lambda loops: [(l - centre) @ axes.T for l in loops]
        core, link = turn(core), turn(link)
        radius = max(np.linalg.norm(l, axis=1).max() for l in core + link)
        out = lambda loops: [[[round(float(c / radius), 3) for c in p] for p in l] for l in loops]
        holding = sum(1 for s in run["rows"] if s["theory"] == THEORY and s["A"] == r["A"] and math.isfinite(s["Q"])
                      and abs(s["Q"] - s["A"]) <= 0.35 * s["A"] and s["edge"] <= 0.01)
        states[r["A"]] = {
            "core": out(core), "link": out(link), "linking": round(number, 3), "Q": round(r["Q"], 4),
            "E_norm": round(r["E_norm"], 5), "r_rms": round(r["r_rms"], 4), "radius_units": round(float(radius * h), 3),
            "row": i, "seed": r["seed"], "seeds_holding_charge": f"{holding}/{run['args']['seeds']}",
        }
        print(f"A={r['A']}: Q={r['Q']:.3f}  linking from the traced lines {number:+.3f}  "
              f"core loops {len(core)}, link loops {len(link)}")
    OUT.write_text(json.dumps({
        "schema": "knots-v1", "generated_by": "proto/clebsch/wallchart/build_knots.py",
        "source": {"run": RUN, "theory": THEORY, "lattice_h": h, "N": run["args"]["N"],
                   "fields_sha256": hashlib.sha256(path.read_bytes()).hexdigest()},
        "states": states,
    }, separators=(",", ":")) + "\n")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
