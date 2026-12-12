"""Stream a native cohere2 trajectory from stdin. See COHERE2.md."""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

L, M = 32, 256
P = L / M
PAD = P / np.sqrt(2)
GRID = (np.indices((M, M)).reshape(2, -1).T + .5) * P
FOUR = [(1, 0), (-1, 0), (0, 1), (0, -1)]
EIGHT = FOUR + [(i, j) for i in (-1, 1) for j in (-1, 1)]


def components(mask, steps):
    """Torus flood with a lift; inconsistent lifts imply nonzero winding."""
    unseen = set(np.flatnonzero(mask).tolist())
    while unseen:
        root = unseen.pop()
        lift = {root: divmod(root, M)}
        todo = [root]
        winds = False
        while todo:
            x, y = lift[todo.pop()]
            for dx, dy in steps:
                u, v = x + dx, y + dy
                k = (u % M) * M + v % M
                if k in unseen:
                    unseen.remove(k)
                    lift[k] = (u, v)
                    todo.append(k)
                elif k in lift and lift[k] != (u, v):
                    winds = True
        extent = np.ptp(list(lift.values()), axis=0) + 1
        yield set(lift), bool(winds or extent.max() >= M // 2)


def holes(d, a):
    excluded = set()
    for pixels, spans in components(d >= 1 - PAD, EIGHT):
        if spans:
            excluded.update(pixels)
    for pixels, _ in components(d > 1 + PAD, FOUR):
        if pixels & excluded or len(pixels) * P**2 < np.pi:
            continue
        peak = max(pixels, key=lambda k: (d[k], -k))
        if d[peak] < 2:
            continue
        delta = a[:, :2] - GRID[peak]
        delta -= L * np.rint(delta / L)
        r = np.linalg.norm(delta, axis=1)
        band = r <= r.min() + 2
        x, y = delta[band].T
        u, v = a[band, 2:4].T
        spin = np.mean((x * v - y * u) / r[band])
        yield pixels, [len(pixels) * P**2, spin, d[peak] - 1, *GRID[peak]]


def link(tracks, prev, current, t):
    links = [[i for old, i in prev if pixels & old] for pixels, _ in current]
    out = []
    for (pixels, event), ids in zip(current, links):
        if len(ids) == 1 and sum(ids[0] in group for group in links) == 1:
            i = ids[0]
        else:
            i = len(tracks)
            tracks.append([])
        tracks[i].append([t, *event])
        out.append((pixels, i))
    return out


def stable(track):
    if len(track) < 49 or track[-1][0] != 32:
        return False
    area, spin = np.array(track[-49:]).T[1:3]
    return bool(area.max() <= 2 * area.min() and (spin.min() >= .25 or spin.max() <= -.25))


def analyse(n, case, stream):
    sha = hashlib.sha256()
    out = dict(N=n, case=case, dt=1/(64 if n == 96 else 96), mass=L**2)
    energies, momentum, maxima, bulk = [], [], [], []
    tracks, prev = [], []
    possible = witness = 0
    for frame in range(129):
        raw = stream.read(n*n*64)
        if len(raw) != n*n*64:
            raise EOFError((n, case, frame))
        sha.update(raw)
        a = np.frombuffer(raw, np.float64).reshape(-1, 8)
        if not np.isfinite(a).all():
            raise ValueError((n, case, frame, np.argwhere(~np.isfinite(a))[0]))
        u, v, r = a[:, 2:5].T
        kinetic = L**2 * np.mean((u*u + v*v)/2)
        internal = L**2 * np.mean(np.exp(.5) - (1.5 + np.log(r))/r)
        energies.append(kinetic + internal)
        momentum.append(L**2 * a[:, 2:4].mean(axis=0))
        bulk.append(np.mean(r >= np.exp(-.5)))
        if frame in (0, 128):
            out["initial" if not frame else "final"] = dict(
                rho_min_mean_max=[r.min(), r.mean(), r.max()], bulk=bulk[-1],
                momentum=momentum[-1].tolist(), kinetic=kinetic, internal=internal)
        d = cKDTree(a[:, :2], boxsize=L).query(GRID)[0]
        maxima.append(d.max())
        possible += int(maxima[-1] >= 1-PAD)
        witness += int(maxima[-1] > 1+PAD)
        prev = link(tracks, prev, list(holes(d, a)), frame/4)
    if stream.read(1):
        raise ValueError("extra trajectory bytes")
    drift = np.abs(np.array(energies)-energies[0])/energies[0]
    out.update(sha256=sha.hexdigest(), max_rel_energy_error=drift.max(),
               max_momentum_change=np.linalg.norm(momentum-momentum[0], axis=1).max(),
               min_bulk=min(bulk), max_d=max(maxima), max_d_time=maxima.index(max(maxima))/4,
               clearance_upper_bound=max(maxima)+PAD-1,
               possible_frames=possible, witness_frames=witness, tracks=tracks,
               longest_duration=max(((len(t)-1)/4 for t in tracks), default=None),
               stable_tracks=[i for i, t in enumerate(tracks) if stable(t)],
               books_bulk_pass=bool(drift.max() <= .001 and bulk[-1] >= .9))
    return out


if __name__ == "__main__":
    print(json.dumps(analyse(int(sys.argv[1]), int(sys.argv[2]), sys.stdin.buffer),
                     indent=2, allow_nan=False))
