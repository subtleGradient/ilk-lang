"""Blind F2 using F1 recipes; write each receipt before returning verdict."""
from collections import Counter
import hashlib
import json
import sys
import numpy as np
from fields_f1_check import KINDS, POS, TIMES, make
from fields_f2 import assess


def challenge(seed):
    jobs = [(b, n, k) for b in range(16) for n in (16, 32) for k in KINDS]
    np.random.default_rng(seed).shuffle(jobs)
    rows = {}
    for b, n, k in jobs:
        f, v, order, w, direction = make(seed, b, n, k)
        for mode, times in TIMES.items():
            obs = f[times]
            result = assess(times, obs, v, order)
            digest = hashlib.sha256(obs.tobytes()+v.tobytes()+order.tobytes()).hexdigest()
            rows[b, n, k, mode] = dict(kind="planted", synthetic=True, block=b, grid=n,
                                       case=k, schedule=mode, sha256=digest,
                                       truth_w=w.tolist(), direction=direction.tolist(), **result)
    return rows


def truth(k, t):
    if k in ("noise", "standing", "pulse") or (k == "spread" and t > 0):
        return "wide"
    if t == 3:
        return {"split": "branch", "replace": "wide"}.get(k, "one")
    return "one"


def score(commit):
    rows = challenge(int(commit[:16], 16))
    counts = Counter()
    failed = []
    sensitivity = Counter()
    for key, row in rows.items():
        b, n, k, mode = key
        full = mode == "full"
        checks = dict(classes=row["classes"] == [truth(k, t) for t in TIMES[mode]],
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
            outcome = decision if checks[f"decision{i}"] else "error"
            counts[f"{n}/{mode}/{i}/{outcome}"] += 1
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
            failed.append(key)
    for n in (16, 32):
        for i in range(2):
            for decision, minimum in (("link", .7*64), ("break", .9*16)):
                metric = f"{n}/full/{i}/{decision}"
                if counts[metric] < minimum:
                    failed.append(metric)
    summary = dict(freeze=commit, numpy=np.__version__, counts=counts,
                   max_grid_delta=sensitivity, failed=failed)
    with open("proto/amtflow/shatter/fields_f2.jsonl", "w") as file:
        for record in [summary, *rows.values()]:
            print(json.dumps(record, sort_keys=True, allow_nan=False, separators=(",", ":")), file=file)
    print(json.dumps(summary, sort_keys=True))
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(score(sys.argv[1]))
