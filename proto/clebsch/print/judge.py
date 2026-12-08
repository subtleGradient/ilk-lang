"""Judge v0 for the continuum first print. FROZEN: committed before any plate existed.

    python3 proto/clebsch/print/judge.py counts            reference cells per split (no values)
    python3 proto/clebsch/print/judge.py score [PLATES]    scores every plate in PLATES (default plates/)
    python3 proto/clebsch/print/judge.py identity          sha256 of judge.py + judge-v0.toml

Every number is in judge-v0.toml; this file only executes it. The splits come from lane/nuclear's
frozen rules, imported by path (nuclear/gap-loop/lockbox.py, holdout.py), never copied. Changing
either file is a new judge version, and every plate is re-scored. Pure Python, no NumPy, so the
one-command print runs anywhere.

The scoring functions take the reference as an argument, so the self-test (selftest_judge.py)
exercises them on a synthetic reference and synthetic plates without reading any real value.
"""
import csv
import hashlib
import importlib.util
import json
import math
import random
import sys
import tomllib
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONFIG_PATH = HERE / "judge-v0.toml"
CFG = tomllib.loads(CONFIG_PATH.read_text())

TRUE = {"1", "true", "yes", "y", "t"}


def identity():
    h = hashlib.sha256()
    for p in (Path(__file__).resolve(), CONFIG_PATH):
        h.update(p.read_bytes())
    return f"{CFG['version']}:{h.hexdigest()[:16]}"


def _import(relpath, name):
    spec = importlib.util.spec_from_file_location(name, ROOT / relpath)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# ---------------------------------------------------------------- reference

def load_reference():
    """Cells of the real reference: dicts with card_id, Z, N, A, value, unc, split."""
    r = CFG["reference"]
    lockbox = _import(CFG["splits"]["lockbox_module"], "gap_loop_lockbox").lockbox()
    holdout = _import(CFG["splits"]["holdout_module"], "gap_loop_holdout")
    cells = []
    with open(ROOT / r["file"], newline="") as f:
        for row in csv.DictReader(f):
            if row["kind"] != r["kind"] or row[r["label_column"]] != r["label"]:
                continue
            if int(row["A"]) < r["min_A"] or not row[r["value_column"]]:
                continue
            cid = row["card_id"]
            cells.append({
                "card_id": cid, "Z": int(row["Z"]), "N": int(row["N"]), "A": int(row["A"]),
                "value": float(row[r["value_column"]]),
                "unc": float(row[r["unc_column"]] or "nan"),
                "split": "lockbox" if cid in lockbox else holdout.side(cid),
            })
    return cells


def project_a(cells):
    """Most-bound measured isobar per A (ties: smaller Z). Returns {A: cell}."""
    best = {}
    for c in cells:
        b = best.get(c["A"])
        if b is None or c["value"] > b["value"] or (c["value"] == b["value"] and c["Z"] < b["Z"]):
            best[c["A"]] = c
    return best


def axis_cells(cells, axis):
    """Reference cells on an axis, keyed by (Z, N) or by A."""
    if axis == "ZN":
        return {(c["Z"], c["N"]): c for c in cells}
    return dict(project_a(cells))


# ---------------------------------------------------------------- plates

def load_plate(csv_path):
    csv_path = Path(csv_path)
    meta = json.loads(csv_path.with_suffix(".json").read_text())
    missing = [k for k in CFG["plate"]["json_required"] if k not in meta]
    if missing:
        raise ValueError(f"{csv_path.name}: JSON missing {missing}")
    if meta["axes"] not in CFG["plate"]["axes"]:
        raise ValueError(f"{csv_path.name}: axes must be one of {CFG['plate']['axes']}")
    if meta["id"] != csv_path.stem:
        raise ValueError(f"{csv_path.name}: JSON id {meta['id']!r} != file stem")
    rows = {}
    with open(csv_path, newline="") as f:
        rd = csv.DictReader(f)
        if rd.fieldnames != CFG["plate"]["csv_columns"]:
            raise ValueError(f"{csv_path.name}: columns {rd.fieldnames} != {CFG['plate']['csv_columns']}")
        for row in rd:
            if not row["value_keV"]:
                continue
            A = int(row["A"])
            if meta["axes"] == "ZN":
                Z, N = int(row["Z"]), int(row["N"])
                if Z + N != A:
                    raise ValueError(f"{csv_path.name}: Z+N != A at {row}")
                key = (Z, N)
            else:
                key = A
            if key in rows:
                raise ValueError(f"{csv_path.name}: duplicate cell {key}")
            rows[key] = {"value": float(row["value_keV"]),
                         "in_fit": row["in_fit"].strip().lower() in TRUE}
    return {"meta": meta, "rows": rows}


def load_plates(plate_dir):
    return [load_plate(p) for p in sorted(Path(plate_dir).glob("*.csv"))]


def plate_on_axis(plate, cells, axis):
    """The plate's rows keyed on `axis`. A ZN plate is read on A at the reference's chosen isobar."""
    if plate["meta"]["axes"] == axis:
        return plate["rows"]
    if axis == "A" and plate["meta"]["axes"] == "ZN":
        out = {}
        for A, c in project_a(cells).items():
            r = plate["rows"].get((c["Z"], c["N"]))
            if r is not None:
                out[A] = r
        return out
    return {}


# ---------------------------------------------------------------- scores

def residuals(plate_rows, ref, split=None, scored_only=False):
    """{key: residual keV} over covered reference cells; scored_only drops in_fit cells."""
    out = {}
    for key, c in ref.items():
        if split is not None and c["split"] != split:
            continue
        r = plate_rows.get(key)
        if r is None:
            continue
        if scored_only and r["in_fit"]:
            continue
        out[key] = r["value"] - c["value"]
    return out


