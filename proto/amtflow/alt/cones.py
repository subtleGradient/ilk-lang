#!/usr/bin/env python3
"""task-alt-director-cones: characteristic speeds of the covariant director (ALT-LEDGER A4-6) on a loaded background, `planted`.

Analytic (great-circle reduction, REVIEW-ASTRA section 2, rederived here): on a static patch theta = k0 x with eps = zeta k0^2,
  in-circle mode (perturbation along e_theta), propagation along the gradient:  v^2 = 1 + 2 eps f''/f'      (> 1 for eps > 0)
  in-circle mode, propagation perpendicular:                                    v^2 = 1
  out-of-circle mode (along e_y), along the gradient:                             v^2 = f'/(f' + k0^2)      (< 1; the quartic adds k0^2)
  out-of-circle mode, perpendicular:                                              v^2 = 1
On a rotating patch theta = Omega t (eps = -zeta Omega^2 < 0): v^2 = f'/(f' + 2 eps f''); the time coefficient vanishes at eps = -0.0844.

Numerical: director.py's own RK4 stepper on a periodic thin box (Nx x 4 x 4) holding theta = k0 x exactly (L = 2 pi m / k0); a small
Gaussian pulse at rest splits into left and right halves; their separation speed / 2 is the characteristic speed. Two grids, two steps,
both tangent branches; the momentum-solve residual is recorded at every output.
    python alt/cones.py [--device cpu]"""
import json
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import director as dr  # noqa: E402


def fp(e):
    return 0.5 * (3 / (1 - e) ** 3 - (1 - e))


def fpp(e):
    return 0.5 * (9 / (1 - e) ** 4 + 1)


def run(Nx, dtfac, branch, zeta=0.05, eps=0.1, device="cpu", T=3.0):
    import torch
    dtype = torch.float64
    k0 = math.sqrt(eps / zeta)
    L = 2 * math.pi * 4 / k0
    h = L / Nx
    D = dr.Director(Nx, h, zeta, device, dtype, iters=8, periodic=True)
    x = np.arange(Nx) * h
    x0, sig, a = L / 2, 1.0, 1e-3
    g = a * np.exp(-((x - x0) ** 2) / (2 * sig ** 2))
    th = k0 * x
    n = np.zeros((1, 3, Nx, 4, 4))
    if branch == "in":
        th2 = th + g
        n[0, 0], n[0, 2] = np.sin(th2)[:, None, None], np.cos(th2)[:, None, None]
    else:
        m = np.stack([np.sin(th), g, np.cos(th)])
        m /= np.linalg.norm(m, axis=0)
        n[0] = m[:, :, None, None]
    n = torch.tensor(n, dtype=dtype, device=D.dev)
    pi = torch.zeros_like(n); u = torch.zeros_like(n)
    dt = dtfac * h
    steps = int(round(T / dt))
    res, rows = [], []
    for s in range(steps + 1):
        if s % max(1, steps // 30) == 0 or s == steps:
            nn = n[0, :, :, 0, 0].cpu().numpy()
            if branch == "in":
                d = (np.arctan2(nn[0], nn[2]) - th + np.pi) % (2 * np.pi) - np.pi
            else:
                d = nn[1]
            w = d ** 2
            xr = x - x0
            R, Lf = xr > 0, xr < 0
            rows.append((s * dt, float((w[R] * xr[R]).sum() / max(w[R].sum(), 1e-300)), float((w[Lf] * xr[Lf]).sum() / max(w[Lf].sum(), 1e-300))))
            if s:
                res.append(D.residual(n, pi, u))
        if s < steps:
            n, pi, u = D.step(n, pi, u, dt)
    t, xr_, xl_ = np.array(rows).T
    sel = t >= 0.4 * T
    vr = float(np.polyfit(t[sel], xr_[sel], 1)[0]); vl = float(np.polyfit(t[sel], xl_[sel], 1)[0])
    E_ = eps
    th_v = math.sqrt(1 + 2 * E_ * fpp(E_) / fp(E_)) if branch == "in" else math.sqrt(fp(E_) / (fp(E_) + k0 ** 2))
    return dict(branch=branch, Nx=Nx, h=h, k0h=k0 * h, dt=dt, eps=eps, zeta=zeta, v_right=vr, v_left=-vl, v_theory=th_v,
                residual_max=max(res) if res else None)


if __name__ == "__main__":
    import memguard
    memguard.start()
    dev = sys.argv[sys.argv.index("--device") + 1] if "--device" in sys.argv else "cpu"
    out = []
    for branch in ("in", "out"):
        for Nx in (128, 256):
            for dtfac in (0.2, 0.1):
                r = run(Nx, dtfac, branch, device=dev)
                print(r, flush=True)
                out.append(r)
    an = []
    for eps in (0.01, 0.05, 0.1, 0.2, 0.5):
        an.append(dict(eps=eps, v_in_parallel=math.sqrt(1 + 2 * eps * fpp(eps) / fp(eps))))
    (HERE / "receipts" / "p4-cones.json").write_text(json.dumps(dict(label="planted", analytic=an, rotating_zero_eps=-0.08444229838,
                                                                      fprime_zero_eps=-0.3160740130, packets=out), indent=1) + "\n")
