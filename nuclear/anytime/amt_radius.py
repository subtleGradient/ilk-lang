"""Charge radius of a fixed M05 Stage 2A diagonal alpha-cluster configuration."""
import argparse
import base64
import os
from functools import lru_cache
from pathlib import Path
import subprocess
import sys
from time import perf_counter
from types import SimpleNamespace
import zlib

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core
sys.path.insert(0, str(ROOT / "nuclear/theory/machines"))
from m05final_common import load_m05

module = lru_cache(maxsize=1)(load_m05)


@lru_cache(maxsize=1)
def packet_bank():
    """Only engine fields read by prep_su4_cfg; M05 lines 120–128 and 285–291."""
    bank = np.frombuffer(zlib.decompress(base64.b85decode(module().STEP12_BANK_B85)),
                         dtype="<f8")
    fits = dict(s_pp=bank[62:67], s_nn=bank[67:72], s_pn=bank[72:77])
    al5 = bank[32:37]
    b2 = 1.43 ** 2
    g5 = (1 + 2 * b2 * al5) ** -1.5
    sigma = g5 @ (0.5 * (fits["s_pp"] + fits["s_nn"]) + 2 * fits["s_pn"])
    return SimpleNamespace(al5=al5, fits=fits, b2=b2, sig_a0=sigma)


def configuration(core, factor):
    if not 0.90 <= factor <= 1.10:
        raise ValueError("use a local scale factor between 0.90 and 1.10")
    m05 = module()
    na, arch, scale = m05core.CORES[core]
    centres = m05.candidate_architectures(na)[arch][1](scale * factor)
    prep = compiled_prep()
    if prep is None:
        return m05.prep_su4_cfg(packet_bank(), centres)
    return prep(packet_bank(), centres)


@lru_cache
def grid(core):
    m05 = module()
    na = m05core.CORES[core][0]
    return m05.euler_grid_o3(6, 5 if na in (5, 6, 7, 9) else 6, 6)


def charge_radius(cfg, point_ms):
    m05 = module()
    sigma = (cfg[11] + cfg[12]) / 2
    dilation = (1 - m05.ETA_CAV_PKT * sigma / (1 + sigma)) ** -0.5
    return float(np.sqrt(point_ms + dilation * (m05.R2_EP + m05.RE2_N)))


def _column(load):
    """A compiled m05core column, or None (AMT_NUMPY=1, no C compiler, or an m05core without it)."""
    if os.environ.get("AMT_NUMPY"):
        return None
    try:
        return load()
    except (AttributeError, ImportError, OSError, RuntimeError, subprocess.SubprocessError):
        return None


@lru_cache(maxsize=1)
def compiled():
    return _column(lambda: m05core.radius_kernel())


@lru_cache(maxsize=1)
def compiled_prep():
    """Column rprep. Its configurations carry only what the radius reads: not usable by reference()."""
    def load():
        import m05prep
        return m05prep.radius_prep()

    return _column(load)


def radius_only(cfg, rotations, weights):
    """M05 one-body contraction; omit the Hamiltonian and symmetry deduplication."""
    kernel = compiled()
    if kernel is None:
        return radius_only_numpy(cfg, rotations, weights)
    norm, moment, _, _ = kernel.run(cfg, cfg, rotations, weights)
    return charge_radius(cfg, moment / norm)


def radius_only_numpy(cfg, rotations, weights):
    """The same sum in NumPy: the fallback, and the comparison."""
    pts, width, c = cfg[:3]
    n = len(pts)
    rotated = pts @ rotations.transpose(0, 2, 1)
    left, right = pts[:, None, :], rotated[:, None, :, :]
    b2 = width ** 2
    overlap = np.exp(-np.sum((left - right) ** 2, axis=-1) / (4 * b2))
    orbital = c.T @ overlap @ c
    singular = np.linalg.svd(orbital, compute_uv=False)
    mass = weights * singular.prod(axis=1) ** 4
    active = (singular.min(axis=1) > 1e-11) & (mass > 1e-6 * mass.max())
    # c @ inv(c.T @ overlap @ c).T @ c.T == inv(overlap).T
    density = np.linalg.inv(overlap[active]).transpose(0, 2, 1) * overlap[active]
    midpoint_sq = np.sum(((left + right[active]) / 2) ** 2, axis=-1)
    point_ms = (density * (midpoint_sq + 1.5 * b2)).sum(axis=(1, 2)) / n
    point_ms -= 1.5 * b2 / (4 * n)
    return charge_radius(cfg, np.average(point_ms, weights=mass[active]))


def preview(cfg):
    return radius_only(cfg, np.eye(3)[None], np.ones(1))


def reference(cfg, quadrature):
    """The full projection kernel; cfg must come from prep_su4_cfg (m05core.config), not configuration()."""
    m05, eng, ie = m05core.setup()
    norm, _, _, moment, _ = m05.su4_proj_alphasq(eng, ie, cfg, cfg, *quadrature)
    return charge_radius(cfg, moment / norm)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("core", choices=m05core.CORES)
    ap.add_argument("--factor", type=float, default=1.03, help="multiply winner's scale")
    ap.add_argument("--teacher", action="store_true", help="also call unmodified upstream")
    args = ap.parse_args()
    t = perf_counter()
    cfg = configuration(args.core, args.factor)
    stages = [("identity preview", lambda: preview(cfg)),
              ("radius-only projection", lambda: radius_only(cfg, *grid(args.core)))]
    if args.teacher:
        stages.append(("M05 reference", lambda: reference(m05core.config(args.core, args.factor),
                                                         grid(args.core))))
    for name, calc in stages:
        print(f"{args.core} x{args.factor:g} {name}: {calc():.9f} fm "
              f"({perf_counter()-t:.6f} s cumulative since query)", flush=True)