def split_scores(plate_rows, ref):
    excl = set(CFG["fairness"]["in_fit_excluded_from"])
    out = {}
    for s in CFG["splits"]["names"]:
        total = sum(1 for c in ref.values() if c["split"] == s)
        res = residuals(plate_rows, ref, s, scored_only=s in excl)
        n = len(res)
        mse = sum(d * d for d in res.values()) / n if n else None
        out[s] = {"cells": total, "scored": n, "coverage": n / total if total else None,
                  "mse_keV2": mse, "rms_keV": math.sqrt(mse) if mse is not None else None}
    return out


def description_length(plate_rows, ref, strokes):
    dl = CFG["description_length"]
    c = dl["gaussian_c"]
    vals = [x["value"] for x in ref.values()]
    mean = sum(vals) / len(vals)
    sigma_values = math.sqrt(sum((v - mean) ** 2 for v in vals) / len(vals))
    raw_per_cell = math.log2(c * sigma_values)
    res = residuals(plate_rows, ref)
    n = len(res)
    sigma_r = math.sqrt(sum(d * d for d in res.values()) / n) if n else None
    resid_bits = n * max(0.0, math.log2(c * sigma_r)) if n and sigma_r > 0 else 0.0
    uncovered = len(ref) - n
    bits = dl["bits_per_constant"] * strokes + resid_bits + uncovered * raw_per_cell
    raw = len(ref) * raw_per_cell
    return {"bits": bits, "raw_bits": raw, "ratio": bits / raw, "k": strokes, "n": n,
            "uncovered": uncovered, "sigma_r_keV": sigma_r, "sigma_values_keV": sigma_values}


def bootstrap_p(d, resamples, seed):
    """P(sum of a paired resample of d <= 0), d = e_plate - e_best per cell."""
    if not d:
        return None
    rng = random.Random(seed)
    n = len(d)
    hits = sum(1 for _ in range(resamples) if sum(rng.choices(d, k=n)) <= 0)
    return hits / resamples


def podium(plates, cells, axis):
    """Podium on one axis. Returns {plate_id: {...}} for every plate that has that axis."""
    pc = CFG["podium"]
    ref = axis_cells(cells, axis)
    split = pc["split"]
    total = sum(1 for c in ref.values() if c["split"] == split)
    entries = {}
    for p in plates:
        rows = plate_on_axis(p, cells, axis)
        if not rows:
            continue
        res = residuals(rows, ref, split, scored_only=True)
        n = len(res)
        entries[p["meta"]["id"]] = {
            "res": res, "coverage": n / total if total else 0.0,
            "mse": sum(x * x for x in res.values()) / n if n else None,
        }
    eligible = sorted((pid for pid, e in entries.items()
                       if e["coverage"] >= pc["min_coverage"] and e["mse"] is not None),
                      key=lambda pid: (entries[pid]["mse"], pid))
    best = eligible[0] if eligible else None
    out = {}
    for pid, e in entries.items():
        rec = {"axis": axis, "lockbox_cells": total, "coverage": e["coverage"], "mse_keV2": e["mse"],
               "eligible": pid in eligible, "best": best, "p_le_best": None, "on_podium": False}
        if pid in eligible:
            if pid == best:
                rec["p_le_best"] = 1.0
            else:
                rb = entries[best]["res"]
                common = [k for k in e["res"] if k in rb]
                d = [e["res"][k] ** 2 - rb[k] ** 2 for k in common]
                rec["p_le_best"] = bootstrap_p(d, pc["bootstrap_resamples"], pc["bootstrap_seed"])
                rec["paired_cells"] = len(common)
            rec["on_podium"] = rec["p_le_best"] is not None and rec["p_le_best"] >= pc["min_probability"]
        out[pid] = rec
    return out


def score(plates, cells):
    """Full scoreboard: per plate, split scores and DL on its own axis, plus podium per axis."""
    podiums = {ax: podium(plates, cells, ax) for ax in CFG["plate"]["axes"]}
    board = []
    for p in plates:
        m = p["meta"]
        ref = axis_cells(cells, m["axes"])
        board.append({
            "id": m["id"], "label": m["label"], "family": m["family"], "axes": m["axes"],
            "strokes": m["strokes"], "compute_s": m["compute_s"],
            "splits": split_scores(p["rows"], ref),
            "description_length": description_length(p["rows"], ref, m["strokes"]),
            "podium": {ax: podiums[ax][m["id"]] for ax in podiums if m["id"] in podiums[ax]},
        })
    return {"judge": identity(), "board": board}


def counts(cells):
    """Counts only: never values. Safe to print for the lockbox and holdout."""
    zn = Counter(c["split"] for c in cells)
    a = Counter(c["split"] for c in project_a(cells).values())
    return {"judge": identity(), "ZN": {"total": len(cells), **{s: zn[s] for s in CFG["splits"]["names"]}},
            "A": {"total": sum(a.values()), **{s: a[s] for s in CFG["splits"]["names"]}}}


def main(argv):
    cmd = argv[0] if argv else "counts"
    if cmd == "identity":
        print(identity())
    elif cmd == "counts":
        print(json.dumps(counts(load_reference()), indent=1))
    elif cmd == "score":
        plate_dir = Path(argv[1]) if len(argv) > 1 else ROOT / CFG["plate"]["dir"]
        print(json.dumps(score(load_plates(plate_dir), load_reference()), indent=1))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
