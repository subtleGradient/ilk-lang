#!/usr/bin/env python3
"""Vortex rings: self-induced speed against the Kelvin-Saffman formula for a Gaussian core,

    U = Gamma/(4 pi R) [ln(8R/a) - 0.558],   a^2 = a0^2 + 4 nu t      (Saffman 1970; the constant is (1 - gamma_E + ln 2)/2 = 0.55797,
                                                                       restated as eq. 1.6 of arXiv 2611.17635)

minus the periodic-image drift 2/3 Gamma pi R^2 / L^3 (OURS: the dipole lattice with its mean flow removed, whose shell sum
vanishes by cubic symmetry). Tested by using two box sizes. The formula is the limit a/R -> 0 with O((a/R)^2) corrections, so
the test is its limit: the bracket's residual, fitted as c0 + c1 (a/R)^2 over four cores, must have |c0| < 0.03 (1 % of the
bracket), and the thinnest ring must match within 2 %. Tolerances OURS, fixed before the first run.

Two sets. `fat` (a/R 0.15-0.3) was the first design and FAILED: residuals -1 to -6 %, not monotone in a/R. Such cores need
t ~ (2 pi a)^2/Gamma ~ 1-4 to settle into the ring's strain, so the window t = 1-3 catches their transient, and the formula's
own corrections are percents. `thin` (a/R 0.06-0.12) is the regime the formula is for; it was designed after seeing `fat`
fail, with the same tolerances. Positions are the first moments of w_theta (circulation centroid).

ERRATUM 2026-12-10: the first receipts of both sets used C = (gamma_E - ln 2 + 1)/2 = 0.442 by a sign slip of ours, against the
0.558 this docstring always stated. `python ring.py rejudge FILE` recomputes the verdict from the stored speeds."""
import platform, sys
from pathlib import Path

import numpy as np
import torch

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import solver as S, prov  # noqa: E402

dev = S.pick_device()
FAT = "fat" in sys.argv
A0, GAM, R0, NU = [0.15, 0.2, 0.25, 0.3] if FAT else [0.06, 0.08, 0.1, 0.12], 1.0, 1.0, 1 / 4000
C = 0.5 * (1 - np.euler_gamma + np.log(2))
f = np.arange(960) * 2 * np.pi / 960
rows = []


def judge(rows, name, **extra):
    thin = min(r["a0"] for r in rows)
    for r in rows:
        th = GAM / (4 * np.pi * r["R"]) * (np.log(8 * r["R"] / r["a"]) - C)
        img = -r["image_drift"]
        r.update(U_formula=th, rel_err=(r["U"] + img) / th - 1, rel_err_without_image_term=r["U"] / th - 1,
                 bracket_residual=(r["U"] + img) * 4 * np.pi * r["R"] / GAM - (np.log(8 * r["R"] / r["a"]) - C))
    fits = {}
    for L in sorted({r["L"] for r in rows}):
        q = [r for r in rows if r["L"] == L]
        c1, c0 = np.polyfit([(r["a"] / r["R"]) ** 2 for r in q], [r["bracket_residual"] for r in q], 1)
        fits[f"{L:.3f}"] = dict(c0=c0, c1=c1)
    ok = all(abs(v["c0"]) < 0.03 for v in fits.values()) and all(abs(r["rel_err"]) < 0.02 for r in rows if r["a0"] == thin)
    by_box = {f"{L:.3f}": bool(abs(fits[f"{L:.3f}"]["c0"]) < 0.03 and all(abs(r["rel_err"]) < 0.02 for r in rows if r["a0"] == thin and r["L"] == L))
              for L in sorted({r["L"] for r in rows})}
    Ls = sorted({r["L"] for r in rows})
    q = (Ls[0] / Ls[1]) ** 5                      # the first image term we leave out falls as (R/L)^5
    inf = (fits[f"{Ls[1]:.3f}"]["c0"] - q * fits[f"{Ls[0]:.3f}"]["c0"]) / (1 - q)
    extra = dict(extra, passed_by_box=by_box, c0_extrapolated_to_infinite_box=inf)
    for r in rows:
        print({k: round(float(v), 5) for k, v in r.items()})
    print(fits, by_box, "c0 at L = inf:", round(float(inf), 4), "PASS" if ok else "FAIL")
    prov.write(name, dict(rows=rows, fits=fits, tolerance=dict(c0=0.03, rel_err_thinnest=0.02), constant=C,
                          tolerance_source="OURS, fixed before the run; see bench/ring.py", passed=bool(ok), **extra), dev)


