"""D7: every disjoint-endpoint pair on the reconstructed RECORD3 fan."""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from detect3_d4 import det
from detect3_d7 import predicate
from record3 import load, recipe, record, restore, state_hash
from record3_check import from_meet, resume_meet


E = Q(1, 2**53)


def emit(panel, **fields):
    print(json.dumps(dict(diagnostic=True, panel=panel, **fields), sort_keys=True), flush=True)


def point(start, end, axis, t):
    """Direct exact test, independent of the control net."""
    p = [tuple((1-t)*x+t*y for x, y in zip(a, b)) for a, b in zip(start, end)]
    if axis is None:
        vol = det(*(tuple(y-x for x, y in zip(p[0], v)) for v in p[1:]))
        return "+" if vol > 0 else "-" if vol < 0 else "?"
    a, b, c, d = [tuple(x for j, x in enumerate(v) if j != axis) for v in p]

    def turn(u, v, w):
        return (u[0]*(v[1]-w[1])+v[0]*(w[1]-u[1])+w[0]*(u[1]-v[1]))
    x = turn(a, b, c)*turn(a, b, d)
    y = turn(c, d, a)*turn(c, d, b)
    return "outside" if x > 0 or y > 0 else "cross" if x < 0 and y < 0 else "?"


def query(a, b, axis, radius, release=False):
    leaves = list(predicate(a, b, axis, radius, open_left=release))
    assert leaves[0][0] == 0 and leaves[-1][1] == 1
    assert all(x[1] == y[0] for x, y in zip(leaves, leaves[1:]))
    for l, r, verdict in leaves:
        if verdict != "?":
            for t in (l, (l+r)/2, r):
                if t or not release:
                    assert point(a, b, axis, t) == verdict, (axis, l, r, t, verdict)
    return leaves


def controls():
    # Horizontal segment and a translating vertical segment, all in unit cube.
    def pair(x, dz):
        return ((Q(1, 4), Q(1, 2), Q(1, 2)), (Q(3, 4), Q(1, 2), Q(1, 2)),
                (x, Q(1, 4), Q(1, 2)+dz), (x, Q(3, 4), Q(1, 2)+dz))

    def labels(a, b, axis, r):
        return {v for l, h, v in query(a, b, axis, r)}
    for r in (0, E):
        p, q = pair(0, Q(1, 8)), pair(1, Q(1, 8))
        spans = query(p, q, 2, r)
        assert {v for _, _, v in spans} == {"outside", "cross", "?"}
        assert all(any(l <= t <= h and v == "?" for l, h, v in spans)
                   for t in (Q(1, 4), Q(3, 4)))
        a, b = pair(Q(3, 8), -Q(1, 8)), pair(Q(5, 8), Q(1, 8))
        assert labels(a, b, 2, r) == {"cross"}
        assert labels(a, b, None, r) == {"+", "-", "?"}
        assert point(a, b, None, Q(1, 2)) == "?"
        # Viewed along y the vertical segment projects to a point at plane contact.
        assert "cross" not in labels(a, b, 1, r)
    sides = []
    for z in (-E/4, E/4):
        a, b = pair(Q(3, 8), z), pair(Q(5, 8), z)
        sides.append(labels(a, b, None, 0))
        assert labels(a, b, None, E) == {"?"}
        assert labels(a, b, 2, None) == {"?"}
    assert {"+", "-"} == sides[0] | sides[1] and sides[0] != sides[1]
    emit("moving-controls", projected_changes=["1/4", "3/4"], contact="1/2",
         ambiguous_offsets=["-2^-55", "2^-55"], passed=True)


