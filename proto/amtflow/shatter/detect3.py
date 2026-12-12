"""D1: blind periodic geometry. Inputs are voxel sets, not density/pressure cuts."""
from dataclasses import dataclass
from itertools import product

import numpy as np
from scipy import ndimage as ndi
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree


@dataclass
class Region:
    ids: np.ndarray             # periodic flat cell indices
    xyz: np.ndarray             # consistent integer lift for non-winding components
    axes: tuple
    dx: float
    upper_cells: int

    @property
    def center(self):
        if self.axes:
            raise ValueError("no compact centroid for a winding component")
        return (self.xyz.mean(0) + .5)*self.dx

    @property
    def volume(self):
        return np.array([len(self.ids), self.upper_cells])*self.dx**3


def _components(mask, corners):
    """Label inside the cube, then lift the graph of fragments connected across seams."""
    n = len(mask)
    labels, count = ndi.label(mask, ndi.generate_binary_structure(3, 3 if corners else 1))
    if not count:
        return
    ids = np.flatnonzero(mask)
    xyz = np.column_stack(np.unravel_index(ids, mask.shape))
    edge = xyz[((xyz == 0) | (xyz == n-1)).any(1)]
    links = [set() for _ in range(count+1)]
    for offset in product((-1, 0, 1), repeat=3):
        if not corners and sum(map(abs, offset)) != 1:
            continue
        q = edge + offset
        cross = ((q < 0) | (q >= n)).any(1)
        a = labels[tuple(edge[cross].T)]
        b = labels[tuple((q[cross] % n).T)]
        for i, j, shift in zip(a, b, q[cross]//n):
            if j:
                links[i].add((j, tuple(shift)))
    order = np.argsort(labels.ravel()[ids])
    groups = np.split(order, np.cumsum(np.bincount(labels.ravel()[ids]))[:-1])
    lifts = {}
    for root in range(1, count+1):
        if root in lifts:
            continue
        lifts[root] = np.zeros(3, int)
        queue, winds = [root], np.zeros(3, bool)
        for i in queue:
            for j, shift in links[i]:
                candidate = lifts[i] + shift
                if j in lifts:
                    winds |= candidate != lifts[j]
                else:
                    lifts[j] = candidate
                    queue.append(j)
        part = np.concatenate([groups[i] for i in queue])
        lifted = np.concatenate([xyz[groups[i]] + n*lifts[i] for i in queue])
        yield ids[part], lifted, tuple(np.flatnonzero(winds))


def regions(inner, dx, possible=None):
    """Return enclosed witnesses and exclusions. A possible-only connection vetoes identity."""
    outer = inner if possible is None else possible
    if (inner.ndim != 3 or len(set(inner.shape)) != 1 or len(inner) < 3
            or inner.dtype != bool or outer.shape != inner.shape or outer.dtype != bool
            or not np.isfinite(dx) or dx <= 0 or (inner & ~outer).any()):
        raise ValueError("need nested boolean cubes and positive finite pitch")
    if not inner.any():
        return [], []
    if outer.all():
        return [], [("full" if inner.all() else "possible-full", None)]
    block = ndi.minimum_filter(inner, size=2, mode="wrap")
    if not block.any():
        return [], [("subresolution", None)]
    parent = np.zeros(inner.size, np.int32)
    parents = []
    for ids, _, winds in _components(outer, True):
        parent[ids] = len(parents)
        parents.append((len(ids), winds))
    parts = list(_components(inner, False))
    keys = [parent[ids[0]] for ids, _, _ in parts]
    siblings = np.bincount(keys)
    accepted, rejected = [], []
    for (ids, xyz, axes), key in zip(parts, keys):
        size, escape = parents[key]
        part = Region(ids, xyz, axes, dx, size)
        if not block.ravel()[ids].any():
            rejected.append(("subresolution", part))
        elif escape:
            rejected.append(("winding" if axes else "possible-winding", part))
        elif siblings[key] != 1:
            rejected.append(("ambiguous-connection", part))
        else:
            accepted.append(part)
    return accepted, rejected


def from_clearance(clearance, dx):
    """Signed 1-Lipschitz geometric clearance sampled at cell centres; positive in void."""
    if not np.isfinite(clearance).all():
        raise ValueError("nonfinite clearance")
    pad = np.sqrt(3)*dx/2
    return regions(clearance > pad, dx, clearance >= -pad)


def _cycle(xyz, diagonal):
    """Longest fundamental cycle of a wall-distance-weighted shortest-path tree."""
    q = xyz - xyz.min(0) + 1
    grid = np.zeros(q.max(0)+2, bool)
    grid[tuple(q.T)] = True
    radius = ndi.distance_transform_edt(grid)[tuple(q.T)]
    pairs = cKDTree(q).query_pairs(1., output_type="ndarray", p=np.inf if diagonal else 2)
    i, j = pairs.T
    w = np.linalg.norm(q[i]-q[j], axis=1)/(radius[i]*radius[j])
    graph = csr_matrix((w, (i, j)), shape=(len(q),)*2)
    root = radius.argmax()
    dist, prev = dijkstra(graph, directed=False, indices=root, return_predecessors=True)
    if not np.isfinite(dist).all():
        return None
    # Lift endpoints of all edges up their parent chains to the common ancestor.
    depth = np.zeros(len(q), int)
    prev[root] = root
    for k in np.argsort(dist)[1:]:
        depth[k] = depth[prev[k]] + 1
    a, b = i.copy(), j.copy()
    while (a != b).any():
        up = depth[a] >= depth[b]
        left, right = up & (a != b), ~up & (a != b)
        a[left], b[right] = prev[a[left]], prev[b[right]]
    length = depth[i] + depth[j] - 2*depth[a] + 1
    k = length.argmax()
    if length[k] < 8:
        return None

    def branch(start):
        path = []
        while start != a[k]:
            path.append(start)
            start = prev[start]
        return path

    path = branch(i[k]) + [a[k]] + branch(j[k])[::-1]
    curve = xyz[path + [path[0]]]
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(curve, axis=0), axis=1))]
    t = np.arange(144)*s[-1]/144
    points = np.column_stack([np.interp(t, s, c) for c in curve.T])
    smooth = ndi.gaussian_filter1d(points, (1.5 if diagonal else 1)*144/s[-1], axis=0, mode="wrap")
    if (cKDTree(smooth).query(xyz)[0].max() > 3*radius.max()
            or not grid[tuple((np.rint(smooth).astype(int)-xyz.min(0)+1).T)].all()):
        return None
    return smooth


