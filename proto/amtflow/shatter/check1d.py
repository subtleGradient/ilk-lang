#!/usr/bin/env python3
"""Known-answer checks of core1d.py (runs labelled `planted`). Prints differences; the tolerances of SHATTER-PREREG.md come from here.

    python shatter/check1d.py --regularized      -> receipts/check1d.json

Gated: these runs are core1d's regularized path, a diagnostic (proto/amtflow/STRICT-GATES.md)."""
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
from scipy.integrate import quad

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "cavity")]
from core1d import ALPHA0, Law, Run, wall_speed  # noqa: E402

# GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): every run below is core1d's regularized path (strict=False:
# artificial viscosity, the density floor, the 1e-300 and 1e-12 offsets). Register: proto/amtflow/STRICT-GATES.md
if "--regularized" not in sys.argv:
    raise SystemExit("gated: these known-answer checks run core1d's regularized path (artificial viscosity, floors); they verify the "
                     "historical instrument, not the strict one. The strict boundary tests are shatter/strictcheck.py and "
                     "shatter/surface1d.py. Re-run with --regularized for the historical diagnostic (receipts/check1d.json)")

out = {}
RE = 2.8179403205                                                                  # fm: c t_r


def note(k, ok, **v):
    out[k] = dict(ok=bool(ok), **v); print("ok  " if ok else "FAIL", k, {a: (float(f"{b:.4g}") if isinstance(b, float) else b) for a, b in v.items()}, flush=True)


def go(run, T, every, f=None):
    rows = []; n = int(round(run.t / every))
    while run.t < T - 1e-12:
        run.step(t_end=min(T, (n + 1) * every)); 
        if run.t >= (n + 1) * every - 1e-12:
            n += 1; rows.append(run.look() if f is None else f(run))
        if run.r[0] < 1e-2 * run.a0 or not np.isfinite(run.v).all():
            break
    return rows


# 1 the exact compressible hollow vortex: an ideal medium must hold it still
for press in "KSQ":
    for N in (300, 600):
        L = Law(press=press, broken="K", test="never"); s = Run(L, 1.0, N=N, n0=N // 15, mu_zero=True, strict=False); T = 2 * math.pi / s.uw
        R = go(s, 50 * T, T)
        da = max(abs(q["a"] - 1) for q in R); du = max(abs(q["u_wall"] / s.uw - 1) for q in R); dG = max(abs(q["G"] - 1) for q in R)
        if N == 600:
            ok = (da < 2e-3 or (press == "Q" and da < 0.02 and da < 0.6 * d300)) and dG < 1e-12      # Q: the density goes to 0 at the wall; first order there
            note(f"compressible hollow vortex holds, law {press}", ok, wall_speed=s.uw, radius_drift=da, wall_speed_drift=du, G_drift=dG, books=max(abs(q["books"]) for q in R), radius_drift_N300=d300)
        d300 = da

# 2 Rayleigh: an empty cylinder in a nearly incompressible medium (ambient 5e-5 against c = 1)
pc, Rr = 5e-5, 20.0
s = Run(Law(press="K", pc=pc, broken="K", test="never"), 1.0, N=600, n0=60, rout=Rr, start="still", mu_zero=True, strict=False)
R = go(s, 400.0, 0.1, lambda s: (s.t, s.r[0]))
tc = next((t for t, a in R if a < 0.2), None)
ex = quad(lambda a: math.sqrt(a * a * math.log(math.sqrt(a * a + Rr * Rr - 1) / a) / (1 - a * a)) if a else 0.0, 0.2, 1)[0] / math.sqrt(pc)
note("Rayleigh, empty cylinder", tc is not None and abs(tc / ex - 1) < 0.03, time_to_a_0_2=tc, incompressible_exact=ex)

# 3 the kills at v_s: rung 0b's vs-budget_rc with law K, against the incompressible code
import radial  # noqa: E402
a0 = (197.3269804 / 939.56542052) / RE
pcs = math.log(1 + ALPHA0 / 2)
s = Run(Law(press="K", pc=pcs, broken="K", test="never"), a0, N=800, n0=200, rout=270.0, strict=False)
R = go(s, 1.5, 0.05)
inc = radial.Line(a0, lambda r: a0 * math.sqrt(ALPHA0) * np.ones_like(r), law="K", hold="spin", p_out=ALPHA0 / 2, rout=270 * a0, N=800, n0=200, mu=ALPHA0, tr=1.0, vs=math.sqrt(ALPHA0))
G2 = []; inc.run(1.5, 0.05, lambda q: G2.append(q.L[0] / (a0 * math.sqrt(ALPHA0))))
d = max(abs(q["G"] - g) for q, g in zip(R, G2[1:]))
half = next((q["t"] for q in R if q["G"] < 0.5), None)
note("kill at v_s matches the incompressible code", d < 0.02, largest_G_difference=d, half_life_t_r=half, half_life_tau0=half * RE / 0.37758 if half else None)

# 4 books with stress, breaking and healing: the day's survivor (swirl at c, all swirl as shear, law T), two grids
for N in (400, 800):
    L = Law(press="K", load="shear", broken="T"); s = Run(L, a0, N=N, n0=N // 4, rout=400.0, strict=False)
    R = go(s, 20.0, 0.5)
    b = max(abs(q["books"]) for q in R)
    if N == 800:
        note("books with breaking (survivor reading, law T)", b < 1e-2 and b <= bprev * 1.05, books=b, books_N400=bprev, G_end=R[-1]["G"], r_broken_end_over_a0=R[-1]["r_broken"] / a0, steps=s.steps)
    bprev = b

# 5 determinism: re-run from a checkpoint and compare bit for bit
L = Law(press="K", load="shear", broken="T"); s = Run(L, a0, N=400, n0=100, rout=400.0, strict=False)
go(s, 2.0, 1.0); ck = s.state(); go(s, 4.0, 1.0); end = s.state()
s2 = Run(L, a0, N=400, n0=100, rout=400.0, strict=False); s2.load(ck); go(s2, 4.0, 1.0); e2 = s2.state()
same = all(np.array_equal(end[k], e2[k]) if isinstance(end[k], np.ndarray) else end[k] == e2[k] for k in end)
note("re-run from a checkpoint is exact", same, steps=end["steps"])

# 6 cost
t = time.time(); s = Run(Law(press="K", load="shear", broken="T"), a0, N=600, n0=150, rout=1000.0, strict=False); go(s, 10.0, 10.0)
note("cost", True, seconds_per_10_t_r=time.time() - t, steps=s.steps, turns=10.0 / (2 * math.pi * a0 / s.uw))
(HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "check1d.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
print("all pass" if all(v["ok"] for v in out.values()) else "SOME FAIL")
