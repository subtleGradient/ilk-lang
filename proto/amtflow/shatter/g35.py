"""Stream G35 measurements from a native trajectory made in this directory."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c
from o3kh import events


def analyse(n, case):
    prefix = Path(f"{n}-{case}")
    mass = 32**2*np.exp(.16-.5)
    sha = hashlib.sha256()
    ds, energy, bulk, prev, tracks = [], [], [], [], []
    rejected = witness = 0
    with prefix.with_suffix(".bin").open("rb") as f:
        for k in range(129):
            raw = f.read(n*n*64)
            if len(raw) != n*n*64:
                raise EOFError((n, case, k))
            sha.update(raw)
            a = np.frombuffer(raw, np.float64).reshape(-1, 8)
            if not np.isfinite(a).all():
                raise ValueError((n, case, k, np.argwhere(~np.isfinite(a))[0]))
            u, v, r = a[:, 2:5].T
            if k == 0:
                launch = np.hypot(u, v).max()
            energy.append(mass*np.mean((u*u+v*v)/2+np.exp(.5)-(1.5+np.log(r))/r))
            bulk.append(np.mean(r >= np.exp(-.5)))
            d = cKDTree(a[:, :2], boxsize=32).query(c.GRID)[0]
            if not ds or d.max() > max(ds):
                peak = [k/8, *c.GRID[d.argmax()]]
            ds.append(d.max())
            if d.max() > 1+c.PAD:
                witness += 1
                rejected += int(any(spans for _, spans in
                                    c.components(d >= 1-c.PAD, c.EIGHT)))
            prev = c.link(tracks, prev, list(events(d, a)), k/8)
        if f.read(1):
            raise ValueError("trailing bytes")
    best = max(range(len(tracks)), key=lambda i: rank(tracks[i]), default=None)
    win = tracks[best] if best is not None else []
    scale = 1 if case < 4 else .5
    return dict(N=n, case=case, U=[.9,.9,.9,0][case%4]*scale,
                S=[0,.4,-.4,.4][case%4]*scale, sha256=sha.hexdigest(),
                launch=launch, post_launch_peak=float(prefix.with_suffix(".speed").read_text().splitlines()[-1]),
                E0=energy[0], E1=energy[-1], max_rel_error=max(abs(np.array(energy)-energy[0]))/energy[0],
                min_bulk=min(bulk), final_bulk=bulk[-1], max_d=max(ds), peak_txy=peak,
                witness_frames=witness, excluded_envelope_frames=rejected, final_d_upper=ds[-1]+c.PAD,
                track_count=len(tracks), longest=win, duration=rank(win)[0] if win else None,
                mean_spin=np.mean([z[2] for z in win]) if win else None,
                censored=bool(win and win[-1][0] == 16),
                persistent=any(t[0][0] <= 8 and t[-1][0] == 16 for t in tracks))


def rank(track):
    return track[-1][0]-track[0][0], max(e[3] for e in track), -track[0][0]


if __name__ == "__main__":
    print(json.dumps(analyse(int(sys.argv[1]), int(sys.argv[2])), indent=2, allow_nan=False))
