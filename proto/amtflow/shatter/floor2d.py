#!/usr/bin/env python3
"""The numerical floor of the 2D solver: four ideal hollow vortices (a planted check run). Per grid and limiter: void radius and the
circulation around a fixed circle of radius 2 a0 about each vortex (conserved exactly by an ideal fluid), after 1, 2, 5 turns.

    python shatter/floor2d.py --regularized            -> receipts/floor2d.json

Gated: a planted void on planar2d's regularized path, a diagnostic (proto/amtflow/STRICT-GATES.md)."""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import planar2d as P  # noqa: E402
from core1d import Law, equilibrium, wall_speed  # noqa: E402

CENTRES = None


def quartet(N, a0=1.0):
    uw = wall_speed("K", 0.5); L = 16 * a0
    x = (np.arange(N) + 0.5) * L / N; X, Y = np.meshgrid(x, x, indexing="ij"); U = np.zeros((N, N)); V = np.zeros((N, N)); cs = []
    for cx, cy, sg in ((L / 4, L / 4, 1), (3 * L / 4, L / 4, -1), (L / 4, 3 * L / 4, -1), (3 * L / 4, 3 * L / 4, 1)):
        dx_, dy_ = X - cx, Y - cy; r2 = np.maximum(dx_ ** 2 + dy_ ** 2, 1e-12)
        f = sg * a0 * uw / r2 * np.exp(-r2 / (L / 4) ** 2); U += -dy_ * f; V += dx_ * f; cs.append((cx, cy, sg))
    return L, np.maximum(equilibrium("K", 0.5, np.hypot(U, V)), 1e-6), U, V, cs, uw


def loop(r, cx, cy, R, n=720):
    """circulation around a circle, by bilinear interpolation of the velocity"""
    _, u, v = r.prim(); th = np.linspace(0, 2 * math.pi, n, endpoint=False)
    px, py = cx + R * np.cos(th), cy + R * np.sin(th)
    def interp(f, x, y):
        gx, gy = x / r.dx - 0.5, y / r.dx - 0.5; i0, j0 = np.floor(gx).astype(int), np.floor(gy).astype(int); fx, fy = gx - i0, gy - j0; N = r.N
        return (f[i0 % N, j0 % N] * (1 - fx) * (1 - fy) + f[(i0 + 1) % N, j0 % N] * fx * (1 - fy) + f[i0 % N, (j0 + 1) % N] * (1 - fx) * fy + f[(i0 + 1) % N, (j0 + 1) % N] * fx * fy)
    ux, vy = interp(u, px, py), interp(v, px, py)
    return float((ux * -np.sin(th) + vy * np.cos(th)).sum() * R * 2 * math.pi / n)


if __name__ == "__main__":
    # GATE (2026-12-12, Tom's no-fudge rule, proto/amtflow/AGENTS.md): the quartet is a planted void and the runs are planar2d's
    # regularized path (strict=False); a planted void cannot even start in strict mode. Register: proto/amtflow/STRICT-GATES.md
    if "--regularized" not in sys.argv:
        raise SystemExit("gated: the planted hollow-vortex quartet needs the density floor to exist at all, and these runs are "
                         "planar2d's regularized path. The strict measurement of the 2D numerical loss is shatter/flux2d.py. "
                         "Re-run with --regularized for the historical diagnostic (receipts/floor2d.json)")
    out = []
    law = Law(press="K", test="never", broken="K", mu=0.0)
    for lim in ("minmod", "mc"):
        for N in (64, 128, 256):
            L, rho, U, V, cs, uw = quartet(N); r = P.Run(law, N, L, rho, U, V, limiter=lim, strict=False); T = 2 * math.pi / uw
            G0 = [abs(loop(r, cx, cy, 2.0)) for cx, cy, _ in cs]; R0 = [s["R"] for s in P.structures(r)]
            rows = []
            def on(r):
                S = P.structures(r); G = [abs(loop(r, cx, cy, 2.0)) for cx, cy, _ in cs]
                rows.append(dict(turns=round(r.t / T, 3), voids=len(S), R_over_R0=float(np.mean([s["R"] for s in S]) / np.mean(R0)) if S else 0.0, Gamma_loop_over_start=float(np.mean(G) / np.mean(G0))))
            r.run(5 * T, T, on)
            out.append(dict(limiter=lim, N=N, cells_per_radius=N / 16, R0=float(np.mean(R0)), Gamma0=float(np.mean(G0)), exact_Gamma=2 * math.pi * uw, rows=rows))
            print(lim, N, "Gamma at 2 a0 over exact", round(np.mean(G0) / (2 * math.pi * uw), 4), [(q["turns"], q["voids"], round(q["R_over_R0"], 3), round(q["Gamma_loop_over_start"], 4)) for q in rows], flush=True)
    (HERE / "receipts").mkdir(exist_ok=True); (HERE / "receipts" / "floor2d.json").write_text(json.dumps(out, indent=1) + "\n")
