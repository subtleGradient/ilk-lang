#!/usr/bin/env python3
"""Does 22b2b43's unit P_tan move the M05 Stage 2A scale minima behind m05-scale-sensitivity.md?

Same nine winners (22b2b43 prints the same architectures and r_E as 03af72a), same sweep as scale_sweep.py:
sc = f * centre of his grid, f = 0.60, 0.62, ..., 1.40, plus his three points. Grids: his final grid and the
converged euler(32,32,32). Energies from the m05core C kernel on 22b2b43's own prep_su4_cfg (the kernel matches
22b2b43's main() exactly, see replay05). Compared with nuclear/anytime/scale-work/summary.json (03af72a).
Usage: python3 scale22.py OUT.json   (from the repo root)
"""
import importlib.util
import json
import os
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[4]
M05 = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"
sys.path.insert(0, str(ROOT / "proto/m05core.ilk"))
import m05core  # noqa: E402

GRIDS = {"16O": (1.45, 1.60, 1.75), "20Ne": (1.70, 1.82, 1.95), "24Mg": (1.85, 1.98, 2.15),
         "28Si": (2.00, 2.18, 2.35), "32S": (2.05, 2.18, 2.35), "36Ar": (2.18, 2.32, 2.48),
         "40Ca": (2.32, 2.45, 2.60), "52Fe": (2.55, 2.68, 2.82), "56Ni": (2.68, 2.75, 2.85)}


def vertex(xs, ys):
    i = int(np.argmin(ys))
    if i == 0 or i == len(xs) - 1:
        return float(xs[i]), float(ys[i]), False
    a, b, c = np.polyfit(xs[i - 1:i + 2], ys[i - 1:i + 2], 2)
    x = -b / (2 * a)
    return float(x), float(np.polyval([a, b, c], x)), True


def main(out):
    spec = importlib.util.spec_from_file_location("m05", M05)
    m05 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m05)
    eng = m05.SuperNucleonEngine(b_core=1.43)
    ie = m05.build_ie4_ext(eng)
    kern = m05core.Kernel()
    conv = m05.euler_grid_o3(32, 32, 32)
    res = {}
    t0 = time.perf_counter()
    for core, (na, arch, _) in m05core.CORES.items():
        g = GRIDS[core]
        fin = m05.euler_grid_o3(6, 5, 6) if na in (5, 6, 7, 9) else m05.euler_grid_o3(6, 6, 6)
        builder = m05.candidate_architectures(na)[arch][1]
        centre = g[1]
        scs = sorted(set([round(f * centre, 10) for f in np.arange(0.60, 1.4001, 0.02)] + list(g)))
        rows = []
        for sc in scs:
            cfg = m05.prep_su4_cfg(eng, builder(sc))
            row = {"sc": sc}
            for name, (rm, w0) in (("final", fin), ("conv", conv)):
                o, _ = kern.run(m05, eng, ie, cfg, cfg, rm, w0)
                row[name] = dict(E_C3=o[1] / o[0], E_LOCV4=o[2] / o[0], r2=o[3] / o[0])
            rows.append(row)
        sx = np.array([r["sc"] for r in rows])
        summ = {}
        for name in ("final", "conv"):
            ey = np.array([r[name]["E_LOCV4"] for r in rows])
            x, e, interior = vertex(sx, ey)
            summ[name] = dict(sc_min=x, E_min=e, interior=interior,
                              n_local_minima=int(np.sum((ey[1:-1] < ey[:-2]) & (ey[1:-1] < ey[2:]))),
                              E_his=[float(ey[list(sx).index(s)]) for s in g])
        res[core] = dict(arch=arch, his_grid=g, rows=rows, summary=summ)
        print(core, json.dumps(summ), f"{time.perf_counter() - t0:.0f}s", flush=True)
    Path(out).write_text(json.dumps(dict(host=os.uname().nodename, wall_s=time.perf_counter() - t0,
                                         m05_note="22b2b43", cores=res), indent=1))


if __name__ == "__main__":
    main(sys.argv[1])
