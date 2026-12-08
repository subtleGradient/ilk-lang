#!/usr/bin/env python3
"""Python binding of the m04core C kernels: drop-ins for five functions of M04 (upstream 03af72a and 22b2b43).

    slater_ie_covariant   delta_t_box_unified   delta_t_gordon_perp   r2_ilam_cov   q2_slater_batch

The kernels compute Binyamin's formulas; the arithmetic is ours (impl/c99/_m04vec.h lists the differences).

Two upstream pins are served, chosen per call by the configuration the module's prep_config built: 22b2b43 appends
the proton weight matrices dW_1/2, dW_1 as cfg[13], cfg[14]. With them, q2_slater_batch runs column q2cov (GitHub
#115) and the box term's df_mats is 22b2b43's; without them, column q2 and 03af72a's df_mats.

Drop-in use, from any code that has imported the upstream module as `m04`:

    import m04core
    m04core.install(m04)          # the five functions above are now the C kernels, same arguments and returns

Standalone: with no ilk and no prebuilt library, the binding compiles impl/<tier>/*.c with $CC (default cc) into a
cache directory ($M04CORE_CACHE, default ~/.cache/m04core). It needs NumPy, a C compiler with GNU vector
extensions (gcc or clang), pthreads, and the folder common.ilk beside this one (the vector exp and the thread
pool).

    python3 m04core.py replay [--pin PIN] [REFERENCE.txt]
                                                run the upstream main() of PIN (default 03af72a, or 22b2b43)
                                                with the kernels installed; with a reference printout, diff
                                                against it (times are ignored)
"""
import contextlib
import ctypes
import hashlib
import importlib.util
import io
import os
import platform
import re
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[1]
COMMON = PKG.parent / "common.ilk/impl"      # the vector exp and the thread pool
PINS = {"03af72a": "7d8d41dd90788d25c5709f00ed635a2996aa0190c2a3ebb18595f24c7285582f",
        "22b2b43": "ed539203bbdc705be709006c1ed7de5b66aadbf9d23dcb0d2e2447221c18e45a"}
PIN = "03af72a"                              # the default: existing goldens and results are pinned to it
SHA256 = PINS[PIN]
CFLAGS = ["-O2", "-ffp-contract=off", "-fno-math-errno"]
COLUMNS = ("slater", "box", "gordon", "r2", "q2")     # one per upstream function
CELLS = (*COLUMNS, "q2cov")                           # q2cov: q2_slater_batch as of 22b2b43
FUNCTIONS = {"slater": "slater_ie_covariant", "box": "delta_t_box_unified", "gordon": "delta_t_gordon_perp",
             "r2": "r2_ilam_cov", "q2": "q2_slater_batch"}
MAXN = 8
_DP = ctypes.POINTER(ctypes.c_double)
POINTERS = ("zp_u", "bp_u", "sp_u", "cp_u", "zn_u", "bn_u", "sn_u", "cn_u",
            "zp_v0", "bp_v", "cp_v", "zn_v0", "bn_v", "cn_v", "zp_v", "sp_v", "zn_v", "sn_v")
STAT_NAMES = ("points", "pairs", "centres", "third_points", "threads", "vector_width")



