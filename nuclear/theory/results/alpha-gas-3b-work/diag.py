"""Post-hoc diagnostic (not scored; written after the n >= 4 runs were seen).
For variants a, b, c, d at n = 4..6: the K = 0 hypercentral potential U00(rho) and every box
eigenvalue below 6 MeV at K <= 12 in 40/50/60 fm boxes, flagged stable if it moves < 10 keV."""
import json
import os
import sys

import numpy as np
from scipy.linalg import eigh

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "machines"))
import alpha_gas_3b as m  # noqa: E402

doc, vbo, m_alpha = m.load_vbo()
T = m.Terms(vbo)
out = {}
for n in (4, 5, 6):
    for v in ("a", "b", "c", "d"):
        m.setup_extras(v, n, T)
        runs = {}
        for L in (40.0, 50.0, 60.0):
            H, rho, nc, info = m.ag.build_phem(n, vbo, 6, L, 0.15, m_alpha)
            ev, vec = eigh(H, subset_by_value=[-np.inf, 6.0])
            pin = [float(np.sum((vec[:, j].reshape(len(rho), nc) ** 2)[rho < 25.0])) for j in range(len(ev))]
            runs[L] = (ev, pin)
            if L == 60.0:
                u = info["U00"]
                sel = np.arange(0, len(rho), 10)
                prof = [(round(float(rho[i]), 2), round(float(u[i]), 3)) for i in sel]
        e60, p60 = runs[60.0]
        stable = []
        for e, p in zip(e60, p60):
            d = max(float(np.min(np.abs(runs[L][0] - e))) for L in (40.0, 50.0))
            if d < 0.010:
                stable.append((round(float(e), 4), round(d, 4), round(p, 2)))
        out[f"{v}:n{n}"] = {"U00_profile": prof, "stable_below_6MeV": stable,
                            "n_levels_60": int(len(e60))}
        print(v, n, "stable:", stable[:8], flush=True)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "diag.json"), "w"), indent=1)
