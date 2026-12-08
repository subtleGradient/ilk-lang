"""Faster free alpha-centre search on M05 (03af72a). OURS: optimizer and quadrature schedule only.

The energy is Binyamin's M05 E_LOCV4 through proto/m05core.ilk. The frozen v2 search files are imported, not edited.
Gradient: fastsearch_adj.c (reverse mode) for the kernel, finite differences of the cheap prep_su4_cfg for the chain.
"""
import ctypes
import hashlib
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "nuclear/theory/machines"))
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core  # noqa: E402
import m05final_tournament as audit  # noqa: E402

_DP = ctypes.POINTER(ctypes.c_double)
_STATE = {}


def build():
    avx2 = m05core._has_avx2()
    src = HERE / "fastsearch_adj.c"
    common = ROOT / "proto/common.ilk/impl"
    flags = ["-O3", "-fno-math-errno", "-ffp-contract=fast"] + (["-DFS_AVX2", "-march=haswell"] if avx2 else [])
    cc = os.environ.get("CC", "cc")
    key = hashlib.sha256(src.read_bytes() + (ROOT / "proto/m05core.ilk/impl/c99/_proj.h").read_bytes()
                         + " ".join(flags).encode() + platform.machine().encode()).hexdigest()[:16]
    cache = Path(os.environ.get("M05CORE_CACHE") or Path.home() / ".cache/m05core")
    lib = cache / f"libfsadj-{key}.{'dylib' if sys.platform == 'darwin' else 'so'}"
    if not lib.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            out = Path(tmp) / lib.name
            kind = ["-dynamiclib"] if sys.platform == "darwin" else ["-shared", "-fPIC"]
            inc = [f"-I{d}" for d in (ROOT / "proto/m05core.ilk/impl/c99", common / "c99", common / "x86_64_v3")]
            subprocess.run([cc, *flags, *kind, *inc, "-o", out, src, "-lm", "-pthread"], check=True)
            os.replace(out, lib)
    return lib


def setup():
    if _STATE:
        return _STATE
    audit._init()
    m05, eng = audit._W["m05"], audit._W["eng"]
    kernel = m05core.Kernel()
    m05core.install(m05, kernel)
    adj = m05core.Kernel(ctypes.CDLL(str(build())), "fs_grad")
    cfn = adj.fn
    cfn.argtypes = [ctypes.POINTER(m05core.Job), _DP, _DP]
    _STATE.update(m05=m05, eng=eng, ie4=audit._W["ie4"], kernel=kernel, adj=adj, cfn=cfn, grids={})
    return _STATE


def grid(orders):
    st = setup()
    if orders not in st["grids"]:
        st["grids"][orders] = st["m05"].euler_grid_o3(*orders)
    return st["grids"][orders]


def inputs(points):
    """prep_su4_cfg in the symmetric (Loewdin) orbital basis. The energy is invariant under an orthogonal change
    of orbital basis; this basis is a smooth function of the centres, unlike eigh's eigenvector signs."""
    st = setup()
    cfg = st["m05"].prep_su4_cfg(st["eng"], points)
    pts, width, c, fp, fn, dfp, dfn, dtp, dtn, ptan = cfg[:10]
    v = c / np.linalg.norm(c, axis=0)
    mats = [v @ m @ v.T for m in (fp, fn, dfp, dfn, dtp, dtn)]
    return (pts, width, c @ v.T, *mats, ptan, *cfg[10:])


def value_and_gradient(points, orders):
    """-> E_LOCV4, dE/dpoints [na,3] (centre-of-mass free), representatives."""
    st = setup()
    points = np.asarray(points, float)
    na = len(points)
    m = na * na
    base = inputs(points)
    grad = np.zeros(6 * na + 14 * m + 18 * na)
    out2 = np.zeros(3)
    adj = st["adj"]

    def call(job_ref):
        return st["cfn"](job_ref, grad.ctypes.data_as(_DP), out2.ctypes.data_as(_DP))

    adj.fn = call
    adj.run(st["m05"], st["eng"], st["ie4"], base, base, *grid(orders))
    # contract the two sides: one configuration is both bra and ket
    off = np.cumsum([0, 3 * na, 3 * na, m, m, 6 * m, 6 * m, 9 * na, 9 * na])
    part = [grad[a:b] for a, b in zip(off[:-1], off[1:])]
    g_pts, g_c, g_f, g_pt = part[0] + part[1], part[2] + part[3], part[4] + part[5], part[6] + part[7]

    def flat(cfg):
        return (cfg[0].ravel(), cfg[2].ravel(), np.concatenate([x.ravel() for x in cfg[3:9]]), cfg[9].ravel())

    adjoint = np.concatenate((g_pts, g_c, g_f, g_pt))
    h = 1e-5
    result = np.empty((na, 3))
    for i in range(na):
        for k in range(3):
            plus, minus = points.copy(), points.copy()
            plus[i, k] += h
            minus[i, k] -= h
            delta = np.concatenate(flat(inputs(plus))) - np.concatenate(flat(inputs(minus)))
            result[i, k] = adjoint @ delta / (2 * h)
    return float(out2[1]), result, int(out2[2])


def energy(points, orders):
    """The unmodified m05core path (same prep as the v2 search)."""
    st = setup()
    cfg = st["m05"].prep_su4_cfg(st["eng"], points)
    n, _, hl, rr, reps = st["m05"].su4_proj_alphasq(st["eng"], st["ie4"], cfg, cfg, *grid(orders))
    return hl / n
