#!/usr/bin/env python3
"""Is 22b2b43's unit P_tan continuous where an alpha sits at a stagnation centre?

isobaric_surface_projector at 22b2b43 sets zeta_i = 1 if |grad Sigma_i| > 1e-8, else 0 (03af72a: a continuous
ratio |sum| / sum|.|). Probe: the printed ⁵²Fe winner (I_h 1a+12a at sc = 2.55) with the centre alpha moved by
delta along a fixed generic unit vector, E_LOCV4 on his final (6,6,6) grid, for both pins. The 03af72a module is
read from git (39e97a1, the commit before the subtree pull). m05core kernel for the projection.
Usage: python3 ptan_step.py OUT.json M05_03af72a.py   (from the repo root)
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
NEW = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core  # noqa: E402


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main(out, old_path):
    kern = m05core.Kernel()
    u = np.array([0.3, -0.5, 0.81])
    u /= np.linalg.norm(u)
    res = {}
    for pin, path in (("22b2b43", NEW), ("03af72a", Path(old_path))):
        m05 = load(path, "m05_" + pin)
        eng = m05.SuperNucleonEngine(b_core=1.43)
        ie = m05.build_ie4_ext(eng)
        rm, w0 = m05.euler_grid_o3(6, 6, 6)
        na, arch, sc = m05core.CORES["52Fe"]
        base = np.asarray(m05.candidate_architectures(na)[arch][1](sc), float)
        ic = int(np.argmin(np.linalg.norm(base - base.mean(0), axis=1)))
        rows = []
        for d in (0.0, 1e-12, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6, 1e-4, 1e-2, 1e-1):
            pts = base.copy()
            pts[ic] += d * u
            cfg = m05.prep_su4_cfg(eng, pts)
            _, zeta = m05.isobaric_surface_projector(eng, cfg[0])
            o, _ = kern.run(m05, eng, ie, cfg, cfg, rm, w0)
            rows.append(dict(delta=d, E_LOCV4=o[2] / o[0], E_C3=o[1] / o[0], zeta_centre=float(zeta[ic]),
                             tr_ptan_centre=float(np.trace(cfg[9][ic]))))
            print(pin, json.dumps(rows[-1]), flush=True)
        res[pin] = dict(centre_index=ic, rows=rows)
    Path(out).write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:3])
