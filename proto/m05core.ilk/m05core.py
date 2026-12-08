#!/usr/bin/env python3
"""Python binding of the m05core C kernel: a drop-in for M05's su4_proj_alphasq (upstream 03af72a).

The kernel computes Binyamin's formulas; the arithmetic is ours (impl/c99/_vec.h lists the differences).

Drop-in use, from any code that has imported the upstream module as `m05`:

    import m05core
    m05core.install(m05)            # m05.su4_proj_alphasq is now the C kernel, same arguments and returns

Standalone: with no ilk and no prebuilt library, the binding compiles impl/*/proj.c with $CC (default cc) into
a cache directory ($M05CORE_CACHE, default ~/.cache/m05core). Needs a C compiler with GNU vector extensions
(gcc or clang), pthreads and NumPy, and the folder common.ilk
beside this one (the vector exp and the thread pool).

    python3 m05core.py replay       run the upstream main() with the kernel installed and diff its printout
                                    against trefoil_05_Output.txt
"""
import ctypes
import hashlib
import importlib.util
import os
import platform
import subprocess
import sys
import tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[1]
COMMON = PKG.parent / "common.ilk/impl"      # the vector exp and the thread pool
CFLAGS = ["-O2", "-ffp-contract=off", "-fno-math-errno"]
_DP = ctypes.POINTER(ctypes.c_double)

SIDE_FIELDS = ("pts", "c", "fp", "fn", "dfp", "dfn", "dtp", "dtn", "ptan")
BANK_FIELDS = ("al5", "s_pn", "s_pp", "s_nn", "betas", "vcoul", "v0_pp", "v0_nn", "v0_c1", "v0_c0",
               "dv_pp", "dv_nn", "dv_c1", "dv_c0", "v1pp_od", "v1nn_od", "vc_od", "v0_od", "poly_vc", "poly_v0")
SCALARS = ("coul_3b", "w3_mid", "s_pp_4", "s_pn_4", "hbar_c", "hb2_2m0", "m_p", "m_n")
STAT_NAMES = ("rotations", "active", "representatives", "centres", "rows", "centre_lanes", "vector_width",
              "threads")


class Side(ctypes.Structure):
    _fields_ = [(n, _DP) for n in SIDE_FIELDS]


class Job(ctypes.Structure):
    _fields_ = ([("na", ctypes.c_int64), ("nrot", ctypes.c_int64), ("nthreads", ctypes.c_int64),
                 ("u", Side), ("v", Side), ("b_w", ctypes.c_double), ("rm", _DP), ("w0", _DP)] +
                [(n, _DP) for n in BANK_FIELDS] + [(n, ctypes.c_double) for n in SCALARS] +
                [("out", ctypes.c_double * 4), ("stats", ctypes.c_int64 * 8)])


class RJob(ctypes.Structure):
    _fields_ = [("na", ctypes.c_int64), ("nrot", ctypes.c_int64), ("nthreads", ctypes.c_int64),
                ("dedup", ctypes.c_int64), ("u_pts", _DP), ("u_c", _DP), ("v_pts", _DP), ("v_c", _DP),
                ("b_w", ctypes.c_double), ("rm", _DP), ("w0", _DP), ("sig_p", ctypes.c_double),
                ("sig_n", ctypes.c_double), ("out", ctypes.c_double * 3), ("stats", ctypes.c_int64 * 8)]


class PJob(ctypes.Structure):
    _fields_ = [("na", ctypes.c_int64), ("centres", _DP), ("b_w", ctypes.c_double), ("al5", _DP), ("s_pp", _DP),
                ("s_nn", _DP), ("s_pn", _DP), ("pts", _DP), ("c", _DP), ("sig_p", ctypes.c_double),
                ("sig_n", ctypes.c_double)]


RSTAT_NAMES = ("rotations", "active", "representatives", "solved", "svd_fallbacks", "unused", "vector_width",
               "threads")


# ------------------------------------------------------------------------------------------------ the library

def _has_avx2():
    if platform.machine() not in ("x86_64", "AMD64"):
        return False
    try:
        return " avx2" in Path("/proc/cpuinfo").read_text()
    except OSError:
        return False


