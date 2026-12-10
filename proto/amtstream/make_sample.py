#!/usr/bin/env python3
"""Write the SYNTHETIC sample stream (proto/amtstream/sample/stream/) and the decoded digests the JS tests compare
against (sample/expect.json). Light: a 16^3 grid, 4 field frames, ~1 MB. Every record says synthetic=true.

The flow is made up: a Gaussian tube of swirl around a trefoil that turns with time. U = I + h grad v (so not
symmetric), vorticity, strain-rate, helicity and pressure follow from v by finite differences. It exercises every
record type and encoding; it is not physics.

  python3 proto/amtstream/make_sample.py [OUT_ROOT]
"""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import amtstream as ams  # noqa: E402

N, L = 16, 4.0
RUN_ID = "sample-trefoil-synthetic"


def trefoil(s, phase):
    x, y, z = np.sin(s) + 2 * np.sin(2 * s), np.cos(s) - 2 * np.cos(2 * s), -np.sin(3 * s)
    c, sn = np.cos(phase), np.sin(phase)
    return np.stack([c * x - sn * y, sn * x + c * y, z], -1) * 0.9


def flow(t, g):
    ax = [g["origin"][i] + g["spacing"][i] * np.arange(N) for i in range(3)]
    X = np.stack(np.meshgrid(*ax, indexing="ij"), 0)                      # (3, N, N, N)
    s = np.linspace(0, 2 * np.pi, 97)[:-1]
    P = trefoil(s, 0.4 * t)
    T = np.gradient(P, axis=0)
    v = np.zeros_like(X)
    for p, tg in zip(P, T):
        d = X - p[:, None, None, None]
        w = np.exp(-(d ** 2).sum(0) / 0.5)
        v += np.cross(tg[:, None, None, None], d, axis=0) * w + 0.3 * tg[:, None, None, None] * w
    h = g["spacing"][0]
    G = np.stack([np.stack(np.gradient(v[a], h), 0) for a in range(3)], 0)   # G[a, b] = d v_a / d x_b
    U = np.eye(3)[:, :, None, None, None] + 0.25 * G
    vort = np.stack([G[2, 1] - G[1, 2], G[0, 2] - G[2, 0], G[1, 0] - G[0, 1]], 0)
    S = 0.5 * (G + G.transpose(1, 0, 2, 3, 4))
    return P, v, U, vort, S, (v * vort).sum(0), -0.5 * (v ** 2).sum(0)


def digest(a):
    a = np.ascontiguousarray(a)
    if a.dtype == np.float64:
        a = a.astype(np.float32)
    return {"n": int(a.size), "dtype": a.dtype.str, "sum": float(a.astype(np.float64).sum()),
            "sha256": hashlib.sha256(a.tobytes()).hexdigest()}


