"""One anonymous stdin batch; no reference data, generator, labels or oracle imports."""
import argparse
from collections import Counter
import json
import math
import operator
import sys


ROSTER = ("alpha", "beta", "gamma", "delta")
SHARED = "shared_generator_constants"
ADJUSTED = "adjusted_constants"
EPS = 0.100
LIMIT = 0.050


class Kernel:
    """Count only operations actually taken, including short-circuit comparisons."""
    def __init__(self, metered):
        self.counts = {} if metered else None
        self.phase = "setup"

    def op(self, fn, a, b, precision="binary64"):
        if self.counts is not None:
            bucket = self.counts.setdefault(self.phase, {}).setdefault(precision, Counter())
            name = "cmp" if fn in (operator.lt, operator.le, operator.eq) else fn.__name__
            bucket[name] += 1
        return fn(a, b)

    def report(self):
        gas = sum(n * (4 if op == "truediv" else 1)
                  for phase in self.counts.values() for ops in phase.values()
                  for op, n in ops.items())
        return {"primitives": self.counts, "weighted_kernel_gas": gas, "cap": "uncapped"}


add, sub, mul, div = operator.add, operator.sub, operator.mul, operator.truediv
lt, le, eq = operator.lt, operator.le, operator.eq


def templates(k):
    k.phase = "setup"
    op = k.op
    mass = 1836.152673426
    numerator = op(mul, 1e9, op(add, 1., op(div, 1., mass)))
    result = {}
    for family, n in zip(ROSTER, (3., 4., 5., 6.)):
        gap = op(sub, .25, op(div, 1., op(mul, n, n)))
        result[family] = op(div, numerator, op(mul, 10973731.568157, gap))
    return result


def classify(k, distance, margin, epsilon=EPS):
    if k.op(le, k.op(add, distance, margin), epsilon):
        return "pass"
    if k.op(lt, epsilon, k.op(sub, distance, margin)):
        return "exclude"
    return "unresolved"


def summarize(states):
    names = [name for name in ROSTER if states[name] != "exclude"]
    if not names:
        status = "absent_within_roster"
    elif len(names) > 1:
        status = "ambiguous"
    elif states[names[0]] == "pass":
        status = "unique_within_tolerance"
    else:
        status = "inconclusive_singleton"
    return {"decisions": states, "set": names, "status": status}


def insert(k, points, t):
    for i, value in enumerate(points):
        if k.op(eq, t, value):
            return
        if k.op(lt, t, value):
            points.insert(i, t)
            return
    points.append(t)


def sweep(k, scores):
    # Closed outer/inner bands express the equality rule directly. For (a,b)
    # open, containment uses its two ends; no rounded midpoint or rank samples.
    k.phase = "sweep"
    points = [-LIMIT, LIMIT]
    bands = {}
    for name, row in scores.items():
        ranges = {}
        for label, fn in (("survive", add), ("pass", sub)):
            radius = k.op(fn, EPS, row["U"])
            if k.op(lt, radius, 0.):
                continue
            lo = k.op(sub, -row["d"], radius)
            hi = k.op(add, -row["d"], radius)
            ranges[label] = (lo, hi)
            for root in (lo, hi):
                if k.op(le, -LIMIT, root) and k.op(le, root, LIMIT):
                    insert(k, points, root)
        bands[name] = ranges

    def cell(a, b):
        states = {}
        for name, ranges in bands.items():
            states[name] = "exclude"
            for label, decision in (("pass", "pass"), ("survive", "unresolved")):
                if label in ranges:
                    lo, hi = ranges[label]
                    if k.op(le, lo, a) and k.op(le, b, hi):
                        states[name] = decision
                        break
        return summarize(states)

    cells = []
    for i, t in enumerate(points):
        if i:
            prev = points[i - 1]
            cells.append({"open": [prev, t], **cell(prev, t)})
        cells.append({"at": t, **cell(t, t)})
    return cells


def number(x):
    if type(x) not in (int, float):
        raise ValueError("expected number")
    x = float(x)
    if not math.isfinite(x):
        raise ValueError("nonfinite input")
    return x


def diagnostic(k, x):
    return x if math.isfinite(x) else ("negative_overflow" if k.op(lt, x, 0.) else "positive_overflow")


