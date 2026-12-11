#!/usr/bin/env python3
"""negcontrol.py N N_CHAOS P_MED P P_CHAOS (run folders): the negative control against the same-kind chaos split, sample by
sample, with the report's own distance functions. Prints; decides nothing."""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(HERE / "report"), str(HERE.parent / "amtstream")]
import amtstream as A, verdicts as V  # noqa: E402
T0 = 0.37758
n, n2, pm, p, p2 = (A.open_run(a) for a in sys.argv[1:6])
D = {r.id: r.scalars() for r in (n, n2, pm, p, p2)}
def series(a, b, name, f):
    x = {round(r.meta["t"] / T0, 2): r for r in a.records(name=name)}; y = {round(r.meta["t"] / T0, 2): r for r in b.records(name=name)}
    g = lambda r: np.array([v for k, v in sorted(r.meta["values"].items())]) if name == "spec_E" else r.array("counts" if name.startswith("hist") else "data").astype(float)
    return {t: f(g(x[t]), g(y[t])) for t in sorted(set(x) & set(y))}
print("untie (tau0):", {r.id.split(".")[0] + r.id.split(".s1")[-1]: round(r.end["data"]["t_untie"], 2) if r.end and r.end["data"].get("t_untie") else None for r in (n, n2, pm, p, p2)})
for d, (name, f) in dict(D_sh=("sh_w2", V.rel_l2), D_spec=("spec_E", V.d_spec), D_hist=("hist_w", V.js_distance), D_qr=("hist_qr", V.js_distance)).items():
    q = [series(a, b, name, f) for a, b in ((n, pm), (n, n2), (p, p2), (n, p))]
    print(f"{d}: t | n-p_med | n-n' | p-p' | n-p | p_med/chaos")
    for t in sorted(set.intersection(*map(set, q))):
        a, b, c, e = (x[t] for x in q); print(f"   {t:4.1f}  {a:.2e}  {b:.2e}  {c:.2e}  {e:.2e}  {a / max(b, c, 1e-30):8.2f}")
print("scalars, |ln ratio|: t | metric: n-p_med / n-n' / n-p")
for t in (0, 1, 2, 2.5, 3, 4, 5, 6, 7):
    row = []
    for m in ("E", "Z", "H", "w999", "s999", "wmax", "dmin", "Wr"):
        v = []
        for r in (n, pm, n2, p):
            i = np.argmin(abs(np.array(D[r.id]["t"]) / T0 - t)); v.append(abs(D[r.id][m][i]) if abs(D[r.id]["t"][i] / T0 - t) < 0.03 else np.nan)
        row.append(f"{m} " + "/".join(f"{abs(np.log(x / v[0])):.1e}" for x in v[1:]))
    print(f"   {t:3}  " + "  ".join(row))
