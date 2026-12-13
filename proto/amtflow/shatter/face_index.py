"""One synthetic closed shell; no opening selection or evolution.

CM 217–235: stream tangency does not prescribe motion of the wall.
Each triangle carries its own signed speed along its winding normal.
Preprint §5.2, 516–531: coordinate volume is not effective strain volume.
Assume an embedded surface: checks cover combinatorial manifold topology
and degenerate geometry, not triangle/triangle intersection detection.
"""
from dataclasses import dataclass
from math import fsum
from typing import NamedTuple

import numpy as np


class Geometry(NamedTuple):
    areas: np.ndarray
    normals: np.ndarray
    signed_volume: float


def _topology(faces, count):
    # At each vertex a, the oriented incident triangles (a,b,c) must
    # link b -> c in one cycle. Two cycles would allow a pinched vertex.
    links = [{} for _ in range(count)]
    triangles = set()
    for i, j, k in faces.tolist():
        key = tuple(sorted((i, j, k)))
        if len(set(key)) != 3 or key in triangles:
            raise ValueError(f"repeated index or duplicate triangle {key}")
        triangles.add(key)
        for a, b, c in ((i, j, k), (j, k, i), (k, i, j)):
            if b in links[a]:
                raise ValueError(f"repeated directed edge {a}->{b}")
            links[a][b] = c

    for a, link in enumerate(links):
        if not link:
            raise ValueError(f"unused vertex {a}")
        for b in link:
            if a not in links[b]:
                raise ValueError(f"open edge {a}->{b}")

    # Check every reverse edge before following any link through a neighbour.
    for a, link in enumerate(links):
        start = b = next(iter(link))
        seen = set()
        while b not in seen:
            seen.add(b)
            b = link[b]
        if b != start or len(seen) != len(link):
            raise ValueError(f"nonmanifold vertex {a}")

    reached = {0}
    pending = [0]
    while pending:
        for b in links[pending.pop()]:
            if b not in reached:
                reached.add(b)
                pending.append(b)
    if len(reached) != count:
        raise ValueError("expected one connected shell")


def _buffer(array, dtype):
    # Immutable snapshot, even when the caller reuses the input arrays.
    return np.frombuffer(array.astype(dtype, copy=False).tobytes(), dtype).reshape(array.shape)


@dataclass(frozen=True, eq=False)
class FaceIndex:
    positions: np.ndarray
    faces: np.ndarray
    normal_speeds: np.ndarray

    def __post_init__(self):
        p, f, s = map(np.asarray, (self.positions, self.faces, self.normal_speeds))
        if p.ndim != 2 or p.shape[1] != 3 or not 4 <= len(p) <= 2**32:
            raise ValueError("expected V x 3 positions, 4 <= V <= 2**32")
        if f.ndim != 2 or f.shape[1] != 3 or len(f) < 4 or f.dtype.kind not in "iu":
            raise ValueError("expected F x 3 integer indices, F >= 4")
        if f.min() < 0 or f.max() >= len(p):
            raise ValueError("vertex index out of range")
        if s.shape != (len(f),):
            raise ValueError("expected one normal speed per triangle")
        if p.dtype.kind not in "iuf" or s.dtype.kind not in "iuf":
            raise ValueError("expected real positions and speeds")
        p, f, s = _buffer(p, np.float64), _buffer(f, np.uint32), _buffer(s, np.float64)
        if not np.isfinite(p).all() or not np.isfinite(s).all():
            raise ValueError("nonfinite position or speed")
        if len(np.unique(p, axis=0)) != len(p):
            raise ValueError("coincident vertices")
        _topology(f, len(p))
        object.__setattr__(self, "positions", p)
        object.__setattr__(self, "faces", f)
        object.__setattr__(self, "normal_speeds", s)
        self.geometry()  # reject degenerate shells; retain no derived arrays

    @property
    def nbytes(self):
        """Raw array payload only."""
        return self.positions.nbytes + self.faces.nbytes + self.normal_speeds.nbytes

    def geometry(self):
        """Oriented tetrahedra about a local reference reduce translation error."""
        with np.errstate(over="raise", invalid="raise", divide="raise"):
            a, b, c = self.positions[self.faces.T]
            cross = np.cross(b - a, c - a)
            lengths = np.hypot.reduce(cross, axis=1)
            areas = lengths / 2
            if not np.isfinite(areas).all() or (areas == 0).any():
                raise ValueError("nonfinite or zero triangle area")
            normals = cross / lengths[:, None]
            triples = np.sum((a - self.positions[0])*cross, axis=1)
            volume = fsum(triples) / 6
            if not np.isfinite(volume) or volume == 0:
                raise ValueError("nonfinite or zero signed volume")
            return Geometry(areas, normals, volume)
