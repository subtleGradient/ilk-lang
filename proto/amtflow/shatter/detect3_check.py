"""D1/D1a planted scorer. Only grids and observations go to detect3* instruments."""
from collections import Counter
import hashlib
import json
from pathlib import Path
from statistics import NormalDist

import numpy as np
import scipy
from scipy import ndimage as ndi

from detect3 import from_clearance, geometry, linking, regions
from detect3_fields import circulation, mechanics, tubes
from detect3_track import track
from zoo3 import BOX, Fixture


FAILURES = []


def report(panel, n, **data):
    if panel != "summary" and not data.get("passed", True):
        FAILURES.append((panel, n))
    print(json.dumps(dict(kind="planted", synthetic=True, panel=panel, n=n, **data),
                     allow_nan=False, default=lambda v: v.tolist()), flush=True)


def shapes(n):
    dx = BOX/n
    truth = {"ring": ["ring"], "seam-ring": ["ring"], "unlinked": ["ring"]*2,
             "hopf": ["ring"]*2, "trefoil+": ["trefoil+"], "trefoil-": ["trefoil-"],
             "figure-eight": ["figure-eight"], "twisted-unknot": ["twisted-unknot"]}
    parts, spread = {}, {}
    for case in truth:
        mask = Fixture(case, n).mask()
        parts[case], _ = regions(mask, dx)
        if case in ("figure-eight", "twisted-unknot"):
            # A boundary stress test, not a distance certificate.
            inner = ndi.binary_erosion(mask)
            outer = ndi.binary_dilation(mask)
            certain, rejected = regions(inner, dx, outer)
            expanded, _ = regions(outer, dx)
            spread[case] = dict(certain=len(certain), excluded=Counter(r for r, _ in rejected),
                                expanded_genus=[geometry(p)["genus"] for p in expanded])
    report("volumes", n, exact={c: [p.volume[0] for p in ps] for c, ps in parts.items()},
           one_cell=spread)
    for diagonal in (False, True):
        errors = Counter(extra=0, missing=0, unresolved=0, wrong=0, link=0)
        readings = {}
        for case, expected in truth.items():
            measured = [geometry(p, diagonal) for p in parts[case]]
            names = [r["shape"] for r in measured]
            errors["extra"] += max(0, len(names)-len(expected))
            errors["missing"] += max(0, len(expected)-len(names))
            for a, b in zip(names, expected):
                if a != b:
                    errors["unresolved" if a == "unresolved" else "wrong"] += 1
            readings[case] = names
            if len(expected) == 2:
                lk = None
                if len(measured) == 2 and all("spine" in r for r in measured):
                    lk = linking(measured[0]["spine"], measured[1]["spine"], BOX)
                errors["link"] += lk != int(case == "hopf")
                readings[case] = [*names, lk]
        report("topology", n, diagonal=diagonal, errors=errors, readings=readings,
               passed=not any(errors.values()))


