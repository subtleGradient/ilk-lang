"""Baseline ladder plates for judge v0: `null` (k = 1) and `semf` (k = 5).

    python3 proto/clebsch/print/plates_baselines.py      writes plates/{null,semf}.{csv,json}

Both are fitted on dev cells only, with the split taken from judge.load_reference(). That loader
returns every split's value, so fit_dev() drops all but the dev values before anything is fitted;
the plates themselves are evaluated from Z and N alone.

null  B/A = mean measured B/A over dev cells.
semf  Bethe-Weizsaecker total binding energy, unweighted least squares on dev total energies
      (measured B/A times A, keV):
        B = aV A - aS A^(2/3) - aC Z(Z-1)/A^(1/3) - aA (N-Z)^2/A + aP d/A^(1/2)
      d = +1 even-even, -1 odd-odd, 0 odd A. Z(Z-1), the A^(-1/2) pairing power and the 2/3, 1/3
      exponents are textbook conventions fixed in advance, not chosen by trying variants; they are
      not counted in k. Other textbooks use Z^2 or A^(-3/4).

Pure Python, like the judge. unc_keV is the plate's dev RMS residual in B/A (one number for every
cell): a model error bar, not a measurement uncertainty.
"""
import csv
import json
import math
import time
from pathlib import Path

import judge

PLATES = judge.ROOT / judge.CFG["plate"]["dir"]
SEMF_NAMES = ["a_volume", "a_surface", "a_coulomb", "a_asymmetry", "a_pairing"]


def semf_terms(Z, N):
    """The five basis functions of total binding energy, signs included (all constants positive)."""
    A = Z + N
    delta = 0 if A % 2 else (1 if Z % 2 == 0 else -1)
    return [A, -A ** (2 / 3), -Z * (Z - 1) / A ** (1 / 3), -(N - Z) ** 2 / A, delta / math.sqrt(A)]


def solve(M, v):
    """Gaussian elimination with partial pivoting."""
    n = len(v)
    a = [row[:] + [b] for row, b in zip(M, v)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(a[r][i]))
        a[i], a[p] = a[p], a[i]
        for r in range(i + 1, n):
            f = a[r][i] / a[i][i]
            a[r] = [x - f * y for x, y in zip(a[r], a[i])]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (a[i][n] - sum(a[i][j] * x[j] for j in range(i + 1, n))) / a[i][i]
    return x


def lstsq(X, y):
    """Least squares by normal equations, columns scaled to unit norm first."""
    k = len(X[0])
    s = [math.sqrt(math.fsum(r[j] ** 2 for r in X)) for j in range(k)]
    U = [[r[j] / s[j] for j in range(k)] for r in X]
    M = [[math.fsum(r[i] * r[j] for r in U) for j in range(k)] for i in range(k)]
    v = [math.fsum(r[i] * t for r, t in zip(U, y)) for i in range(k)]
    return [c / sj for c, sj in zip(solve(M, v), s)]


def fit_dev():
    """(cells without values, dev cells with values)."""
    ref = judge.load_reference()
    dev = [c for c in ref if c["split"] == "dev"]
    cells = [{k: c[k] for k in ("card_id", "Z", "N", "A", "split")} for c in ref]
    return cells, dev


def rms(d):
    return math.sqrt(math.fsum(x * x for x in d) / len(d))


def write_plate(pid, label, cells, predict, dev, meta, t0):
    unc = rms([predict(c["Z"], c["N"]) - c["value"] for c in dev])
    values = [predict(c["Z"], c["N"]) for c in cells]
    compute_s = time.perf_counter() - t0
    with open(PLATES / f"{pid}.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(judge.CFG["plate"]["csv_columns"])
        for c, v in zip(cells, values):
            w.writerow([c["card_id"], c["Z"], c["N"], c["A"], f"{v:.6f}", f"{unc:.6f}",
                        int(c["split"] == "dev")])
    k = len(meta["constants_keV"])
    (PLATES / f"{pid}.json").write_text(json.dumps({
        "id": pid, "label": label, "family": "baseline", "strokes": k,
        "strokes_breakdown": {"fitted_constants": k},
        "fitted_on": f"{len(dev)} dev cells of {judge.CFG['version']}; in_fit = 1 on exactly those",
        "axes": "ZN", "compute_s": round(compute_s, 4),
        "provenance": {"script": "proto/clebsch/print/plates_baselines.py",
                       "judge": judge.identity(), "reference": judge.CFG["reference"]["file"],
                       "unc_keV": "dev RMS residual of B/A, same for every cell"},
        **meta, "dev_rms_keV": unc,
    }, indent=1) + "\n")
    print(f"{pid}: k={k} cells={len(cells)} in_fit={len(dev)} dev_rms={unc:.1f} keV "
          + " ".join(f"{n}={v:.2f}" for n, v in meta["constants_keV"].items()))


def main():
    PLATES.mkdir(exist_ok=True)

    t0 = time.perf_counter()
    cells, dev = fit_dev()
    load_s = time.perf_counter() - t0

    t0 = time.perf_counter() - load_s
    mean = math.fsum(c["value"] for c in dev) / len(dev)
    write_plate("null", "Null model: constant B/A", cells, lambda Z, N: mean, dev,
                {"formula": "B/A = mean of dev B/A", "constants_keV": {"mean_B_per_A": mean}}, t0)

    t0 = time.perf_counter() - load_s
    coef = lstsq([semf_terms(c["Z"], c["N"]) for c in dev], [c["value"] * c["A"] for c in dev])

    def semf(Z, N):
        return math.fsum(a * t for a, t in zip(coef, semf_terms(Z, N))) / (Z + N)

    write_plate("semf", "Semi-empirical mass formula (Bethe-Weizsaecker)", cells, semf, dev,
                {"formula": "B = aV A - aS A^(2/3) - aC Z(Z-1)/A^(1/3) - aA (N-Z)^2/A + aP d/A^(1/2); "
                            "d = +1 even-even, -1 odd-odd, 0 odd A; value = B/A",
                 "fit": "unweighted least squares on dev total binding energy (keV)",
                 "constants_keV": dict(zip(SEMF_NAMES, coef))}, t0)


if __name__ == "__main__":
    main()
