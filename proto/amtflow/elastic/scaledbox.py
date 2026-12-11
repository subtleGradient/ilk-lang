#!/usr/bin/env python3
"""Why the scaled-box p_med misses A-005's limit (D_sh <= 1e-3): D_sh in physical units against D_sh in units of the knot.

p_med is n with every length times s = 0.706838/0.705865. In a box scaled by s the two runs are the same flow in the knot's own units
(M0: exactly; M3e: up to his fixed t_r, which does not scale). But sh_w2 is the power of |w|^2 in fixed shells of r (fm), at equal
times in fm/c, so it still sees s: |w| falls by s^-1 and the shells cut elsewhere. Here sh_w2 is recomputed from the stored velocity
(u_trk, 80^3) with the shell radii, the time and |w| scaled. Read only.

M0 is compared at t = 0 only: its fields are stored every 0.25 tau0, too far apart to interpolate at A1 (a midpoint guess is off by
17 %). t = 0 settles it, because the limit applies from t = 0. R2 does not become equal in its own units: part of it does not scale.

    python elastic/scaledbox.py          (on tosh)"""
import json
import sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent), str(HERE.parent / "report"), str(HERE.parent.parent / "amtstream")]
import amtstream as ams, measure as M, nucleon as NU, solver as S, verdicts as V  # noqa: E402

s, R0 = 0.706838 / 0.705865, M.R_SH


def fields(p):
    r = ams.open_run(p)
    return {round(float(q.t) / NU.TAU0, 3): np.array(q.array(), np.float64) for q in r.records(name="u_trk")}


def at(F, t):
    """linear in time between stored fields (the shift is 0.14 % of t)"""
    k = sorted(F); i = min(max(int(np.searchsorted(k, t + 1e-9)) - 1, 0), len(k) - 2); a = (t - k[i]) / (k[i + 1] - k[i])
    return F[k[i]] * (1 - a) + F[k[i + 1]] * a


def sh(u, L, rs):
    g = S.Grid(u.shape[-1], L, "cpu", torch.float64); uh = g.compact(torch.as_tensor(u)[None]); w2 = (g.phys(g.curl(uh)) ** 2).sum(1)
    M.R_SH = rs; m = M.Meter(g, 1.0, 1.0, [L / 2] * 3); out = m.sh(w2); M.R_SH = R0
    return np.asarray(out, float)


if __name__ == "__main__":
    D, rows = Path("~/amtflow-data").expanduser(), []
    for st, root in (("M0r2000.R1.A1", D / "streams"), ("M0r500.R1.A1", D / "streams"), ("M0r2000.R2.A1", D / "streams"), ("M3e.R1.A2", D / "m3e" / "streams")):
        a, c = fields(root / f"n.{st}.N144.s0"), fields(root / f"p_med.{st}.N144.s0.box4.005514")
        for t in (0.0, 1.0, 2.0, 2.5) if st[:2] == "M3" else (0.0,):
            x = sh(at(a, t), 4.0, R0); phys = V.rel_l2(x, sh(at(c, t), 4.0 * s, R0))
            # M0 at A1: speeds go as Gamma/length = s/s = 1, times as s; M3e at A2: speeds are v_s, times as s
            own = V.rel_l2(x, sh(at(c, t * s), 4.0 * s, R0 * s) * s ** 4)
            rows.append(dict(stratum=st, t_tau0=t, D_sh_physical=phys, D_sh_knot_units=own)); print(f"{st:15s} t {t:3.1f}  D_sh in fm {phys:.1e}   in the knot's own units {own:.1e}", flush=True)
    (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "scaledbox.json").write_text(json.dumps(rows, indent=1) + "\n")
