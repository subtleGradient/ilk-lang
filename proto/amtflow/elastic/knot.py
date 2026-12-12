#!/usr/bin/env python3
"""3D: a vortex ring or a knot of GOVERNING section 4 (reading R1) in the elastic medium.
  knot.py IC AMP LAW/SCHEME N[,N] T_tau0 TAG [beta=0.1] [throttle] [box=4] [dev=cuda] [every=0.5] [sig=1] [cfl=0.4]
beta: solvent viscosity as a share of nu_visc (0: his Maxwell stress is the only dissipation). throttle: solvent as level M3 had it
(alpha_s beta nu_visc, floor 1e-3 in legacy replay only). Diagnostic only. On a GPU: float32, holds the host's GPU lock only while running, one grid at a time."""
import fcntl, json, math, os, sys, time
from pathlib import Path
import numpy as np, torch
HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent / "amt")]
from ve import *
from cases import ALPHA, NUV, RE, TAU0, save, stop
import nucleon as NU, solver as CS                            # read-only copies of the campaign's initial conditions

def velocity(ic, N, L, dev, dtype):
    g = CS.Grid(N, L, dev, dtype)
    return g.phys(CS.blobs(g, *(q[None] for q in ic["w"])))[0]

def axis_line(g, f, X):
    """nearest-cell samples of a scalar at points X (fm)"""
    i = torch.as_tensor(np.round(X / g.dx).astype(int) % g.N, device=g.dev)
    return f[i[:, 0], i[:, 1], i[:, 2]]

def main(a):
    ic_name, amp, kind, Ns, T_, tag = a[0], a[1], a[2].split("/"), [int(n) for n in a[3].split(",")], float(a[4]), a[5]
    o = dict(x.split("=") for x in a[6:] if "=" in x); beta, L, dev = float(o.get("beta", 0.1)), float(o.get("box", 4)), o.get("dev", "cpu")
    every, cfl = float(o.get("every", 0.5)), float(o.get("cfl", 0.4)); dtype = torch.float32 if dev != "cpu" else torch.float64
    rows = []
    for N in Ns:
        lock = None
        if dev != "cpu" and os.environ.get("AMTFLOW_GPULOCK") != "held":
            lock = open(os.path.expanduser("~/ilk-lanes/amtflow-env/gpu.lock"), "a"); tw = time.time(); fcntl.flock(lock, fcntl.LOCK_EX); print(f"GPU lock after {time.time() - tw:.0f} s", flush=True)
        t0 = time.time(); ic = NU.build(ic_name, amp=amp, box=L, sigma_ratio=float(o.get("sig", 1)))
        g = Box(3, N, L, dev, dtype); u = velocity(ic, N, L, dev, dtype)
        w0 = float(sum((g.ph(1j * g.k[j] * g.sp(u[i]) - 1j * g.k[i] * g.sp(u[j]))) ** 2 for i, j in ((0, 1), (0, 2), (1, 2))).max().sqrt())
        th = (beta * NUV, 1e-3, ALPHA, 0.05 * w0) if "throttle" in a else None
        f = Flow(g, u, Law(kind[0], ALPHA, RE, kind[1]), nu=0.0 if th else beta * NUV, filt="nofilt" not in a, throttle=th); del u
        ser = []; r = dict(partial=True, series=ser, ic=ic_name, amp=amp, law=kind[0], scheme=kind[1], N=N, cells_per_sigma=ic["sigma"] / g.dx, beta=beta, throttle=bool(th), cfl=cfl, dtype=str(dtype))
        def on(f):
            v = f.look(); G2 = [f.g.ph(1j * g.k[j] * f.uh[i] - 1j * g.k[i] * f.uh[j]) for i, j in ((0, 1), (0, 2), (1, 2))]
            v["wmax"] = float(sum(q ** 2 for q in G2).max().sqrt()); ser.append(v)
            if "snap" in a:                                                          # truncated velocity spectrum, for track.py
                q = torch.cat([torch.arange(g.K + 1), torch.arange(N - g.K, N)]).to(dev)
                np.savez(HERE.parent / "out" / f"snap-{tag}-{N}-{v['t'] / TAU0:05.2f}.npz", uh=f.uh[:, q][:, :, q][..., : g.K + 1].cpu().numpy().astype(np.complex64), N=N, L=L, t=v["t"],
                         sig=ic["sigma"], Gam=ic["Gamma"], w0=w0, trC=v.get("trC_max", np.nan))
            save(f"knot-{tag}", rows + [r], T_tau0=T_, L=L)                     # a job may be stopped by its time limit
            print(f"{ic_name} {amp} {a[2]} N {N} t {v['t']/TAU0:5.2f}", {q: float(f"{v[q]:.4g}") for q in ("K", "E_el", "wmax", "umax", "smax", "trC_max", "detC_min", "V_not_spd", "V_det_below_1", "budget", "lost_num", "tail_w", "tail_s") if q in v}, f"{time.time() - t0:.0f} s", flush=True)
        try:
            on(f); f.run(T_ * TAU0, every=every * TAU0, on=on, cfl=cfl); r.update(ser[-1])
        except Unresolved as e:
            stop(f"knot-{tag}", rows, r, f, e, T_tau0=T_, L=L)
        except FloatingPointError as e:
            r["blowup"] = str(e); print(e, flush=True)
        r.update(partial=False, wall=time.time() - t0); rows.append(r)
        z = g.ph(f.uh) if "blowup" not in r else None
        if z is not None:
            np.savez_compressed(HERE.parent / "out" / f"{tag}-{N}.npz", uh=f.uh.cpu().numpy().astype(np.complex64), Sh=f.Sh.cpu().numpy().astype(np.complex64), t=f.t, L=L)
        del f, z
        if dev != "cpu":
            torch.cuda.empty_cache()
        if lock:
            lock.close()
        save(f"knot-{tag}", rows, T_tau0=T_, L=L)

if __name__ == "__main__":
    main(sys.argv[1:])
