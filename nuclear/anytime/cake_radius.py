"""Metal-only charge-radius residual diffusion; coordinates are always (Z, N)."""
import argparse
import csv
import hashlib
import json
import struct
import subprocess
import tempfile
from pathlib import Path
from time import perf_counter

import numpy as np

HERE = Path(__file__).resolve().parent
PASSES = (1, 4, 16, 64)


def compile_solver(binary):
    subprocess.run(["xcrun", "clang", "-O2", "-fobjc-arc", "-framework", "Foundation",
                    "-framework", "Metal", str(HERE / "cake_radius.m"), "-o", str(binary)],
                   check=True)


def predict(binary, train_zn, train_r, query_zn):
    """Return {pass: predicted radii in query order}, device receipt. No query labels."""
    start = perf_counter()
    train, query = (np.asarray(x) for x in (train_zn, query_zn))
    radii = np.asarray(train_r, dtype=float)
    for coords in (train, query):
        if (coords.ndim != 2 or coords.shape[1] != 2 or not len(coords)
                or coords.dtype.kind not in "iu" or coords.min() < 0 or coords.max() > 511):
            raise ValueError("expected nonempty integer (Z,N) pairs between 0 and 511")
    if len(np.unique(train, axis=0)) != len(train):
        raise ValueError("duplicate training nuclides")
    if radii.shape != (len(train),) or not np.isfinite(radii).all():
        raise ValueError("expected one finite radius per training coordinate")

    def design(zn):
        return np.column_stack((np.ones(len(zn)), np.cbrt(zn.sum(axis=1))))

    x = design(train)
    coef = np.linalg.lstsq(x, radii, rcond=None)[0]
    residuals = radii - x @ coef
    fitted = perf_counter()
    # 64-cell halo: no artificial upper grid boundary within the propagation horizon.
    shape = np.maximum(train.max(axis=0), query.max(axis=0)) + 65
    anchors = np.zeros(shape, dtype="<f4")
    mask = np.zeros_like(anchors)
    anchors[tuple(train.T)] = residuals
    mask[tuple(train.T)] = 1
    payload = struct.pack("<II", shape[1], shape[0]) + anchors.tobytes() + mask.tobytes()
    p = subprocess.run([str(binary)], input=payload, capture_output=True)
    if p.returncode:
        raise RuntimeError(p.stderr.decode())
    receipt = json.loads(p.stderr)
    surfaces = np.frombuffer(p.stdout, dtype="<f4").reshape(len(PASSES), *shape)
    trend = design(query) @ coef
    preds = {step: trend + surface[tuple(query.T)] for step, surface in zip(PASSES, surfaces)}
    done = perf_counter()
    receipt["fit_ms"] = 1000 * (fitted - start)
    receipt["inference_ms"] = 1000 * (done - fitted)
    receipt["fit_and_predict_wall_ms"] = 1000 * (done - start)
    return preds, receipt


def interpolate(train, radii, query):
    """Linear within an isotope chain, constant beyond it; nearest nuclide if absent."""
    out = []
    for z, n in query:
        chain = train[:, 0] == z
        if not chain.any():
            out.append(radii[np.argmin(((train - [z, n])**2).sum(axis=1))])
            continue
        ns = train[chain, 1]
        order = ns.argsort()
        out.append(np.interp(n, ns[order], radii[chain][order]))
    return np.asarray(out)


def dataset(mode):
    rows = []
    if mode == "synthetic":
        # Deliberately invented smooth, unevenly sampled surface; no experimental inputs.
        for z in range(18, 45):
            for n in range(z, z+20):
                if (3*z+n) % 7:
                    r = 0.88*np.cbrt(z+n) + 0.12*np.sin(n/5)*np.cos(z/4)
                    rows.append((z, n, r, (z+3*n) % 5))
    else:
        with (HERE / "dev.csv").open(newline="") as f:
            for row in csv.DictReader(f):
                fold = int(row["fold"])
                if fold < -1:
                    raise ValueError("invalid fold")
                if fold >= 0:
                    rows.append((int(row["Z"]), int(row["N"]), float(row["r_fm"]), fold))
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["synthetic", "dev"])
    args = parser.parse_args()
    rows = dataset(args.mode)
    zn = np.array([[z, n] for z, n, _, _ in rows])
    r = np.array([v for _, _, v, _ in rows])
    folds = np.array([f for _, _, _, f in rows])
    if len(set(folds)) < 2 or len(np.unique(zn, axis=0)) != len(rows):
        raise ValueError("need unique nuclides and at least two eligible folds")
    errors = {}
    receipts = []
    held_predictions = []
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp) / "radius"
        compile_solver(binary)
        for fold in sorted(set(folds)):
            test = folds == fold
            train = ~test
            pred, receipt = predict(binary, zn[train], r[train], zn[test])
            start = perf_counter()
            pred["interpolation"] = interpolate(zn[train], r[train], zn[test])
            receipt["interpolation_wall_ms"] = 1000*(perf_counter()-start)
            receipt["metrics"] = {}
            for method, y in pred.items():
                err = y - r[test]
                if not np.isfinite(err).all():
                    raise ValueError("missing prediction")
                errors.setdefault(str(method), []).extend(err)
                receipt["metrics"][str(method)] = dict(
                    rmse_fm=np.sqrt(np.mean(err**2)), mae_fm=np.mean(abs(err)))
            if args.mode == "dev":
                held_predictions.extend(zip(*zn[test].T, folds[test], *(pred[k] for k in PASSES)))
            receipts.append(dict(receipt, fold=int(fold), query=int(test.sum())))
        grid = np.indices((118, 185)).reshape(2, -1).T + [1, 0]
        pred, full = predict(binary, zn, r, grid)
        if args.mode == "dev":
            np.savez_compressed(HERE / "cake_dev_grid.npz",
                                **{f"pass_{k}": v.reshape(118, 185) for k,v in pred.items()})
            with (HERE / "cake_dev_oof.csv").open("w", newline="") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(["Z", "N", "fold", *(f"pass_{k}" for k in PASSES)])
                writer.writerows(held_predictions)
    print(json.dumps(dict(dataset=args.mode, eligible_rows=len(rows),
                          eligible_sha256=hashlib.sha256(repr(rows).encode()).hexdigest(),
                          rmse_fm={k: np.sqrt(np.mean(np.square(v))) for k,v in errors.items()},
                          mae_fm={k: np.mean(np.abs(v)) for k,v in errors.items()},
                          full_grid=full, receipts=receipts), indent=2))


if __name__ == "__main__":
    main()
