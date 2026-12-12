"""Detector instrument only. No dynamical evidence from these masks."""
import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c


def check():
    # Disk across both seams; unit tangential motion around the corner.
    xy = np.indices((64, 64)).reshape(2, -1).T / 2
    z = (xy + 16) % 32 - 16
    r = np.linalg.norm(z, axis=1)
    keep = r >= 4
    velocity = z[keep, ::-1] * [-1, 1] / r[keep, None]
    a = np.column_stack((xy[keep], velocity))
    d = cKDTree(a[:, :2], boxsize=32).query(c.GRID)[0]
    events = list(c.holes(d, a))
    assert len(events) == 1 and events[0][1][1] > .99
    # Even just a possible winding connection invalidates the witness.
    crack = np.where(c.GRID[:, 0] < c.P, .99, 0)
    assert not list(c.holes(np.maximum(d, crack), a))
    tracks, prev = [], []
    for i in range(49):
        prev = c.link(tracks, prev, events, 20+i/4)
    assert c.stable(tracks[0])
    both = [(set(list(events[0][0])[j::2]), events[0][1]) for j in range(2)]
    prev = c.link(tracks, prev, both, 32.25)
    c.link(tracks, prev, events, 32.5)
    assert list(map(len, tracks)) == [49, 1, 1, 1]
    print("OK: seam, winding exclusion, spin, persistence, split and merge")


if __name__ == "__main__":
    check()
