"""D5 planted oracle. No case identifiers or anchor answers enter certify()."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
import sys

from detect3_d4 import boundary
from detect3_d5 import Unknown, at, certify


FREEZE = "0fa9d9373bcced0375f60ab03b3f38be9db35e79"
BASE = [(0, 0), (3, 0), (6, 0), (6, 6), (3, 6), (0, 6),
        (3, 2), (3, 4), (1, 3), (5, 3)]
RINGS = ((0, 1, 6, 7, 4, 5), (1, 2, 3, 4, 7, 6))


def build(rng):
    # Two fans with three common edges. Index 6,7 are rim ports; 8,9 lobe centers.
    names = rng.sample(range(1000), 34)
    lo = names[:10]
    hi = names[10:20]
    lower = names[20:30]
    upper = lower[:6]+names[30:]
    pairs = list(zip(lower[6:], upper[6:]))
    cells = []
    for center, ring in enumerate(RINGS, 8):
        for a, b in zip(ring, ring[1:]+ring[:1]):
            i, j, k = sorted((a, b, center))
            (x, y), (u, v), (r, s) = [BASE[h] for h in (i, j, k)]
            orientation = (u-x)*(s-y)-(v-y)*(r-x)
            for bottom, top, material in ((lo, lower, True), (lower, upper, False), (upper, hi, True)):
                for sign, tet in ((1, (bottom[i], bottom[j], bottom[k], top[k])),
                                  (-1, (bottom[i], bottom[j], top[j], top[k])),
                                  (1, (bottom[i], top[i], top[j], top[k]))):
                    if len(set(tet)) < 4:
                        continue
                    if sign*orientation < 0:
                        tet = (tet[1], tet[0], *tet[2:])
                    cells.append((tet, material))
    rng.shuffle(cells)
    pinned = {id_: (*point, z) for layer, z in ((lo, -4), (hi, 4), (lower[:6], 0))
              for id_, point in zip(layer, BASE)}
    exterior = boundary([tet for tet, _ in cells])
    assert set().union(*exterior) == pinned.keys()
    drift = {i: tuple(Q(rng.choice((-2, -1, 1, 2)), 32) for _ in range(3)) for i in range(6, 10)}
    tilt = {i: (Q(rng.choice((-1, 1)), 64), Q(rng.choice((-1, 1)), 64), 1) for i in drift}

    def geometry(heights):
        paths = {key: (p,)*3 for key, p in pinned.items()}
        for i, h in enumerate(heights, 6):
            for vertex, sign in ((lower[i], -1), (upper[i], 1)):
                paths[vertex] = tuple(
                    tuple(x+d*Q(j, 2)+sign*amp*t for x, d, t in zip((*BASE[i], 0), drift[i], tilt[i]))
                    for j, amp in enumerate(h))
        return paths, cells, pairs, (pinned, exterior)
    return geometry


def cases(rng):
    make = build(rng)
    t, u = rng.sample([Q(1, 3), Q(2, 3), Q(1, 4), Q(3, 4), Q(2, 5), Q(3, 5)], 2)
    def pinch(r):
        return (r*r, -r*(1-r), (1-r)**2)
    p, q = pinch(t), pinch(u)
    chord = (p[0], (p[0]+p[2])/2, p[2])
    h, z = (Q(1, 2),)*3, (0,)*3
    touch = [(t, "split"), (t, "merge")]
    replace = [(t, "death"), (t, "birth")]
    both, left = [2, 3], [2]
    plans = [
        ("open", [h]*4, left, left, "C", [], {}),
        ("divided", [z, z, h, h], both, both, "CSSC", [], {}),
        ("pinch", [p, p, h, h], left, left, "A", touch, {t: [0, 1]}),
        ("single", [z, p, h, h], left, left, "A", touch, {t: [1]}),
        ("bypass", [p, q, h, h], left, left, "C", [], {t: [0], u: [1]}),
        ("beside", [z, z, p, h], both, both, "SSSC", replace, {t: [2]}),
        ("whole", [p]*4, left, left, "S", replace, {t: range(4)}),
        ("split", [pinch(1)]*2+[h, h], left, both, "AA", [(1, "split")], {1: [0, 1]}),
        ("merge", [pinch(0)]*2+[h, h], both, left, "AA", [(0, "merge")], {0: [0, 1]}),
        ("encounter", [(0, 1, 0)]*2+[h, h], both, both, "AAAA",
         [(0, "merge"), (1, "split")], {0: [0, 1], 1: [0, 1]}),
        ("chord", [chord, chord, h, h], left, left, "C", [], {}),
    ]
    for name, heights, start, end, links, events, contacts in plans:
        data = make(heights)
        pairs = data[2]
        roots = {r: {pairs[i] for i in which} for r, which in contacts.items()}
        fixed = {pairs[i] for i, control in enumerate(heights) if control == z}
        yield name, data, (start, end), links, Counter(events), roots, fixed


def compare(item, probes, counts):
    name, data, anchors, links, events, roots, fixed = item
    (ends, pairs, found), isolated, permanent = certify(*data, "quadratic", probes)
    assert (isolated, permanent) == (roots, fixed), ("contacts", isolated, permanent)
    assert events == found, ("events", events, found)
    # Locate each planted lobe by a filler spanning its two center traces.
    _, cells, sides, _ = data
    mapped = []
    for groups, indices in zip(ends, anchors):
        side = []
        for i in indices:
            group, = [g for g in groups if any(set(sides[i]) <= set(cells[j][0]) for j in g)]
            side.append(group)
        assert len(groups) == len(indices) == len(set(side)), ("partition", groups)
        mapped.append(side)
    answer = "".join(pairs[key] for key in product(*mapped))
    assert answer == links, ("links", answer, links)
    counts.update(links)
    counts.update(histories=1, events=found.total(), contacts=sum(map(len, isolated.values())),
                  permanent=len(permanent), enclosures=sum(map(len, ends)))


def controls(block, probes, counts):
    data = {item[0]: item[1] for item in block}
    paths, cells, pairs, shell = data["pinch"]
    chord = data["chord"][0]
    assert all((p[0], p[2]) == (chord[i][0], chord[i][2]) for i, p in paths.items())
    for cadence in ((0, 1), (0, Q(1, 2), 1)):
        # Static certificates at the observed ticks, without intervening motion.
        for r in cadence:
            static = {i: (at(p, r),)*3 for i, p in paths.items()}
            result, _, fixed = certify(static, cells, pairs, shell, "quadratic", probes)
            assert not fixed and len(result[0][0]) == 1
        counts[f"missed_at_{len(cadence)}_samples"] += 1
    opened = data["open"][0]
    bad = dict(opened)
    a, b = pairs[0]
    # Signed height (t-1/4)(t-3/4) reverses between two rational roots.
    for vertex, sign in ((a, -1), (b, 1)):
        bad[vertex] = tuple(tuple((x+y)/2+sign*h*(y-x) for x, y in zip(lo, hi))
                            for lo, hi, h in zip(opened[a], opened[b], (Q(3, 16), Q(-5, 16), Q(3, 16))))
    flat = dict(paths)
    flat[a] = (paths[a][0], paths[a][1], (3, 2, -4))
    flat[b] = (paths[b][0], paths[b][1],
               tuple(z+y-x for x, y, z in zip(paths[a][2], paths[b][2], flat[a][2])))
    moved = dict(paths)
    moved[next(iter(shell[0]))] = ((0, 0, 9),)*3
    for name, args, rule in (
        ("missing-pinch", data["pinch"], None), ("missing-chord", data["chord"], None),
        ("penetration", (bad, cells, pairs, shell), "quadratic"),
        ("flat", (flat, cells, pairs, shell), "quadratic"),
        ("broken", (paths, cells[1:], pairs, shell), "quadratic"),
        ("exterior", (moved, cells, pairs, shell), "quadratic"),
    ):
        try:
            certify(*args, rule, probes)
        except Unknown as exc:
            counts["veto:"+name] += 1
            counts["reason:"+str(exc.args[0])] += 1
        else:
            raise AssertionError(("accepted", name))


def main():
    rng = random.Random(int(FREEZE[:16], 16))
    blocks = [list(cases(rng)) for _ in range(8)]
    panel = [(i, item) for i, block in enumerate(blocks) for item in block]
    rng.shuffle(panel)
    print(json.dumps(dict(planted=True, freeze=FREEZE, files={
        name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
        for name in ("detect3_d4.py", "detect3_d5.py", Path(__file__).name)})), flush=True)
    ok = True
    for probes in (1, 2):
        counts = Counter()
        failures = []
        for i, item in panel:
            try:
                compare(item, probes, counts)
            except (Unknown, AssertionError, ValueError) as exc:
                failures.append((i, item[0], repr(exc)))
        for i, block in enumerate(blocks):
            try:
                controls(block, probes, counts)
            except (Unknown, AssertionError, ValueError) as exc:
                failures.append((i, "controls", repr(exc)))
        print(json.dumps(dict(planted=True, probes=probes, counts=counts, failures=failures),
                         sort_keys=True), flush=True)
        ok &= not failures
    return int(not ok)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    sys.exit(main())
