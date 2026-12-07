"""m05core: law helpers and the golden harness for the M05 projection kernel.

The reference is the upstream Python itself, loaded unmodified from repos/asymmetric-tensor with its sha256
checked (nuclear/theory/machines/m05final_common.py). Nothing here reads a measured value.
"""
import importlib.util
import math
import sys
from functools import lru_cache
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[1]
BINDING = PKG / "m05core.py"
COMMON = ROOT / "nuclear/theory/machines/m05final_common.py"
UPSTREAM = ROOT / "repos/asymmetric-tensor/Nuclear Geometry/trefoil_05_supernucleon_periodic_ladder.py"


@lru_cache(maxsize=1)
def binding():
    spec = importlib.util.spec_from_file_location("m05core_binding", BINDING)
    mod = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dont
    return mod


def law_sources():
    return [UPSTREAM, COMMON]


def unit_sources():
    return [BINDING]


def law_helpers(np):
    def detsv(a):
        return np.concatenate([[abs(np.linalg.det(a))], np.linalg.svd(a, compute_uv=False)])

    return {"detsv": detsv}


_REF = {}


def _reference(label):
    if label not in _REF:
        b = binding()
        m05, eng, ie = b.setup()
        cfg_u, cfg_v, rm, w0 = b.case(label)
        n, hc3, hl, r, nrep = m05.su4_proj_alphasq(eng, ie, cfg_u, cfg_v, rm, w0)
        _REF[label] = ((float(n), float(hc3), float(hl), float(r)), int(nrep))
    return _REF[label]


def golden(lib, symbol, handle, ev, weights) -> dict:
    b = binding()
    m05, eng, ie = b.setup()
    kernel = b.Kernel(lib=lib, symbol=symbol)
    tol = ev["tol"]
    worst, fails, maxrel, cases = -math.inf, [], 0.0, 0
    for label in b.golden_cases():
        cfg_u, cfg_v, rm, w0 = b.case(label)
        want, nrep = _reference(label)
        out, stats = kernel.run(m05, eng, ie, cfg_u, cfg_v, rm, w0)
        cases += 1
        for name, got, ref in zip(("n", "h_c3", "h_locv", "r"), out, want):
            err = abs(got - ref)
            exc = err - (tol["abs"] + tol["rel"] * abs(ref))
            if not math.isfinite(err):
                exc = math.inf
            worst = max(worst, exc)
            maxrel = max(maxrel, err / abs(ref) if ref else err)
            if not (exc <= 0):
                fails.append(f"{label} {name}: got {got!r} want {ref!r} (rel {err / abs(ref):.2e})")
        if stats[2] != nrep:
            fails.append(f"{label}: {stats[2]} representatives, Python has {nrep}")
    print(f"     golden: {cases} projections · max relative difference {maxrel:.2e} vs upstream Python · "
          f"failures {len(fails)}")
    return {"cases": cases, "worst": worst, "fails": fails[:5]}