def build_library(tier=None, column="proj"):
    """Compile one tier of a column (proj, rproj or rprep) into a shared library; return (path, symbol)."""
    tier = tier or os.environ.get("M05CORE_TIER") or ("x86_64_v3" if _has_avx2() else "c99")
    cc = os.environ.get("CC", "cc")
    src = PKG / "impl" / tier / f"{column}.c"
    if not (COMMON / "c99/_par.h").exists():
        raise RuntimeError(f"m05core needs the folder common.ilk beside {PKG.name}: no {COMMON}")
    shared = [COMMON / "c99" / f for f in ("_par.h", "_vexp.h", "_vexp2.h")] + [COMMON / "x86_64_v3/_vexp4.h"]
    own = {"proj": ("_vec.h",), "rproj": ("_rproj.h", "_rvec.h"), "rprep": ("_rprep.h", "_rprepvec.h")}[column]
    own = ("_proj.h", *own)
    deps = [src, *(PKG / "impl/c99" / f for f in own), *shared]
    version = subprocess.run([cc, "--version"], capture_output=True, text=True, check=True).stdout
    key = hashlib.sha256(b"".join(f.read_bytes() for f in deps) + version.encode() + platform.machine().encode())
    cache = Path(os.environ.get("M05CORE_CACHE") or Path.home() / ".cache/m05core")
    lib = cache / f"libm05core-{column}-{tier}-{key.hexdigest()[:16]}.{'dylib' if sys.platform == 'darwin' else 'so'}"
    if not lib.exists():
        cache.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            out = Path(tmp) / lib.name
            kind = ["-dynamiclib"] if sys.platform == "darwin" else ["-shared", "-fPIC"]
            inc = [f"-I{d}" for d in (PKG / "impl/c99", COMMON / "c99", COMMON / "x86_64_v3")]
            subprocess.run([cc, *CFLAGS, *kind, *inc, "-o", out, src, "-lm", "-pthread"],
                           check=True)
            os.replace(out, lib)
    return lib, f"ilk_{column}__{tier}"


class Kernel:
    """One loaded cell. `lib` may be a ctypes library (ilk's build) with `symbol`; otherwise it is compiled."""

    def __init__(self, lib=None, symbol=None, tier=None, nthreads=None):
        if lib is None:
            path, symbol = build_library(tier)
            lib = ctypes.CDLL(str(path))
        self.fn = getattr(lib, symbol or "ilk_proj")
        self.fn.argtypes, self.fn.restype = [ctypes.POINTER(Job)], ctypes.c_int
        self.symbol = symbol
        self.nthreads = int(os.environ.get("M05CORE_THREADS", "0")) if nthreads is None else nthreads

    def run(self, m05, eng, ie, cfg_u, cfg_v, rm_all, w0_all):
        """-> ([n_acc, h_c3_acc, h_locv_acc, r_acc], [eight counters])"""
        keep = []

        def arr(a, shape):
            x = np.ascontiguousarray(a, dtype=np.float64)
            if x.shape != shape:
                raise ValueError(f"shape {x.shape} != {shape}")
            keep.append(x)
            return x.ctypes.data_as(_DP)

        na, nrot = len(cfg_u[0]), len(w0_all)
        job = Job()
        job.na, job.nrot, job.nthreads = na, nrot, self.nthreads

        def side(cfg):
            pts, _, c, fp, fn, dfp, dfn, dtp, dtn, ptan = cfg[:10]
            m = (na, na)
            return Side(arr(pts, (na, 3)), arr(c, m), arr(fp, m), arr(fn, m), arr(dfp, m), arr(dfn, m),
                        arr(dtp, m), arr(dtn, m), arr(ptan, (na, 3, 3)))

        job.u, job.v = side(cfg_u), side(cfg_v)
        job.b_w = float(cfg_u[1])
        job.rm, job.w0 = arr(rm_all, (nrot, 3, 3)), arr(w0_all, (nrot,))
        bank = {
            "al5": eng.al5, "s_pn": eng.fits["s_pn"], "s_pp": eng.fits["s_pp"], "s_nn": eng.fits["s_nn"],
            "betas": eng.betas, "vcoul": eng.sog["VCoul_erf"],
            "v1pp_od": eng.odd_sog["V1_pp_od"], "v1nn_od": eng.odd_sog["V1_nn_od"],
            "vc_od": eng.odd_sog["VC_pn_od"], "v0_od": eng.odd_sog["V0_pn_od"],
            "poly_vc": eng.poly["VC_pn_ev"], "poly_v0": eng.poly["V0_pn_ev"],
            **{n: ie[n] for n in ("v0_pp", "v0_nn", "v0_c1", "v0_c0", "dv_pp", "dv_nn", "dv_c1", "dv_c0")},
        }
        for name in BANK_FIELDS:
            shape = (5,) if name in ("al5", "s_pn", "s_pp", "s_nn") else (5, 28) if name.startswith("poly") else (28,)
            setattr(job, name, arr(bank[name], shape))
        job.coul_3b, job.w3_mid = float(ie["coul_3b"]), float(ie["w3_mid"])
        job.s_pp_4, job.s_pn_4 = float(eng.s_pp_4), float(eng.s_pn_4)
        job.hbar_c, job.hb2_2m0 = float(m05.HBAR_C), float(m05.HB2_2M0)
        job.m_p, job.m_n = float(m05.M_P), float(m05.M_N)
        rc = self.fn(ctypes.byref(job))
        if rc:
            raise RuntimeError(f"m05core kernel failed: {({1: 'bad size', 2: 'out of memory'}).get(rc, rc)}")
        return [job.out[i] for i in range(4)], [job.stats[i] for i in range(8)]