def _diagrams(x, y=None):
    """Generic orthographic projections. Skip singular views rather than perturbing a crossing."""
    rng = np.random.default_rng(319)
    if y is None:
        i, j = np.triu_indices(len(x), k=2)
        keep = (j-i) != len(x)-1
        i, j = i[keep], j[keep]
    else:
        i, j = np.indices((len(x), len(y))).reshape(2, -1)

    def cross(a, b):
        return a[:, 0]*b[:, 1] - b[:, 0]*a[:, 1]

    for _ in range(32):
        rotation, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        p = x @ rotation
        q = p if y is None else y @ rotation
        u = (np.roll(p, -1, axis=0)-p)[i]
        v = (np.roll(q, -1, axis=0)-q)[j]
        gap = q[j]-p[i]
        den = cross(u, v)
        r, s = cross(gap, v), cross(gap, u)
        if ((den == 0) & (r == 0) & (s == 0)).any():
            continue
        sign = np.sign(den)
        hit = (den != 0) & (r*sign >= 0) & (s*sign >= 0) & (abs(r) <= abs(den)) & (abs(s) <= abs(den))
        t, h = r[hit]/den[hit], s[hit]/den[hit]
        dz = t*u[hit, 2] - h*v[hit, 2] - gap[hit, 2]
        if ((t == 0) | (t == 1) | (h == 0) | (h == 1) | (dz == 0)).any():
            continue
        first, second = i[hit]+t, j[hit]+h
        over = np.where(dz > 0, first, second)
        under = np.where(dz > 0, second, first)
        yield under, over, int((sign[hit]*np.sign(dz)).sum())


def _knot(line):
    views = list(_diagrams(line))
    if len(views) < 16:
        return "unresolved"
    under, over, signed = min(views, key=lambda view: len(view[0]))
    c = len(under)
    if c <= 1:
        wr = np.mean([v[2] for v in views])
        return "twisted-unknot" if abs(wr) > .5 else "ring"
    # Within this small catalogue require a reduced alternating 3- or 4-crossing
    # diagram. No adjacent encounters of the same crossing (a removable kink).
    if c in (3, 4):
        order = np.argsort(np.r_[under, over])
        if np.all((order < c) != (np.roll(order, 1) < c)) and np.all(order % c != np.roll(order, 1) % c):
            if c == 3 and abs(signed) == 3:
                return "trefoil+" if signed > 0 else "trefoil-"
            if c == 4 and signed == 0:
                return "figure-eight"
    return "unresolved"


def geometry(part, diagonal=False):
    """Shape and derived spine of one compact region. No spine for a ball or an ambiguous tunnel."""
    if part.axes:
        raise ValueError("winding component")
    xyz = part.xyz
    q = xyz - xyz.min(0) + 1
    m = np.zeros(q.max(0)+2, bool)
    m[tuple(q.T)] = True
    # Cubical characteristic, plus the complementary 26-connected pocket count.
    faces = [m | np.roll(m, 1, i) for i in range(3)]
    edges = [f | np.roll(f, 1, (i+1) % 3) for i, f in enumerate(faces)]
    vertices = edges[0] | np.roll(edges[0], 1, 2)
    chi = vertices.sum() - sum(e.sum() for e in edges) + sum(f.sum() for f in faces) - len(xyz)
    pockets = ndi.label(~m, np.ones((3,)*3))[1]-1
    genus = int(1+pockets-chi)
    result = dict(volume=part.volume, genus=genus, pockets=pockets, shape="unresolved")
    if not pockets and genus == 0:
        result["shape"] = "compact"
    if not pockets and genus == 1:
        line = _cycle(xyz, diagonal)
        if line is not None:
            x = (line+.5)*part.dx
            length = np.linalg.norm(x-np.roll(x, 1, axis=0), axis=1).sum()
            result.update(shape=_knot(line), spine=x, length=length,
                          aspect=length/np.sqrt(part.volume[0]/(np.pi*length)))
    return result


def linking(a, b, box):
    """Unsigned linking of two nearest-image spines; orientation is not observed."""
    b = b + box*np.rint((a.mean(0)-b.mean(0))/box)
    sums = [s for _, _, s in _diagrams(a, b)]
    if len(sums) < 16 or len(set(sums)) != 1 or sums[0] % 2:
        return None
    return abs(sums[0])//2
