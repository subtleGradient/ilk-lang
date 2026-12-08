"""Rebuild the chain-blocked public development CSV. Run from any directory."""

import csv
import hashlib
import json
import math
import runpy
from collections import Counter
from pathlib import Path


HERE = Path(__file__).resolve().parent
NUCLEAR = HERE.parent
SOURCE = NUCLEAR / "atlas/charge-radii/charge_radii.csv"
MANIFEST = NUCLEAR / "theory/results/anchor-forecast-ld-fit.json"


def verify(path, digest):
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f"Review changed input before generating data: {path}")


def eligible_ids():
    verify(MANIFEST, "9e2f4d499771f5a3dfa5f7bc083656ea3660748953db89b675ec65f1fad45435")
    verify(NUCLEAR / "forecasts/README.md",
           "1620c234bbaac7a6504d2a1799763c6b6001486c4e960e41b8f5554c7d9e2c84")
    manifest = json.loads(MANIFEST.read_text())
    side = runpy.run_path(str(NUCLEAR / "gap-loop/holdout.py"))["side"]
    sealed = runpy.run_path(str(NUCLEAR / "gap-loop/lockbox.py"))["lockbox"]()
    excluded = set(manifest["excluded_forecast_ids"]) | sealed
    excluded.add("nuc-14-28")  # pending 42Si forecast
    # Eight exposed lap-2 endpoints, then five exposed chart-wide alpha parents.
    exposed = [(z, n) for z in (14, 16) for n in (14, 16, 20)]
    exposed += [(38, 56), (40, 56), (84, 128), (86, 130), (88, 132),
                (90, 134), (92, 146)]
    with (NUCLEAR / "atlas/upstream/observations.csv").open(newline="") as f:
        for row in csv.DictReader(f):
            z = int(row["Z"])
            exposed.append((z, int(row["A"]) - z))
    excluded.update(f"nuc-{z}-{n}" for z, n in exposed)
    return {cid for cid in manifest["fit_ids"] if cid not in excluded and side(cid) == "dev"}


def chain_fold(z):
    digest = hashlib.sha256(f"anytime-chain-v1:{z}".encode()).digest()
    return int.from_bytes(digest[:4], "big") % 6 - 1


def main():
    allowed = eligible_ids()
    verify(SOURCE, "683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6")
    rows = {}
    with SOURCE.open(newline="") as f:
        header = next(f).strip().split(",")
        assert header[:5] == ["z", "symbol", "n", "a", "radius_val"]
        for line in f:
            # The pinned source has plain integer IDs; leave the label suffix opaque.
            z, _, n, rest = line.split(",", 3)
            z, n = int(z), int(n)
            if f"nuc-{z}-{n}" not in allowed:
                continue
            a, value, *_ = next(csv.reader([rest]))
            if not value.strip():
                continue
            if (z, n) in rows or int(a) != z + n or not 0 < float(value) < math.inf:
                raise ValueError(f"Invalid published entry for Z={z}, N={n}")
            rows[z, n] = value.strip()

    with (HERE / "dev.csv").open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("Z", "N", "r_fm", "fold"))
        for (z, n), value in sorted(rows.items()):
            writer.writerow((z, n, value, chain_fold(z)))
    print("rows per fold:", sorted(Counter(chain_fold(z) for z, n in rows).items()))
    print("chains per fold:", sorted(Counter(map(chain_fold, {z for z, n in rows})).items()))


if __name__ == "__main__":
    main()
