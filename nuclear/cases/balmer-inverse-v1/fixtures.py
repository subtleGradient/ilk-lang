"""Assessor only. Generate/seal input bytes without calling scorer or oracle."""
from collections import Counter
import csv
from decimal import Decimal as D, localcontext
import hashlib
import io
import json
from pathlib import Path
import secrets
import sys


ROOT = Path(__file__).resolve().parent
SHARED, ADJUSTED = "shared_generator_constants", "adjusted_constants"
NAMES = ("alpha", "beta", "gamma", "delta")
ASD_SHA = "691fa418326f371cca66f577f89440de905ced6767436c39471f636d41402a0d"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def position(n, offset="0", rounded=False):
    with localcontext() as ctx:
        ctx.prec = 70
        p = D(10)**9 * (1 + 1/D("1836.152673426")) / (
            D("10973731.568157") * (D(1)/4 - D(1)/(n*n)))
        y = p + D(offset)
        if rounded:
            y = (y/30).to_integral_value() * 30
        return float(y)


def row(y, **kwargs):
    return dict(dict(y=y, b=0., s=.010, bounds={"residual_calibration": .010},
                     medium="vacuum", unit="nm", frame="rest",
                     feature="single_family_or_unassigned"), **kwargs)


def development():
    edge = row(position(3, ".0799999995"), bounds={})
    return [
        (SHARED, row(position(3, ".010")), "robust"),
        (SHARED, row(position(4)), "zero"),
        (SHARED, row(position(4, ".200"), b=.200), "translated"),
        (SHARED, row(550.), "empty"),
        (SHARED, row(position(4, ".075"), s=.001), "boundaries"),
        (SHARED, edge, "constants_shared"),
        (ADJUSTED, edge, "constants_adjusted"),
        (SHARED, row(550., medium="air"), "invalid"),
        (SHARED, row(550., medium=None), "invalid"),
        (SHARED, row(550., unit="Hz"), "invalid"),
        (SHARED, row(550., unit="pixel"), "invalid"),
        (SHARED, row(550., feature="cross_family_blend"), "invalid"),
        (SHARED, row(550., frame="unbounded"), "invalid"),
        (SHARED, row(550., s=0.), "invalid"),
        (SHARED, row(550., s=-1.), "invalid"),
        (SHARED, row(550., bounds={"rounding": -1}), "invalid"),
        (SHARED, row(690.), "invalid"),
        (SHARED, row(430., s=5e-324), "diagnostic_overflow"),
        (SHARED, row(423., s=8.), "dev_ambiguous"),
    ]


def fine(n, sign):
    require(type(sign) is int and sign in (-1, 1) and (n != 3 or sign == -1), "bad sign")
    return row(position(n, ".010" if sign == 1 else "-.010"))


def reserved(truth):
    rows = []
    expected = ([("fine", n) for n in range(3, 7)] +
                [("rounded", 5), ("rounded", 6), ("absent", 520), ("absent", 580)])
    require(Counter((r["kind"], r["source"]) for r in truth) == Counter(expected),
            "reserved truth roster")
    for item in truth:
        kind, n = item["kind"], item["source"]
        if kind == "fine":
            rows.append(fine(n, item["sign"]))
        elif kind == "rounded":
            rows.append(row(position(n, rounded=True), bounds={"rounding": 15.}))
        else:
            rows.append(row(float(n)))
    return rows


def catalogue():
    raw = (ROOT/"asd.tsv").read_bytes()
    require(len(raw) == 4897 and hashlib.sha256(raw).hexdigest() == ASD_SHA, "no-reference")
    table = csv.DictReader(io.StringIO(raw.decode("ascii")), delimiter="\t")
    selected = {}
    expected = {3: ("656.460", "0.003", "L7400c29"), 4: ("486.271", "0.005", "L7439c30"),
                5: ("434.1692", "0.0006", "L7436c29"), 6: ("410.2892", "0.0006", "L7436c29")}
    for rec in table:
        if rec["conf_i"] != "2" or rec["conf_k"] not in ("3", "4", "5", "6"):
            continue
        if any(rec[k] for k in ("J_i", "J_k", "term_i", "term_k")):
            continue
        n = int(rec["conf_k"])
        observation = tuple(rec[k] for k in ("obs_wl_vac(nm)", "unc_obs_wl", "line_ref"))
        require(n not in selected and observation == expected[n], "no-reference: row identity")
        selected[n] = observation
    require(selected == expected, "no-reference: incomplete selection")
    return selected


def payload(rows, mode="full"):
    return dict(report=mode, readings=rows)


def canonical(regime, rec):
    # Normalize at the worker's precision, including +/-0, independently of JSON
    # spelling, key order or type(int/float); no row IDs, digests or truth keys.
    def norm(x):
        if type(x) in (int, float):
            return (0. if x == 0 else float(x)).hex()
        if isinstance(x, dict):
            return tuple(sorted((k, norm(v)) for k, v in x.items()))
        return x
    return regime, norm(rec)


def validate_reserved(batch, truth, regime):
    require(regime == SHARED and batch == payload(reserved(truth)), "reserved recipe mismatch")
    dev_keys = {canonical(r, rec) for r, rec, _ in development()}
    keys = Counter(canonical(regime, rec) for rec in batch["readings"])
    coarse = canonical(SHARED, row(420., bounds={"rounding": 15.}))
    require(not dev_keys.intersection(keys), "development/reserved overlap")
    require(len(keys) == 7 and keys[coarse] == 2, "unexpected reserved duplicate")


def encode(obj):
    return (json.dumps(obj, indent=2, allow_nan=False) + "\n").encode()


def write_new(name, obj):
    with (ROOT/name).open("xb") as f:
        f.write(encode(obj))


def seal():
    rng = secrets.SystemRandom()
    truth = [dict(kind="fine", source=n, sign=-1 if n == 3 else rng.choice([-1, 1]))
             for n in range(3, 7)]
    truth += [dict(kind="rounded", source=n) for n in (5, 6)]
    truth += [dict(kind="absent", source=y) for y in (520, 580)]
    rng.shuffle(truth)
    batch = payload(reserved(truth))
    validate_reserved(batch, truth, SHARED)
    selected = catalogue()
    order = list(selected)
    rng.shuffle(order)
    cat = payload([row(float(selected[n][0]), s=float(selected[n][1]), bounds={})
                   for n in order], "distances_only")
    write_new("synthetic.stdin.json", batch)
    write_new("synthetic.truth.json", truth)
    write_new("catalogue.stdin.json", cat)
    write_new("catalogue.truth.json", order)


def load(name):
    return json.loads((ROOT/name).read_bytes())


def validate():
    validate_reserved(load("synthetic.stdin.json"), load("synthetic.truth.json"), SHARED)
    selected = catalogue()
    order = load("catalogue.truth.json")
    require(sorted(order) == sorted(selected), "catalogue truth")
    rows = [row(float(selected[n][0]), s=float(selected[n][1]), bounds={}) for n in order]
    require(load("catalogue.stdin.json") == payload(rows, "distances_only"), "catalogue payload")


if __name__ == "__main__":
    if sys.argv[1:] == ["seal-once"]:
        seal()
    elif sys.argv[1:] != ["validate"]:
        sys.exit("use seal-once (once before F) or validate")
    validate()
