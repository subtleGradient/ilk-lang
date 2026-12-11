#!/usr/bin/env python3
"""Read the stored runs once and write what the film needs into a cache (never touches the streams).

    python prep.py CACHE TAG...       # on tosh, niced; TAG from RUNS below, or `wall`

Per run: w.npy (T, n, n, n) float16, |vorticity| in c/fm on a fine periodic grid; u.npy (T, 3, m, m, m) float16, velocity in c;
s.npy, |his Almansi strain| (M3e only); dye.npy, which knot the fluid came from (2H, 4He: 1 = proton; computed here by
carrying a label with the stored flow); tr.npy tracers, unwrapped; meta.json. Grids are refined by zero padding in Fourier space,
which adds no detail that was not stored."""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import scipy.fft as sf

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "amtstream"))
import amtstream as ams  # noqa: E402

TAU0 = 0.37758
HOME = Path.home()
S, E, Q = HOME / "amtflow-data/streams", HOME / "amtflow-data/m3e/streams", HOME / "amtflow-smoke/streams"
RUNS = {                                      # tag: (run, fine grid, last time kept in tau0, source)
    "p": (S / "p.M0r2000.R1.A1.N256.s1", 256, 9, "vid"),
    "n": (S / "n.M0r2000.R1.A1.N256.s1", 256, 9, "vid"),
    "pe": (E / "p.M3e.R1.A2.N192.s0", 256, 11, "vid"),
    "ne": (E / "n.M3e.R1.A2.N192.s0", 256, 11, "vid"),
    "d2": (S / "d2.M0r2000.R1.A1.N216.s0.box6", 256, 9, "vid"),
    "he4": (S / "he4.M0r2000.R1.A1.N216.s0.box6", 256, 9, "vid"),
    "nxb": (S / "n.M0r2000.R1.A1.N192.s1.X_b", 192, 5, "trk"),
    "ring": (S / "ring1.M0r2000.R1.A1.N192.s1", 192, 21, "trk"),
    "bad": (Q / "n.M3.R1.A1.N144.s0", 160, 3, "trk"),
}


