"""Measure a cake G35 refinement trajectory, one frame at a time."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c
from g35 import events, rank


def grid(m):
    return (np.indices((m, m)).reshape(2, -1).T + .5)*(32/m)


tiles = grid(64)
grids = {q: grid(32*q) for q in (8, 16)}


def detect(tree, upper, q, a, check):
    # Reconfigure the original detector for one pitch, consuming events
    # before changing its globals again. Nearest distance is 1-Lipschitz:
    # even the far corner of an omitted tile cannot enter the envelope.
    c.M, c.P, c.PAD, c.GRID = 32*q, 1/q, 1/(q*np.sqrt(2)), grids[q]
    side = q//2
    d = upper.reshape(64, 64).repeat(side, 0).repeat(side, 1).ravel()
    keep = d >= 1-c.PAD
    d[keep] = tree.query(c.GRID[keep])[0]
    if check:
        full = tree.query(c.GRID)[0]
        assert np.array_equal(d >= 1-c.PAD, full >= 1-c.PAD)
        assert np.array_equal(d[keep], full[keep])
    return d.max(), list(events(d, a))


def summary(tracks):
    if not tracks:
        return dict(count=0)
    best = max(tracks, key=rank)
    return dict(count=len(tracks), start=best[0][0], end=best[-1][0],
                duration=rank(best)[0], peak=max(best, key=lambda e: e[3]),
                mean_spin=np.mean([e[2] for e in best]))


def analyse(n, rate):
    folder = Path(f"{n}-{rate}")
    speed = (folder/"speed").read_text().splitlines()
    hit = None
    if len(speed) == 2:
        tag, t, i, v = speed[0].split()
        assert tag == "hit" and float(v) >= 1
        hit = [float(t), int(i), float(v)]
    else:
        assert len(speed) == 1 and float(speed[0]) < 1
    sha = hashlib.sha256()
    tracks = {(q, hz): [] for q in grids for hz in (8, 32)}
    prev = {key: [] for key in tracks}
    energy, bulk = [], []
    mass = 1024*np.exp(-.34)
    final_upper = {}
    with (folder/"frames").open("rb") as f:
        for k in range(321):
            raw = f.read(n*n*64)
            sha.update(raw)
            a = np.frombuffer(raw, np.float64).reshape(n*n, 8)
            u, v, r = a[:, 2:5].T
            if not np.isfinite(a).all() or not (r > 0).all():
                raise ValueError((folder, k, "nonfinite state or invalid density"))
            if k == 0:
                launch = np.hypot(u, v).max()
                assert launch < 1 and np.count_nonzero(u)*16 == n*n*3
                assert np.array_equal(u, np.where((abs(a[:, 0]-16) < 8) &
                                                  (abs(a[:, 1]-16) < 6),
                                                  np.sign(a[:, 0]-16)*.45, 0))
                rho0 = r.mean()
            energy.append(mass*np.mean((u*u+v*v)/2+np.exp(.5)-(1.5+np.log(r))/r))
            bulk.append(np.mean(r >= np.exp(-.5)))
            tree = cKDTree(a[:, :2], boxsize=32)
            upper = tree.query(tiles)[0] + .5/np.sqrt(2)
            for q in grids:
                bound, current = detect(tree, upper, q, a, k in (160, 224, 304))
                final_upper[q] = bound+c.PAD
                for hz in (8, 32):
                    if k % (32//hz) == 0:
                        key = q, hz
                        prev[key] = c.link(tracks[key], prev[key], current, k/32)
        assert not f.read(1)
    return dict(N=n, rate=rate, sha256=sha.hexdigest(), launch=launch,
                first_sonic=hit, peak_speed=max(launch, float(speed[-1])),
                rho0=rho0, E0=energy[0], min_bulk=min(bulk),
                max_rel_error=max(abs(np.array(energy)-energy[0]))/energy[0],
                final_d_upper=final_upper,
                detectors=[dict(pitch_den=q, sample_rate=hz, **summary(ts))
                           for (q, hz), ts in tracks.items()])


if __name__ == "__main__":
    print(json.dumps(analyse(*map(int, sys.argv[1:])), indent=2, allow_nan=False))
