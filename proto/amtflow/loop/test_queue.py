#!/usr/bin/env python3
"""Write the stub test queue (test_hosts.sh): gates, plain runs to race for, one that crashes, one that aborts, one
that blows up once, one slow run (its driver gets killed), one for cake only. Prints the queue file path."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "report"))
import plan  # noqa: E402
import schema as S  # noqa: E402

P0 = S.PRIMARY[0]


def it(cat, ic, N, seed, stub, H=1.0, **kw):
    x = plan.item(cat, ic, P0, N, seed, **kw)
    x["horizon_tau0"] = H
    x["stub"] = stub
    return x


q = [it("gate", "p", 96, 0, {"step_s": 0.05}, stage="S0"), it("gate", "n", 96, 0, {"step_s": 0.05}, stage="S0")]
q += [it("pair", ic, 144, s, {"step_s": 0.1}) for s in range(4) for ic in ("p", "n", "p_med")]
q.append(it("pair", "p", 192, 0, {"step_s": 0.1, "crash_at": 0.6, "ckpt_every": 0.25}))          # crashes once
q.append(it("pair", "n", 192, 0, {"step_s": 0.1, "abort_at": 0.5}))                               # conservation abort
q.append(it("pair", "p_med", 192, 0, {"step_s": 0.1, "blowup_at": 0.3}))                          # blow-up once
q.append(it("pair", "p", 192, 1, {"step_s": 1.0, "ckpt_every": 0.25}, H=2.0, host="tosh"))         # slow (40 s): its driver is killed
q.append(it("hero", "n", 384, 0, {"step_s": 0.1}, variant="hero", host="cake", tier="sweep"))     # cake only
for i, x in enumerate(q):
    x["prio"] = i
out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/amtflow-test-queue.json")
out.write_text(json.dumps(q, indent=1))
print(out)
