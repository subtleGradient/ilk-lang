"""D2 planted blind scoring. No case names, birth labels or expected links cross into assess()."""
from collections import Counter
from fractions import Fraction
import hashlib
import json
from pathlib import Path

import numpy as np
import scipy
from scipy.ndimage import label

from detect3_d2 import Motion, assess, render


FREEZE = "4812300d2bff16a681c15e1267c494998c080eba"
SEED = int(FREEZE[:16], 16)
METHODS = ("overlap", "centroid")
POSITIVE = ("still", "axial", "partial", "handoff")
CLOCK = tuple(range(5))


def emit(panel, **values):
    print(json.dumps(dict(kind="planted", synthetic=True, panel=panel, **values),
                     allow_nan=False, sort_keys=True), flush=True)


def block(rng, index):
    """Construct paired solid-face histories. Independently specify the event oracle."""
    x = int(rng.integers(1, 4))
    z = int(rng.integers(1, 6))
    width, depth = map(int, rng.integers(3, 6, size=2))
    mid = int(rng.choice([20, 22, 24, 26]))
    half = int(rng.choice([6, 8, 10]))
    opened = np.array([mid-half, mid+half])
    axes = tuple(int(i) for i in rng.permutation(2))
    flip_x, flip_z, reflect = rng.integers(2, size=3)

    def transform(h):
        h = h.transpose(0, axes[0]+1, axes[1]+1, 3)
        if flip_x:
            h = h[:, ::-1]
        if flip_z:
            h = h[:, :, ::-1]
        if reflect:
            h = 48-h[..., ::-1]
        return h.copy()

    def solid():
        return np.full((5, 12, 12, 2), mid, np.int64)

    cases = {}
    for name, span, step in (("still", width, 0), ("axial", width, 0),
                             ("partial", width, 1), ("handoff", 2, 2)):
        h = solid()
        for k in CLOCK:
            left = x + (step if k == 4 else 0)
            right = x + span + (step if k > 0 else 0)
            h[k, left:right, z:z+depth] = opened + (k if name == "axial" else 0)
        cases[name] = (transform(h), [], None)
        if name != "handoff":
            # Hide complete closure at a discarded knot; all retained face positions match.
            k = int(rng.choice([1, 3]))
            h[k] = mid
            cases[name+"-new"] = (transform(h), [(k, "death"), (k, "birth")], None)

    # A simultaneous local exchange must not censor an independent neighbour.
    h = solid()
    h[:, x:x+2, z:z+depth] = opened
    stable = transform(h)[0]
    anchor = tuple(np.argwhere(stable[..., 0] < stable[..., 1])[0])
    h[:, x+5:x+7, z:z+depth] = opened
    h[3, x+5:x+7, z:z+depth] = mid
    cases["neighbour"] = (transform(h), [(3, "death"), (3, "birth")], anchor)

    for name, closed, events in (("split", [2, 3, 4], ["split"]),
                                 ("merge", [0, 1, 2], ["merge"]),
                                 ("rejoin", [2], ["split", "merge"])):
        h = solid()
        h[:, x:x+5, z:z+depth] = opened
        h[closed, x+2, z:z+depth] = mid
        cases[name] = (transform(h), [(2, e) for e in events], None)

    # Each bridge always touches the tall left bay. It touches the right one iff
    # its lower face is below 32. At the selected crossing both cease to touch.
    h = solid()
    h[:, x:x+2, z:z+depth] = [12, 44]
    h[:, x+3:x+5, z:z+depth] = [16, 32]
    k = int(rng.integers(0, 4))
    a, b = (2, 4) if index % 2 else (4, 4)
    for tick in CLOCK:
        for j, bottom in enumerate(([32-a, 32+b] if tick <= k else [32+b, 32-a])):
            h[tick, x+2, z+2*j] = [bottom, bottom+6]
    cases["exchange"] = (transform(h), [(k+Fraction(a, a+b), "split"),
                                        (k+Fraction(b, a+b), "merge")], None)
    return cases


