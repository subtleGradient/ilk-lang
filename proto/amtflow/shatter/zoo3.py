"""Manufactured geometry for detector checks only. True means void, never low pressure."""
from dataclasses import dataclass
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from topo import torus_knot


BOX = 12.
RADIUS = .25
CASES = ("empty", "full", "hollow", "wrap-x", "wrap-y", "wrap-z", "ring",
         "seam-ring", "unlinked", "hopf", "trefoil+", "trefoil-", "figure-eight",
         "twisted-unknot", "replacement")


@dataclass(frozen=True)
class Fixture:
    case: str
    n: int = 96

    def __post_init__(self):
        if self.case not in CASES or not isinstance(self.n, int) or self.n <= 0:
            raise ValueError((self.case, self.n))

    @property
    def recipe(self):
        return dict(kind="planted", synthetic=True, generator="zoo3",
                    run_id=f"zoo3:{self.case}:{self.n}", case=self.case, n=self.n)

    @property
    def frames(self):
        # Repeat A, close, reopen identically, then replace by disjoint B.
        return range(5 if self.case == "replacement" else 1)

    def curves(self, frame=0):
        """Unwrapped closed polygons, final point implicit. No artificial closure of winding tubes."""
        if frame not in self.frames:
            raise IndexError(frame)
        case = self.case
        if case == "replacement" and frame == 2:
            return ()
        m = 384
        t = np.arange(m) * (2*np.pi/m)
        if case in ("trefoil+", "trefoil-", "twisted-unknot"):
            line = torus_knot(q=1 if case == "twisted-unknot" else 3,
                              R=1.5, r=.75, n=m, mirror=case == "trefoil-")
            return (line + BOX/2,)
        if case == "figure-eight":
            r = 1.5 + .75*np.cos(2*t)
            return (np.column_stack((r*np.cos(3*t), r*np.sin(3*t), .75*np.sin(4*t))) + BOX/2,)
        circle = 1.5*np.column_stack((np.cos(t), np.sin(t), np.zeros(m)))
        if case == "seam-ring":
            return (circle,)
        ring = circle + BOX/2
        if case == "hopf":
            return ring - [.75, 0, 0], ring[:, [0, 2, 1]] + [.75, 0, 0]
        if case == "unlinked":
            return ring - [0, 0, .75], ring + [0, 0, .75]
        if case in ("ring", "replacement"):
            return (ring + [0, 0, 1.5 if frame == 4 else 0],)
        return ()

    def mask(self, frame=0):
        """Cell-centred periodic cube, axes x,y,z. Sample the solid tubes, not just their spines."""
        curves = self.curves(frame)
        shape = (self.n,)*3
        if self.case == "full":
            return np.ones(shape, dtype=bool)
        if self.case == "hollow" or self.case.startswith("wrap-"):
            axis = 2 if self.case == "hollow" else "xyz".index(self.case[-1])
            r = .75 if self.case == "hollow" else RADIUS
            x = (np.arange(self.n)+.5)*BOX/self.n - BOX/2
            disk = x[:, None]**2 + x[None, :]**2 < r*r
            return np.repeat(np.expand_dims(disk, axis), self.n, axis=axis)
        void = np.zeros(shape, dtype=bool)
        for line in curves:
            _tube(void, line)
        return void

    def velocity(self, xy):
        """Hollow vortex, constant along z. Only defined on this material annulus."""
        if self.case != "hollow":
            raise ValueError("no velocity channel")
        x, y = np.moveaxis(np.asarray(xy) - BOX/2, -1, 0)
        r2 = x*x + y*y
        if not np.all((r2 >= .75**2) & (r2 < (BOX/2)**2)):
            raise ValueError("outside vortex annulus")
        return np.stack((-y/r2, x/r2, np.zeros_like(x)), axis=-1)


def _tube(void, line):
    """Union of segment capsules. Only visit each capsule's lifted bounding box."""
    n = len(void)
    dx = BOX/n
    for a, b in zip(line, np.roll(line, -1, axis=0)):
        lo = np.floor((np.minimum(a, b) - RADIUS)/dx).astype(int)
        hi = np.floor((np.maximum(a, b) + RADIUS)/dx).astype(int)
        ijk = np.indices(hi-lo+1).reshape(3, -1).T + lo
        p = (ijk+.5)*dx - a
        v = b-a
        # Closest point is the corresponding endpoint outside the segment.
        t = (p @ v)/(v @ v)
        t = np.where(t < 0, 0, np.where(t > 1, 1, t))
        inside = ((p-t[:, None]*v)**2).sum(axis=1) < RADIUS**2
        void[tuple((ijk[inside] % n).T)] = True
