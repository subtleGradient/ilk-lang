"""amtline.ilk's hooks for ilk: the law helpers are the live float64 code of proto/amtflow/cavity/radial.py (class Line), the oracle.

The oracle is the file the sweeps run, not a copy: a change to radial.py changes the hash of every cell here, so evidence recorded
against older physics stops counting and `ilk check` says so. The compressible code that is replacing Line gets its own columns."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np

RADIAL = Path(__file__).resolve().parent.parent / "amtflow" / "cavity" / "radial.py"
NF = 16                                                    # fields per record, see spec.ilk
LAWS, HOLDS, KINDS, WALLS, FACES = "KTSQIYN", ("spin", "curv", "fixed"), ("alm", "ucm"), ("free", "driven"), ("mean", "min", "max")
DEAD = {None: 0, "the cavity closed": 1, "blow-up": 2, "makes energy": 3, "step limit": 4}


def _radial():
    name = "amtline_radial"
    if name not in sys.modules:
        s = importlib.util.spec_from_file_location(name, RADIAL)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    return sys.modules[name]


def k_lrun(phys, drv, cfl, tm, ro, B, N, n0, R, law, hold, kind, wall, face, prof, maxsteps):
    """B runs of Line, recorded every `every`: [B, R + 1, NF] (records, then a trailer: steps, dead code, E0, records written)"""
    Ln = _radial().Line
    P, D, T = (np.asarray(x, np.float64) for x in (phys, drv, tm))
    P, D, T = P.reshape(B, 8), D.reshape(B, 3), T.reshape(B, 2)
    cfl, ro = np.asarray(cfl, np.float64).reshape(B), np.asarray(ro, np.float64).reshape(B)
    out = np.zeros((B, R + 1, NF))
    for b in range(B):
        a0, G, Rs, mu, tr, vs, nu, c = P[b]
        swirl = (lambda r, G=G: G * np.ones_like(r)) if not prof else (lambda r, G=G, Rs=Rs: G / (1 + (r / Rs) ** 4))
        s = Ln(a0, swirl, law=LAWS[law], hold=HOLDS[hold], p_out=D[b, 0], p_in=D[b, 1], rout=ro[b], N=N, n0=n0, mu=mu, tr=tr, vs=vs, nu=nu,
               kind=KINDS[kind], wall=WALLS[wall], u_wall=D[b, 2], face=FACES[face], c=c)
        s.dead = None
        rows = []
        t_end, every = T[b]
        n = min(int(round(t_end / every)), R - 1)
        s.run(n * every, every, lambda s: rows.append(s.look()), cfl=cfl[b], max_steps=maxsteps)
        for i, v in enumerate(rows[:R]):
            out[b, i, :15] = [v["t"], v["a"], v["adot"], v["L_wall"], v["u_wall"], v["r_yield"], v["out"], v["J"], v["torque"], v["work"], v["lost"],
                              v["E_swirl"], v["E_elastic"], v.get("E_radial", 0.0), v.get("E_pressure", 0.0)]
        out[b, R, :4] = [s.steps, DEAD[s.dead], s.E0, min(len(rows), R)]
    return out.reshape(-1)


def law_helpers(np_) -> dict:
    return {"spec": sys.modules[__name__]}


def law_sources():
    return [RADIAL]