def oracle(name, frames, anchor, n):
    # Pair indices are observation-local. Locate the unaffected bay by a physical point
    # in the scorer only, without relying on the detector's component enumeration order.
    counts = tuple(map(len, frames))
    expected = {"split": (1, 2), "merge": (2, 1), "neighbour": (2, 2)}.get(name, (1, 1))
    assert counts == expected, (name, counts)
    if name in POSITIVE:
        return {(0, 0)}, set(), set()
    if name.endswith("-new"):
        return set(), {(0, 0)}, {(0, 0)}
    if name == "neighbour":
        i, j = [next(i for i, part in enumerate(frame)
                     if np.all(part.xyz[:, [0, 2]]//(n//12) == anchor, axis=1).any())
                for frame in frames]
        return {(i, j)}, {(1-i, 1-j), (i, 1-j), (1-i, j)}, {(1-i, 1-j)}
    return set(), set(), set()


def score(summary, name, mode, reading, truth, negative, replacements, events, expected):
    for key in METHODS:
        record = summary[mode, key]
        r = reading[key]
        links, sep, unknown = set(r["links"]), r["separated"], r["abstain"]
        assert not (links & sep or links & unknown or sep & unknown)
        record.update(cases=1, pairs=len(links | sep | unknown), positives=len(truth),
                      positive_links=len(links & truth), missed=len(truth-links),
                      false_links=len(links-truth), abstain=len(unknown),
                      separated=len(sep), false_separations=len(sep-negative),
                      replacements=len(replacements), confirmed=len(sep & replacements),
                      raw_false=len(r["raw"]-truth), raw_missed=len(truth-r["raw"]),
                      event_errors=int(events != (expected if mode == "complete" else None)))
        if mode == "complete" and truth:
            record["covered_"+name] += int(links == truth)
        if mode == "complete" and events == expected and expected:
            record["events_"+name] += 1


def bridge_check(cases):
    """Independent face flood on the integer lattice: no knot-only observer sees this split."""
    h, expected, _ = cases["exchange"]
    assert all(label(render(y, 48))[1] == 1 for y in h)
    for time, _ in expected:
        k = int(time)
        a, b = (time-k).as_integer_ratio()
        y = (b-a)*h[k] + a*h[k+1]
        assert not (y % b).any() and label(render(y//b, 48))[1] == 2


def passed(mode, key, r):
    if (r["false_links"] or r["false_separations"] or r["event_errors"]
            or r["cases"] != 192 or r["pairs"] != 272 or r["positives"] != 80
            or r["replacements"] != 64):
        return False
    if mode != "complete":
        return r["abstain"] == r["pairs"]
    required = ["still", "axial", "partial", "neighbour"]
    if key == "centroid":
        required.append("handoff")
    return (10*r["positive_links"] >= (7 if key == "overlap" else 9)*r["positives"]
            and 10*r["confirmed"] >= 9*r["replacements"]
            and all(r["covered_"+name] == 16 for name in required))


def panel(n, blocks, order):
    modes = ("complete", "geometry", "gapped")
    totals = {(mode, key): Counter() for mode in modes for key in METHODS}
    disagreements = 0
    for cases in blocks:
        bridge_check(cases)
        for name in ("still", "axial", "partial"):
            h, other = cases[name][0], cases[name+"-new"][0]
            assert h[::2].tobytes() == other[::2].tobytes() and h.tobytes() != other.tobytes()
            for k in (0, 4):
                assert render(h[k], n).tobytes() == render(other[k], n).tobytes()
    for index, name in order:
        h, expected, anchor = blocks[index][name]
        first, last = render(h[0], n), render(h[-1], n)
        for mode, history in (("complete", Motion(CLOCK, h, "affine-per-tick")),
                              ("geometry", None),
                              ("gapped", Motion((0, 2, 4), h[::2].copy(), "affine-per-tick"))):
            frames, reading, events = assess(first, last, history)
            truth, negative, replacements = oracle(name, frames, anchor, n)
            if mode == "complete":
                disagreements += len(reading["overlap"]["raw"] ^ reading["centroid"]["raw"])
            score(totals, name, mode, reading, truth, negative, replacements, events, expected)
    ok = True
    for (mode, key), counts in totals.items():
        good = passed(mode, key, counts)
        emit("lineage", n=n, history=mode, method=key, counts=dict(counts), passed=good)
        ok &= good
    emit("paired", n=n, endpoint_matches=48, gapped_matches=48, hidden_bridge_checks=16,
         raw_disagreements=disagreements)
    return ok


def guards(h):
    first, last = render(h[0], 24), render(h[-1], 24)
    _, result, events = assess(first, last, Motion(CLOCK, h, "unspecified"))
    assert events is None and all(r["abstain"] == {(0, 0)} for r in result.values())
    for fault in ("penetration", "rim", "mismatch"):
        bad = h.copy()
        if fault == "penetration":
            bad[2, 2, 2] = [32, 16]
        elif fault == "rim":
            bad[2, 0, 1] = [12, 24]
        else:
            bad[0, :, :, :] = 24
        try:
            assess(first, last, Motion(CLOCK, bad, "affine-per-tick"))
        except ValueError:
            continue
        raise AssertionError(fault)


if __name__ == "__main__":
    here = Path(__file__).parent
    digest = hashlib.sha256((here.parent/"DETECT3-D2-FREEZE.md").read_bytes()).hexdigest()
    if not __debug__ or digest != "dddae945949f2086ae9c2d60197762b5ccdade4244412ed9c2e7d3d7f89dfb97":
        raise SystemExit("requires the D2 freeze and enabled assertions")
    files = ["detect3.py", "detect3_track.py", "detect3_d2.py", "detect3_d2_check.py"]
    emit("source", freeze=digest, seed=hex(SEED), numpy=np.__version__, scipy=scipy.__version__,
         hashes={p: hashlib.sha256((here/p).read_bytes()).hexdigest() for p in files})
    rng = np.random.Generator(np.random.PCG64(SEED))
    blocks = [block(rng, i) for i in range(16)]
    order = [(i, name) for i, cases in enumerate(blocks) for name in cases]
    rng.shuffle(order)
    guards(blocks[0]["still"][0])
    results = [panel(n, blocks, order) for n in (24, 48)]
    emit("summary", passed=all(results))
    raise SystemExit(0 if all(results) else 1)
