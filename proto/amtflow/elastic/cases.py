#!/usr/bin/env python3
"""Diagnosis cases: cases.py mill|tsmill|pair [...]. Numerics or equations? JSON receipts in receipts/."""
import json, math, sys, time
from pathlib import Path
import torch
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from ve import *
from strict import IDENTITY
ALPHA = 1 / 137.035999084; HBARC, MN, ME = 197.3269804, 939.56542052, 0.51099895
VS, RE, RT = math.sqrt(ALPHA), ALPHA * HBARC / ME, HBARC / (math.sqrt(3) * MN)
NUV, GAM1, GAM2 = HBARC / (2 * MN), TAU * HBARC / MN, TAU * RT * VS                    # his nu_visc, Gamma at A1 and A2
TAU0 = 0.37758

def save(name, rows, **k):
    import platform, hashlib
    (HERE / "receipts").mkdir(exist_ok=True)
    (HERE / "receipts" / f"{name}-{IDENTITY}.json").write_text(json.dumps(dict(case=name, solver_identity=IDENTITY, scope="diagnostic", host=platform.node(), time=time.strftime("%FT%T%z"), torch=torch.__version__,
        ve_sha256=hashlib.sha256((HERE / "ve.py").read_bytes()).hexdigest()[:16], cases_sha256=hashlib.sha256((HERE / "cases.py").read_bytes()).hexdigest()[:16], **k, rows=rows), indent=1, default=float) + "\n")

def stop(name, rows, row, f, error, **params):
    """Keep the independent fields before the rejected step, even on the diagnostic benches."""
    import numpy as np
    state = HERE.parent / "out" / f"{name}-{f.g.N}-{time.time_ns()}-unresolved.npz"
    state.parent.mkdir(exist_ok=True)
    np.savez(state, uh=f.uh.cpu().numpy(), Sh=f.Sh.cpu().numpy(), t=f.t, step=f.steps)
    row.update(unresolved=dict(error.state, reason=error.what, t=f.t, step=f.steps, N=f.g.N, L=f.g.L,
                               recipe=sys.argv[1:], state=str(state)))
    save(name, rows + [row], **params)
    raise SystemExit(6) from error

def mill():
    """frozen four-roll mill u = a (sin x cos y, -cos x sin y): at the origin C_xx grows as exp((2 a - 1/tr) t) exactly"""
    rows = []
    for Wi in (0.2, 0.4, 1.0, 2.0):
        T_ = {0.2: 8.0, 0.4: 8.0, 1.0: 3.0, 2.0: 2.0}[Wi]
        s = 2 * Wi - 1; ex = 1 + 2 * Wi * ((math.exp(s * T_) - 1) / s)                     # tr = 1, a = Wi
        for k, sc in (("ucm", "tau"), ("ucm", "sqrt"), ("ucm", "log")):
            for N in (32, 64, 128) if Wi < 1 else (64, 128, 256):
                g = Box(2, N); x, y = g.x; u = Wi * torch.stack([torch.sin(x) * torch.cos(y), -torch.cos(x) * torch.sin(y)])
                f = Flow(g, u, Law(k, 1.0, 1.0, sc), frozen=True); r = dict(Wi=Wi, law=k, scheme=sc, N=N, T=T_, exact_Cmax=ex)
                try:
                    f.run(T_); v = f.look(); C = conf(f.law, g, g.ph(f.Sh)); i = 0 if k == "ucm" else 1
                    r.update(v, C0=float(C[i][i][0, 0]), err=float(C[i][i][0, 0]) / ex - 1)
                except Unresolved as e:
                    stop("mill", rows, r, f, e)
                except FloatingPointError as e:
                    r["blowup"] = str(e)
                rows.append(r); print(f"Wi {Wi} {k} {sc:4s} N {N:3d}  C at centre {r.get('C0', math.nan):.5g} (exact {ex:.5g}, err {r.get('err', math.nan):+.1e})  det min {r.get('detC_min', math.nan):+.2e}  area not SPD {r.get('V_not_spd', math.nan):.3f}  det<1 {r.get('V_det_below_1', math.nan):.3f}  tail {r.get('tail_s', math.nan):.1e} {r.get('blowup', '')}", flush=True)
        save("mill", rows)

