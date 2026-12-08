"""Common blocked development race and frozen checkpoint for empirical charge radii."""

import argparse
import csv
import hashlib
import inspect
import json
import platform
import tempfile
from pathlib import Path
from time import perf_counter

import numpy as np

import models
import radius

HERE = Path(__file__).resolve().parent
REPORT = HERE / "validation.json"
CHECKPOINT = HERE / "winner.npz"
FINAL = HERE / "final-dev.json"
FLAGS = dict(radius_only=True, empirical=True, amt_prediction=False)


def read_rows(final=False):
    rows, seen, chains = [], set(), {}
    with (HERE / "dev.csv").open(newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["Z", "N", "r_fm", "fold"]:
            raise ValueError("unexpected dev.csv schema")
        for row in reader:
            z, n, f = (int(row[k]) for k in ("Z", "N", "fold"))
            if ((z,n) in seen or z < 1 or n < 0 or f < -1 or None in row
                    or chains.setdefault(z, f) != f):
                raise ValueError("invalid coordinate or chain fold")
            seen.add((z,n))
            if (f == -1) == final:
                r = float(row["r_fm"])
                if not np.isfinite(r) or r <= 0:
                    raise ValueError("invalid radius")
                rows.append((z,n,r,f))
    return np.array(rows)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_identity():
    helpers = "".join(inspect.getsource(fn) for fn in
                      (radius._coordinates, radius.baseline, radius._smooth))
    return dict(models=digest(HERE/"models.py"),
                helpers=hashlib.sha256(helpers.encode()).hexdigest())


def check_native(rows, results):
    """Abort publication if native workers used different rows or disagree on scores."""
    tosh, gold, cake = [json.loads((HERE/f"{k}_dev.json").read_text())
                        for k in ("tosh","gold","cake")]
    triples = [(int(z),int(n),float(r),int(f)) for z,n,r,f in rows]
    human_hash = hashlib.sha256(repr(triples).encode()).hexdigest()
    binary_hash = hashlib.sha256(rows.astype("<f8").tobytes()).hexdigest()
    if (gold["rows_sha256"] != human_hash or cake["eligible_sha256"] != human_hash
            or tosh["used_rows_sha256"] != binary_hash):
        raise ValueError("native benchmark data identity mismatch")
    for metric in ("rmse_fm", "mae_fm"):
        values = {f"cake{k}" if k.isdigit() else k:v for k,v in cake[metric].items()}
        values.update(tosh=tosh["residual_scores"][metric],gold=gold["pooled_oof"][metric])
        for name, expected in values.items():
            if abs(results[name][metric]-expected) > .00001:
                raise ValueError(f"{name}: portable {metric} disagrees with native receipt")


def metrics(e):
    return dict(n=len(e), rmse_fm=float(np.sqrt(np.mean(e**2))),
                mae_fm=float(np.mean(abs(e))), p90_fm=float(np.quantile(abs(e), .9)))


def checked(name, state, z, n):
    pred = models.predict(name, state, z, n)
    if pred.shape != z.shape or not np.all(np.isfinite(pred) & (pred > 0)):
        raise ValueError(f"{name}: incomplete, nonfinite, or nonpositive prediction")
    return pred


def beats(a, b):
    wins = sum(a["folds"][k]["rmse_fm"] < val["rmse_fm"] for k, val in b["folds"].items())
    return (a["rmse_fm"] < b["rmse_fm"] and a["mae_fm"] <= b["mae_fm"]
            and wins > len(b["folds"])/2)


def race():
    if FINAL.exists():
        raise ValueError("final assessment already consumed; use the frozen checkpoint")
    rows = read_rows()
    z,n,r,f = rows.T
    groups = np.unique(f)
    if len(groups) < 2:
        raise ValueError("insufficient blocked development folds")
    gz, gn = np.repeat(np.arange(1,119),185), np.tile(np.arange(185),118)
    results = {}
    for name in models.NAMES:
        start = perf_counter()
        e = np.empty(len(rows))
        for k in groups:
            test = f == k
            state = models.fit(name, rows[~test])
            e[test] = checked(name, state, z[test], n[test])-r[test]
        cv_ms = 1000*(perf_counter()-start)
        start = perf_counter()
        state = models.fit(name, rows)
        fit_ms = 1000*(perf_counter()-start)
        start = perf_counter()
        try:
            checked(name, state, gz, gn)
            chart_error = None
        except ValueError as exc:
            chart_error = str(exc)
        inference_ms = 1000*(perf_counter()-start)
        results[name] = dict(**metrics(e), folds={str(int(k)):metrics(e[f==k]) for k in groups},
                             cv_ms=cv_ms, fit_ms=fit_ms, chart_inference_ms=inference_ms,
                             chart_error=chart_error)
    check_native(rows, results)
    baseline, neighbor = results["baseline"], results["neighbor"]
    if baseline["chart_error"] or neighbor["chart_error"]:
        raise ValueError("invalid comparator")
    winner = "neighbor" if beats(neighbor, baseline) else "baseline"
    eligible = [k for k,v in results.items() if not v["chart_error"]
                and beats(v, baseline) and beats(v, neighbor)]
    if eligible:
        winner = min(eligible, key=lambda k: results[k]["rmse_fm"])
    state = models.fit(winner, rows)
    grid = checked(winner, state, gz, gn).reshape(118,185)
    with tempfile.NamedTemporaryFile(dir=HERE, suffix=".npz", delete=False) as tmp:
        np.savez_compressed(tmp, grid=grid, **state)
        tmp.flush()
    Path(tmp.name).replace(CHECKPOINT)
    report = dict(**FLAGS, winner=winner, checkpoint_sha256=digest(CHECKPOINT),
                  inner_rows_sha256=hashlib.sha256(rows.astype("<f8").tobytes()).hexdigest(),
                  source_sha256=source_identity(),
                  cv_rows=len(rows), cv_elements=len(np.unique(z)), grid_rows=len(gz),
                  platform=platform.node(), backend="NumPy CPU", results=results)
    REPORT.write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    print(f"Validation selection: {winner}; {results[winner]['rmse_fm']:.6f} fm")


def load_winner():
    report = json.loads(REPORT.read_text())
    if (any(report.get(k) != v for k,v in FLAGS.items()) or
            digest(CHECKPOINT) != report["checkpoint_sha256"] or
            source_identity() != report["source_sha256"]):
        raise ValueError("checkpoint or inference source changed; refusing refinement")
    with np.load(CHECKPOINT, allow_pickle=False) as data:
        return report["winner"], dict(data)


def predict_winner(z, n):
    name, state = load_winner()
    z,n = radius._coordinates(z,n)
    if np.all((z<=118)&(n<=184)):
        return state["grid"][z.astype(int)-1,n.astype(int)]
    return checked(name, state, z.ravel(), n.ravel()).reshape(z.shape)


def final_assessment():
    name, state = load_winner()
    with FINAL.open("x") as stream:  # Claim before opening outcomes; never silently rerun.
        z,n,r,_ = read_rows(final=True).T
        e = checked(name, state, z,n)-r
        result = dict(**FLAGS, winner=name, checkpoint_sha256=digest(CHECKPOINT),
                      validation_sha256=digest(REPORT), elements=len(np.unique(z)), **metrics(e))
        stream.write(json.dumps(result, indent=2, allow_nan=False)+"\n")
    print(json.dumps(result))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("validate", "final"))
    parser.add_argument("--radius-only", action="store_true", required=True)
    parser.add_argument("--empirical-not-amt", action="store_true", required=True)
    args = parser.parse_args()
    race() if args.action == "validate" else final_assessment()