class RadiusKernel:
    """Column rproj: (n_acc, r_acc, sig_m) of su4_proj_alphasq's projection, with no Hamiltonian.

    n_acc and r_acc are the first and fourth accumulators of su4_proj_alphasq. sig_m = 0.5 (cfg_u[11] + cfg_u[12])
    is the bra's pocket mean that main() uses for the charge radius (M05 lines 1210-1212). Of a configuration only
    pts, width, c and (bra) fields 11, 12 are read. dedup=True merges rotations as the author does (slower)."""

    def __init__(self, lib=None, symbol=None, tier=None, nthreads=None):
        if lib is None:
            path, symbol = build_library(tier, "rproj")
            lib = ctypes.CDLL(str(path))
        self.fn = getattr(lib, symbol or "ilk_rproj")
        self.fn.argtypes, self.fn.restype = [ctypes.POINTER(RJob)], ctypes.c_int
        self.symbol = symbol
        self.nthreads = int(os.environ.get("M05CORE_THREADS", "0")) if nthreads is None else nthreads

    def run(self, cfg_u, cfg_v, rm_all, w0_all, dedup=False):
        """-> (n_acc, r_acc, sig_m, [eight counters])"""
        keep = []

        def arr(a, shape):
            x = np.ascontiguousarray(a, dtype=np.float64)
            if x.shape != shape:
                raise ValueError(f"shape {x.shape} != {shape}")
            keep.append(x)
            return x.ctypes.data_as(_DP)

        na, nrot = len(cfg_u[0]), len(w0_all)
        job = RJob()
        job.na, job.nrot, job.nthreads, job.dedup = na, nrot, self.nthreads, int(dedup)
        job.u_pts, job.u_c = arr(cfg_u[0], (na, 3)), arr(cfg_u[2], (na, na))
        job.v_pts, job.v_c = arr(cfg_v[0], (na, 3)), arr(cfg_v[2], (na, na))
        job.b_w = float(cfg_u[1])
        job.rm, job.w0 = arr(rm_all, (nrot, 3, 3)), arr(w0_all, (nrot,))
        job.sig_p, job.sig_n = float(cfg_u[11]), float(cfg_u[12])
        rc = self.fn(ctypes.byref(job))
        if rc:
            raise RuntimeError(f"m05core rproj failed: {({1: 'bad size', 2: 'out of memory'}).get(rc, rc)}")
        return job.out[0], job.out[1], job.out[2], [job.stats[i] for i in range(8)]