if "rejudge" in sys.argv:
    import json
    f = Path(sys.argv[-1])
    if f.suffix == ".log":                       # a run whose receipt could not be written: rows from its printout (5 decimals)
        import ast
        old = dict(rows=[ast.literal_eval(x) for x in f.read_text().splitlines() if x.startswith("{'L'")], provenance=f"stdout {f.name}, rounded to 1e-5")
        f = HERE / "receipts" / f"ring-thin-{platform.node().split('.')[0]}.json"
    else:
        old = json.loads(f.read_text())
    judge(old["rows"], f, speeds_from=old["provenance"], note="verdict recomputed with the corrected constant; speeds unchanged")
    sys.exit()


def centroid(flow, z0):
    g = flow.g
    x = torch.arange(g.N, device=dev, dtype=g.dt) * g.dx - g.L / 2
    r = (x[:, None] ** 2 + x[None] ** 2).sqrt().clamp_min(0.5 * g.dx)
    w = g.phys(g.curl(flow.uh))
    q = (x[:, None, None] * w[:, 1] - x[None, :, None] * w[:, 0]) / r[..., None] ** 2     # w_theta / r: dV -> dr dz
    p = q.sum((1, 2)).cpu().numpy().astype(float)
    z = (x + g.L / 2).cpu().numpy()
    c = np.array([z0[b] + (((z - z0[b] + g.L / 2) % g.L - g.L / 2) * p[b]).sum() / p[b].sum() for b in range(len(p))])
    s = q.sum(3)
    return c, ((s * r).sum((1, 2)) / s.sum((1, 2))).cpu().numpy()


for L, N in ((2 * np.pi, 160), (3 * np.pi, 240)) if FAT else ((2 * np.pi, 320), (1.5 * np.pi, 240)):
    g = S.Grid(N, L, dev)
    X = np.stack([R0 * np.cos(f) + L / 2, R0 * np.sin(f) + L / 2, 0 * f + 1.5], 1)
    # two at a time, to stay within 8 GB
    for part in (A0[:2], A0[2:]):
        u = S.blobs(g, *S.pad_batch([S.join(S.tube(X, GAM, a)) for a in part]))
        fl = S.Flow(g, u, NU)
        z, track = np.full(len(part), 1.5), []

        def on(fl):
            global z
            z, r = centroid(fl, z)
            track.append((float(fl.t.max()), z.copy(), r))
        on(fl)
        fl.run(3.0, cfl=0.8, every=0.25, on=on)
        t = np.array([q[0] for q in track]); Z = np.array([q[1] for q in track]); Rr = np.array([q[2] for q in track])
        m = t >= 0.99                                                     # after the core has adjusted to the ring's strain
        for b, a0 in enumerate(part):
            print("  z(t)", np.round(Z[:, b], 4).tolist(), "R(t)", np.round(Rr[:, b], 4).tolist(), flush=True)
            U = np.polyfit(t[m], Z[m, b], 1)[0]
            tm, R = t[m].mean(), Rr[m, b].mean()
            a = np.sqrt(a0 ** 2 + 4 * NU * tm)
            img = 2 / 3 * GAM * np.pi * R ** 2 / L ** 3
            th = GAM / (4 * np.pi * R) * (np.log(8 * R / a) - C)
            rows.append(dict(L=L, N=N, a0=a0, a=a, a_cells=a / g.dx, R=R, U=U, image_drift=-img, U_formula=th, rel_err=(U + img) / th - 1,
                             rel_err_without_image_term=U / th - 1, bracket_residual=(U + img) * 4 * np.pi * R / GAM - (np.log(8 * R / a) - C)))
            print({k: round(float(v), 5) for k, v in rows[-1].items()}, flush=True)
judge(rows, HERE / "receipts" / f"ring-{'fat' if FAT else 'thin'}-{platform.node().split('.')[0]}.json")
