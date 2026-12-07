"""At two dev minima, change only the channel response and keep the state fixed."""

import argparse
import json
from pathlib import Path
import socket
import time

from lap2_stress_v1 import AS, BoundedAnchor, READINGS, grid_kw, occupation


def probe(rows):
    cases = {}
    for z, n in ((14, 20), (38, 56)):
        card = f"nuc-{z}-{n}"
        optimum = next(r["runs"][-1] for r in rows if r["reading"] == "primary" and r["card"] == card)
        bp, bn = optimum["bp"], optimum["bn"]
        readings = {}
        for reading in READINGS:
            cls = BoundedAnchor if reading == "bounded" else AS.AnchorSlater
            c = cls(z, n, occupation=(occupation(z), occupation(n)), **grid_kw("fine"),
                    sigma_trunc="secant" if reading == "secant" else "full")
            d = c.energy(bp, bn, detail=True)
            readings[reading] = {k: d[k] for k in ("E", "V_pp_nuc", "V_nn", "V_pn")}
        cases[card] = {"bp": bp, "bn": bn, "pair_load": d["Sigma_pair"],
                       "like_reference": 2*c.eng.s_pn_4, "pn_reference": c.eng.s_pp_4+c.eng.s_pn_4,
                       "fixed_width_MeV": readings}
        if abs(readings["primary"]["E"]-optimum["E"]) > 1.e-5:
            raise ValueError(f"{card}: frozen dev minimum did not replay")
    return cases


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("shard", type=Path)
    p.add_argument("output", type=Path)
    args = p.parse_args()
    start = time.monotonic()
    result = probe(json.loads(args.shard.read_text())["rows"])
    with args.output.open("x") as f:
        json.dump({"host": socket.gethostname(), "wall_s": time.monotonic()-start, "cases": result},
                  f, indent=2, allow_nan=False)
        f.write("\n")
