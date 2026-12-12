"""Score scratch trajectories with the bccdd8e enclosure and track detector."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import cohere2 as c

c.L, c.M = 20, 160  # pitch and PAD unchanged
c.GRID = (np.indices((c.M, c.M)).reshape(2, -1).T + .5) * c.P
np.seterr(divide="raise", invalid="raise", over="raise")


def late(track, end):
    if len(track) < 49 or track[-1][0] != end:
        return None
    _, area, spin, radius, x, y = np.array(track[-49:]).T
    xy = np.unwrap(np.array([x, y]), period=c.L)
    drift = area[-16:].mean()/area[:16].mean()-1
    return dict(mean=area.mean(), ratio=area.max()/area.min(), drift=drift,
                radius_min=radius.min(), displacement=np.linalg.norm(xy[:, -1]-xy[:, 0]),
                spin=[spin.min(), spin.max()],
                spinning=bool(spin.min() >= .25 or spin.max() <= -.25),
                persistent=bool(area.max() <= 2*area.min() and abs(drift) <= .2))


def score(path):
    N, mode, rho, U, T = path.name.split("-")
    n, end = int(N), int(T)
    mass = c.L**2*float(rho)
    tracks, prev, distances, E, momentum = [], [], [], [], []
    sha = hashlib.sha256()
    info = dict(name=path.name, mass=mass, tracks=tracks)
    with (path/"frames").open("rb") as f:
        for j in range(4*end+1):
            raw = f.read(n*n*64)
            sha.update(raw)
            a = np.frombuffer(raw, np.float64).reshape(n*n, 8)
            if not np.isfinite(a).all():
                raise ValueError((path, j, np.argwhere(~np.isfinite(a))[0]))
            u, v, r = a[:, 2:5].T
            kinetic = mass*np.mean((u*u+v*v)/2)
            internal = mass*np.mean(np.exp(.5)-(1.5+np.log(r))/r)
            E.append(kinetic+internal)
            momentum.append(mass*a[:, 2:4].mean(axis=0))
            if j in (0, 4*end):
                info["initial" if not j else "final"] = dict(
                    density=[r.min(), r.mean(), r.max()], bulk=np.mean(r >= np.exp(-.5)),
                    pressure_mean=.5+np.log(r).mean(), kinetic=kinetic, internal=internal,
                    speed=np.hypot(u, v).max(), momentum=momentum[-1].tolist())
            d = c.cKDTree(a[:, :2], boxsize=c.L).query(c.GRID)[0]
            distances.append(d.max())
            prev = c.link(tracks, prev, list(c.holes(d, a)), j/4)
        if f.read(1):
            raise ValueError("trailing data")
    d = np.array(distances)
    de = np.abs(np.array(E)-E[0]).max()/E[0]
    dp = np.linalg.norm(momentum-momentum[0], axis=1).max()
    windows = {i: late(t, end) for i, t in enumerate(tracks)}
    tail = {i: w for i, w in windows.items() if w}
    best = max((w["mean"] for w in tail.values() if w["persistent"]), default=0)
    info.update(sha256=sha.hexdigest(), d0=d[0], dmax=d.max(), tmax=int(d.argmax())/4,
                dend=d[-1], dlate_min=d[-49:].min(), witness=int(sum(d>1+c.PAD)),
                possible=int(sum(d>=1-c.PAD)), dE=de, dP=dp, late=tail, best=best,
                longest=max(((len(t)-1)/4 for t in tracks), default=0),
                books=bool(de<=.001 and dp<=1e-8 and d[0]+c.PAD<1))
    print(path, "dmax", round(d.max(), 5), "end", round(d[-1], 5),
          "witness", info["witness"], "long", info["longest"], "best", best,
          "dE", "%.4g"%de, "dP", "%.4g"%dp, flush=True)
    (path/"score.json").write_text(json.dumps(info, allow_nan=False))


if __name__ == "__main__":
    for name in sys.argv[1:]:
        score(Path(name))
