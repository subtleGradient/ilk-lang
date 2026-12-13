"""D4: Boolean incidence reduction and exact affine tetrahedron certificates."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, product

import numpy as np


def reduce_events(layers):
    """Each layer: time, exact-root flag, [(persistent token set, winding)].

    Tokens must witness incidence on adjacent strata; arbitrary snapshots
    cannot supply this guarantee. None is an unsupported interval.
    """
    if not layers or any(layer is None for layer in layers):
        return None
    ends = [[s for s, w in layer[2] if not w] for layer in (layers[0], layers[-1])]
    reach = np.eye(len(layers[0][2]), dtype=bool)
    simple = reach.copy()
    events = Counter()
    for (t, exact, a), (u, _, b) in zip(layers, layers[1:]):
        time = t if exact else u
        matrix = np.zeros((len(a), len(b)), dtype=bool)
        owner = {token: j for j, (tokens, _) in enumerate(b) for token in tokens}
        for i, (tokens, _) in enumerate(a):
            for token in tokens:
                if token in owner:
                    matrix[i, owner[token]] = True
        outgoing, incoming = matrix.sum(axis=1), matrix.sum(axis=0)
        wa = np.array([w for _, w in a], bool)[:, None]
        wb = np.array([w for _, w in b], bool)[None, :]
        for name, mask in (("split", outgoing > 1), ("merge", incoming > 1),
                           ("birth", incoming == 0), ("death", outgoing == 0),
                           ("vent", matrix & ~wa & wb), ("seal", matrix & wa & ~wb)):
            if mask.any():
                events[time, name] += int(mask.sum())
        reach = reach @ matrix
        simple = simple @ (matrix & (outgoing[:, None] == 1) & (incoming == 1) & ~wa & ~wb)
    pairs = {(x, y): ("C" if simple[i, j] else "A" if reach[i, j] else "S")
             for i, (x, wx) in enumerate(layers[0][2]) if not wx
             for j, (y, wy) in enumerate(layers[-1][2]) if not wy}
    return ends, pairs, events


def boundary(cells):
    """Oriented face chain. Require paired internal faces with opposite signs."""
    faces = defaultdict(list)
    for cell in cells:
        if len(set(cell)) != 4:
            raise ValueError("degenerate connectivity", cell)
        for i in range(4):
            f = cell[:i]+cell[i+1:]
            parity = i+sum(x > y for x, y in combinations(f, 2))
            faces[tuple(sorted(f))].append((-1)**int(parity))
    for f, signs in faces.items():
        if len(signs) != 1 and (len(signs) != 2 or sum(signs)):
            raise ValueError("inconsistent interface", f, signs)
    return {f: signs[0] for f, signs in faces.items() if len(signs) == 1}


def complete(mesh):
    """Recognize a split triangular fan by topology, not face or cell IDs."""
    groups = mesh.groups()
    original = [tuple(map(int, row)) for row in mesh.cells]
    exterior = boundary(original)
    by_vertex = defaultdict(set)
    for v, g in zip(mesh.cells.flat, groups.flat):
        by_vertex[int(v)].add(int(g))
    split, = [v for v, copies in by_vertex.items() if len(copies) > 1]
    tips = sorted(by_vertex[split])
    rim = set().union(*mesh.seams)-{split}
    if (len(tips) != 2 or len(rim) != 3 or
            {frozenset(f) for f in mesh.seams} !=
            {frozenset((split, *edge)) for edge in combinations(rim, 2)}):
        raise ValueError("unsupported seam")
    # Renumber the second tip; all exterior faces must retain original IDs.
    other = max(by_vertex)+1
    labels = {g: v for v, copies in by_vertex.items() for g in copies}
    labels[tips[1]] = other
    ids = np.array([[labels[g] for g in row] for row in groups])
    cells = [tuple(map(int, row)) for row in ids]
    edges = list(combinations(sorted(map(int, rim)), 2))
    if any(split in f for f in exterior):
        raise ValueError("boundary seam")
    # Orient each filler to cancel the corresponding exposed material face.
    exposed = boundary(cells)
    for i, j in edges:
        tet = (split, other, i, j)
        face = tuple(sorted((split, i, j)))
        if boundary([tet])[face] == exposed[face]:
            tet = (other, split, i, j)
        cells.append(tet)
    if boundary(cells) != exterior:
        raise ValueError("completion changed exterior")
    return ids, cells, set().union(*exterior)


def det(a, b, c):
    return (a[0]*(b[1]*c[2]-b[2]*c[1]) + a[1]*(b[2]*c[0]-b[0]*c[2])
            + a[2]*(b[0]*c[1]-b[1]*c[0]))


def coefficients(start, end):
    """Three times the cubic Bernstein controls for six times volume."""
    a, b, c = start
    x, y, z = end
    return (3*det(a, b, c), det(x, b, c)+det(a, y, c)+det(a, b, z),
            det(a, y, z)+det(x, b, z)+det(x, y, c), 3*det(x, y, z))


def edges_at(x, ids, cells, pinned, ref):
    xyz = {}
    for i, p, r in zip(ids.flat, x.reshape(-1, 3), ref.reshape(-1, 3)):
        point = tuple(p)
        if xyz.setdefault(i, point) != point or (i in pinned and point != tuple(r)):
            raise ValueError("inconsistent tie or moving exterior", i)
    # Every binary64 coordinate is a dyadic rational.
    ratios = {i: [float(v).as_integer_ratio() for v in p] for i, p in xyz.items()}
    scale = max(d for row in ratios.values() for _, d in row)
    points = {i: tuple(v*(scale//d) for v, d in row) for i, row in ratios.items()}
    return scale, [tuple(tuple(v-w for v, w in zip(points[j], points[tet[0]]))
                         for j in tet[1:]) for tet in cells]


def bound(a, b, step, count, release):
    """Return exact minimum control per class; release omits the initial zero."""
    scales = a[0], b[0]
    minima = [None, None]
    for i, (start, end) in enumerate(zip(a[1], b[1], strict=True)):
        empty = i >= count
        controls = coefficients(start, end)
        for k, value in enumerate(controls):
            collapse = empty and release and k == 0
            if (collapse and value != 0) or (not collapse and value <= 0):
                raise ArithmeticError("unresolved determinant", step, i, k, value, scales)
        values = controls[1:] if release and empty else controls
        if minima[empty] is None:
            minima[empty] = list(values)
        else:
            minima[empty] = list(map(min, minima[empty], values))
    return tuple(min(Fraction(v, 18*scales[0]**(3-k)*scales[1]**k)
                     for k, v in enumerate(row, start=4-len(row))) for row in minima)
