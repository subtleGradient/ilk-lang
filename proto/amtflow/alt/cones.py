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
            if w[R].sum() == 0 or w[Lf].sum() == 0:
                raise dr.Unresolved("pulse vanished", t=s * dt)
            rows.append((s * dt, float((w[R] * xr[R]).sum() / w[R].sum()), float((w[Lf] * xr[Lf]).sum() / w[Lf].sum())))
            if s * dt >= 0.5 * T:
                res.append(D.residual(n, pi, u))
            if bool(D.unconv_any.any()) if getattr(D, "unconv_any", None) is not None else False:
                raise dr.Unresolved("momentum solve did not converge", t=s * dt)
        if s < steps:
            n, pi, u = D.step(n, pi, u, dt)
    t, xr_, xl_ = np.array(rows).T
    sel = t >= 0.4 * T
    vr = float(np.polyfit(t[sel], xr_[sel], 1)[0]); vl = float(np.polyfit(t[sel], xl_[sel], 1)[0])
    E_ = eps
    th_v = math.sqrt(1 + 2 * E_ * fpp(E_) / fp(E_)) if branch == "in" else math.sqrt(fp(E_) / (fp(E_) + k0 ** 2))
    return dict(branch=branch, Nx=Nx, h=h, k0h=k0 * h, dt=dt, eps=eps, zeta=zeta, v_right=vr, v_left=-vl, v_theory=th_v,
                residual_max=max(res) if res else None)


def standing(Nx, branch, ms=(8, 12, 16), zeta=0.05, eps=0.1, device="cpu", periods=4):
    """omega(k) of small standing waves on the loaded patch, from the zero crossings of the mode amplitude; omega^2 = v^2 k^2 - m^2 is
    fitted (the out-of-plane branch is tachyonic at long wavelength, m^2 = f' k0^2/(f' + k0^2), so a pulse grows instead of travelling)"""
    import torch
    dtype = torch.float64
    k0 = math.sqrt(eps / zeta)
    L = 2 * math.pi * 4 / k0
    h = L / Nx
    x = np.arange(Nx) * h
    out = []
    for m_ in ms:
        k = 2 * math.pi * m_ / L
        D = dr.Director(Nx, h, zeta, device, dtype, iters=8, periodic=True)
        g = 1e-5 * np.cos(k * x)
        th = k0 * x
        if branch == "in":
            nn = np.stack([np.sin(th + g), np.zeros(Nx), np.cos(th + g)])
        else:
            nn = np.stack([np.sin(th), g, np.cos(th)]); nn /= np.linalg.norm(nn, axis=0)
        n = torch.tensor(np.broadcast_to(nn[:, :, None, None], (3, Nx, 4, 4))[None].copy(), dtype=dtype)
        pi = torch.zeros_like(n); u = torch.zeros_like(n)
        dt = 0.05 * h
        amp, ts = [], []
        steps = int(periods * 2 * math.pi / (k * 0.5) / dt)
        for s_ in range(steps):
            a_ = n[0, :, :, 0, 0].numpy()
            d = ((np.arctan2(a_[0], a_[2]) - th + np.pi) % (2 * np.pi) - np.pi) if branch == "in" else a_[1]
            amp.append(float((d * np.cos(k * x)).sum())); ts.append(s_ * dt)
            n, pi, u = D.step(n, pi, u, dt)
        amp = np.array(amp)
        sc = np.nonzero(np.sign(amp[1:]) != np.sign(amp[:-1]))[0]
        if len(sc) < 3:
            out.append(dict(k=k, omega=None, why="fewer than 3 zero crossings (no oscillation)"))
            continue
        tc = np.array(ts)[sc] + dt * amp[sc] / (amp[sc] - amp[sc + 1])
        out.append(dict(k=k, omega=math.pi / float(np.mean(np.diff(tc)))))
    good = [o for o in out if o["omega"]]
    fit = None
    if len(good) >= 2:
        K2 = np.array([o["k"] ** 2 for o in good]); W2 = np.array([o["omega"] ** 2 for o in good])
        v2, c0 = np.polyfit(K2, W2, 1)
        fit = dict(v=math.sqrt(v2) if v2 > 0 else None, v2=float(v2), m2=float(-c0))
    th_v = math.sqrt(1 + 2 * eps * fpp(eps) / fp(eps)) if branch == "in" else math.sqrt(fp(eps) / (fp(eps) + k0 ** 2))
    th_m2 = 0.0 if branch == "in" else fp(eps) * k0 ** 2 / (fp(eps) + k0 ** 2)
    return dict(branch=branch, Nx=Nx, h=h, modes=out, fit=fit, v_theory=th_v, m2_theory=th_m2)


if __name__ == "__main__":
    import memguard
    memguard.start()
    dev = sys.argv[sys.argv.index("--device") + 1] if "--device" in sys.argv else "cpu"
    out = []
    for branch in ("in",):
        for Nx in (128, 256):
            for dtfac in (0.2, 0.1):
                r = run(Nx, dtfac, branch, device=dev)
                print(r, flush=True)
                out.append(r)
    stand = [standing(Nx, br, device=dev) for br in ("in", "out") for Nx in (128, 256)]
    for r in stand:
        print(r, flush=True)
    an = []
    for eps in (0.01, 0.05, 0.1, 0.2, 0.5):
        an.append(dict(eps=eps, v_in_parallel=math.sqrt(1 + 2 * eps * fpp(eps) / fp(eps))))
    (HERE / "receipts" / "p4-cones.json").write_text(json.dumps(dict(label="planted", analytic=an, rotating_zero_eps=-0.08444229838,
                                                                      fprime_zero_eps=-0.3160740130, packets=out, standing=stand), indent=1) + "\n")