def enclosure(n):
    dx = BOX/n
    controls = {}
    for case in ("empty", "full", "wrap-x", "wrap-y", "wrap-z", "hollow"):
        parts, rejected = regions(Fixture(case, n).mask(), dx)
        controls[case] = [len(parts), [r for r, _ in rejected]]
    ring = Fixture("ring", n).mask()
    escape = ring.copy()
    i, j, _ = np.argwhere(ring)[0]
    escape[i, j, :] = True
    pair = Fixture("unlinked", n).mask()
    bridge = pair.copy()
    i, j, _ = np.argwhere(pair)[0]
    bridge[i, j, n//3:2*n//3] = True
    sheet = np.zeros_like(pair)
    sheet[n//3:2*n//3, n//3:2*n//3, n//2] = True
    for case, inner, outer in (("escape", ring, escape), ("bridge", pair, bridge), ("sheet", sheet, sheet)):
        parts, rejected = regions(inner, dx, outer)
        controls[case] = [len(parts), [r for r, _ in rejected]]
    x = (np.arange(n)+.5)*dx
    d2 = np.minimum(x, BOX-x)**2
    radial = d2[:, None, None]+d2[None, :, None]
    ball, _ = from_clearance(1-np.sqrt(radial+d2[None, None, :]), dx)
    cylinder, rejected = from_clearance(np.broadcast_to(1-np.sqrt(radial), ring.shape), dx)
    controls["cylinder"] = [len(cylinder), [r for r, _ in rejected]]
    bracket = len(ball) == 1 and ball[0].volume[0] <= 4*np.pi/3 <= ball[0].volume[1]
    extra = sum(v[0] for v in controls.values())
    passed = (not extra and bracket and controls["bridge"][1] == ["ambiguous-connection"]*2
              and controls["escape"][1] == ["possible-winding"]
              and controls["cylinder"][1] == ["winding"])
    report("enclosure", n, controls=controls, ball=[p.volume for p in ball], bracket=bracket,
           extra=extra, passed=passed)


def fields(n):
    dx = BOX/n
    f = Fixture("hollow", n)
    mask = f.mask()
    _, rejected = regions(mask, dx)
    part = next((p for reason, p in rejected if reason == "winding" and p.axes == (2,)), None)
    axis = (np.arange(n)+.5)*dx
    xy = np.stack(np.meshgrid(axis, axis, indexing="ij"), axis=-1)
    radius = np.linalg.norm(xy-BOX/2, axis=-1)
    sampled = ~mask[:, :, 0] & (radius < BOX/2)
    bg = np.zeros((n, n, 3))
    bg[..., :2] = (xy[..., ::-1]-BOX/2)*[-.2, .2]
    velocity = bg.copy()
    velocity[sampled] += f.velocity(xy[sampled])
    loops = {}
    if part is not None:
        for points in (32, 64):
            values = circulation(part, velocity, sampled, points, bg)
            null = circulation(part, bg, sampled, points, bg)
            loops[points] = dict(relative=[abs(r["residual"]/(2*np.pi)-1) for r in values],
                                 background=[r["residual"] for r in null])
    # Independent manufactured tangent field and disconnected material indicator.
    w = np.zeros((n, n, n, 3))
    tangent = (xy[..., ::-1]-BOX/2)*[-1, 1]/radius[..., None]
    strength = np.exp(-((radius[..., None]-1.65)**2+(axis-BOX/2)**2)/.6**2)
    w[..., :2] = strength[..., None]*tangent[:, :, None, :]
    fracture = (radius[..., None]**2 + (axis-BOX/2)**2) < .55**2
    shattered, _ = regions(fracture, dx)
    results = {}
    for cut in (.5, .7):
        for diagonal in (False, True):
            found, rejected = tubes(w, dx, cut, diagonal)
            results[f"{cut}/{26 if diagonal else 6}"] = dict(
                found=[[r["shape"], round(r["coherence"], 5)] for r in found],
                rejected=Counter(s for s, _ in rejected))
    passed = (len(loops) == 2 and len(shattered) == 1
              and all(max(v["relative"]) <= .05 and max(map(abs, v["background"])) <= 1e-12
                      for v in loops.values())
              and all([s for s, _ in v["found"]] == ["ring"] for v in results.values()))
    report("fields", n, loops=loops, shattered=len(shattered), tubes=results, passed=passed)


def mechanical():
    x = np.array([[0., 0, 0], [2., 0, 0]])
    v = np.array([[1., -1, 0], [1., 1, 0]])
    m = np.ones(2)
    absent = mechanics(x, v, m)
    known = mechanics(x, v, m, np.array([[0., 0, 3], [0., 0, 5]]), m)
    assert absent["integrated_current"] is None
    assert np.array_equal(known["integrated_current"], [0, 0, 8])
    assert np.array_equal(known["spin"], [0, 0, 2]) and known["kinetic"] == 2
    assert np.array_equal(known["impulse"], [2, 0, 0])
    report("mechanical", None, **known, absent=absent["integrated_current"])


def random_fields(n):
    hits = Counter()
    for seed in range(4100, 4116):
        rng = np.random.default_rng(seed)
        mask = rng.random((n,)*3) < .0005
        hits["void"] += bool(regions(mask, BOX/n)[0])
        noise = rng.normal(0, .1, (n, n, n, 3))
        for cut in (.5, .7):
            for diagonal in (False, True):
                found, _ = tubes(noise, BOX/n, cut, diagonal)
                hits[f"{cut}/{26 if diagonal else 6}"] += bool(found)
        del noise
    z = NormalDist().inv_cdf(.975)
    intervals = {}
    for k in set(hits.values()):
        center = k + z*z/2
        half = z*np.sqrt(k*(1-k/16)+z*z/4)
        intervals[k] = [(center-half)/(16+z*z), (center+half)/(16+z*z)]
    report("random", n, trials=16, fields_with_hits=hits, wilson_by_count=intervals,
           passed=not any(hits.values()))


def tracking(n):
    dx = BOX/n
    ring = Fixture("ring", n).mask()
    seam = Fixture("seam-ring", n).mask()
    replacement = Fixture("replacement", n)
    shifted = np.roll(ring, 1, axis=2)
    # Equal centroid, disjoint cells and comparable volume.
    axis = (np.arange(n)+.5)*dx-BOX/2
    rho = np.hypot.outer(axis, axis)
    concentric = (rho[..., None]-.8)**2 + axis**2 < .25**2
    assert not (ring & concentric).any() and (ring & shifted).any()
    sequences = {
        "seam": ([np.roll(seam, (k-3)*2, axis=0) for k in range(7)], "AAAAAAA"),
        "reopen": ([replacement.mask(k) for k in replacement.frames], "AA-BC"),
        "equal": ([ring]*3+[concentric]*4, "AAABBBB"),
        "partial": ([ring]*3+[shifted]*4, "AAABBBB"),
        "invisible": ([ring]*7, "AAABBBB"),
    }
    frames = {key: [regions(m, dx)[0] for m in masks] for key, (masks, _) in sequences.items()}
    for stride in (1, 2, 3):
        totals = {k: Counter(false=0, missed=0) for k in ("overlap", "centroid", "joint")}
        details, positives, negatives, disagree, gaps = {}, 0, 0, 0, 0
        for case, (_, identity) in sequences.items():
            ticks = list(range(0, len(identity), stride))
            observed = [frames[case][t] for t in ticks]
            observed_links = track(observed, ticks, BOX)
            truth = {(a, 0, b, 0) for a, b in zip(ticks, ticks[1:])
                     if identity[a] == identity[b] != "-"}
            positives += len(truth)
            negatives += len(ticks)-1-len(truth)
            disagree += len(observed_links["overlap"]["links"] ^ observed_links["centroid"]["links"])
            gaps += sum(e[1] == "gap-censor" for e in observed_links["joint"]["events"])
            for key, result in observed_links.items():
                wrong = len(result["links"]-truth)
                lost = len(truth-result["links"])
                totals[key].update(false=wrong, missed=lost)
                if wrong or lost:
                    details.setdefault(case, {})[key] = [wrong, lost]
        report("tracking", n, stride=stride, positives=positives, negatives=negatives, errors=totals,
               disagreements=disagree, gaps=gaps, false_missed=details, passed=not details)
    # Two nearby parallel slabs -> solid -> two slabs -> transverse pair -> empty -> pair.
    cube = np.zeros_like(ring)
    c = n//2
    cube[c-3:c+3, c-3:c+3, c-3:c+3] = True
    split = cube.copy()
    split[c-1:c+1] = False
    masks = [split, cube, split, split.swapaxes(0, 1), np.zeros_like(cube), split]
    result = track([regions(m, dx)[0] for m in masks], list(range(len(masks))), BOX)
    counts = {k: Counter(e[1] for e in v["events"]) for k, v in result.items()}
    expected = {"left-censor": 2, "merge": 1, "split": 1, "encounter": 1,
                "death": 2, "birth": 2, "right-censor": 2}
    links = {k: len(v["links"]) for k, v in result.items()}
    report("events", n, counts=counts, links=links,
           passed=not any(links.values()) and all(c == expected for c in counts.values()))


if __name__ == "__main__":
    here = Path(__file__).parent
    freeze = hashlib.sha256((here.parent/"DETECT3-FREEZE.md").read_bytes()).hexdigest()
    if not __debug__ or freeze != "2bb1f1ca451155691f48b29c05a784f45c43e60242c79bfc767aa883d054c932":
        raise SystemExit("D1a requires the frozen protocol and enabled assertions")
    report("source", None, freeze=freeze, numpy=np.__version__, scipy=scipy.__version__,
           hashes={p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                   for p in [*sorted(here.glob("detect3*.py")), here/"zoo3.py"]})
    mechanical()
    for grid in (64, 96, 128):
        shapes(grid)
        enclosure(grid)
        fields(grid)
        tracking(grid)
        random_fields(grid)
    report("summary", None, failures=FAILURES, passed=not FAILURES)
    if FAILURES:
        raise SystemExit(1)
