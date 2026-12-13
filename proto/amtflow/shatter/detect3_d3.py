"""Exact manufactured PL boundary reader. Sparse integer samples, implicit -1."""
from collections import Counter
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb


def add(p, d, n):
    return tuple((x+y) % n for x, y in zip(p, d))


EDGES = tuple(product((0, 1), repeat=3))[1:]
STARS = []
for order in permutations(range(3)):
    corners = [tuple(int(i in order[:j]) for i in range(3)) for j in range(4)]
    for anchor in corners:
        STARS.append(tuple(tuple(x-y for x, y in zip(v, anchor)) for v in corners))


def vertices(opened, n):
    """Flood 1-skeleton, lifting by edge increments."""
    unseen = set(opened)
    out = []
    while unseen:
        p = unseen.pop()
        lift = {p: p}
        stack = [p]
        winding = False
        while stack:
            p = stack.pop()
            for d in EDGES:
                for sign in (-1, 1):
                    x = tuple(a+sign*b for a, b in zip(lift[p], d))
                    q = tuple(a % n for a in x)
                    if q in unseen:
                        unseen.remove(q)
                        stack.append(q)
                        lift[q] = x
                    elif q in lift and lift[q] != x:
                        winding = True
        out.append((frozenset(lift), winding))
    return out


def tetrahedra(opened, n):
    """Build positive tetra patches, then glue stars via positive corners."""
    incident = {p: [] for p in opened}
    patches = {}
    for p in opened:
        for star in STARS:
            tet = tuple(add(p, d, n) for d in star)
            if tet in patches:
                continue
            patches[tet] = {}
            for q, d in zip(tet, star):
                if q in opened:
                    incident[q].append(tet)
                    patches[tet][q] = tuple((x+y)//n for x, y in zip(p, d))
    unseen = set(patches)
    out = []
    while unseen:
        stack = [(unseen.pop(), (0, 0, 0))]
        images = {}
        winding = False
        while stack:
            tet, shift = stack.pop()
            for q, local in patches[tet].items():
                image = tuple(a+b for a, b in zip(shift, local))
                if q in images:
                    winding |= images[q] != image
                    continue
                images[q] = image
                for other in incident[q]:
                    if other in unseen:
                        unseen.remove(other)
                        offset = tuple(a-b for a, b in zip(image, patches[other][q]))
                        stack.append((other, offset))
        out.append((frozenset(images), winding))
    return out


def fraction(values):
    """Third divided difference of (x_+)³, including repeated nodes."""
    x = sorted(values)
    a = [Q(v**3 if v > 0 else 0) for v in x]
    for k in range(1, 4):
        a = [(a[i+1]-a[i])/(v-x[i]) if v != x[i] else
             Q(comb(3, k)*v**(3-k) if v > 0 else 0)
             for i, v in enumerate(x[k:])]
    return a[0]


def volume(field, component, n):
    cells = {tuple(add(p, d, n) for d in star) for p in component for star in STARS}
    return sum(fraction([field.get(p, -1) for p in cell]) for cell in cells)*Q(12**3, 6*n**3)


def slices(frames, probes):
    for k, (a, b) in enumerate(zip(frames, frames[1:])):
        pairs = {p: (a.get(p, -1), b.get(p, -1)) for p in a.keys() | b.keys()}
        roots = sorted({Q(0), Q(1)} | {Q(x, x-y) for x, y in pairs.values() if x*y < 0})
        for l, r in zip(roots, roots[1:]):
            for j in range(probes+1):
                t = l+(r-l)*Q(j, probes+1)
                yield k+t, j == 0, frozenset(
                    p for p, (x, y) in pairs.items()
                    if x*t.denominator+(y-x)*t.numerator > 0)
    yield Q(len(frames)-1), True, frozenset(p for p, x in frames[-1].items() if x > 0)


def track(frames, n, probes, method, contract):
    if contract != "affine" or any(f is None for f in frames):
        return None
    cache = {}
    layers = []
    for t, exact, opened in slices(frames, probes):
        if opened not in cache:
            cache[opened] = method(opened, n)
        layers.append((t, exact, cache[opened]))
    reverse = method is tetrahedra
    if reverse:
        layers.reverse()
    start = [s for s, wind in layers[0][2] if not wind]
    # Each reachable source carries a flag: still uniquely enclosed throughout?
    paths = [{} if w else {s: True} for s, w in layers[0][2]]
    events = Counter()
    names = ("death", "birth", "split", "merge", "vent", "seal")
    if reverse:
        names = ("birth", "death", "merge", "split", "seal", "vent")
    for (ta, ea, a), (tb, eb, b) in zip(layers, layers[1:]):
        time = ta if ea else tb
        edges = [(i, j) for i, (u, _) in enumerate(a) for j, (v, _) in enumerate(b)
                 if not u.isdisjoint(v)]
        left = Counter(i for i, j in edges)
        right = Counter(j for i, j in edges)
        for side, counts, size in ((0, left, len(a)), (1, right, len(b))):
            for i in range(size):
                if counts[i] != 1:
                    events[time, names[side+2*int(counts[i] > 1)]] += 1
        new = [{} for _ in b]
        for i, j in edges:
            if a[i][1] != b[j][1]:
                events[time, names[4+int(a[i][1])]] += 1
            clean = left[i] == right[j] == 1 and not b[j][1]
            for source, ok in paths[i].items():
                new[j][source] = ok and clean
        paths = new
    links = {}
    for (target, wind), path in zip(layers[-1][2], paths):
        if not wind:
            for source in start:
                key = (target, source) if reverse else (source, target)
                links[key] = ("continue" if path[source] else "ambiguous") if source in path else "separate"
    ends = tuple([s for s, w in layer[2] if not w] for layer in (layers[0], layers[-1]))
    return (ends[::-1] if reverse else ends), links, events
