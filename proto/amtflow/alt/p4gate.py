"""The gate of ALT-PREREG 4.3.1: exit 0 only if the covariant fix passed its planted checks (receipts/p4-fixchecks.json)."""
import json
import math
import sys
from pathlib import Path

d = json.loads((Path(__file__).resolve().parent / "receipts" / "p4-fixchecks.json").read_text())
fp32 = d.get("device") != "cpu"
fails = []
if not d["static_energy"]["rel"] < 1e-9 or not d["static_force_rel"] < 1e-9:
    fails.append(f"static energy/force differ from spec.py: {d['static_energy']['rel']}, {d['static_force_rel']}")
for w in d["waves"]:
    if not abs(w["omega_over_klat"] - 1) < 0.01:
        fails.append(f"wave {w['component']} {w['direction']}: omega/k_lat {w['omega_over_klat']}")
r = d["knot_rest"]
if not r["E_drift"] < (1e-3 if fp32 else 1e-6):                       # the Hamiltonian over 20 units (prereg 4.3.1)
    fails.append(f"knot at rest: energy drift {r['E_drift']}")
if not abs(r["Q0"] - 1) < 0.15 or not abs(r["Q1"] - 1) < 0.15:
    fails.append(f"knot charge {r['Q0']} -> {r['Q1']}")
if not r["moved"] < 0.1:
    fails.append(f"knot at rest moved {r['moved']}")
for b in d["boost"]:
    if not abs(b["speed"] / b["v"] - 1) < 0.01:
        fails.append(f"boost {b['v']}: speed {b['speed']}")
    for k in ("E_over_gammaE0", "widthx_gamma_over_rest"):
        if not abs(b[k] - 1) < 0.02 or not math.isfinite(b[k]):
            fails.append(f"boost {b['v']}: {k} {b[k]}")
cal = d.get("texture_calibration")
if cal is None:
    fails.append("no texture calibration")
else:
    if abs(cal["trivial"]["Q"]) > 0.15 or any(abs(q) >= 0.5 for q in cal["trivial"]["tex"]):
        fails.append(f"trivial field reads {cal['trivial']}")
    b1 = [q for q in cal["Q1"]["tex"] if abs(q) >= 0.5]
    if not (len(b1) == 1 and abs(b1[0] - 1) < 0.15):
        fails.append(f"Q = 1 reads {cal['Q1']}")
    if abs(cal["Q2"]["Q"] - 2) > 0.15 or abs(sum(cal["Q2"]["tex"]) - 2) > 0.3:
        fails.append(f"Q = 2 reads {cal['Q2']}")
    big = [q for q in cal["pair"]["tex"] if abs(q) >= 0.5]
    if not (len(big) == 2 and abs(big[0] + 1) < 0.15 and abs(big[1] - 1) < 0.15):
        fails.append(f"+1/-1 pair reads {cal['pair']}")
print("PASS" if not fails else "FAIL\n" + "\n".join(fails))
sys.exit(1 if fails else 0)
