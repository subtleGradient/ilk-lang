"""S1: certificates for compact unions of closed voxels. No smooth shape inference."""
from bisect import bisect_right
from collections import defaultdict, deque
from fractions import Fraction
from functools import lru_cache
from itertools import product

import numpy as np
from scipy.spatial import cKDTree

from detect3 import _components


class Unresolved(Exception):
    pass


BITS = tuple(product(range(2), repeat=3))


def facets(cell):
    # Doubled lattice: odd coordinates span an interval; even ones are fixed.
    for i, x in enumerate(cell):
        if x % 2:
            for side in (-1, 1):
                yield cell[:i]+(x+side,)+cell[i+1:]


def collapse(cells, reverse=False):
    """Remove free facet/maximal coface pairs, stopping at an irreducible complex."""
    parents = {cell: set() for cell in cells}
    for cell in parents:
        for f in facets(cell):
            parents[f].add(cell)
    queue = deque(sorted((c for c in parents if len(parents[c]) == 1), reverse=reverse))
    while queue:
        f = queue.popleft()
        if f not in parents or len(parents[f]) != 1:
            continue
        m, = parents[f]
        if parents[m]:
            raise AssertionError("nonmaximal coface")
        for c in (m, f):
            for g in facets(c):
                parents[g].remove(c)
                if len(parents[g]) == 1:
                    queue.append(g)
            del parents[c]
    return parents