class RadiusPrep:
    """Column rprep: what the radius reads of prep_su4_cfg(eng, centres, b_w), without the rest.

    Returns a 13-field tuple laid out like prep_su4_cfg's, for RadiusKernel only: pts, b_w, c, and fields 11 and 12
    (mean pocket eigenvalues); every other field is None. c satisfies c c^T = the Python's, but its columns differ
    in order, sign and basis within degenerate eigenvalues: do not mix it with the Python's other matrices. `eng`
    needs only al5 and fits."""

    def __init__(self, lib=None, symbol=None, tier=None):
        if lib is None:
            path, symbol = build_library(tier, "rprep")
            lib = ctypes.CDLL(str(path))
        self.fn = getattr(lib, symbol or "ilk_rprep")
        self.fn.argtypes, self.fn.restype = [ctypes.POINTER(PJob)], ctypes.c_int
        self.symbol = symbol

    def __call__(self, eng, centres, b_w=1.43):
        x = np.ascontiguousarray(centres, dtype=np.float64)
        na = len(x)
        if x.shape != (na, 3):
            raise ValueError(f"shape {x.shape} != ({na}, 3)")
        bank = [np.ascontiguousarray(a, dtype=np.float64) for a in
                (eng.al5, eng.fits["s_pp"], eng.fits["s_nn"], eng.fits["s_pn"])]
        if any(a.shape != (5,) for a in bank):
            raise ValueError("engine bank: expected five coefficients")
        pts, c = np.empty((na, 3)), np.empty((na, na))
        job = PJob(na, x.ctypes.data_as(_DP), b_w, *(a.ctypes.data_as(_DP) for a in (*bank, pts, c)), 0.0, 0.0)
        rc = self.fn(ctypes.byref(job))
        if rc:
            raise RuntimeError(f"m05core rprep failed: {({1: 'bad size', 2: 'out of memory'}).get(rc, rc)}")
        return (pts, b_w, c, *(None,) * 8, job.sig_p, job.sig_n)


@lru_cache(maxsize=1)
def radius_prep():
    return RadiusPrep()


@lru_cache(maxsize=1)
def radius_kernel():
    return RadiusKernel()


def rproj(cfg_u, cfg_v, rm_all, w0_all):
    """(n_acc, r_acc, sig_m) through the compiled radius-only column."""
    return radius_kernel().run(cfg_u, cfg_v, rm_all, w0_all)[:3]


def install(m05, kernel=None):
    """Replace m05.su4_proj_alphasq by the C kernel (same arguments, same five returns). Returns the original."""
    kernel = kernel or Kernel()
    original = m05.su4_proj_alphasq

    def su4_proj_alphasq(eng, ie, cfg_u, cfg_v, rm_all, w0_all):
        out, stats = kernel.run(m05, eng, ie, cfg_u, cfg_v, rm_all, w0_all)
        return (*out, stats[2])

    m05.su4_proj_alphasq = su4_proj_alphasq
    return original


# ------------------------------------------------------------------------------------------------ the cases

# The nine printed tournament winners (M05 audit, nuclear/theory/results/m05-final-audit.md):
# label -> (N_alpha, index into candidate_architectures, scale in fm)
CORES = {"16O": (4, 0, 1.60), "20Ne": (5, 1, 1.70), "24Mg": (6, 0, 1.98), "28Si": (7, 1, 2.35),
         "32S": (8, 0, 2.05), "36Ar": (9, 0, 2.18), "40Ca": (10, 0, 2.32), "52Fe": (13, 0, 2.55),
         "56Ni": (14, 1, 2.68)}


@lru_cache(maxsize=1)
def setup():
    """The upstream module (sha256 checked), its engine and its four-body coefficients."""
    spec = importlib.util.spec_from_file_location("m05final_common",
                                                  ROOT / "nuclear/theory/machines/m05final_common.py")
    common = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(common)
        m05 = common.load_m05()
    finally:
        sys.dont_write_bytecode = dont
    eng = m05.SuperNucleonEngine(b_core=1.43)
    return m05, eng, m05.build_ie4_ext(eng)


def centres(core, factor=1.0):
    na, arch, sc = CORES[core]
    return setup()[0].candidate_architectures(na)[arch][1](factor * sc)


@lru_cache(maxsize=None)
def config(core, factor=1.0):
    m05, eng, _ = setup()
    return m05.prep_su4_cfg(eng, centres(core, factor))


@lru_cache(maxsize=None)
def grid(n):
    return setup()[0].euler_grid_o3(n, n, n)


def golden_cases():
    labels = [f"{c}@{n}" for n in (6, 16) for c in CORES]
    return labels + ["16O:gcm@6", "28Si:gcm@6"]


