"""smoke for phase2d.py (not evidence): books and counts of a few short runs on each device given. ALT_T_END sets the length.
    python alt/smoke_p3.py cpu mps"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phase2d as p  # noqa: E402

for d in ([] if sys.argv[1:2] == ["g6"] else sys.argv[1:]):
    for f, M, xi in (("G4", 0.9, 0.1), ("G6", 1.2, 0.1), ("G2", 1.2, 0.1), ("G4", 1.2, 1.0)):
        for prec in (("f64",) if d == "cpu" else ("f32",)):
            o = p.batch(f, M, xi, [0], p.NBASE[xi], d, prec, "base", None)[0]
            print(d, prec, f, M, xi, {k: o[k] for k in ("circ_unresolved", "norm_drift", "E_drift", "P_drift", "nvort_max", "nvort_end", "broke", "wall_s")},
                  [c[:3] for c in o["counts"][::4]], flush=True)

if sys.argv[1:2] == ["g6"]:
    import numpy as np
    import torch
    torch.set_num_threads(1)
    p.use_box(0.1)
    N = 512
    psi0 = p.start("G6", 1.2, 0.1, 0, N)
    fac = float(sys.argv[2])
    sim = p.GP(N, 0.1, p.step_for(N, 0.1) * fac, 1, "cpu", "f64")
    psi = torch.tensor(psi0[None])
    for k in range(9):
        n_, E, jx, jy = sim.books(psi)
        P = torch.fft.fft2(psi)[0].abs() ** 2
        hi = float(P[200:312].sum() / P.sum())
        print(fac, "t", k, "E", float(E[0]), "rho", float((psi.abs() ** 2).min()), float((psi.abs() ** 2).max()), "hi-k power", hi, flush=True)
        psi = sim.steps(psi, int(round(1.0 / sim.dt)))
