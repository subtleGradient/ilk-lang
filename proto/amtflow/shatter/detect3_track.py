"""D1 pairwise trackers. Each frame is a sequence of compact regions."""
import numpy as np


def overlap(previous, current):
    """Tracker A: exact intersections of periodic voxel sets, no position model."""
    return {(i, j) for i, a in enumerate(previous) for j, b in enumerate(current)
            if np.intersect1d(a.ids, b.ids, assume_unique=True).size}


def centroid(previous, current, box, dt):
    """Tracker B: kinematic and volume bounds, no voxel correspondence."""
    links = set()
    for i, a in enumerate(previous):
        for j, b in enumerate(current):
            delta = b.center - a.center
            delta -= box*np.rint(delta/box)
            if np.linalg.norm(delta) <= .5*dt and 1/3 <= b.volume[0]/a.volume[0] <= 3:
                links.add((i, j))
    return links


def _events(edges, before, after):
    """Connected bipartite groups; even a single branched edge ends the entire identity."""
    groups = []
    for i, j in sorted(edges):
        left, right = {i}, {j}
        for a, b in groups.copy():
            if i in a or j in b:
                left.update(a)
                right.update(b)
                groups.remove((a, b))
        groups.append((left, right))
    events, links = [], set()
    for left, right in groups:
        if len(left) == len(right) == 1:
            links.add((next(iter(left)), next(iter(right))))
        else:
            name = "split" if len(left) == 1 else "merge" if len(right) == 1 else "encounter"
            events.append((name, sorted(left), sorted(right)))
    for i in set(range(before)) - {i for i, j in edges}:
        events.append(("death", [i], []))
    for j in set(range(after)) - {j for i, j in edges}:
        events.append(("birth", [], [j]))
    return links, events


def track(frames, ticks, box):
    """Integer observation ticks. Never interpolate an identity across a missing tick."""
    if not frames or len(frames) != len(ticks) or not all(isinstance(t, int) for t in ticks):
        raise ValueError("integer tick per frame required")
    out = {key: dict(links=set(), events=[], tracks=[]) for key in ("overlap", "centroid", "joint")}
    for result in out.values():
        result["tracks"] = [[(ticks[0], i)] for i in range(len(frames[0]))]
        result["events"] = [(ticks[0], "left-censor", [], [i]) for i in range(len(frames[0]))]
    for k, (before, after) in enumerate(zip(frames, frames[1:])):
        t, u = ticks[k:k+2]
        if u <= t:
            raise ValueError("non-increasing ticks")
        a = overlap(before, after)
        b = centroid(before, after, box, u-t)
        for key, edges in (("overlap", a), ("centroid", b), ("joint", a | b)):
            links, events = _events(edges, len(before), len(after))
            if key == "joint":
                for i, j in links - (a & b):
                    events.append(("disagreement", [i], [j]))
                links &= a & b
                if u-t != 1:
                    events = [("gap-censor", list(range(len(before))), list(range(len(after))))]
                    links = set()
            result = out[key]
            result["events"].extend((u, *e) for e in events)
            result["links"].update((t, i, u, j) for i, j in links)
            active = {tr[-1]: tr for tr in result["tracks"] if tr[-1][0] == t}
            for i, j in links:
                active[t, i].append((u, j))
            for j in set(range(len(after))) - {j for i, j in links}:
                result["tracks"].append([(u, j)])
    for result in out.values():
        result["events"].extend((ticks[-1], "right-censor", [i], []) for i in range(len(frames[-1])))
    return out
