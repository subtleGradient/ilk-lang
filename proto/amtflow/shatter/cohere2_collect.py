"""Collect N-case.{bin,json} in cwd after the isolated cake run."""
import json

import numpy as np
from scipy.spatial import cKDTree

import cohere2 as c
from cohere2_peak import inspect


def collect():
    for case in range(8):
        for n in (96, 128):
            prefix = f"{n}-{case}"
            with open(prefix+".json") as f:
                row = json.load(f)
            assert (row["N"], row["case"]) == (n, case)
            if case >= 4:
                with open(prefix+".bin", "rb") as raw:
                    row["posthoc_peak"] = inspect(row, raw)
                    raw.seek(-n*n*64, 2)
                    xy = np.fromfile(raw, np.float64).reshape(-1, 8)[:, :2]
                    row["final_d_upper"] = cKDTree(xy, boxsize=c.L).query(c.GRID)[0].max()+c.PAD
            yield row


if __name__ == "__main__":
    print(json.dumps(list(collect()), indent=2, allow_nan=False))
