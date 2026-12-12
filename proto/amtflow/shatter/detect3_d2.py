"""D2. Read-time certificates for affine opposed material columns, not a flow solver."""
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

import numpy as np

if __package__:
    from .detect3 import regions
    from .detect3_track import track
else:
    from detect3 import regions
    from detect3_track import track


SIDE, COLUMNS, UNITS = 3, 12, 48
TICKS = (0, 1, 2, 3, 4)
METHODS = ("overlap", "centroid")


@dataclass(frozen=True)
class Motion:
    """Per footprint (x,z): upper y face of bottom solid, lower y face of top solid."""
    ticks: tuple
    faces: np.ndarray
    law: str


def _validate(h):
    if (h.shape[-3:] != (COLUMNS, COLUMNS, 2) or h.dtype.kind not in "iu"
            or np.any(h <= 0) or np.any(h >= UNITS) or np.any(h[..., 0] > h[..., 1])):
        raise ValueError("invalid material face coordinates")
    gap = h[..., 0] != h[..., 1]
    if gap[..., [0, -1], :].any() or gap[..., :, [0, -1]].any():
        raise ValueError("open boundary")


def render(h, n):
    """Derived (x,y,z) empty voxels, exactly aligned at the observation times."""
    _validate(h)
    if h.ndim != 3 or n not in (24, 48) or (h % (UNITS//n)).any():
        raise ValueError("unaligned endpoint")
    faces = h//(UNITS//n)
    faces = faces.repeat(n//COLUMNS, axis=0).repeat(n//COLUMNS, axis=1)
    y = np.arange(n)[None, :, None]
    return (faces[:, None, :, 0] <= y) & (y < faces[:, None, :, 1])


def _neighbors():
    ids = np.arange(COLUMNS**2).reshape(COLUMNS, COLUMNS)
    return (np.r_[ids[:-1].ravel(), ids[:, :-1].ravel()],
            np.r_[ids[1:].ravel(), ids[:, 1:].ravel()])


I, J = _neighbors()


def _critical(h):
    """The only predicates are positive height and the two cross-face inequalities."""
    lo, hi = h[:, :, 0], h[:, :, 1]
    tests = np.column_stack((hi-lo, hi[:, I]-lo[:, J], hi[:, J]-lo[:, I]))
    times = set(map(Fraction, TICKS))
    for k, (a, b) in enumerate(zip(tests, tests[1:])):
        for i in np.flatnonzero(a*b < 0):
            times.add(k + Fraction(int(a[i]), int(a[i]-b[i])))
    return sorted(times)


def _slice(h, time):
    # Multiply through by the common positive denominator: exact contact stays closed.
    k = min(int(time), TICKS[-2])
    t = time-k
    y = (t.denominator-t.numerator)*h[k] + t.numerator*h[k+1]
    lo, hi = y.T
    open_cells = lo < hi
    edges = open_cells[I] & open_cells[J] & (lo[I] < hi[J]) & (lo[J] < hi[I])
    graph = {i: [] for i in np.flatnonzero(open_cells)}
    for i, j in zip(I[edges], J[edges]):
        graph[i].append(j)
        graph[j].append(i)
    parts = []
    while graph:
        queue = [next(iter(graph))]
        component = set(queue)
        for i in queue:
            for j in graph.pop(i):
                if j not in component:
                    component.add(j)
                    queue.append(j)
        parts.append(frozenset(component))
    return parts


def _endpoint(parts, n):
    # The same column cannot contain two open intervals on a slice.
    return [frozenset((p.xyz[:, 0]//(n//COLUMNS))*COLUMNS + p.xyz[:, 2]//(n//COLUMNS))
            for p in parts]


def _slabs(faces, endpoints):
    """Alternating exact event slices and open intervals, in temporal order."""
    h = faces.astype(np.int64).reshape(len(TICKS), -1, 2)
    events = _critical(h)
    times = [t for a, b in zip(events, events[1:]) for t in (a, (a+b)/2)] + [events[-1]]
    layers = [_slice(h, t) for t in times]
    for k, observed in zip((0, -1), endpoints):
        if len(layers[k]) != len(observed) or set(layers[k]) != set(observed):
            raise ValueError("raster and material partitions disagree")
        layers[k] = observed
    return times, layers


def _paths(times, layers):
    """Propagate reachable sets, separately retaining only unbranched witnesses."""
    reach = [{i} for i in range(len(layers[0]))]
    clean = {i: (i, columns, []) for i, columns in enumerate(layers[0])}
    events = []
    for k, (a, b) in enumerate(zip(layers, layers[1:])):
        # One of these strata is a contact slice, the other an open time interval.
        time = times[k + k % 2]
        out = [{j for j, y in enumerate(b) if x & y} for x in a]
        incoming = [{i for i, row in enumerate(out) if j in row} for j in range(len(b))]
        for row in out:
            if len(row) != 1:
                events.append((time, "split" if row else "death"))
        for row in incoming:
            if len(row) != 1:
                events.append((time, "merge" if row else "birth"))
        reach = [{j for i in row for j in out[i]} for row in reach]
        following = {}
        for source, (i, common, via) in clean.items():
            if len(out[i]) == 1:
                j, = out[i]
                if len(incoming[j]) == 1:
                    following[source] = (j, common & b[j], via + [min(a[i] & b[j])])
        clean = following
    separated = {(i, j) for i, row in enumerate(reach) for j in range(len(layers[-1])) if j not in row}
    return clean, separated, events


def assess(before, after, motion=None):
    """One observation interval. Results index the two lists of detected endpoint regions."""
    if before.shape != after.shape or len(before) not in (24, 48):
        raise ValueError("need matching D2 renders")
    n = len(before)
    frames = []
    for mask in (before, after):
        parts, exclusions = regions(mask, SIDE/n)
        if exclusions:
            raise ValueError("unresolved endpoint geometry")
        frames.append(parts)
    candidates = track(frames, [0, 1], SIDE)
    pairs = set(product(range(len(frames[0])), range(len(frames[1]))))
    result = {}
    for name in METHODS:
        raw = {(i, j) for _, i, _, j in candidates[name]["links"]}
        result[name] = dict(raw=raw, links={}, separated=set(), abstain=pairs.copy())
    if motion is None or motion.law != "affine-per-tick" or motion.ticks != TICKS:
        return frames, result, None
    h = motion.faces
    if h.shape != (len(TICKS), COLUMNS, COLUMNS, 2):
        raise ValueError("incomplete material history")
    _validate(h)
    if not np.array_equal(before, render(h[0], n)) or not np.array_equal(after, render(h[-1], n)):
        raise ValueError("material endpoints disagree with geometry")
    times, layers = _slabs(h, [_endpoint(parts, n) for parts in frames])
    clean, separated, events = _paths(times, layers)
    for name, reading in result.items():
        reading["separated"] = separated.copy()
        for i, (j, common, via) in clean.items():
            if (i, j) not in reading["raw"]:
                continue
            if name == "overlap":
                if not common:
                    continue
                # Mid-height of this material column stays open across every segment.
                reading["links"][i, j] = min(common)
            else:
                # One shared positive column per transition. Switch within an open stratum.
                reading["links"][i, j] = tuple(via)
        reading["abstain"] = pairs - separated - reading["links"].keys()
    return frames, result, events