@lru_cache(None)
def local(pattern):
    """At one voxel corner: check both links and every mixed dual face."""
    selected = {v for i, v in enumerate(BITS) if pattern & (1 << i)}
    for side in (selected, set(BITS)-selected):
        cells = set()
        for c in product(range(3), repeat=3):
            support = set(product(*[(0, 1) if x == 1 else (x//2,) for x in c]))
            if support <= side:
                cells.add(c)
            if len(support) == 4:
                a = support & side
                if len(a) == 2:
                    p, q = a
                    if sum(i != j for i, j in zip(p, q)) != 1:
                        return False
        if len(collapse(cells)) != 1:
            return False
    return True


def core(xyz, reverse):
    origin = xyz.min(axis=0)-1
    points = xyz-origin
    mask = np.zeros(points.max(axis=0)+2, bool)
    mask[tuple(points.T)] = True
    patterns = np.zeros(np.array(mask.shape)-1, np.uint8)
    for i, offset in enumerate(BITS):
        sub = mask[tuple(slice(x, x+n) for x, n in zip(offset, patterns.shape))]
        patterns |= sub.astype(np.uint8) << i
    if not all(local(int(p)) for p in np.unique(patterns) if p not in (0, 255)):
        raise Unresolved("local-link")
    # Full subcomplex K on occupied sample sites.
    cells = set()
    for span in BITS:
        present = mask.copy()
        for axis, active in enumerate(span):
            if active:
                present &= np.roll(present, -1, axis)
        cells.update(map(tuple, (2*np.argwhere(present)+span).tolist()))
    rest = collapse(cells, reverse)
    graph = defaultdict(list)
    for c in rest:
        faces = list(facets(c))
        if not faces:
            graph[c]
        elif len(faces) == 2:
            a, b = faces
            graph[a].append(b)
            graph[b].append(a)
        else:
            raise Unresolved("residual-surface")
    if not graph or any(len(adj) != 2 for adj in graph.values()):
        raise Unresolved("not-circle")
    loop = [min(graph)]
    prev = None
    while True:
        nxt = min(v for v in graph[loop[-1]] if v != prev)
        if nxt == loop[0]:
            break
        prev = loop[-1]
        loop.append(nxt)
    if len(loop) != len(graph):
        raise Unresolved("multiple-cycles")
    return np.array(loop)//2+origin


def cross(a, b):
    return a[:, 0]*b[:, 1]-a[:, 1]*b[:, 0]


def diagram(loops):
    """Exact regular projection of axis-unit polygons within a common lift."""
    x = np.concatenate(loops)
    u = np.concatenate([np.roll(c, -1, axis=0)-c for c in loops])
    if np.abs(x).max() > 256 or not (np.abs(u).sum(axis=1) == 1).all():
        raise Unresolved("projection-domain")
    # Components of the view direction are pairwise coprime and exceed
    # the lifted coordinate span. No projected nonincident vertex/edge hit
    # or overlap of distinct parallel lattice lines is then possible.
    i, j = np.triu_indices(len(x), k=1)
    for a, b, d in ((521, 523, 541), (547, 557, 563), (569, 571, 577)):
        def project(p):
            return d*p[:, :2]-p[:, 2:]*[a, b]
        v = project(u)
        gap = project(x[j]-x[i])
        den = cross(v[i], v[j])
        r, s = cross(gap, v[j]), cross(gap, v[i])
        hit = ((r*np.sign(den) > 0) & (s*np.sign(den) > 0)
               & (abs(r) < abs(den)) & (abs(s) < abs(den)))
        seen = set()
        rows = []
        for k in np.flatnonzero(hit):
            m, n = int(i[k]), int(j[k])
            t, h = Fraction(int(r[k]), int(den[k])), Fraction(int(s[k]), int(den[k]))
            if m+t in seen or n+h in seen:
                break  # multiple crossing; reject this view
            seen.update((m+t, n+h))
            dz = int(x[m, 2]-x[n, 2])+t*int(u[m, 2])-h*int(u[n, 2])
            if not dz:
                raise Unresolved("intersecting-segments")
            under, over = (n+h, m+t) if dz > 0 else (m+t, n+h)
            rows.append((under, over, int(np.sign(den[k]))*(1 if dz > 0 else -1)))
        else:
            return rows
    raise Unresolved("nongeneric-views")


def fox(rows, prime):
    """Does the crossing system admit more than the constant colorings?"""
    cuts = sorted(u for u, _, _ in rows)
    if not cuts:
        return False
    mat = np.zeros((len(rows), len(rows)), dtype=int)
    for row, (under, over, _) in zip(mat, rows):
        k = bisect_right(cuts, under)-1
        row[k] -= 1
        row[k-1] -= 1
        row[bisect_right(cuts, over)-1] += 2
    rank = 0
    for j in range(len(mat)):
        pivots = np.flatnonzero(mat[rank:, j] % prime)
        if not len(pivots):
            continue
        k = rank+pivots[0]
        mat[[rank, k]] = mat[[k, rank]]
        base = mat[rank]*pow(int(mat[rank, j]), -1, prime)
        mat[rank+1:] = (mat[rank+1:] - mat[rank+1:, j:j+1]*base) % prime
        rank += 1
    return rank < len(rows)-1


def assess(mask, pitch, reverse):
    n = len(mask)
    if mask.shape != (n, n, n) or mask.dtype != bool or n > 256 or pitch <= 0:
        raise ValueError("need boolean periodic grid, positive pitch, n <= 256")
    if mask.all():
        return [], None, None
    parts = [xyz for _, xyz, winds in _components(mask, True) if not winds]
    if not parts:
        return [], None, None
    # Cut at an unoccupied slice on each axis so the entire link is in a box.
    occupied = np.concatenate(parts) % n
    cuts = [np.setdiff1d(np.arange(n), col) for col in occupied.T]
    if any(not len(c) for c in cuts):
        return ["no-cut"]*len(parts), None, None
    offset = [c[0] for c in cuts]
    results, loops = [], []
    for xyz in parts:
        try:
            c = core((xyz-offset) % n, reverse)
            rows = diagram([c])
            results.append(tuple(p for p in (3, 5) if fox(rows, p)))
            loops.append(c)
        except Unresolved as e:
            results.append(str(e))
    gap = link = None
    if len(parts) == 2:
        tree = cKDTree(parts[0] % n, boxsize=n)
        gap = (int(tree.query(parts[1] % n, p=np.inf)[0].min())-1)*pitch
        if len(loops) == 2:
            try:
                cut = len(loops[0])
                signed = sum(s for u, o, s in diagram(loops) if (u < cut) != (o < cut))
                if signed % 2:
                    raise AssertionError("odd signed crossing sum")
                link = abs(signed)//2
            except Unresolved:
                pass
    return sorted(results, key=str), link, gap
