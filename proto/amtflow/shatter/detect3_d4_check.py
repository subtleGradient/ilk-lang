"""Read-only RECORD3 consumer and independent D3 regression. No campaign."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import random
from tempfile import TemporaryDirectory

import numpy as np

from detect3_d3 import slices, vertices
from detect3_d3_check import FREEZE, block, refine
from detect3_d4 import bound, complete, edges_at, reduce_events
from record3 import load, recipe, record, restore, state_hash
from record3_check import faces, from_meet, resume_meet


def emit(panel, **data):
    print(json.dumps(dict(panel=panel, diagnostic=True, **data), sort_keys=True), flush=True)


def regression(scale):
    rng = random.Random(int(FREEZE[:16], 16))
    counts = Counter()
    for index in range(8):
        for name, frames, truth, expected, events in block(rng, index):
            if scale == 2:
                frames = tuple(map(refine, frames))
            cache = {}
            layers = []
            for t, exact, opened in slices(frames, 1):
                if opened not in cache:
                    cache[opened] = vertices(opened, scale*12)
                layers.append((t, exact, cache[opened]))
            ends, pairs, actual = reduce_events(layers)
            mapped = [[next(s for s in side if tuple(scale*x for x in p) in s)
                       for p in anchors] for anchors, side in zip(truth, ends)]
            assert all(len(set(m)) == len(m) == len(s) for m, s in zip(mapped, ends))
            assert "".join(pairs[key] for key in product(*mapped)) == expected, (index, name)
            assert actual == events, (index, name, actual, events)
            assert reduce_events([layers[0], None, layers[-1]]) is None
            counts.update(expected)
            counts.update(histories=1, events=events.total(), enclosed=sum(map(len, ends)))
    emit("D3", n=scale*12, counts=counts)


def octahedron(root):
    spec = recipe("faces")
    record(root, spec, faces(spec))
    saved = load(root)
    a, b = saved[1]["x"], saved[2]["x"]
    assert np.array_equal(a, saved[3]["x"]) and np.array_equal(b, saved[4]["x"])
    assert np.array_equal(a[:, 1:], b[:, 1:]) and not a[:, 0].any()
    assert np.array_equal(b[:, 0], b[:, 1:].sum(axis=1)/6)
    # Linear segments between these quarter-tick states; velocities are payloads.
    paths = []
    for heights in ((0, .25, .5, .75, 1), (0, .5, 0, .5, 1)):
        path = [a if h == 0 else b if h == 1 else a+h*(b-a) for h in heights]
        samples = {**saved, 1: {**saved[1], "x": path[0]}, 2: {**saved[2], "x": path[-1]}}
        assert all(state_hash(samples[k]) == state_hash(saved[k]) for k in saved)
        paths.append(sum(np.array_equal(p, a) for p in path[1:-1]))
    assert paths == [0, 1]
    emit("faces", recipe=spec["sha256"], interior_closures=paths, motion="unresolved")


def check_motion(step, frame, first, motion):
    if motion != "endpoint-chord" or frame["time"] != step*.00025:
        raise ValueError("missing drift or unsupported motion", step)
    for key in ("cells", "seams", "reference"):
        if not np.array_equal(first[key], frame[key]):
            raise ValueError("mesh epoch changed", step, key)


def must_reject(fn, *args):
    try:
        fn(*args)
    except (ValueError, ArithmeticError):
        return
    raise AssertionError("unsupported input accepted")


def replay(root):
    spec = recipe("meet")
    samples, run, _ = from_meet(spec, True)
    short, stop, _ = from_meet(spec, False)
    assert run["trigger"] == stop["trigger"] == 249*spec["dt"] and max(short) == 250
    short[250]["heat"] = np.asarray(stop["heat"])
    record(root, spec, {**samples, 250: short[250]})
    saved = load(root)
    first = saved[250]
    emit("meet-input", recipe=spec["sha256"], checkpoint=state_hash(first),
         saved=sorted(saved), dt=spec["dt"])
    ids, cells, pinned = complete(restore(spec, first))
    count = len(ids)
    assert not len(saved[249]["seams"]) and len(cells) == count+3
    assert np.array_equal(saved[249]["cells"], first["cells"])
    must_reject(check_motion, 251, first, first, "endpoint-chord")
    must_reject(check_motion, 250, first, first, None)
    must_reject(check_motion, 250, {**first, "seams": first["seams"][:-1]}, first, "endpoint-chord")
    # Positive determinants at both ends, collapsed in two directions at half.
    eye = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    turn = ((-1, 0, 0), (0, -1, 0), (0, 0, 1))
    must_reject(bound, (1, [eye, eye]), (1, [turn, eye]), 0, 1, False)
    before = edges_at(saved[249]["x"], ids, cells, pinned, first["reference"])
    assert all(not any(x) for x in (e[0] for e in before[1][count:]))
    bounds = []
    matched = []
    layers = [(249, True, [])]
    # Filler tetrahedra share internal triangles; use cell indices as tokens.
    opened = [(frozenset(range(count, len(cells))), False)]

    def frames():
        yield 250, first
        for step, frame, _, _ in resume_meet(spec, 250, first):
            yield step, frame

    for expected, (step, frame) in enumerate(frames(), 250):
        assert step == expected
        check_motion(step, frame, first, "endpoint-chord")
        if step in samples:
            assert state_hash(frame) == state_hash(samples[step])
            matched.append(step)
        after = edges_at(frame["x"], ids, cells, pinned, first["reference"])
        bounds.append(bound(before, after, step-1, count, step == 250))
        layers.extend([(Q(2*step-1, 2), False, opened), (step, True, opened)])
        before = after
    assert step == 280 and matched == sorted(k for k in samples if k >= 250)
    assert reduce_events(layers)[2] == Counter({(249, "birth"): 1})
    _, pairs, events = reduce_events(layers[2:])
    assert list(pairs.values()) == ["C"] and not events
    material = min(a for a, b in bounds)
    empty = min(b for a, b in bounds[1:])
    emit("meet-chords", drifts=len(bounds), material_cells=count, fillers=len(cells)-count,
         exact_matches=matched, birth=249, censored=step, vetoes=4,
         material=str(material), first_positive_controls=str(bounds[0][1]), empty=str(empty),
         approx=[float(x) for x in (material, bounds[0][1], empty)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    emit("sources", freeze="a4ed0cb", files={p.name: sha256(p.read_bytes()).hexdigest()
         for p in sorted(Path(__file__).parent.glob("detect3_d[34]*.py"))})
    for scale in (1, 2):
        regression(scale)
    with TemporaryDirectory() as tmp:
        octahedron(Path(tmp)/"faces")
        replay(Path(tmp)/"meet")