def radius_cases():
    """Column rproj's golden set: column proj's, the ladder's small tiers, off-scale configurations, and a far
    pair whose determinants are tiny enough to need the SVD fallback of the screen."""
    return (golden_cases() + [f"{c}*{f}@6" for f in (0.6, 1.4) for c in ("16O", "28Si", "40Ca", "56Ni")] +
            ["28Si@id", "40Ca@id", "20Ne@3", "56Ni@oh", "16O:far@4"])


def prep_cases():
    """Column rprep's golden set: every (core, factor) that is a bra or a ket in radius_cases()."""
    out = []
    for label in radius_cases():
        name = label.split("@")[0]
        if "*" in name:
            core, f = name.split("*")
            pairs = [(core, float(f))]
        elif name.endswith(":gcm"):
            pairs = [(name[:-4], 0.94), (name[:-4], 1.06)]
        elif name.endswith(":far"):
            pairs = [(name[:-4], 0.6), (name[:-4], 6.0)]
        else:
            pairs = [(name, 1.0)]
        out += [p for p in pairs if p not in out]
    return out


def case(label):
    """label = CORE@G, CORE*F@G (winner's scale times F), CORE:gcm@G (bra 0.94 s, ket 1.06 s, as use_gcm) or
    CORE:far@G (bra 0.6 s, ket 6 s). G = N for euler(N,N,N), id for the identity, oh for the O_h(48) qualifier."""
    name, g = label.split("@")
    if g == "id":
        rm, w0 = np.eye(3)[None], np.ones(1)
    elif g == "oh":
        rm, w0 = setup()[0].fast_qualifier_grid_oh()
    else:
        rm, w0 = grid(int(g))
    if "*" in name:
        core, factor = name.split("*")
        cfg = config(core, float(factor))
        return cfg, cfg, rm, w0
    if name.endswith(":gcm"):
        core = name[:-4]
        return config(core, 0.94), config(core, 1.06), rm, w0
    if name.endswith(":far"):
        core = name[:-4]
        return config(core, 0.6), config(core, 6.0), rm, w0
    cfg = config(name)
    return cfg, cfg, rm, w0


def replay():
    """The upstream main(), unmodified except that su4_proj_alphasq is the C kernel."""
    import contextlib
    import difflib
    import io
    import resource
    import time
    m05 = setup()[0]
    kernel = Kernel()
    spent = {"calls": 0, "wall": 0.0, "cpu": 0.0}
    run = kernel.run

    def timed(*args):
        t, c = time.perf_counter(), time.process_time()
        out = run(*args)
        spent["calls"] += 1
        spent["wall"] += time.perf_counter() - t
        spent["cpu"] += time.process_time() - c
        return out

    kernel.run = timed
    install(m05, kernel)
    buf = io.StringIO()
    argv, sys.argv = sys.argv, ["m05"]
    t0, c0 = time.perf_counter(), time.process_time()
    try:
        with contextlib.redirect_stdout(buf):
            m05.main()
    finally:
        sys.argv = argv
    wall, cpu = time.perf_counter() - t0, time.process_time() - c0
    ref = (ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_Output.txt").read_text()

    def wrap(text):  # the author's capture is hard-wrapped at 79 columns
        return [line[i:i + 79].rstrip() for line in text.splitlines() for i in range(0, len(line), 79)
                if line[i:i + 79].strip()]

    diff = list(difflib.unified_diff(wrap(ref), wrap(buf.getvalue()), "trefoil_05_Output.txt", "with m05core",
                                     lineterm="", n=0))
    print(buf.getvalue())
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 ** 2 if sys.platform == "darwin" else 1024)
    print(f"== m05core replay: {kernel.symbol}, main() {wall:.1f} s wall, {cpu:.1f} s cpu; kernel {spent['calls']} calls, "
          f"{spent['wall']:.1f} s wall, {spent['cpu']:.1f} s cpu; peak RSS {rss:.0f} MiB; load {os.getloadavg()}")
    print("\n".join(diff) or "== no differences from trefoil_05_Output.txt")


if __name__ == "__main__":
    if sys.argv[1:] == ["replay"]:
        replay()
    else:
        print(__doc__)
        raise SystemExit(2)
