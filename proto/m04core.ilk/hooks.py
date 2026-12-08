"""m04core: law helpers and the golden harness for the M04 kernels.

The reference is the upstream Python itself, loaded unmodified from repos/asymmetric-tensor with its sha256
checked. Nothing here reads a measured value.
"""
import importlib.util
import math
import sys
from functools import lru_cache
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[1]
BINDING = PKG / "m04core.py"
_PIN_SPEC = importlib.util.spec_from_file_location("upstream_pin", ROOT / "nuclear/theory/machines/upstream_pin.py")
_PIN = importlib.util.module_from_spec(_PIN_SPEC)
_PIN_SPEC.loader.exec_module(_PIN)
UPSTREAM = _PIN.path("trefoil_04_part2_quantum_gcm_z3_to_z7.py")   # 03af72a: the vendored file if it is the pin, else nuclear/upstream-pins/03af72a

# Golden cases: column -> indices into that kernel's calls in main(), in order (m04core.call_list).
CASES = {
    "slater": (0,      # 6p 6n, one rotation (stage 0 checks)
               3,      # 4He
               5,      # 8Be, 32 rotations
               111,    # 2H
               510,    # 6Li, Full-K chunk of 72
               168,    # 7Li
               339,    # 7Be
               2190,   # 9Be, Full-K
               2414,   # 10B, Full-K
               2664,   # 12C
               2772,   # 8Be (4d ring), 576 rotations
               2773,   # 12C (6d ring)
               2774,   # 13C
               2894,   # 14C, C3 rotations
               2897,   # 14C, Full-K rotations
               2972,   # 14N, C3 basis
               2987,   # 14N, 1-matrix basis
               2162,   # a late 6Li pair
               2410),  # a 9Be pair
    "box": (0, 3, 166, 337, 508, 2188, 2412, 2662, 2878, 3001, 3076, 3091),
    "gordon": (0, 3, 109, 154, 166, 337, 508, 509),
    "r2": (0, 1, 92, 149, 320, 491, 2171, 2395, 2645, 2753, 2876, 2951, 2966),
    # q2 indexes m04core.be2_calls: two configuration pairs for each of 12C (one and five nu) and 6Li, on rotation grids of main()'s kind
    "q2": (0, 1, 2, 3, 4, 5),
}


@lru_cache(maxsize=1)
def binding():
    spec = importlib.util.spec_from_file_location("m04core_binding", BINDING)
    mod = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dont
    return mod


def law_sources():
    return [UPSTREAM]


def unit_sources():
    return [BINDING]


def law_helpers(np):
    def sincos64(x):
        x = np.asarray(x, np.float64)
        return np.concatenate([np.sin(x), np.cos(x)])

    def svcheck(a, rank):
        a = np.asarray(a, np.float64)
        b = a[:, 0::2] + 1j * a[:, 1::2]
        b[int(rank):] = 0.0
        return np.concatenate([np.linalg.svd(b, compute_uv=False), np.zeros(3)])

    return {"sincos64": sincos64, "svcheck": svcheck}


_REF = {}


def _flat(res):
    """A kernel's result as a tuple of arrays (q2 returns {nu: (bare, half, full)})."""
    if isinstance(res, dict):
        return tuple(a for nu in sorted(res) for a in res[nu])
    return res if isinstance(res, tuple) else (res,)


def golden(lib, symbol, handle, ev, weights) -> dict:
    import numpy as np
    b = binding()
    m04, calls = b.setup()
    column = symbol.split("__")[0].removeprefix("ilk_")
    cell = getattr(lib, symbol)
    kernels = b.Kernels(m04, cells={column: cell}, tier=symbol)
    tol = ev["tol"]
    worst, fails, maxrel, cases = -math.inf, [], 0.0, 0
    for index in CASES[column]:
        args = calls[column][index]
        key = (column, index)
        if key not in _REF:
            _REF[key] = getattr(m04, b.FUNCTIONS[column])(*args)
        want = _REF[key]
        got = kernels.call(column, args)
        want = _flat(want)
        got = _flat(got)
        cases += 1
        if len(got) != len(want):
            fails.append(f"{column} call {index}: {len(got)} arrays, Python returns {len(want)}")
            continue
        # V_LS vanishes identically in spin-saturated calls (both codes return rounding noise), so an array's scale
        # is floored at 1e-6 of the call's Hamiltonian
        floor = 1e-6 * float(max(np.max(np.abs(want[1])), np.max(np.abs(want[2])))) if column == "slater" else 0.0
        if column == "q2":  # components of Q_2 that vanish by symmetry: floored at the call's largest amplitude
            floor = 1e-6 * float(max(np.max(np.abs(a)) for a in want))
        for n, (g, r) in enumerate(zip(got, want)):
            if g.shape != r.shape:
                fails.append(f"{column} call {index} array {n}: shape {g.shape} != {r.shape}")
                continue
            scale = max(float(np.max(np.abs(r))), floor)
            err = float(np.max(np.abs(g - r)))
            exc = err - (tol["abs"] + tol["rel"] * scale)
            if not math.isfinite(err):
                exc = math.inf
            worst = max(worst, exc)
            maxrel = max(maxrel, err / scale if scale else err)
            if not (exc <= 0):
                fails.append(f"{column} call {index} array {n}: max difference {err:.3e} at scale {scale:.3e}")
    print(f"     golden: {cases} calls · max relative difference {maxrel:.2e} vs upstream Python · "
          f"failures {len(fails)}")
    return {"cases": cases, "worst": worst, "fails": fails[:5]}
