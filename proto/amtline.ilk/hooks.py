"""amtline.ilk's hooks for ilk: the law helpers are the live float64 code of proto/amtflow/cavity/radial.py (class Line), the oracle.

The oracle is the file the sweeps run, not a copy: a change to radial.py changes the hash of every cell here, so evidence recorded
against older physics stops counting and `ilk check` says so. The compressible code that is replacing Line gets its own columns."""
from __future__ import annotations

import importlib.util
import math
import sys
from pathlib import Path

import numpy as np

RADIAL = Path(__file__).resolve().parent.parent / "amtflow" / "cavity" / "radial.py"
CORE1D = Path(__file__).resolve().parent.parent / "amtflow" / "shatter" / "core1d.py"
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
    P, D, T = (w3(x) for x in (phys, drv, tm))
    P, D, T = P.reshape(B, 8), D.reshape(B, 3), T.reshape(B, 2)
    cfl, ro = w3(cfl).reshape(B), w3(ro).reshape(B)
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


# ---------------------------------------------------------------------------------------------------- the compressible code
PRESS, LOAD, TEST = ("K", "S", "Q"), ("P", "shear", "dh", "vort"), ("state", "cav", "rate", "tresca", "never")
BROKEN = ("Y", "T", "Q", "N", "I", "H14", "K")
NC = 24                                                    # fields per record of crun
DEAD1 = {None: 0, "blow-up": 1, "the cavity closed": 2, "spun down": 3, "books": 4, "step limit": 5}


def _core1d():
    """shatter/core1d.py, the oracle of column crun. Its kernels are numba-jitted; where numba is not installed (ilk's own venv) they run as plain
    Python, slowly but with the same arithmetic, which is all the short evidence runs need."""
    name = "amtline_core1d"
    if name not in sys.modules:
        try:
            import numba  # noqa: F401
        except ImportError:
            import types
            fake = types.ModuleType("numba")
            fake.njit = lambda *a, **k: (a[0] if a and callable(a[0]) else (lambda f: f))
            sys.modules["numba"] = fake
        sys.path[:0] = [str(CORE1D.parent)]
        s = importlib.util.spec_from_file_location(name, CORE1D)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    return sys.modules[name]


def c_size(N):
    return 16 + 7 * (N + 1) + 2 * N


def c_pack(s, N, E0n, J0n, dead, nrec):
    v = np.zeros(c_size(N))
    if dead == 1:                                          # a blown-up run's state is not defined: only where it stopped
        v[0], v[1], v[13], v[14] = s.t, s.steps, dead, nrec
        return v
    v[:16] = [s.t, s.steps, s.lost, s.lostq, s.wout, s.tout, s.Pout, s.uw, s.G0, s.E0, s.Es0, E0n, J0n, dead, nrec, 0.0]
    o = 16
    for a in (s.r, s.v, s.last_broken, s.C[0], s.C[1], s.C[2], s.C[3], s.l, s.m):
        v[o:o + len(a)] = a
        o += len(a)
    return v


def _near(s, R):
    rc = np.sqrt((s.r[1:] ** 2 + s.r[:-1] ** 2) / 2)
    k = rc <= R
    X = np.log(s.r[1:] / s.r[:-1]) / (0.5 * np.diff(s.r ** 2))
    return float(0.5 * (s.m * s.l ** 2 * X)[k].sum()), float((s.m * s.l)[k].sum())


_CC = {}


def w3(a):
    """float32 triples (hi, mid, lo) -> the binary64 values they carry exactly, summed as the tiers do"""
    a = np.asarray(a, np.float64).reshape(-1, 3)
    return (a[:, 0] + a[:, 1]) + a[:, 2]


