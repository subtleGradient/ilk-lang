"""D5: conditional complement certificate for quadratic moving tetrahedra."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

from detect3_d4 import boundary, det, reduce_events


class Unknown(Exception):
    """No certificate. Never translate this into death or separation."""


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def at(path, t):
    a, b, c = path
    return tuple((1-t)**2*x + 2*t*(1-t)*y + t*t*z for x, y, z in zip(a, b, c))


def restrict(path, l, r):
    a, b = at(path, l), at(path, r)
    m = at(path, (l+r)/2)
    return a, tuple(2*z-(x+y)/2 for x, y, z in zip(a, b, m)), b


def contacts(paths, pairs):
    """Solve one non-identical coordinate and verify all three exactly."""
    times = defaultdict(set)
    fixed = set()
    used = set()
    for i, j in pairs:
        if i in used or j in used or i == j:
            raise Unknown("unsupported pairing", i, j)
        used.update((i, j))
        delta = [sub(u, v) for u, v in zip(paths[i], paths[j])]
        coord = next((d for d in zip(*delta) if any(d)), None)
        if coord is None:
            fixed.add((i, j))
            continue
        x, y, z = coord
        a, b, c = x-2*y+z, 2*(y-x), x
        if not a:
            roots = [-c/b] if b else []
        else:
            d = b*b-4*a*c
            if d < 0:
                continue
            s = Q(isqrt(d.numerator), isqrt(d.denominator))
            if s*s != d:
                raise Unknown("nonrational root candidate", i, j, d)
            roots = [(-b+s)/(2*a), (-b-s)/(2*a)]
        for t in roots:
            if 0 <= t <= 1 and not any(at(delta, t)):
                times[t].add((i, j))
    return times, fixed


def positive(curves, tet, interval, index):
    """Exact Bernstein numerators of degree six; no division by small volumes."""
    p, *others = (curves[v] for v in tet)
    a, b, c = [[sub(x, y) for x, y in zip(q, p)] for q in others]
    if interval[0] == interval[1]:
        controls = [det(a[0], b[0], c[0])]
    else:
        controls = [0]*7
        for i, j, k in product(range(3), repeat=3):
            controls[i+j+k] += 2**((i == 1)+(j == 1)+(k == 1))*det(a[i], b[j], c[k])
    if min(controls) < 0 or not any(controls):
        raise Unknown("uncertified orientation", interval, index, controls)


def partition(paths, cells, exterior, collapsed, interval):
    """Check the quotient chain and flood empty cells across full faces."""
    l, r = interval
    curves = {v: restrict(p, l, r) for v, p in paths.items()}
    alias = {j: i for i, j in collapsed}
    live = []
    empty = {}
    faces = defaultdict(list)
    for idx, (tet, material) in enumerate(cells):
        q = tuple(alias.get(v, v) for v in tet)
        if len(set(q)) < 4:
            if material:
                raise Unknown("collapsed material", interval, idx)
            continue
        positive(curves, q, interval, idx)
        live.append(q)
        if not material:
            empty[idx] = set()
            for face in combinations(sorted(q), 3):
                faces[face].append(idx)
    try:
        observed = boundary(live)
    except ValueError as e:
        raise Unknown("inconsistent complex", interval, e.args) from e
    if observed != exterior or faces.keys() & exterior.keys():
        raise Unknown("boundary mismatch or exposed filler", interval)
    for incident in faces.values():
        if len(incident) == 2:
            i, j = incident
            empty[i].add(j)
            empty[j].add(i)
    groups = []
    while empty:
        todo = {next(iter(empty))}
        group = set()
        while todo:
            i = todo.pop()
            group.add(i)
            todo.update(empty.pop(i)-group)
        groups.append((frozenset(group), False))
    return groups


def certify(paths, cells, pairs, shell, motion, probes=1):
    """Trusted shell = fixed reference vertices and oriented exterior chain."""
    if motion != "quadratic" or probes not in (1, 2):
        raise Unknown("missing motion contract")
    pinned, exterior = shell
    if any(len(p) != 3 or any(len(x) != 3 or any(type(v) not in (int, Q) for v in x)
                              for x in p) for p in paths.values()):
        raise Unknown("need exact three-dimensional quadratic controls")
    paths = {i: tuple(tuple(map(Q, p)) for p in curve) for i, curve in paths.items()}
    if any(paths[i] != (p,)*3 for i, p in pinned.items()):
        raise Unknown("moving exterior")
    times, fixed = contacts(paths, pairs)
    knots = sorted({Q(0), Q(1)} | times.keys())
    layers = []
    for k, t in enumerate(knots):
        exact = partition(paths, cells, exterior, fixed | times.get(t, set()), (t, t))
        layers.append((t, True, exact))
        if k+1 < len(knots):
            end = knots[k+1]
            groups = partition(paths, cells, exterior, fixed, (t, end))
            for i in range(1, probes+1):
                layers.append((t+(end-t)*i/(probes+1), False, groups))
    return reduce_events(layers), dict(times), fixed
