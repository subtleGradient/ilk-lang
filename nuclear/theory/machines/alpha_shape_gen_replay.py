"""Compare generated, grid-checked minima with the exposed M05 scale tournament."""

import argparse
import json
from pathlib import Path

import numpy as np
from scipy.spatial.distance import pdist, squareform

from m05final_common import load_m05


REFERENCE = (Path(__file__).resolve().parents[1] / "results" / "m05-final-audit-work"
             / "final-cake.json")


def same_shape(left, right, tol=0.02):
    """Isometry up to overall scale: match all distances under one relabelling.

    tol is absolute in units of the RMS pair separation of each shape.
    """
    def distances(points):
        pairs = pdist(points)
        return squareform(pairs / np.sqrt(np.mean(pairs ** 2)))

    a, b = distances(left), distances(right)
    # Necessary condition: each matched point has the same distance spectrum.
    candidates = [np.flatnonzero(np.max(abs(np.sort(row) - np.sort(b)), axis=1) <= tol)
                  for row in a]
    order = sorted(range(len(a)), key=lambda i: len(candidates[i]))
    mapping = {}
    used = set()

    def matches(k):
        if k == len(order):
            return True
        i = order[k]
        for j in candidates[i]:
            if j in used or any(abs(a[i, p] - b[j, q]) > tol for p, q in mapping.items()):
                continue
            mapping[i] = j
            used.add(j)
            if matches(k + 1):
                return True
            del mapping[i]
            used.remove(j)
        return False

    return matches(0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    m05 = load_m05()
    board = json.loads(REFERENCE.read_text())["results"]
    print("core restart fit_grid check_grid E_LOCV4 B(MeV) r_ch(fm) delta_E(MeV) same_shape")
    for run in args.runs:
        rows = [json.loads(line) for line in run.read_text().splitlines()]
        for index, row in enumerate(rows):
            if "accepted" not in row:
                continue
            count = row["count"]
            winner = min((r for r in board if r["na"] == count), key=lambda r: r["E_LOCV4"])
            _, geometry = m05.candidate_architectures(count)[winner["arch_i"]]
            same = same_shape(rows[index - 1]["points"], geometry(winner["sc"]))
            energy, radius = row["accepted"]["E_LOCV4"], row["accepted"]["rE"]
            print(winner["core"], row["restart"], row["grid"], row["checked_grid"],
                  f"{energy:.5f}", f"{-energy:.5f}", f"{radius:.5f}",
                  f"{energy - winner['E_LOCV4']:+.5f}", same)


if __name__ == "__main__":
    main()
