"""Run under GOLD_SLOT_GPU=1 tools/gold-slot python3 nuclear/anytime/gold_batch.py synthetic|dev.

predict(training, coordinates) accepts (Z,N,r_fm) training triples and unlabeled
(Z,N) queries. It must also be called under the gold GPU slot.
"""
import csv
import hashlib
import json
import math
import os
from pathlib import Path
import random
import statistics
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def baseline(z, n):
    return 0.94 * (z + n) ** (1 / 3)


def batch(rows, offset=0):
    if os.environ.get("GOLD_SLOT_GPU") != "1":
        raise RuntimeError("run inside the gold GPU slot")
    payload = f"{len(rows)} {offset or len(rows)} {offset}\n" + "".join(
        f"{z} {n} {r-baseline(z,n):.12g} {fold}\n" for z, n, r, fold in rows
    )
    with tempfile.TemporaryDirectory(prefix="gold-radius-") as tmp:
        exe = Path(tmp) / "batch"
        subprocess.run(["cc", "-O2", str(HERE / "gold_gpu.c"), "-o", str(exe),
                        "-lEGL", "-lGLESv2"], check=True)
        result = subprocess.run([exe], input=payload, capture_output=True, text=True, timeout=30)
    if result.returncode:
        raise RuntimeError(result.stderr)
    residuals = list(map(float, result.stdout.split()))
    queries = rows[offset:]
    if len(residuals) != len(queries) * 12 or not all(map(math.isfinite, residuals)):
        raise ValueError("incomplete GPU readback")
    return [baseline(z, n) + statistics.mean(residuals[i::len(queries)])
            for i, (z, n, _, _) in enumerate(queries)], dict(
                line.split("=", 1) for line in result.stderr.splitlines())


def predict(training, coordinates):
    rows = [(z, n, r, 0) for z, n, r in training]
    if not rows:
        raise ValueError("empty training set")
    queries = [(z, n, baseline(z, n), -1) for z, n in coordinates]
    predictions = []
    for start in range(0, len(queries), 1024):
        predictions.extend(batch(rows + queries[start:start+1024], len(rows))[0])
    return predictions


def main(mode):
    if mode == "synthetic":
        rng = random.Random(2127)
        rows = [(z, n, baseline(z, n) + .15 * math.sin(z / 9) + rng.gauss(0, .01),
                 (z + n) % 5) for z in range(12, 76) for n in range(z, z + 8)]
    elif mode == "dev":
        with (HERE / "dev.csv").open() as src:
            rows = [(int(row["Z"]), int(row["N"]), float(row["r_fm"]), int(row["fold"]))
                    for row in csv.DictReader(src) if int(row["fold"]) >= 0]
    else:
        raise SystemExit("choose synthetic or dev")
    if len({(z, n) for z, n, _, _ in rows}) != len(rows):
        raise ValueError("duplicate training coordinates")
    folds = sorted({fold for *_, fold in rows})
    if len(folds) < 2:
        raise ValueError("need two training folds for cross-validation")
    estimates, info = batch(rows)
    errors = [abs(prediction - row[2]) for prediction, row in zip(estimates, rows)]
    def metrics(values):
        return dict(n=len(values), rmse_fm=math.sqrt(statistics.mean(v*v for v in values)),
                    mae_fm=statistics.mean(values))
    print(json.dumps(dict(dataset=mode, rows=len(rows), member_count=12,
                          rows_sha256=hashlib.sha256(repr(rows).encode()).hexdigest(),
                          pooled_oof=metrics(errors), folds={
                              f: metrics([e for e, row in zip(errors, rows) if row[3] == f])
                              for f in folds}, **info),
                     allow_nan=False, indent=2))


if __name__ == "__main__":
    main(*sys.argv[1:])