def main(out=None):
    root = Path(out) if out else HERE / "sample" / "stream"
    if (root / RUN_ID).exists():
        shutil.rmtree(root / RUN_ID)
    rng = np.random.default_rng(7)
    g = ams.grid([N] * 3, spacing=2 * L / N, origin=-L, periodic=False, units="fm (synthetic)")
    params = {"N": N, "L": L, "kind": "synthetic trefoil", "omega": 0.4, "tube_sigma2": 0.5}
    w = ams.Writer(root, label="sample-trefoil", params=params, synthetic=True, solver="make_sample.py (no solver)",
                   device="cpu", seed=7, run_id=RUN_ID, series="sample", t_units="fm/c (synthetic)",
                   units={"length": "fm", "time": "fm/c", "velocity": "c"},
                   notes="SYNTHETIC sample for format tests; the numbers mean nothing")
    w.event("start", {"what": "synthetic sample", "catalogue_item": None}, t=0.0, step=0)
    ids = np.arange(64)
    tracers = rng.uniform(-2.5, 2.5, (64, 3))
    for step in range(20):
        t = 0.25 * step
        w.scalars({"E": 1.0 + 0.1 * np.sin(t), "enstrophy": 3.0 * np.exp(-0.05 * t), "helicity": 0.2 * np.cos(t),
                   "max_vort": 4 + rng.normal(0, 0.1), "residual": float("nan") if step == 13 else 10.0 ** -step},
                  t=t, step=step, units={"E": "MeV (synthetic)", "enstrophy": "1", "helicity": "1", "max_vort": "c/fm"})
        if step % 5:
            continue
        P, v, U, vort, S, hel, pres = flow(t, g)
        w.field("U", U, t=t, step=step, grid=g, units="1", enc="q16", comp_shape=[3, 3], compress=True,
                components=["xx", "xy", "xz", "yx", "yy", "yz", "zx", "zy", "zz"])
        w.field("velocity", v, t=t, step=step, grid=g, units="c", enc="f16", components=["x", "y", "z"])
        w.field("vorticity", vort, t=t, step=step, grid=g, units="c/fm", enc="f32", compress=True)
        w.field("strain_rate", S, t=t, step=step, grid=g, units="c/fm", enc="q16", comp_shape=[3, 3])
        w.field("helicity_density", hel, t=t, step=step, grid=g, units="c^2/fm", enc="f32", comp_shape=[])
        w.field("pressure", pres, t=t, step=step, grid=g, units="c^2 (synthetic)", enc="q16", comp_shape=[])
        pg = ams.grid([N, N], spacing=2 * L / N, origin=-L, units="fm (synthetic)", axes=("x", "y"))
        k = N // 2
        w.slice("vort_z", vort[2, :, :, k], t=t, step=step, axis="z", index=k, position=g["origin"][2] + k * g["spacing"][2],
                grid=pg, units="c/fm", comp_shape=[])
        w.slice("U_xy", U[:, :, :, :, k], t=t, step=step, axis="z", index=k, position=g["origin"][2] + k * g["spacing"][2],
                grid=pg, units="1", enc="q16", comp_shape=[3, 3])
        curv = np.linalg.norm(np.gradient(np.gradient(P, axis=0), axis=0), axis=1)
        core = np.concatenate([P, P[:1]])
        w.polylines("vortex_core", core, [0, len(core)], t=t, step=step, units="fm",
                    attrs_v=np.stack([np.r_[curv, curv[:1]], np.full(len(core), 4.0 + t)], 1),
                    attr_names=["curvature", "vort_mag"], line_ids=[1], closed=[1])
        w.particles("tracers", ids, tracers, t=t, step=step, units="fm", attrs=np.linalg.norm(tracers, axis=1),
                    attr_names=["r"])
        c = np.cos(0.1); sn = np.sin(0.1)
        tracers = tracers @ np.array([[c, -sn, 0], [sn, c, 0], [0, 0, 1]]).T
        counts, edges = np.histogram(np.linalg.norm(vort, axis=0), bins=24)
        w.hist("vort_mag", counts, edges, t=t, step=step, units="c/fm")
    w.event("reconnection", {"synthetic": True, "lines": [1], "note": "made-up event to exercise the reader"}, t=3.1, step=12)
    w.event("abort", {"reason": "deviated from catalogue item trefoil-p (synthetic example)", "catalogue_item": "trefoil-p"},
            t=4.75, step=19)
    w.close("ok")

    run = ams.open_run(root / RUN_ID)
    expect = {"run": RUN_ID, "records": len(run.records()), "scalars": {}, "parts": {}}
    sc = run.scalars()
    expect["scalars"] = {k: [None if not np.isfinite(x) else float(x) for x in v] for k, v in sc.items()}
    for r in run.records():
        for p in r.meta.get("parts", {}):
            expect["parts"][f"{r.seq}/{p}"] = digest(r.array(p))
    (root.parent / "expect.json").write_text(json.dumps(expect, indent=1) + "\n")
    size = sum(f.stat().st_size for f in (root / RUN_ID).rglob("*") if f.is_file())
    print(f"wrote {root / RUN_ID}: {expect['records']} records, {len(expect['parts'])} chunks, {size} bytes")


if __name__ == "__main__":
    main(*sys.argv[1:])