def _pinned(name, pin=PIN):
    """File `name` at `pin` via nuclear/theory/machines/upstream_pin.py (vendored copy if it is the pin, else the
    pinned copy). repos/ moved to 22b2b43 on 2026-12-08."""
    spec = importlib.util.spec_from_file_location("upstream_pin", ROOT / "nuclear/theory/machines/upstream_pin.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.path(name, pin)


def upstream_path(pin=PIN):
    return _pinned("trefoil_04_part2_quantum_gcm_z3_to_z7.py", pin)


def _covariant(cfg):
    """A configuration of 22b2b43's prep_config (it carries dW_1/2 and dW_1 at 13 and 14)."""
    return len(cfg) >= 15


UPSTREAM = upstream_path()

class Job(ctypes.Structure):
    _fields_ = ([(n, ctypes.c_int64) for n in ("np", "nn", "nrot", "nthreads", "flags", "nc")] +
                [(n, ctypes.c_void_p) for n in POINTERS] +
                [("m", ctypes.c_void_p * 8), ("tab", ctypes.c_void_p), ("x", ctypes.c_double * 8),
                 ("out", ctypes.c_void_p), ("stats", ctypes.c_int64 * 8)])


# ------------------------------------------------------------------------------------------------ the library

def _has_avx2():
    if platform.machine() not in ("x86_64", "AMD64"):
        return False
    try:
        return " avx2" in Path("/proc/cpuinfo").read_text()
    except OSError:
        return False


def build_library(tier=None):
    """Compile one tier's kernel columns into a shared library; return (path, tier). A column with no file in the
    tier takes the c99 one."""
    tier = tier or os.environ.get("M04CORE_TIER") or ("x86_64_v3" if _has_avx2() else "c99")
    cc = os.environ.get("CC", "cc")
    if not (COMMON / "c99/_par.h").exists():
        raise RuntimeError(f"m04core needs the folder common.ilk beside {PKG.name}: no {COMMON}")
    own = {c: PKG / "impl" / tier / f"{c}.c" for c in CELLS}
    srcs = [own[c] if own[c].exists() else PKG / "impl/c99" / f"{c}.c" for c in CELLS]
    deps = (srcs + sorted((PKG / "impl" / tier).glob("_*.h")) + sorted((PKG / "impl/c99").glob("_*.h")) +
            [COMMON / "c99" / f for f in ("_par.h", "_vexp.h", "_vexp2.h")] + [COMMON / "x86_64_v3/_vexp4.h"])
    version = subprocess.run([cc, "--version"], capture_output=True, text=True, check=True).stdout
    key = hashlib.sha256(b"".join(f.read_bytes() for f in deps) + version.encode() + platform.machine().encode())
    cache = Path(os.environ.get("M04CORE_CACHE") or Path.home() / ".cache/m04core")
    lib = cache / f"libm04core-{tier}-{key.hexdigest()[:16]}.{'dylib' if sys.platform == 'darwin' else 'so'}"
    if not lib.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            unit = Path(tmp) / "unit.c"
            unit.write_text("".join(f'#include "{s}"\n' for s in srcs))
            out = Path(tmp) / lib.name
            shared = ["-dynamiclib"] if sys.platform == "darwin" else ["-shared", "-fPIC"]
            inc = [f"-I{COMMON / d}" for d in ("c99", "x86_64_v3")]
            subprocess.run([cc, *CFLAGS, *shared, *inc, "-o", out, unit, "-lm", "-pthread"], check=True)
            os.replace(out, lib)
    return lib, tier


def _c128(a, shape):
    x = np.ascontiguousarray(a, dtype=np.complex128)
    if x.shape != shape:
        raise ValueError(f"shape {x.shape} != {shape}")
    return x


class Kernels:
    """The kernel columns of one tier. `cells` maps a column name to a loaded C function (ilk's check passes its
    own build); otherwise the tier is compiled. `m04` is the upstream module (constants and batch_euler_states)."""

    def __init__(self, m04, cells=None, tier=None, nthreads=None):
        self.m04 = m04
        self.original = {c: getattr(m04, FUNCTIONS[c]) for c in COLUMNS}
        if cells is None:
            path, self.tier = build_library(tier)
            lib = ctypes.CDLL(str(path))
            cells = {c: getattr(lib, f"ilk_{c}__{self.tier}", None) or getattr(lib, f"ilk_{c}__c99") for c in CELLS}
        else:
            self.tier = tier
        for fn in cells.values():
            fn.argtypes, fn.restype = [ctypes.POINTER(Job)], ctypes.c_int
        self.cells = cells
        self.nthreads = int(os.environ.get("M04CORE_THREADS", "0")) if nthreads is None else nthreads
        self.stats = None

    # ---- the common part of every call
    def _job(self, cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e):
        zp_u, bp_u, spp_u, zn_u, bn_u, spn_u, cp_u, cn_u = cfg_u[:8]
        zp_v0, bp_v, spp_v0, zn_v0, bn_v, spn_v0, cp_v, cn_v = cfg_v[:8]
        n_p, n_n, e = len(zp_u), len(zn_u), len(al_e)
        zp_v, spp_v, zn_v, spn_v = self.m04.batch_euler_states(zp_v0, spp_v0, zn_v0, spn_v0, al_e, bt_e, gm_e, pr_e)
        keep = {
            "zp_u": _c128(zp_u, (n_p, 3)), "sp_u": _c128(spp_u, (n_p, 2)), "cp_u": _c128(cp_u, (n_p, n_p)),
            "zn_u": _c128(zn_u, (n_n, 3)), "sn_u": _c128(spn_u, (n_n, 2)), "cn_u": _c128(cn_u, (n_n, n_n)),
            "zp_v0": _c128(zp_v0, (n_p, 3)), "cp_v": _c128(cp_v, (n_p, n_p)),
            "zn_v0": _c128(zn_v0, (n_n, 3)), "cn_v": _c128(cn_v, (n_n, n_n)),
            "zp_v": _c128(zp_v, (e, n_p, 3)), "sp_v": _c128(spp_v, (e, n_p, 2)),
            "zn_v": _c128(zn_v, (e, n_n, 3)), "sn_v": _c128(spn_v, (e, n_n, 2)),
        }
        for name, b, n in (("bp_u", bp_u, n_p), ("bn_u", bn_u, n_n), ("bp_v", bp_v, n_p), ("bn_v", bn_v, n_n)):
            keep[name] = np.ascontiguousarray(b, dtype=np.float64)
            if keep[name].shape != (n,):
                raise ValueError(f"{name}: shape {keep[name].shape}")
        job = Job()
        job.np, job.nn, job.nrot, job.nthreads = n_p, n_n, e, self.nthreads
        for name in POINTERS:
            setattr(job, name, keep[name].ctypes.data)
        return job, keep, n_p, n_n, e

    def _run(self, column, job, keep, nout, e, mats=(), tab=None, x=()):
        out = np.empty((nout, e), np.complex128)
        for i, m in enumerate(mats):
            n = job.np if i % 2 == 0 else job.nn
            keep[f"m{i}"] = _c128(m, (n, n))
            job.m[i] = keep[f"m{i}"].ctypes.data
        if tab is not None:
            keep["tab"] = np.ascontiguousarray(tab, dtype=np.float64)
            job.tab = keep["tab"].ctypes.data
        for i, v in enumerate(x):
            job.x[i] = float(v)
        job.out = out.ctypes.data
        rc = self.cells[column](ctypes.byref(job))
        if rc:
            raise RuntimeError(f"m04core {column} failed: {({1: 'bad size', 2: 'out of memory'}).get(rc, rc)}")
        self.stats = dict(zip(STAT_NAMES, job.stats))
        return out

    @staticmethod
    def _fits(cfg_u):
        return 1 <= len(cfg_u[0]) <= MAXN and 1 <= len(cfg_u[3]) <= MAXN

    # ---- the five drop-ins, with the upstream signatures
    def slater_ie_covariant(self, eng, ie, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, need_c3=True):
        if not self._fits(cfg_u):
            return self.original["slater"](eng, ie, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, need_c3)
        m04 = self.m04
        job, keep, _, _, e = self._job(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        job.flags = int(bool(need_c3))
        odd, sog = eng.odd_vec, eng.sog
        w28 = [ie["v0_pp"], odd["V1_pp_od"], ie["dv_pp"], sog["VCoul_erf"],
               ie["v0_nn"], odd["V1_nn_od"], ie["dv_nn"],
               ie["v0_c1"], odd["VC_pn_od"], ie["v0_c0"], odd["V0_pn_od"], eng.vt_r2_raw_ev, eng.vt_r2_raw_od,
               ie["dv_c1"], ie["dv_c0"], ie["dv3_c1"], ie["dv3_c0"], ie["dv4_c1"], ie["dv4_c0"]]
        tab = np.concatenate([eng.al5, eng.betas, *w28, eng.w_ls_pp_raw, eng.w_ls_nn_raw, eng.w_ls_pn_raw,
                              eng.fits["s_pp"], eng.fits["s_nn"], eng.fits["s_pn"]])
        out = self._run("slater", job, keep, 4, e, mats=(f_u[0], f_u[1], f_v[0], f_v[1]), tab=tab,
                        x=(ie["coul_3b"], m04.HBAR_C, m04.M_P, m04.M_N))
        return out[0], out[1], out[2], out[3]

    def delta_t_box_unified(self, eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, sig_a0, nc,
                            include_tan=False):
        n_p, n_n = len(cfg_u[0]), len(cfg_u[3])
        if n_p + n_n <= 4:
            return np.zeros(len(al_e), complex)
        if not self._fits(cfg_u):
            return self.original["box"](eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, sig_a0, nc, include_tan)
        m04 = self.m04
        cp_m = (np.arange(n_p) < nc).astype(float)
        cn_m = (np.arange(n_n) < nc).astype(float)

        cov = _covariant(cfg_u)

        def df_mats(f_tot, c_mask):  # upstream's nested function of the same name, restated for both pins
            s_orb = np.linalg.inv(f_tot) - np.eye(len(f_tot))
            ev, vc = np.linalg.eigh(0.5 * (s_orb + s_orb.conj().T))
            if include_tan and not cov:     # 03af72a: every eigenvalue, scaled by the gated fraction
                s_ext = np.maximum(0.0, ev - sig_a0 * float(np.mean(c_mask)))
                f_ext = (vc / (1.0 + s_ext)[None, :]) @ vc.conj().T
                dr_m, dt_m = f_ext - f_tot, np.eye(len(f_tot)) - f_ext
                return dr_m, dt_m, float(np.real(np.mean(np.diag(dr_m)))), float(np.real(np.mean(np.diag(dt_m))))
            sub = np.zeros_like(ev)
            sub[-nc:] = sig_a0
            s_ext = np.maximum(0.0, ev - sub)
            dr_v = (1.0 / (1.0 + s_ext)) - (1.0 / (1.0 + ev))
            dr_m = (vc * dr_v[None, :]) @ vc.conj().T
            if not include_tan:
                return dr_m, np.zeros_like(f_tot), float(np.mean(dr_v[-nc:])), 0.0
            dt_v = np.zeros_like(ev)        # 22b2b43: the tangential shield on the core eigenvalues only
            dt_v[-nc:] = 1.0 - (1.0 / (1.0 + s_ext[-nc:]))
            return dr_m, (vc * dt_v[None, :]) @ vc.conj().T, float(np.mean(dr_v[-nc:])), float(np.mean(dt_v[-nc:]))

        d = [df_mats(f_u[0], cp_m), df_mats(f_u[1], cn_m), df_mats(f_v[0], cp_m), df_mats(f_v[1], cn_m)]
        job, keep, _, _, e = self._job(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        job.flags, job.nc = int(bool(include_tan)), int(nc)
        out = self._run("box", job, keep, 1, e, mats=[x[0] for x in d] + [x[1] for x in d],
                        x=(m04.M_P, m04.M_N, m04.HBAR_C, eng.b_core ** 2,
                           0.25 * (d[0][2] + d[1][2] + d[2][2] + d[3][2]),
                           0.25 * (d[0][3] + d[1][3] + d[2][3] + d[3][3])))
        return out[0]

    def delta_t_gordon_perp(self, eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, rot_only=False):
        if not self._fits(cfg_u):
            return self.original["gordon"](eng, cfg_u, f_u, cfg_v, f_v, al_e, bt_e, gm_e, pr_e, rot_only)
        f_bar = 0.25 * float(np.real(
            np.mean(np.diag(f_u[0])) + np.mean(np.diag(f_u[1])) +
            np.mean(np.diag(f_v[0])) + np.mean(np.diag(f_v[1]))
        ))
        sc_soldner = f_bar / (1.0 + 1.0 / np.sqrt(f_bar))
        xg, wg = leggauss(6 if rot_only else 10)
        tq, wq = 0.5 * (xg + 1.0), 0.5 * wg
        gams = (eng.al5[:, None] / (tq[None, :] ** 2)).reshape(-1)
        wts = [(2.0 * (eng.al5 * eng.fits[k])[:, None] * wq[None, :] / (tq[None, :] ** 3)).reshape(-1)
               for k in ("s_pp", "s_nn", "s_pn")]
        job, keep, _, _, e = self._job(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        job.flags, job.nc = int(bool(rot_only)), len(gams)
        raw_g = self._run("gordon", job, keep, 1, e, tab=np.concatenate([gams, *wts]), x=(self.m04.HB2_2M0,))[0]
        if rot_only:
            return (1.0 - f_bar) * raw_g
        return sc_soldner * raw_g, f_bar * raw_g

    def r2_ilam_cov(self, eng, cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e):
        if not self._fits(cfg_u):
            return self.original["r2"](eng, cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        job, keep, _, _, e = self._job(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        out = self._run("r2", job, keep, 2, e,
                        tab=np.concatenate([eng.al5, eng.fits["l_pp"], eng.fits["l_nn"], eng.fits["l_pn"]]),
                        x=(self.m04.M_P, self.m04.M_N))
        return out[0], out[1]

    def q2_slater_batch(self, cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e, nu_list):
        if not self._fits(cfg_u) or not 1 <= len(nu_list) <= 5:
            return self.original["q2"](cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e, nu_list)
        m04 = self.m04
        job, keep, n_p, n_n, e = self._job(cfg_u, cfg_v, al_e, bt_e, gm_e, pr_e)
        job.flags = len(nu_list)
        mats = np.concatenate([np.asarray(m04._C2_MATS[nu], complex).reshape(9) for nu in nu_list])
        if _covariant(cfg_u):               # 22b2b43 (#115): column q2cov
            for i, w in enumerate((cfg_u[13], cfg_v[13], cfg_u[14], cfg_v[14])):
                keep[f"dw{i}"] = _c128(w, (n_p, n_p))
                job.m[i] = keep[f"dw{i}"].ctypes.data
            out = self._run("q2cov", job, keep, 3 * len(nu_list), e, tab=mats.view(np.float64),
                            x=(m04.M_P, m04.M_N))
            return {nu: (out[3 * i], out[3 * i + 1], out[3 * i + 2]) for i, nu in enumerate(nu_list)}
        m_p, m_n = m04.M_P, m04.M_N
        m_tot = n_p * m_p + n_n * m_n
        al_n = n_p * (m_n ** 2) / (m_tot ** 2)
        tab = np.concatenate([mats.view(np.float64), np.real(cfg_u[8]), np.real(cfg_v[8])])
        out = self._run("q2", job, keep, 3 * len(nu_list), e, tab=tab,
                        x=(1.0 - 2.0 * m_p / m_tot + n_p * (m_p ** 2) / (m_tot ** 2), al_n,
                           -2.0 * m_p / m_tot + n_p * (m_p ** 2) / (m_tot ** 2), al_n,
                           -2.0 * m_n / m_tot + 2.0 * n_p * m_p * m_n / (m_tot ** 2)))
        return {nu: (out[3 * i], out[3 * i + 1], out[3 * i + 2]) for i, nu in enumerate(nu_list)}

    def call(self, column, args):
        return getattr(self, FUNCTIONS["q2" if column == "q2cov" else column])(*args)


def install(m04, kernels=None):
    """Replace the five functions of the imported upstream module by the C kernels. Returns the originals."""
    kernels = kernels or Kernels(m04)
    for column, name in FUNCTIONS.items():
        setattr(m04, name, getattr(kernels, name))
    return kernels.original


# ------------------------------------------------------------------------------------------------ the cases

def load_upstream(check=True, pin=PIN):
    """A fresh import of the upstream module of `pin`, sha256 checked."""
    path = upstream_path(pin)
    if check and hashlib.sha256(path.read_bytes()).hexdigest() != PINS[pin]:
        raise SystemExit(f"M04 is not the pinned {pin} file")
    spec = importlib.util.spec_from_file_location("m04", path)
    mod = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dont
    return mod


def be2_calls(m04, calls):
    """The q2 calls of main()'s B(E2) steps for the 12C (eval_be2_gcm) and 6Li (eval_be2_full_k) basis: one pair
    of configurations each, with main()'s rotation sets."""
    out = []
    betas = m04.clustered_beta_grid(5)[0]
    az9, az3 = np.linspace(0.0, 2.0 * np.pi, 9, endpoint=False), np.linspace(0.0, 2.0 * np.pi / 3.0, 3, endpoint=False)
    cfg12 = [args[1] for column, args in calls if column == "r2" and len(args[1][0]) == 6 and len(args[1][3]) == 6]
    cfg6 = [args[1] for column, args in calls if column == "r2" and len(args[1][0]) == 3 and len(args[1][3]) == 3]
    for cfgs, al_l, gm_l, nbeta, nus in ((cfg12, az9, az3, 5, [0]), (cfg12, az9, az3, 5, [-2, -1, 0, 1, 2]),
                                         (cfg6, np.linspace(0.0, 2.0 * np.pi, 6, endpoint=False),
                                          np.linspace(0.0, 2.0 * np.pi, 6, endpoint=False), 4, [-2, -1, 0, 1, 2])):
        betas = m04.clustered_beta_grid(nbeta)[0]
        grid = np.array([(a, b, g, p) for a in al_l for g in gm_l for b in betas for p in (1.0, -1.0)]).T
        for u, v in ((0, -1), (len(cfgs) // 2, 1)):
            out.append(("q2", (cfgs[u], cfgs[v], grid[0], grid[1], grid[2], grid[3], nus)))
    return out


def call_list(m04):
    """Every kernel call of the upstream main(), in order, as (column, args): main() with the four kernels stubbed
    (overlap 1, the rest 0 except a short-range well that keeps the 8Be WKB integrals finite) and with the solves
    and B(E2) steps stubbed. Takes under a second."""
    seen = []

    def shape(column, args):
        return len(args[6] if column == "slater" else args[5] if column in ("box", "gordon") else args[3])

    def stub(column):
        def fn(*args, **kw):
            seen.append((column, args))
            e = shape(column, args)
            one, zero = np.ones(e, complex), np.zeros(e, complex)
            if column == "slater":
                well = -10.0 if len(args[2][0]) == 4 and np.ptp(np.real(args[2][0])[:, 2]) < 6.0 else 0.0
                return one, zero + well, zero + well, zero.copy()
            if column == "box":
                return zero
            if column == "gordon":
                return zero if (args[9] if len(args) > 9 else kw.get("rot_only", False)) else (zero, zero.copy())
            return one.copy(), zero
        return fn

    stubbed = [c for c in COLUMNS if c != "q2"]
    names = (*(FUNCTIONS[c] for c in stubbed), "solve_hw_spectrum", "eval_be2_gcm", "eval_be2_full_k")
    saved = {n: getattr(m04, n) for n in names}
    for column in stubbed:
        setattr(m04, FUNCTIONS[column], stub(column))
    m04.solve_hw_spectrum = lambda *a, **k: (-28.0, 1.7, 0.0, 0.3)
    m04.eval_be2_gcm = lambda *a, **k: (0.0,) * 6
    m04.eval_be2_full_k = lambda *a, **k: (0.0,) * 5
    try:
        with np.errstate(all="ignore"), contextlib.redirect_stdout(io.StringIO()):
            m04.main()
    finally:
        for n, f in saved.items():
            setattr(m04, n, f)
    return seen


def be2_odd_calls(m04, calls):
    """q2 calls with unequal proton and neutron numbers (main() makes none): one 3p+4n and one 4p+3n configuration
    pair on be2_calls' 6Li grid."""
    betas = m04.clustered_beta_grid(4)[0]
    az = np.linspace(0.0, 2.0 * np.pi, 6, endpoint=False)
    grid = np.array([(a, b, g, p) for a in az for g in az for b in betas for p in (1.0, -1.0)]).T
    out = []
    for n_p, n_n in ((3, 4), (4, 3)):
        cfgs = [a[1] for column, a in calls if column == "r2" and len(a[1][0]) == n_p and len(a[1][3]) == n_n]
        out.append(("q2", (cfgs[0], cfgs[-1], grid[0], grid[1], grid[2], grid[3], [-2, -1, 0, 1, 2])))
    return out


def box_valence_calls(calls):
    """22b2b43 box calls that main() does not make but where its df_mats differs from 03af72a's: the tangential
    path with more packets than gated ones. Radial-path calls of such systems, with include_tan switched on."""
    out = []
    for column, args in calls:
        if column == "box" and max(len(args[1][0]), len(args[1][3])) > args[10]:
            key = (len(args[1][0]), len(args[1][3]), args[10])
            if key not in [k for k, _ in out]:
                out.append((key, (*args[:11], True)))
    return [("box_valence", args) for _, args in out]


@lru_cache(maxsize=2)
def setup(pin=PIN):
    """(upstream module, {column: [args of its calls in main(), in order]}; q2: the cases of be2_calls, then of
    be2_odd_calls; box_valence: those of box_valence_calls)."""
    m04 = load_upstream(pin=pin)
    calls = {c: [] for c in (*COLUMNS, "box_valence")}
    listed = call_list(m04)
    for column, args in listed + be2_calls(m04, listed) + be2_odd_calls(m04, listed) + box_valence_calls(listed):
        calls[column].append(args)
    return m04, calls


def normalized(text):
    """A printout with its timings removed."""
    text = re.sub(r"\+\s*[0-9.]+s\]", "+_s]", text)
    return re.sub(r"Elapsed: [0-9.]+ s", "Elapsed: _ s", text).splitlines()


def replay(reference=None, pin=PIN):
    """The upstream main() of `pin`, unmodified except that the five kernels are the C ones."""
    import difflib
    import resource
    import time
    m04 = load_upstream(pin=pin)
    kernels = Kernels(m04)
    install(m04, kernels)
    buf = io.StringIO()
    t0, c0 = time.perf_counter(), time.process_time()
    with contextlib.redirect_stdout(buf):
        m04.main()
    wall, cpu = time.perf_counter() - t0, time.process_time() - c0
    print(buf.getvalue())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == "darwin" else 1024)
    print(f"== m04core replay {pin}: tier {kernels.tier}, main() {wall:.1f} s wall, {cpu:.1f} s cpu, "
          f"peak RSS {rss:.0f} MiB, load {os.getloadavg()}")
    if reference:
        diff = list(difflib.unified_diff(normalized(Path(reference).read_text()), normalized(buf.getvalue()),
                                         "reference", "with m04core", lineterm="", n=0))
        print("\n".join(diff) or f"== no differences from {Path(reference).name} apart from times")


if __name__ == "__main__":
    if sys.argv[1:2] == ["replay"]:
        rest, pin = sys.argv[2:], PIN
        if rest[:1] == ["--pin"]:
            pin, rest = rest[1], rest[2:]
        replay(*rest[:1], pin=pin)
    else:
        print(__doc__)
        raise SystemExit(2)