def k_crun(pcv, law, alpha, cl, geo, ro, tmarks, B, N, n0, R, press, load, test, broken, mzero, maxsteps):
    """B fresh runs of core1d.Run through the marks of sweep1d.work: ([B, R + 1, NC] records, [B, S] states), both flattened"""
    key = (np.asarray(pcv).tobytes(), np.asarray(law).tobytes(), np.asarray(alpha).tobytes(), np.asarray(cl).tobytes(), np.asarray(geo).tobytes(), np.asarray(ro).tobytes(), np.asarray(tmarks).tobytes(), B, N, n0, R, press, load, test, broken, mzero, maxsteps)
    if key in _CC:
        return _CC[key]
    core = _core1d()
    PC, Lw, AL, CL, G, RO, TM = (w3(x) for x in (pcv, law, alpha, cl, geo, ro, tmarks))
    PC, Lw, AL, CL, G, RO, TM = PC.reshape(B), Lw.reshape(B, 7), AL.reshape(B), CL.reshape(B), G.reshape(B, 2), RO.reshape(B), TM.reshape(B, R)
    rec = np.zeros((B, R + 1, NC))
    st = np.zeros((B, c_size(N)))
    for b in range(B):
        de, tk, heal, tr, place, mu, cq = Lw[b]
        pc, alpha, cl = PC[b], AL[b], CL[b]
        L = core.Law(press=PRESS[press], pc=pc, load=LOAD[load], test=TEST[test], de=de, tresca_k=tk, broken=BROKEN[broken], heal=heal, tr=tr, place=place, mu=mu, alpha=alpha, cq=cq, cl=cl)
        a0, gf = G[b]
        # crun mirrors core1d's regularized path (artificial viscosity, floors), so its oracle is that path, chosen explicitly since
        # core1d.Run lost its default (49e9519); strict=False replays the old default bit for bit (amtflow/SHATTER-STRICT.md section 1)
        s = core.Run(L, a0, gamma_factor=gf, N=N, n0=n0, rout=RO[b], mu_zero=bool(mzero), strict=False)
        T = 2 * math.pi * a0 / s.uw
        E0n, J0n = _near(s, 5 * a0)
        dead, nrec = None, 0

        def sample():
            nonlocal nrec
            q = s.look()
            e, Jn = _near(s, 5 * a0)
            rec[b, nrec] = [q["t"], q["a"], q["G"], q["u_wall"], q["rho_wall"], q["r_broken"], q["n_broken"], q["voids_inside"], q["J"], q["books"], q["lost"], q["lostq"], q["E_radial"],
                            q["E_swirl"], q["E_internal"], q["E_elastic"], q["E_outer"], q["E_total"], e / E0n if E0n else 0.0, Jn / J0n if J0n else 0.0, 0, 0, 0, 0]
            nrec += 1
            return q
        sample()
        for i in range(1, R):
            tt = TM[b, i]
            try:
                while s.t < tt - 1e-12 * T:
                    s.step(t_end=tt)
                    if s.r[0] < 1e-2 * a0:
                        break
                    if s.steps > maxsteps:
                        dead = "step limit"
                        break
            except (FloatingPointError, ValueError, ZeroDivisionError):
                dead = "blow-up"
                break
            q = sample()
            if dead:
                break
            if s.r[0] < 1e-2 * a0:
                dead = "the cavity closed"
                break
            if not mzero and q["G"] < 0.5:
                dead = "spun down"
                break
            if abs(q["books"]) > 0.01:
                dead = "books"
                break
        rec[b, R, :4] = [s.steps, DEAD1[dead], nrec, s.t]
        st[b] = c_pack(s, N, E0n, J0n, DEAD1[dead], nrec)
    _CC.clear()
    _CC[key] = (rec.reshape(-1), st.reshape(-1))
    return _CC[key]


def k_crun_rec(*a):
    return k_crun(*a)[0]


def k_crun_st(*a):
    return k_crun(*a)[1]


def law_helpers(np_) -> dict:
    return {"spec": sys.modules[__name__]}


def law_sources():
    return [RADIAL, CORE1D]
