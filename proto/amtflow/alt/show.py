"""print the razor tables of receipts/sg-bench.json, p3.json, p4.json compactly (no numpy needed)"""
import json
import sys
from pathlib import Path

R = Path(__file__).resolve().parent / "receipts"
which = sys.argv[1:] or ["sg"]
if "sg" in which or "a4" in which:
    d = json.loads((R / ("sg-bench-a4.json" if "a4" in which else "sg-bench.json")).read_text())["results"]
    for med, gs in d.items():
        for g, r in gs.items():
            print("==", med, g, "runs", r["runs"])
            for k in ("RR1", "RR2", "RR3", "RR4", "RR6a", "RR6b", "RR7"):
                print("  ", k, r.get(k))
            r5 = r["RR5"]
            print("   RR5 pass", r5.get("pass"), "E_rest", r5.get("E_rest"), "w_rest", r5.get("w_rest"), "n_rest", r5.get("n_rest"), "breather_rest", r5.get("breather_rest_ratio"))
            for b, v in (r5.get("bins") or {}).items():
                print("      bin", b, v)
for name in ("p3", "p4"):
    if name in which and (R / f"{name}.json").exists():
        d = json.loads((R / f"{name}.json").read_text())
        for k, v in d.items():
            if k not in ("runs", "E5", "RR3_RR10", "checks"):
                print(name, k, v)
