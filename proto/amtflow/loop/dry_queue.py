#!/usr/bin/env python3
"""The dry-run queue: n, p, p_med and n's chaos twin, float64 on CPU at N 96 for 0.5 tau0, in the primary stratum."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "report"))
import plan  # noqa: E402
import schema as S  # noqa: E402

P0 = S.PRIMARY[0]
q = []
for ic in ("n", "p", "p_med"):
    q.append(plan.item("gate", ic, P0, 96, 0, variant="f64", precision="float64", stage="S0",
                       pair_with=S.run_id("n", P0, 96, 0, "f64") if ic == "p_med" else None, why="dry run"))
q.append(plan.item("gate", "n", P0, 96, 0, variant="f64+chaos", control="chaos", precision="float64", stage="S0",
                   pair_with=S.run_id("n", P0, 96, 0, "f64"), why="dry run: chaos twin on its partner's host"))
for ic in ("n", "p"):                                     # and on the GPU (lock), when the GPUs are free
    q.append(plan.item("gate", ic, P0, 96, 1, stage="S0", why="dry run on the GPU"))
for i, x in enumerate(q):
    x["horizon_tau0"], x["prio"], x["host"] = 0.5, i, None
Path(sys.argv[1]).write_text(json.dumps(q, indent=1))
print(sys.argv[1])
