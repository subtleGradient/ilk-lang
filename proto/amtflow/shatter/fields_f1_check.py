"""Generate, blind, then score F1. Argument: freeze commit SHA."""
from collections import Counter
import hashlib
import json
import sys
import numpy as np
from fields_f1 import assess


POS = ("still", "slow", "wrap", "exchange")
KINDS = POS + ("replace", "split", "noise", "pulse", "standing", "spread")
TIMES = {"full": list(range(9)), "alternate": list(range(0, 9, 2)),
         "gap": [i for i in range(9) if i != 3]}


def make(seed, block, n, kind):
    rng = np.random.default_rng([seed, block])
    h = 16/n
    x = (np.indices((n,)*3)+.5)*h
    direction = np.eye(3, dtype=int)[rng.integers(3)]*rng.choice([-1, 1])
    w = rng.integers(-2, 3, 3)
    order = np.exp(2j*np.pi*(w[:, None, None, None]*x).sum(axis=0)/16)
    d = (x-rng.uniform(0, 16, (3, 1, 1, 1))+8) % 16-8
    u = rng.normal(size=3)
    u /= np.linalg.norm(u)
    para = (u[:, None, None, None]*d).sum(axis=0)
    q = (d*d).sum(axis=0)/2.6**2 + para**2*(1/2.85**2-1/2.6**2)
    bump = np.where(q < 1, (1-q)**2, 0)
    bump /= bump.sum()*h**3
    phase = (direction[:, None, None, None]*x).sum(axis=0)*2*np.pi/16
    frames = []
    for t in range(9):
        step = {"wrap": 2, "slow": 1, "replace": 1, "split": 1}.get(kind, 0)
        f = np.roll(bump, direction*step*t*(n//16), axis=(0, 1, 2))
        if kind == "noise":
            f = rng.uniform(.5, 1.5, bump.shape)
        elif kind == "standing":
            f = 2 + np.cos(phase-t) + np.cos(phase+t)
        elif kind == "pulse":
            f = np.exp(4*np.cos(phase-t*np.pi/8))
        elif kind == "spread":
            f = (1-t/8)*f + t/8/16**3
        elif kind == "replace" and t == 3:
            f = np.full_like(f, 1/16**3)
        elif kind == "split" and t == 3:
            f = (f + np.roll(f, direction*6*(n//16), axis=(0, 1, 2)))/2
        frames.append(f/(f.sum()*h**3))
    return np.array(frames), direction*int(kind == "exchange"), order, w, direction


def run(commit):
    seed = int(commit[:16], 16)
    recipes = [(b, n, k) for b in range(16) for n in (16, 32) for k in KINDS]
    np.random.default_rng(seed).shuffle(recipes)
    rows = {}
    for b, n, k in recipes:
        f, v, order, w, direction = make(seed, b, n, k)
        for mode, times in TIMES.items():
            obs = f[times]
            result = assess(times, obs, v, order)
            digest = hashlib.sha256()
            for array in (obs, v, order):
                digest.update(array.tobytes())
            rows[b, n, k, mode] = dict(kind="planted", synthetic=True, block=b, grid=n,
                                       case=k, schedule=mode, sha256=digest.hexdigest(),
                                       truth_w=w.tolist(), direction=direction.tolist(), **result)

    counts = Counter()
    fails = []
    sensitivity = Counter()
    for key, row in rows.items():
        b, n, k, mode = key
        full = mode == "full"
        expected = ["one"]*9
        if k in ("noise", "standing", "pulse"):
            expected = ["wide"]*9
        elif k == "spread":
            expected[1:] = ["wide"]*8
        elif k in ("replace", "split"):
            expected[3] = "wide" if k == "replace" else "branch"
        checks = dict(classes=row["classes"] == [expected[t] for t in TIMES[mode]],
                      winding=row["winding"] == row["truth_w"], energy=row["mass_error"] <= 1e-10)
        if not full and k in ("replace", "split"):
            checks["blind"] = row["sha256"] == rows[b, n, "slow", mode]["sha256"]
        if full and k == "wrap":
            checks["wrap"] = np.linalg.norm(np.array(row.get("displacement", np.inf))
                                             - 16*np.array(row["direction"])) <= .01
        if full and k in ("exchange", "still"):
            checks["material"] = abs(row.get("retained", -1)-int(k == "still")) <= 1e-10
        if full and k == "still":
            checks["stationary"] = max(map(abs, row["net"])) < 1e-10
        if full and k == "spread":
            checks["outward"] = row["net"][-1] > .8
        for i, decision in enumerate(row["decisions"]):
            target = "link" if k in POS else "break" if k == "replace" else "?"
            checks[f"decision{i}"] = decision in ("?", target if full else "?")
            counts[f"{n}/{mode}/{i}/{decision}"] += 1
            if row["raw"][i] and k not in POS:
                counts[f"{n}/{mode}/{i}/raw_false"] += 1
        if full and n == 16:
            other = rows[b, 32, k, mode]
            for name in ("radius", "net"):
                if name in row and name in other:
                    diff = abs(np.array(row[name])-other[name]).max()
                    sensitivity[name] = max(sensitivity[name], float(diff))
        row["failed"] = [name for name, ok in checks.items() if not ok]
        if row["failed"]:
            fails.append(key)
    for n in (16, 32):
        for i in range(2):
            for decision, minimum in (("link", .7*64), ("break", .9*16)):
                metric = f"{n}/full/{i}/{decision}"
                if counts[metric] < minimum:
                    fails.append(metric)
    summary = dict(freeze=commit, numpy=np.__version__, counts=counts,
                   max_grid_delta=sensitivity, failed=fails)
    with open("proto/amtflow/shatter/fields_f1.jsonl", "w") as file:
        for record in [summary, *rows.values()]:
            print(json.dumps(record, sort_keys=True, allow_nan=False, separators=(",", ":")), file=file)
    print(json.dumps(summary, sort_keys=True))
    return int(bool(fails))


if __name__ == "__main__":
    sys.exit(run(sys.argv[1]))