def tsmill():
    """coupled four-roll mill, as Thomases & Shelley 2007 (here Re = 1 rather than Stokes): forcing that alone drives the mill, polymer/solvent 0.5"""
    rows = []
    for Wi in (0.5, 5.0):
        for k in ("ucm", "jau"):
            for N in (64, 128):
                g = Box(2, N); x, y = g.x; u = torch.stack([torch.sin(x) * torch.cos(y), -torch.cos(x) * torch.sin(y)])
                f = Flow(g, 0 * u, Law(k, 0.5 / Wi, Wi), nu=1.0, force=2 * u); r = dict(Wi=Wi, law=k, N=N); ser = []
                try:
                    f.run(10.0, every=2.0, on=lambda f: ser.append(f.look())); r.update(ser[-1], series=ser)
                except Unresolved as e:
                    stop("tsmill", rows, dict(r, series=ser), f, e)
                except FloatingPointError as e:
                    r["blowup"] = str(e); r["series"] = ser
                rows.append(r); print(f"TS Wi {Wi} {k} N {N:3d}", {a: float(f"{r[a]:.5g}") for a in ("K", "E_el", "trC_max", "smax", "detC_min", "V_det_below_1", "budget", "lost_num", "tail_s") if a in r}, r.get("blowup", ""), flush=True)
                save("tsmill", rows)

def gauss(g, pts, sig):
    """velocity of Gaussian vortices (Gamma, x, y)"""
    w = 0
    for G, a, b in pts:
        dx = (g.x[0] - a + g.L / 2) % g.L - g.L / 2; dy = (g.x[1] - b + g.L / 2) % g.L - g.L / 2
        w = w + G / (math.pi * sig ** 2) * torch.exp(-(dx ** 2 + dy ** 2) / sig ** 2)
    wh = g.sp(w[None])[0] * g.k2i
    return g.ph(torch.stack([1j * g.k[1] * wh, -1j * g.k[0] * wh]))

def pair(amps, kinds, Ns, T_=10.0, L=2.0, filt=True, tag="", beta=0.1):
    """two equal vortices 2 r_t apart (his neutron's strands at the throat), like-signed, his mu_s, t_r, solvent 0.1 nu_visc"""
    rows = []
    for amp in amps:
        G = GAM1 if amp == "A1" else GAM2
        for k, sc in kinds:
            for N in Ns:
                g = Box(2, N, L); u = gauss(g, [(G, L / 2 - RT, L / 2), (G, L / 2 + RT, L / 2)], RT)
                f = Flow(g, u, Law(k, ALPHA, RE, sc), nu=beta * NUV, filt=filt); ser = []; r = dict(amp=amp, law=k, scheme=sc, N=N, filt=filt); t0 = time.time()
                try:
                    f.run(T_ * TAU0, every=T_ * TAU0 / 10, on=lambda f: ser.append(f.look())); r.update(ser[-1], series=ser)
                except Unresolved as e:
                    stop("pair" + tag, rows, dict(r, series=ser), f, e, T_tau0=T_, L=L, solvent_beta=beta)
                except FloatingPointError as e:
                    r["blowup"] = str(e); r["series"] = ser
                r["wall"] = time.time() - t0; rows.append(r)
                for v in (ser[1::4] or ser):
                    print(f"pair {amp} {k} {sc} N {N:3d} t {v['t']/TAU0:5.1f}", {a: float(f"{v[a]:.5g}") for a in ("K", "E_el", "umax", "smax", "trC_max", "detC_min", "V_not_spd", "V_det_below_1", "budget", "lost_num", "tail_w", "tail_s") if a in v}, flush=True)
                print("   ", r.get("blowup", "ok"), f"{r['wall']:.0f} s", flush=True)
                save("pair" + tag, rows, T_tau0=T_, L=L, solvent_beta=beta)

if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "pair":
        kinds = [tuple(k.split("/")) for k in a[2].split(",")]
        pair(a[1].split(","), kinds, [int(n) for n in a[3].split(",")], *([float(a[4])] if len(a) > 4 else []), tag="-" + (a[5] if len(a) > 5 else "x"), filt="nofilt" not in a, beta=next((float(x[5:]) for x in a if x.startswith("beta=")), 0.1))
    else:
        globals()[a[0]]()
