"""D3 construction oracle and blind planted scoring."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
import sys

from detect3_d3 import track, vertices, tetrahedra, volume

FREEZE = "ea905d28b80166e3e6c8e9ecaee38bae33e2b1a7"
N = 12


def refine(f):
    # Use units of half the old amplitude; the sparse default must remain -1.
    out = {}
    for p in f:
        for d in product((0, 1), repeat=3):
            for sign in (-1, 1):
                q = tuple((x+sign*y) % N for x, y in zip(p, d))
                mid = tuple((2*x+sign*y) % (2*N) for x, y in zip(p, d))
                out[mid] = Q(f[p]+f.get(q, -1), 2)
    return out


def block(rng, index):
    axes = rng.sample(range(3), 3)
    shift = [rng.randrange(N) for i in axes]
    if index % 2 == 0:
        shift[0] = N-2

    def transform(p):
        return tuple((p[i]+shift[i]) % N for i in axes)

    def row(*xs):
        return {(x, 2, 2): 1 for x in xs}

    def case(name, frames, first, last, links, *events):
        return (name, tuple({transform(p): x for p, x in f.items()} for f in frames),
                tuple(tuple(transform(p) for p in end) for end in (first, last)),
                links, Counter(events))

    a, b, c = row(2), row(3), row(4)
    left, right = (2, 2, 2), (4, 2, 2)
    one, two = [left], [left, right]
    death = ((1, "death"), (1, "birth"))
    yield case("still", [a]*3, one, one, "C")
    yield case("move", [a, a | b | c, c], one, [right], "C")
    shut = {left: 0}
    yield case("replace", [a, shut, a], one, one, "S", *death)
    yield case("partial", [a | b, dict.fromkeys(a | b | c, 0), b | c], one, [right], "S", *death)
    yield case("beside", [a | c, shut | c, a | c], two, two, "SSSC", *death)
    joined, apart = a | b | c, a | c
    yield case("split", [joined, apart, apart], one, two, "AA", (Q(1, 2), "split"))
    yield case("merge", [apart, apart, joined], two, one, "AA", (Q(3, 2), "merge"))
    touch = apart | {(3, 2, 2): 0}
    yield case("pinch", [joined, touch, joined], one, one, "A", (1, "split"), (1, "merge"))
    yield case("encounter", [apart, joined, apart], two, two, "AAAA",
               (Q(1, 2), "merge"), (Q(3, 2), "split"))
    banks = {(x, y, 2): 1 for x in (2, 4) for y in range(2, 7)}
    old = banks | b
    new = banks | {(3, 6, 2): 1}
    yield case("exchange", [old, new, new], one, one, "A",
               (Q(1, 2), "split"), (Q(1, 2), "merge"))
    channel = row(*range(N))
    cut = row(*range(1, N))
    yield case("vent", [cut, channel, cut], one, one, "A",
               (Q(1, 2), "vent"), (Q(3, 2), "seal"))
    loop = {(x, y, 2): 1 for x in range(2, 8) for y in range(2, 8)
            if x in (2, 7) or y in (2, 7)}
    stacked = loop | {(2, 2, 6): 1, (2, 2, 7): 1}
    layers = [left, (2, 2, 6)]
    yield case("stacked", [stacked]*3, layers, layers, "CSSC")
    noise = {}
    for _ in range(rng.randint(2, 5)):
        x, y = rng.randrange(N), rng.randrange(N)
        for i, j, z in product(range(2), range(2), range(N)):
            noise[(x+i) % N, (y+j) % N, z] = 1
    yield case("random", [noise]*3, [], [], "")
    if index == 0:
        yield case("solid", [{}]*3, [], [], "")
        yield case("empty", [dict.fromkeys(product(range(N), repeat=3), 1)]*3, [], [], "")
        yield case("zero", [touch]*3, two, two, "CSSC")


def score(cases, scale, probes, method):
    counts = Counter()
    failures = []
    for index, (name, frames, truth, labels, events) in cases:
        ends, links, found = track(frames, N*scale, probes, method, "affine")
        problems = []
        counts["histories"] += 1
        for side, anchors in zip(ends, truth):
            counts["expected_enclosed"] += len(anchors)
            counts["found_enclosed"] += len(side)
        mapped = [[next((s for s in side if tuple(scale*x for x in p) in s), None)
                   for p in anchors] for anchors, side in zip(truth, ends)]
        if any(None in m or len(set(m)) != len(m) or len(m) != len(s)
               for m, s in zip(mapped, ends)):
            problems.append(("enclosures", list(map(len, ends))))
        for key, label in zip(product(*mapped), labels, strict=True):
            observed = links.get(key, "miss")[0].upper()
            counts[label+":"+observed] += 1
            if observed != label:
                problems.append(("pair", label, observed))
        counts["events"] += events.total()
        counts["missed_events"] += (events-found).total()
        counts["extra_events"] += (found-events).total()
        if events != found:
            problems.append(("events", str(events), str(found)))
        if name == "still":
            if not ends[0] or volume(frames[0], ends[0][0], N*scale) != Q(1, 2):
                problems.append("volume")
        if track((frames[0], None, frames[2]), N*scale, probes, method, "affine") is not None:
            problems.append("gap")
        else:
            counts["gaps_censored"] += 1
        if problems:
            failures.append((index, name, problems))
            counts["failed:"+name] += 1
    print(json.dumps(dict(planted=True, n=N*scale, probes=probes, tracker=method.__name__,
                          counts=counts, failures=failures), sort_keys=True), flush=True)
    return not failures


def main():
    rng = random.Random(int(FREEZE[:16], 16))
    cases = [(i, item) for i in range(8) for item in block(rng, i)]
    rng.shuffle(cases)
    print(json.dumps(dict(planted=True, freeze=FREEZE, python=sys.version,
                          sources={p.name: sha256(p.read_bytes()).hexdigest()
                                   for p in sorted(Path(__file__).parent.glob("detect3_d3*.py"))})), flush=True)
    ok = True
    for scale in (1, 2):
        if scale == 2:
            cases = [(i, (name, tuple(map(refine, frames)), *rest))
                     for i, (name, frames, *rest) in cases]
        for probes, method in product((1, 2), (vertices, tetrahedra)):
            ok &= score(cases, scale, probes, method)
    return int(not ok)


if __name__ == "__main__":
    sys.exit(main())
