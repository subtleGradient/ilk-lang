"""D6. Exact projected overlay of unpaired oriented quadratic triangle traces."""
from collections import Counter, defaultdict
from fractions import Fraction as Q

from detect3_d4 import reduce_events
from detect3_d5 import Unknown


class Penetration(Unknown):
    """Negative gap witness (projected point, time, signed gap)."""


def edges(poly):
    return zip(poly, poly[1:]+poly[:1])


def cross(a, b, p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])


def fan(poly):
    for i in range(1, len(poly)-1):
        yield poly[0], poly[i], poly[i+1]


def sheet(tris):
    """Consistent vertex traces, oriented single cover of a convex polygon."""
    heights = {}
    counts = Counter()
    area2 = Q(0)
    for tri, z in tris:
        for p, h in zip(tri, z):
            if heights.setdefault(p, h) != h:
                raise Unknown("discontinuous sheet", p)
        counts.update(edges(tri))
        area2 += cross(*tri)
    if not counts or max(counts.values()) > 1:
        raise Unknown("missing or duplicate sheet")
    rim = [(a, b) for a, b in counts if (b, a) not in counts]
    if not rim or len({a for a, b in rim}) != len(rim):
        raise Unknown("nonmanifold boundary")
    if any(cross(a, b, p) < 0 for a, b in rim for p in heights):
        raise Unknown("hole or unsupported nonconvex projection")
    return area2, rim


def decode(soup):
    lower, upper = [], []
    for face in soup:
        if len(face) != 3:
            raise Unknown("nontriangle")
        points, heights = [], []
        for curve in face:
            if len(curve) != 3 or any(len(p) != 3 or any(type(v) not in (int, Q) for v in p)
                                      for p in curve):
                raise Unknown("exact quadratic controls required")
            xy = tuple(map(Q, curve[0][:2]))
            if any(tuple(p[:2]) != xy for p in curve):
                raise Unknown("moving projection")
            points.append(xy)
            heights.append(tuple(Q(p[2]) for p in curve))
        orient = cross(*points)
        if not orient:
            raise Unknown("collapsed projection")
        if orient > 0:
            lower.append((points, heights))
        else:
            upper.append((points[::-1], heights[::-1]))
    return lower, upper


def clip(poly, tri):
    """Convex intersection; keep collinear subdivision vertices."""
    for a, b in edges(tri):
        out = []
        for p, q in edges(poly):
            d, e = cross(a, b, p), cross(a, b, q)
            if d >= 0:
                out.append(p)
            if d*e < 0:
                out.append(tuple(x+d*(y-x)/(d-e) for x, y in zip(p, q)))
        if len(out) < 3:
            return []
        poly = out
    return poly


def height(p, tri, z):
    a, b, c = tri
    weights = (cross(b, c, p), cross(c, a, p), cross(a, b, p))
    h = tuple(sum(w*v for w, v in zip(weights, row))/sum(weights) for row in zip(*z))
    return h, "VEF"[sum(w != 0 for w in weights)-1]


def overlay(soup):
    bottom, top = decode(soup)
    area, rim = sheet(bottom)
    other, _ = sheet(top)
    total = Q(0)
    gap, features = {}, {}
    graph = defaultdict(set)
    volume = [Q(0)]*3
    for a, za in bottom:
        for b, zb in top:
            poly = clip(a, b)
            size = sum(cross(*t) for t in fan(poly))
            if not size:
                continue
            total += size
            for p in poly:
                low, l = height(p, a, za)
                high, h = height(p, b, zb)
                values = tuple(x-y for x, y in zip(high, low))
                if gap.setdefault(p, values) != values:
                    raise Unknown("inconsistent overlay", p)
                features[p] = l+h
                # Every straight segment between positive vertices stays open.
                graph[p].update(poly)
            for tri in fan(poly):
                for j in range(3):
                    volume[j] += cross(*tri)*sum(gap[p][j] for p in tri)/6
    if area != other or total != area:
        raise Unknown("different projected domains")
    for p, z in gap.items():
        if any(z) and any(cross(a, b, p) == 0 for a, b in rim):
            raise Unknown("open rim", p)
    return gap, features, graph, tuple(volume)


def value(z, t):
    a, b, c = z
    return (1-t)**2*a+2*t*(1-t)*b+t*t*c


def minima(gap):
    contacts = defaultdict(set)
    worst = None
    for p, z in gap.items():
        if not any(z):
            continue
        a, b, c = z
        d = a-2*b+c
        candidates = [Q(0), Q(1)]
        if d > 0 and 0 < a-b < d:
            candidates.append((a-b)/d)
        for t in candidates:
            v = value(z, t)
            if v < 0 and (worst is None or v < worst[2]):
                worst = p, t, v
            if not v:
                contacts[t].add(p)
    if worst is not None:
        raise Penetration(*worst)
    return dict(contacts)


def certify(soup, motion):
    if motion != "quadratic":
        raise Unknown("missing motion contract")
    gap, features, graph, volume = overlay(soup)
    contacts = minima(gap)
    knots = sorted({Q(0), Q(1)} | contacts.keys())
    layers = []
    for i, t in enumerate(knots):
        for time in ([t, (t+knots[i+1])/2] if i+1 < len(knots) else [t]):
            opened = {p for p, z in gap.items() if value(z, time) > 0}
            groups = []
            while opened:
                todo = {opened.pop()}
                group = set()
                while todo:
                    p = todo.pop()
                    group.add(p)
                    new = graph[p] & opened
                    opened -= new
                    todo.update(new)
                groups.append((frozenset(group), False))
            if bool(groups) != (value(volume, time) > 0):
                raise Unknown("inconsistent empty volume", time)
            layers.append((time, time == t, groups))
    return reduce_events(layers), {t: {p: features[p] for p in points}
                                   for t, points in contacts.items()}, volume
