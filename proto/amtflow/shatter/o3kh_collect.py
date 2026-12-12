"""Collect the 12 frozen cases. Add descriptive angular snapshots."""
import json
from pathlib import Path

import numpy as np

from o3kh import flow


def collect():
    for n in (96, 128):
        for recipe in range(8 if n == 96 else 4):
            prefix = Path(f"{n}-{recipe}")
            row = json.loads(prefix.with_suffix(".json").read_text())
            assert (n, recipe % 4) == (row["N"], row["case"])
            assert row["pressure"] == (.04 if recipe < 4 else .16)
            snapshots = {}
            with prefix.with_suffix(".bin").open("rb") as f:
                for t in (0, 8, 16, 32, 64, 96):
                    f.seek(2*t*n*n*64)
                    a = np.fromfile(f, np.float64, n*n*8).reshape(-1, 8)
                    snapshots[t] = flow(a)
            row["descriptive_snapshots"] = snapshots
            yield row


if __name__ == "__main__":
    print(json.dumps(list(collect()), indent=2, allow_nan=False))
