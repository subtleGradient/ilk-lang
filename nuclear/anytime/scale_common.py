"""Shared pieces for the M05 scale-sensitivity sweep and the radius ladder (ours, not Binyamin's).

Upstream: Module 05 at 03af72a, imported unmodified through proto/m05core.ilk (sha256 checked there).
Everything here is fidelity/numerics for his model; no measured value is read.
"""
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core  # noqa: E402

# His hand-set three-point scale grids, M05 L1134-1143 (the `specs` tuples). Only the scale
# grid is copied; the same tuples also carry measured E and r, which we deliberately do not copy.
HIS_GRID = {"16O": (1.45, 1.60, 1.75), "20Ne": (1.70, 1.82, 1.95), "24Mg": (1.85, 1.98, 2.15),
            "28Si": (2.00, 2.18, 2.35), "32S": (2.05, 2.18, 2.35), "36Ar": (2.18, 2.32, 2.48),
            "40Ca": (2.32, 2.45, 2.60), "52Fe": (2.55, 2.68, 2.82), "56Ni": (2.68, 2.75, 2.85)}
ORDER = list(HIS_GRID)
# Converged-grid size per core, from the M05 final audit (each core converged to < 0.1 MeV by
# N = 20-28; 52Fe needs N = 40, 56Ni N = 48, 0.05 MeV between 40 and 48).
CONV_N = {c: 32 for c in ORDER} | {"52Fe": 40, "56Ni": 40}


def has_c3(na):
    return na in (5, 6, 7, 9)


def builder(core):
    m05 = m05core.setup()[0]
    na, arch, _ = m05core.CORES[core]
    lbl, fn = m05.candidate_architectures(na)[arch]
    return lbl, fn


def cfg_at(core, sc):
    m05, eng, _ = m05core.setup()
    return m05.prep_su4_cfg(eng, builder(core)[1](sc))


def grids(core):
    """name -> (rm, w0): his qualifier, his final, and our larger Euler grids."""
    m05 = m05core.setup()[0]
    na = m05core.CORES[core][0]
    out = {}
    if has_c3(na):
        out["qual"] = m05.euler_grid_o3(3, 3, 3)
        out["final"] = m05.euler_grid_o3(6, 5, 6)
    else:
        out["qual"] = m05.fast_qualifier_grid_oh()
        out["final"] = m05.euler_grid_o3(6, 6, 6)
    return out


def euler(n):
    return m05core.setup()[0].euler_grid_o3(n, n, n)


def charge_radius(cfg, point_ms):
    """M05 L1210-1212: r_E^2 = r2 + lambda (R2_EP + RE2_N), lambda from the bra's pocket mean."""
    m05 = m05core.setup()[0]
    sig = 0.5 * (cfg[11] + cfg[12])
    lam = (1.0 - m05.ETA_CAV_PKT * (sig / (1.0 + sig))) ** -0.5
    return float(np.sqrt(point_ms + lam * (m05.R2_EP + m05.RE2_N)))


def radius_point_ms(pts, width, c, rm, w0, chunk=4096):
    """Projected one-body point mean-square radius, M05 L920-925 without the Hamiltonian.

    Same algebra as nuclear/anytime/amt_radius.py:radius_only (which reproduces upstream to 2e-15 fm),
    chunked over rotations so N = 48 grids fit in memory. Returns (point_ms, n_active).
    """
    n = len(pts)
    b2 = width ** 2
    left = pts[:, None, :]
    mass_all, pms_all = [], []
    for s in range(0, len(w0), chunk):
        rot = rm[s:s + chunk]
        rotated = pts @ rot.transpose(0, 2, 1)
        right = rotated[:, None, :, :]
        overlap = np.exp(-np.sum((left - right) ** 2, axis=-1) / (4 * b2))
        orbital = c.T @ overlap @ c
        sv = np.linalg.svd(orbital, compute_uv=False)
        mass = w0[s:s + chunk] * sv.prod(axis=1) ** 4
        ok = sv.min(axis=1) > 1e-11
        pms = np.full(len(rot), np.nan)
        if ok.any():
            dens = np.linalg.inv(overlap[ok]).transpose(0, 2, 1) * overlap[ok]
            mid = np.sum(((left + right[ok]) / 2) ** 2, axis=-1)
            pms[ok] = (dens * (mid + 1.5 * b2)).sum(axis=(1, 2)) / n
        mass = np.where(ok, mass, 0.0)
        mass_all.append(mass)
        pms_all.append(pms)
    mass = np.concatenate(mass_all)
    pms = np.concatenate(pms_all)
    active = mass > 1e-6 * mass.max()
    val = np.average(pms[active], weights=mass[active]) - 1.5 * b2 / (4 * n)
    return float(val), int(active.sum())


def random_rotations(k, seed):
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(k):
        q, r = np.linalg.qr(rng.standard_normal((3, 3)))
        q = q * np.sign(np.diag(r))
        if np.linalg.det(q) < 0:
            q[:, 0] = -q[:, 0]
        out.append(q)
    return out
