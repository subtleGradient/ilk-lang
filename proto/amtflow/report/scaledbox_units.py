"""A-007: the scaled-box p_med against n in each run's own box units (erratum to A-005, which compared D_sh in fm).

sh_w2 is recomputed from the stored velocity u_trk (80^3) with proto/amtflow/elastic/scaledbox.py's own functions (read
only, not edited): n's field at time t in its box against p_med's at time s t in a box s times larger, with the shell
radii times s and |w|^2 power times s^4. Every stored time of n up to t_untie is compared; p_med is interpolated
linearly in time at s t, which sits within 0.14 % x t of a stored sample (a fraction of at most 0.014 of the 0.25 tau0
spacing at 2.5 tau0). Needs torch and the stream folders: run on tosh. Same 1e-3 limit as A-005."""
from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 1e-3


def _sb():
    p = HERE.parent / "elastic" / "scaledbox.py"
    sp = importlib.util.spec_from_file_location("amtflow_scaledbox", p)
    m = importlib.util.module_from_spec(sp)
    sys.modules["amtflow_scaledbox"] = m
    sp.loader.exec_module(m)
    return m


def check(n_dir, c_dir, t_untie=math.inf, box=4.0):
    """{explains: True/False/None, max, at_t, series: [(t, D)], limit}. None: fields missing."""
    sb = _sb()
    s, R0 = sb.s, sb.R0
    a, c = sb.fields(Path(n_dir)), sb.fields(Path(c_dir))
    if not a or len(c) < 2:
        return {"explains": None, "max": None, "at_t": None, "series": [], "limit": LIMIT, "why": "no u_trk fields"}
    tc = max(c)
    ts = [t for t in sorted(a) if t <= min(t_untie, tc / s)]
    series = []
    for t in ts:
        x = sb.sh(a[t], box, R0)
        y = sb.sh(sb.at(c, t * s), box * s, R0 * s) * s ** 4
        series.append((t, float(sb.V.rel_l2(x, y))))
    if not series:
        return {"explains": None, "max": None, "at_t": None, "series": [], "limit": LIMIT, "why": "no common times"}
    t_m, d_m = max(series, key=lambda z: z[1])
    ok = all(math.isfinite(d) for _, d in series)
    return {"explains": (d_m <= LIMIT) if ok else None, "max": d_m, "at_t": t_m, "series": series, "limit": LIMIT,
            "t_untie": t_untie if math.isfinite(t_untie) else None}