def refine(f, n):
    """band-limited interpolation of a periodic field onto n^3 points"""
    m = f.shape[0]
    F = sf.rfftn(f, workers=1)
    G = np.zeros((n, n, n // 2 + 1), np.complex64)
    h = m // 2
    i = np.r_[0:h, n - h + 1:n]
    j = np.r_[0:h, m - h + 1:m]
    G[np.ix_(i, i, np.arange(h))] = F[np.ix_(j, j, np.arange(h))]
    return sf.irfftn(G, s=(n, n, n), workers=1) * (n / m) ** 3


def curl_abs(u, n, box):
    """|curl u| on n^3 points from u on m^3"""
    m = u.shape[1]
    k = np.fft.fftfreq(m, 1 / m) * 2 * np.pi / box
    k[m // 2] = 0
    kz = k[:m // 2 + 1].copy(); kz[-1] = 0
    K = (k[:, None, None], k[None, :, None], kz[None, None, :])
    U = [sf.rfftn(c) for c in u]
    W = [1j * (K[(a + 1) % 3] * U[(a + 2) % 3] - K[(a + 2) % 3] * U[(a + 1) % 3]) for a in range(3)]
    return np.stack([refine(sf.irfftn(c, s=(m,) * 3), n) for c in W])


def unwrap(X, box):
    d = np.diff(X, axis=0)
    d -= box * np.round(d / box)
    return np.concatenate([X[:1], X[:1] + np.cumsum(d, 0)])


def one(job):
    tag, i, out = job
    path, n, tmax, src = RUNS[tag]
    run = ams.open_run(path)
    box = run.meta["params"]["box_fm"]
    v = [r for r in run.records("field", "vid" if src == "vid" else "u_trk") if r.t / TAU0 <= tmax][i]
    W = np.lib.format.open_memmap(out / "w.npy", mode="r+")
    Uo = np.lib.format.open_memmap(out / "u.npy", mode="r+")
    if src == "vid":
        a = v.array().astype(np.float32)
        Uo[i], W[i] = a[:3], np.maximum(refine(a[3], n), 0)
        if (out / "s.npy").exists():
            e = [r for r in run.records("field", "vid_strain") if abs(r.t - v.t) < 1e-6][0].array().astype(np.float32)
            s = np.sqrt(e[0] ** 2 + e[3] ** 2 + e[5] ** 2 + 2 * (e[1] ** 2 + e[2] ** 2 + e[4] ** 2))
            np.lib.format.open_memmap(out / "s.npy", mode="r+")[i] = np.maximum(refine(s, n), 0)
    else:
        u = v.array().astype(np.float32)
        w = curl_abs(u, n, box)
        for r in run.records("field", "w_core"):                  # full-resolution vorticity around the cores, where stored
            N = r.meta["attrs"]["N"]
            if abs(r.t - v.t) < 1e-6 and N == n:
                c = r.array().astype(np.float32)
                ix = [(np.arange(c.shape[k + 1]) + r.meta["attrs"]["start"][k]) % n for k in range(3)]
                f = 1.0
                for k in range(3):                                # fade into the coarser field over 5 cells at the crop's edge
                    e = np.minimum(np.arange(c.shape[k + 1]), np.arange(c.shape[k + 1])[::-1]) / 5.0
                    f = f * np.clip(e, 0, 1).reshape([-1 if q == k else 1 for q in range(3)])
                for q in range(3):
                    g = np.ix_(*ix)
                    w[q][g] = f * c[q] + (1 - f) * w[q][g]
        Uo[i], W[i] = u, np.sqrt((w ** 2).sum(0))
    return i


def prep(tag, cache):
    path, n, tmax, src = RUNS[tag]
    run = ams.open_run(path)
    assert run.meta["synthetic"] is False and run.end, path
    P = run.meta["params"]
    v = [r for r in run.records("field", "vid" if src == "vid" else "u_trk") if r.t / TAU0 <= tmax]
    keep = [i for i in range(len(v)) if i == 0 or v[i].t - v[i - 1].t > 1e-6]
    assert len(keep) == len(v), "repeated times"
    out = cache / tag
    out.mkdir(parents=True, exist_ok=True)
    m = v[0].meta["grid"]["shape"][0]
    names = ["w"] + (["s"] if src == "vid" and run.records("field", "vid_strain") else [])
    for a in names:
        np.lib.format.open_memmap(out / f"{a}.npy", mode="w+", dtype=np.float16, shape=(len(v), n, n, n))
    np.lib.format.open_memmap(out / "u.npy", mode="w+", dtype=np.float16, shape=(len(v), 3, m, m, m))
    with Pool(4) as pool:
        for i in pool.imap_unordered(one, [(tag, i, out) for i in range(len(v))]):
            pass
    meta = dict(run=run.meta.get("id", Path(path).name), name=Path(path).name, box=P["box_fm"], n=n, m=m, t=[r.t / TAU0 for r in v], level=P["level"],
                amplitude=P["amplitude"], rotation=P.get("rotation"), offset=P.get("offset_fm"), synthetic=run.meta["synthetic"])
    tr = run.records("particles", "tracers")
    if tr:
        X = np.stack([r.arrays()["pos"][np.argsort(r.arrays()["ids"])] for r in tr])
        np.save(out / "tr.npy", unwrap(X, P["box_fm"]).astype(np.float32))
        meta["tr_t"] = [r.t / TAU0 for r in tr]
    c = run.records("polylines", "core")
    np.save(out / "core0.npy", np.stack([np.asarray(L[0] if isinstance(L, tuple) else L, np.float32)[:480, :3] for L in c[0].lines()]))
    cc = []                                                       # centre of the core lines, unwrapped (camera tracking of the ring)
    for r in c:
        L = r.lines()
        if L:
            a = np.asarray(L[0][0] if isinstance(L[0], tuple) else L[0])[:, :3]
            cc.append([r.t / TAU0, *a.mean(0)])
    cc = np.array(cc)
    cc[:, 1:] = unwrap(cc[:, 1:], P["box_fm"])
    np.save(out / "centre.npy", cc)
    (out / "meta.json").write_text(json.dumps(meta, indent=1))
    if tag in ("d2", "he4"):
        dye(tag, out)
    print(tag, len(v), "frames", [round(x, 2) for x in (meta["t"][0], meta["t"][-1])], flush=True)


def dye(tag, out):
    """label 1 = nearer a proton's core line at t = 0, 0 = nearer a neutron's; carried by the stored flow. Only a colour."""
    from scipy.spatial import cKDTree

    import engine
    meta = json.loads((out / "meta.json").read_text())
    kinds = [k["kind"] for k in json.loads((HERE.parent / "data/nuclides.json").read_text())["nuclides"][tag]["knots"]]
    core = np.load(out / "core0.npy")
    m, box, u = meta["m"], meta["box"], np.load(out / "u.npy", mmap_mode="r")
    cen = np.array([k["centre"] for k in json.loads((HERE.parent / "data/nuclides.json").read_text())["nuclides"][tag]["knots"]])
    own = [int(np.argmin(np.linalg.norm(cen - (c.mean(0) - core.mean((0, 1)) + cen.mean(0)), axis=1))) for c in core]
    assert sorted(own) == list(range(len(kinds))), own
    g = np.arange(m) * box / m
    G = np.stack(np.meshgrid(g, g, g, indexing="ij"), -1).reshape(-1, 3)
    d = np.stack([cKDTree(c).query(G, workers=4)[0] for c in core])
    p = np.array([kinds[o] == "p" for o in own])
    a, b = d[p].min(0), d[~p].min(0)
    D = np.clip(0.5 + (b - a) / 0.06, 0, 1).reshape(m, m, m).astype(np.float32)
    o = np.lib.format.open_memmap(out / "dye.npy", mode="w+", dtype=np.float16, shape=(len(meta["t"]), m, m, m))
    o[0] = D
    one_, n = np.ones(3, np.float32), [m] * 3
    for i in range(1, len(o)):                                    # each label is looked up where the fluid was one frame before
        dt = (meta["t"][i] - meta["t"][i - 1]) * TAU0 / (box / m)
        mp = engine.flow_map(u[i - 1].astype(np.float32), u[i].astype(np.float32), 1.0, dt, 4)
        D = engine.flow_blend(D, D, mp, 1.0, 0.0)
        o[i] = D


def wall_one(job):
    """small pictures of one run: the largest |vorticity| along the knot's axis, every stored 0.25 tau0"""
    import engine
    path, size = job
    run = ams.open_run(path)
    P = run.meta["params"]
    if run.meta["synthetic"] or not run.end or P["box_fm"] > 5:        # finished, real, one knot
        return None
    box = P["box_fm"]
    v = [r for r in run.records("field", "u_trk") if r.t / TAU0 <= 4.3]
    ts = np.array([r.t / TAU0 for r in v])
    rot = np.array(P.get("rotation") or np.eye(3))
    ax = rot @ np.ones(3) / np.sqrt(3)
    R, U, F = engine.frame(ax, 22, 18)
    m = 80
    W = []
    Uf = [r.array().astype(np.float32) for r in v]
    W = [np.sqrt((curl_abs(u, m, box) ** 2).sum(0)).astype(np.float32) for u in Uf]
    c = int(round(0.66 * 4 / box * m))                            # only the middle of the box is in the picture
    q = np.s_[(m - c) // 2:(m - c) // 2 + c]
    Uf, w0 = [np.ascontiguousarray(u[:, q, q, q]) for u in Uf], W[0].max()
    W = [np.ascontiguousarray(w[q, q, q]) for w in W]
    pics = []
    for t in np.arange(0, 4.2001, 1 / 15):                        # 64 pictures, flow-blended between stored frames
        i = int(np.clip(np.searchsorted(ts, t, "right") - 1, 0, len(ts) - 2))
        a = float(np.clip((t - ts[i]) / (ts[i + 1] - ts[i]), 0, 1))
        dt = (ts[i + 1] - ts[i]) * TAU0 / (box / m)
        mp = engine.flow_map(Uf[i], Uf[i + 1], a, dt, 3)
        f = engine.flow_blend(W[i], W[i + 1], mp, 1.0, a)
        pics.append(engine.mip(f, R, U, F, 2.45 / (box / m) / size, size))
    kind = P["ic"].split(":")[0].replace("_bar", "").replace("_med", "")
    return Path(path).name, kind, P["level"], (np.stack(pics) / w0).astype(np.float16)


def wall(cache, size=120):
    runs = [p.parent for root in (S, E) for p in sorted(root.glob("*/run.json"))]
    with Pool(6) as pool:
        got = [g for g in pool.imap(wall_one, [(r, size) for r in runs], chunksize=2) if g]
    (cache / "wall").mkdir(exist_ok=True)
    np.save(cache / "wall/pics.npy", np.stack([g[3] for g in got]))
    (cache / "wall/meta.json").write_text(json.dumps([dict(run=g[0], kind=g[1], level=g[2]) for g in got], indent=0))
    print("wall", len(got), "finished runs of", len(runs), flush=True)


if __name__ == "__main__":
    cache = Path(sys.argv[1]).expanduser()
    for tag in sys.argv[2:] or [*RUNS, "wall"]:
        wall(cache) if tag == "wall" else prep(tag, cache)