def score(k, ps, regime, mode, row):
    tags = {"unit": "nm", "medium": "vacuum", "frame": "rest",
            "feature": "single_family_or_unassigned"}
    if not isinstance(row, dict) or row.keys() != tags.keys() | {"y", "b", "s", "bounds"}:
        raise ValueError("invalid reading schema")
    if any(row[key] != value for key, value in tags.items()):
        raise ValueError("unsupported unit, medium, frame or blend")
    y, b, s = (number(row[key]) for key in ("y", "b", "s"))
    k.phase = "uncertainty"
    op = k.op
    if not op(lt, 0., s) or not isinstance(row["bounds"], dict):
        raise ValueError("invalid uncertainty")
    B = 0.
    for key in sorted(row["bounds"]):
        value = number(row["bounds"][key])
        if key not in ("residual_calibration", "rounding") or op(lt, value, 0.):
            raise ValueError("invalid absolute bound")
        B = op(add, B, value)
    k.phase = "scoring"
    center = op(sub, y, b)
    if not (op(le, 400., center) and op(le, center, 680.)):
        raise ValueError("outside wavelength window")
    scores = {}
    for name, p in ps.items():
        k.phase = "scoring"
        d = op(sub, p, center)
        distance = abs(d)
        rec = scores[name] = {"p": p, "d": d, "distance": distance}
        if mode == "distances_only":
            continue
        k.phase = "uncertainty"
        ur = um = 0.
        ud = s
        if regime == ADJUSTED:
            mass = 1836.152673426
            ur = op(div, op(mul, p, .000012), 10973731.568157)
            um = op(div, op(mul, p, .000000032), op(mul, mass, op(add, mass, 1.)))
            ud = op(add, op(add, ud, ur), um)
        U = op(add, op(mul, 2., ud), B)
        if not math.isfinite(U):
            raise ValueError("uncertainty overflow")
        k.phase = "scoring"
        remaining = op(sub, distance, B)
        if op(lt, remaining, 0.):
            remaining = 0.
        rec.update(u_R_nm=ur, u_M_nm=um, u_d=ud, U=U,
                   standardized=diagnostic(k, op(div, d, s)),
                   remaining_standardized=diagnostic(k, op(div, remaining, s)),
                   decision=classify(k, distance, U))
    k.phase = "ordering"
    for rec in scores.values():
        rank = 1
        for other in scores.values():
            if op(lt, other["distance"], rec["distance"]):
                rank = op(add, rank, 1, "integer")
        rec["rank"] = rank
    order = []
    for name, rec in scores.items():
        for i, other in enumerate(order):
            if op(lt, rec["rank"], scores[other]["rank"], "integer"):
                order.insert(i, name)
                break
        else:
            order.append(name)
    out = {"center": center, "candidates": scores, "nominal_order": order}
    if mode == "full":
        nominal = summarize({name: rec["decision"] for name, rec in scores.items()})
        cells = sweep(k, scores)
        robust = (nominal["status"] == "unique_within_tolerance" and
                  all(cell["status"] == nominal["status"] and cell["set"] == nominal["set"]
                      for cell in cells))
        out.update(B=B, nominal=nominal, sweep=cells, robust_identification=robust)
    return out


def run(batch, regime, metered=False):
    if regime not in (SHARED, ADJUSTED):
        raise ValueError("missing or invalid uncertainty regime")
    if batch.keys() != {"report", "readings"} or batch["report"] not in ("full", "distances_only"):
        raise ValueError("invalid batch")
    rows = batch["readings"]
    if not isinstance(rows, list) or not 1 <= len(rows) <= 8:
        raise ValueError("batch must have 1..8 readings")
    k = Kernel(metered)
    ps = templates(k)
    answers = []
    for row in rows:
        try:
            answers.append(score(k, ps, regime, batch["report"], row))
        except (ValueError, OverflowError) as exc:
            answers.append({"status": "unsupported", "reason": str(exc)})
    return answers, k.report() if metered else None


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--regime", choices=(SHARED, ADJUSTED), required=True)
    parser.add_argument("--meter", action="store_true")
    args = parser.parse_args()
    answers, counts = run(json.load(sys.stdin), args.regime, args.meter)
    print(json.dumps(answers, allow_nan=False, separators=(",", ":")))
    if args.meter:
        print(json.dumps(counts, sort_keys=True), file=sys.stderr)
