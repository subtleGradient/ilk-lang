"""Post hoc inspection at the sampled peak; no changes to track scoring."""
import json
import sys

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c


def inspect(row, stream):
    n = row["N"]
    stream.seek(int(row["max_d_time"]*4)*n*n*64)
    a = np.fromfile(stream, np.float64, n*n*8).reshape(-1, 8)
    d = cKDTree(a[:, :2], boxsize=c.L).query(c.GRID)[0]
    peak = d.argmax()
    assert d[peak] == row["max_d"]
    if d[peak] <= 1:
        return None
    outer, spans = next(pair for pair in c.components(d >= 1-c.PAD, c.EIGHT)
                        if peak in pair[0])
    inner = next((part for part, _ in c.components(d > 1+c.PAD, c.FOUR)
                  if peak in part), set())
    delta = a[:, :2] - c.GRID[peak]
    delta -= c.L * np.rint(delta/c.L)
    r = np.linalg.norm(delta, axis=1)
    band = r <= r.min()+2
    x, y = delta[band].T
    u, v = a[band, 2:4].T
    return dict(centre=c.GRID[peak].tolist(), empty_radius=d[peak]-1,
                witness_area=len(inner)*c.P**2, envelope_area=len(outer)*c.P**2,
                excluded=spans, tangential=np.mean((x*v-y*u)/r[band]),
                radial=np.mean((x*u+y*v)/r[band]))


if __name__ == "__main__":
    with open(sys.argv[1]) as receipt, open(sys.argv[2], "rb") as raw:
        print(json.dumps(inspect(json.load(receipt), raw), allow_nan=False))
