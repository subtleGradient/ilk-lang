"""D6 manufactured two-sheet oracle. Only shuffled triangles enter the verifier."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
import sys

from detect3_d6 import Penetration, Unknown, certify, cross, overlay, value


FREEZE = "ea050848c439aea0f6fea4d148269213562a4dce"
ZERO = (0,)*3
BOX = [(0, 0), (8, 0), (8, 8), (0, 8)]
FLAT = ([(BOX[0], BOX[1], BOX[2]), (BOX[0], BOX[2], BOX[3])], {})


def ring(center, points):
    return [(center, p, q) for p, q in zip(points, points[1:]+points[:1])]


def roofs(h, ridge, horizontal=False):
    # Independent orthogonal ridges intersect at (4,4), not a mesh vertex.
    left = [(0, 0), (4, 0), (4, 2), (4, 6), (4, 8), (0, 8)]
    right = [(4, 0), (8, 0), (8, 8), (4, 8), (4, 6), (4, 2)]
    faces = ring((2, 4), left)+ring((6, 4), right)
    z = {(2, 4): h, (6, 4): h, (4, 2): ridge, (4, 6): ridge}
    if horizontal:
        return [tuple(p[::-1] for p in f) for f in faces], {p[::-1]: v for p, v in z.items()}
    return faces, z


def isolated(center, h, tip):
    inner = [(2, 2), (6, 2), (6, 6), (2, 6)]
    faces = ring(center, inner)
    for i in range(4):
        faces.extend([(BOX[i-1], BOX[i], inner[i]), (BOX[i-1], inner[i], inner[i-1])])
    return faces, {**dict.fromkeys(inner, h), center: tip}


def integrate(surface):
    """Integrate each construction independently before combining surfaces."""
    faces, z = surface
    return tuple(sum(Q(abs(cross(*f)), 6)*sum(z.get(p, ZERO)[i] for p in f)
                     for f in faces) for i in range(3))


def soup(rng, lower, upper):
    result = []
    for sign, (faces, z) in ((-1, lower), (1, upper)):
        for f in faces:
            if sign*cross(*f) > 0:
                f = f[::-1]
            j = rng.randrange(3)
            # Common sloped, accelerating reference cancels only after interpolation.
            result.append(tuple(tuple((x, y, Q(x+2*y, 8)+i*i+sign*amp)
                                      for i, amp in enumerate(z.get((x, y), ZERO)))
                                for x, y in f[j:]+f[:j]))
    rng.shuffle(result)
    return result


def refine(tris):
    result = []
    for tri in tris:
        if cross(*(path[0][:2] for path in tri)) < 0:
            result.append(tri)
            continue
        center = tuple(tuple(Q(sum(coords), 3) for coords in zip(*row)) for row in zip(*tri))
        result.extend(ring(center, tri))
    return result


def block(rng, index):
    t = rng.choice([Q(1, 3), Q(2, 3), Q(2, 5), Q(3, 5)])
    eps = Q(1, 2**(20 if index % 2 == 0 else 90))
    center = (4, rng.choice([Q(5, 2), Q(7, 2), 3, 5]))
    h = (Q(rng.randint(5, 9), 4),)*3
    p = (t*t, -t*(1-t), (1-t)**2)
    near, bad = (tuple(x+d for x in p) for d in (eps, -eps))
    chord = (p[0], (p[0]+p[2])/2, p[2])
    first, both = [(2, 4)], [(2, 4), (6, 4)]
    plans = []
    for kind, point in (("VF", center), ("EE", (4, 4))):
        for suffix, tip in (("", p), ("-near", near), ("-bad", bad)):
            lower, upper = ((FLAT, isolated(center, h, tip)) if kind == "VF" else
                            (roofs(h, ZERO, True), roofs(h, tip)))
            if index % 4 >= 2:
                lower, upper = upper, lower
            feature = ("VF" if index % 4 >= 2 else "FV") if kind == "VF" else "EE"
            anchor = [(2, 2)] if kind == "VF" else first
            witness = (point, t, -eps) if suffix == "-bad" else None
            plans.append((kind+suffix, lower, upper, anchor, anchor, "C", [],
                          {t: {point: feature}} if not suffix else {}, witness))
    for name, height, ridge, start, end, answer, events in [
        ("pinch", h, p, first, first, "A", [(t, "split"), (t, "merge")]),
        ("near-cut", h, near, first, first, "C", []),
        ("divided", h, ZERO, both, both, "CSSC", []),
        ("split", h, (1, 0, 0), first, both, "AA", [(1, "split")]),
        ("merge", h, (0, 0, 1), both, first, "AA", [(0, "merge")]),
        ("encounter", h, (0, 1, 0), both, both, "AAAA", [(0, "merge"), (1, "split")]),
        ("replace", p, p, first, first, "S", [(t, "death"), (t, "birth")]),
        ("chord", h, chord, first, first, "C", []),
    ]:
        plans.append((name, FLAT, roofs(height, ridge), start, end, answer, events,
                      {r: None for r, _ in events}, None))
    for name, lo, hi, start, end, answer, events, contacts, witness in plans:
        vol = tuple(a+b for a, b in zip(integrate(lo), integrate(hi)))
        yield name, soup(rng, lo, hi), (start, end), answer, Counter(events), contacts, witness, vol


def compare(case, refined, counts):
    name, tris, anchors, answer, events, contacts, witness, vol = case
    if refined:
        tris = refine(tris)
    try:
        (ends, pairs, found), touches, actual = certify(tris, "quadratic")
    except Penetration as exc:
        assert witness == exc.args, (witness, exc.args)
        if name == "EE-bad":
            gap = overlay(tris)[0]
            for pt in {curve[0][:2] for face in tris for curve in face}:
                a, b, c = gap[pt]
                d = a-2*b+c
                assert a >= 0 and c >= 0
                if d > 0 and 0 < a-b < d:
                    assert value(gap[pt], (a-b)/d) >= 0
            counts["vertex_only_misses"] += 1
        counts["penetrations"] += 1
        return
    assert witness is None, "missed penetration"
    assert actual == vol, ("volume", actual, vol)
    assert events == found and touches.keys() == contacts.keys(), (found, touches)
    for t, points in contacts.items():
        if points is not None:
            assert touches[t].keys() == points.keys(), touches
            assert refined or touches[t] == points, touches
            counts["isolated"] += 1
    mapped = []
    for side, expected in zip(ends, anchors):
        row = [next(group for group in side if p in group) for p in expected]
        assert len(set(row)) == len(expected) == len(side), (side, expected)
        mapped.append(row)
    assert "".join(pairs[key] for key in product(*mapped)) == answer, pairs
    counts.update(answer)
    counts.update(valid=1, volumes=1, enclosures=sum(map(len, ends)), events=events.total())
    if "near" in name:
        counts["near"] += 1


def controls(cases, refined, counts):
    data = {c[0]: refine(c[1]) if refined else c[1] for c in cases}
    pin, chord = data["pinch"], data["chord"]
    # Compare original vertices, disregarding randomized corner and face order.
    def endpoints(tris):
        return Counter(tuple(sorted((c[0], c[-1]) for c in f)) for f in tris)
    assert endpoints(pin) == endpoints(chord)
    def perturb(tris, fn):
        return [tuple(tuple(fn(p, i) for i, p in enumerate(c)) for c in f) for f in tris]
    rim = perturb(pin, lambda p, i: (p[0], p[1], p[2]+1) if p[:2] == (0, 0) else p)
    # Move only upper rim, keeping its own sheet continuous.
    rim = [f if cross(*(c[0][:2] for c in f)) > 0 else g for f, g in zip(pin, rim)]
    moving = perturb(pin, lambda p, i: (p[0]+i, p[1], p[2]))
    flat = [(pin[0][0], pin[0][0], pin[0][2])]+pin[1:]
    for name, soup_, rule in (("pinch", pin, None), ("chord", chord, None),
                              ("rim", rim, "quadratic"), ("moving", moving, "quadratic"),
                              ("flat", flat, "quadratic"), ("hole", pin[1:], "quadratic")):
        try:
            certify(soup_, rule)
        except Penetration:
            raise AssertionError(("spurious penetration", name))
        except Unknown as exc:
            counts["censor:"+name] += 1
            counts["reason:"+exc.args[0]] += 1
        else:
            raise AssertionError(("accepted", name))


def main():
    rng = random.Random(int(FREEZE[:16], 16))
    cases = [list(block(rng, i)) for i in range(8)]
    panel = [(i, c) for i, row in enumerate(cases) for c in row]
    rng.shuffle(panel)
    print(json.dumps(dict(planted=True, freeze=FREEZE, files={
        name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
        for name in ("detect3_d4.py", "detect3_d5.py", "detect3_d6.py", Path(__file__).name)})), flush=True)
    ok = True
    for refined in (False, True):
        counts, failures = Counter(), []
        for i, case in panel:
            try:
                compare(case, refined, counts)
            except (Unknown, AssertionError, StopIteration, KeyError) as exc:
                failures.append((i, case[0], repr(exc)))
        for i, row in enumerate(cases):
            try:
                controls(row, refined, counts)
            except (Unknown, AssertionError) as exc:
                failures.append((i, "controls", repr(exc)))
        print(json.dumps(dict(planted=True, refined=refined, counts=counts, failures=failures),
                         sort_keys=True), flush=True)
        ok &= not failures
    return int(not ok)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    sys.exit(main())