def replay(path):
    spec = recipe("meet")
    assert spec["sha256"] == "9a644db6749b8c1f230685dbc0048d56fee236e182c8cab7fa94e94814723945"
    samples, run, _ = from_meet(spec, True)
    short, stop, _ = from_meet(spec, False)
    assert run["trigger"] == stop["trigger"] == 249*spec["dt"] and max(short) == 250
    short[250]["heat"] = np.asarray(stop["heat"])
    record(path, spec, {**samples, 250: short[250]})
    saved = load(path)
    first = saved[250]
    assert state_hash(first) == "13c0836709a1c4e104c47f7b6c0b619681cb95ee6e386c53d9de4bb4b3f612fd"
    mesh = restore(spec, first)
    groups = mesh.groups().ravel()
    edges, corners = set(), {}
    for face in mesh.seams:
        for owner in mesh.faces[face]:
            ids = mesh.corners(owner, face)
            for i in ids:
                corners.setdefault(int(groups[i]), set()).add(i)
            edges.update(combinations(sorted(int(groups[i]) for i in ids), 2))
    pairs = [(a, b) for a, b in combinations(sorted(edges), 2) if set(a).isdisjoint(b)]
    assert len(corners) == 5 and len(edges) == 9 and len(pairs) == 12

    def extract(frame):
        flat = frame["x"].reshape(-1, 3)
        out = {}
        for key, indices in corners.items():
            out[key], = {tuple(Q(float(v)) for v in flat[i]) for i in indices}
        return out

    frames = [extract(saved[249]), extract(first)]
    matches = []
    for step, f, _, _ in resume_meet(spec, 250, first):
        assert step == len(frames)+249 and f["time"] == step*spec["dt"]
        for k in ("seams", "cells"):
            assert np.array_equal(f[k], first[k])
        if step in samples:
            assert state_hash(f) == state_hash(samples[step])
            matches.append(step)
        frames.append(extract(f))
    assert len(frames) == 32 and matches == list(range(252, 281, 4))
    emit("replay", recipe=spec["sha256"], checkpoint=state_hash(first), matches=matches,
         pairs=pairs, drifts=31)
    return frames, pairs


def audit(frames, pairs, radius):
    counts = Counter()
    examples, brackets = {}, []
    exposures = Counter()
    for step, (start, end) in enumerate(zip(frames, frames[1:]), 249):
        for idx, (u, v) in enumerate(pairs):
            a = tuple(start[i] for i in u+v)
            b = tuple(end[i] for i in u+v)
            if step == 249:
                counts["initial_coincident_endpoints"] += int(bool(set(a[:2]) & set(a[2:])))
            spatial = query(a, b, None, radius, step == 249)
            separated = all(s != "?" for _, _, s in spatial)
            counts["separated" if separated else "uncertain_3d"] += 1
            for axis in (None, 0, 1, 2):
                leaves = spatial if axis is None else query(a, b, axis, radius, step == 249)
                states = {s for _, _, s in leaves}
                for l, r, status in leaves:
                    exposures[("3d:" if axis is None else "view:")+status] += r-l
                    if status == "?":
                        brackets.append((step, idx, axis, str(l), str(r)))
                if axis is None:
                    continue
                status = next(iter(states)) if len(states) == 1 else "?"
                counts["view:"+status] += 1
                if status == "cross":
                    counts["separated_cross"] += int(separated)
                    counts[f"cross_axis:{axis}"] += 1
                    examples.setdefault("cross", (step, idx, axis))
                if {"cross", "outside"} <= states:
                    counts["transition_drifts"] += 1
                    examples.setdefault("transition", (step, idx, axis))
            assert query(a, b, None, None) == [(0, 1, "?")]
    emit("tube", radius=str(radius), counts=counts, examples=examples,
         duration={k: str(v) for k, v in exposures.items()}, unresolved=brackets)
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    emit("sources", freeze="58d42f8", files={name: sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
         for name in ("detect3_d4.py", "detect3_d7.py", Path(__file__).name)})
    controls()
    with TemporaryDirectory() as root:
        frames, pairs = replay(Path(root)/"meet")
    exact = audit(frames, pairs, 0)
    tube = audit(frames, pairs, E)
    assert exact["separated_cross"] > 0 and exact["separated"] == 31*12
