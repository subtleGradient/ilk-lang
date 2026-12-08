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
PREP = PKG / "m05prep.py"
COMMON = ROOT / "nuclear/theory/machines/m05final_common.py"
_PIN_SPEC = importlib.util.spec_from_file_location("upstream_pin", ROOT / "nuclear/theory/machines/upstream_pin.py")
_PIN = importlib.util.module_from_spec(_PIN_SPEC)
_PIN_SPEC.loader.exec_module(_PIN)
UPSTREAM = _PIN.path("trefoil_05_supernucleon_periodic_ladder.py")   # 03af72a: the vendored file if it is the pin, else nuclear/upstream-pins/03af72a


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dont
    return mod


@lru_cache(maxsize=1)
def binding():
    return _load(BINDING, "m05core_binding")


@lru_cache(maxsize=1)
def prep_binding():
    return _load(PREP, "m05prep_binding")


def law_sources():
    return [UPSTREAM, COMMON]


def unit_sources():
    return [BINDING, PREP]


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


MERGE_BOUND = 5e-8  # how far upstream's merged accumulators may sit from the sum over all rotations (spec.ilk)


def _all_rotations(cfg_u, cfg_v, rm, w0):
    """(n_acc, r_acc) by upstream's screen and formulas, summed over every active rotation with no merging."""
    import numpy as np
    pu, bw, cu = cfg_u[:3]
    cv = cfg_v[2]
    na, b2 = len(pu), bw ** 2
    pv = np.einsum("ic,emc->eim", cfg_v[0], rm)
    raw = np.exp(-np.sum((pu[None, :, None, :] - pv[:, None, :, :]) ** 2, axis=-1) / (4.0 * b2))
    u, s, vh = np.linalg.svd(np.einsum("ia,eik,kc->eac", cu, raw, cv, optimize=True))
    det4 = np.prod(s, axis=-1) ** 4
    wdet = w0 * det4
    n_acc = r_acc = 0.0
    for e in np.where((s.min(axis=-1) > 1e-11) & (wdet > 1e-6 * wdet.max()))[0]:
        gp = cu @ ((u[e] / s[e]) @ vh[e]) @ cv.T
        mid = 0.5 * (pu[:, None, :] + pv[e][None, :, :])
        r2 = np.sum(gp * raw[e] * (np.sum(mid ** 2, -1) + 1.5 * b2)) / na - 1.5 * b2 / (4 * na)
        n_acc += wdet[e]
        r_acc += wdet[e] * r2
    return float(n_acc), float(r_acc)


def golden_rproj(lib, symbol, ev) -> dict:
    """Column rproj. dedup=1 against the upstream Python (n_acc, r_acc, representative count); dedup=0 against the
    same formulas summed over every rotation, and within MERGE_BOUND of upstream. sig_m is main()'s expression.
    Neither may depend on the thread count (bitwise)."""
    b = binding()
    b.setup()
    one, many = (b.RadiusKernel(lib=lib, symbol=symbol, nthreads=t) for t in (1, 3))
    tol = ev["tol"]
    worst, fails, cases = -math.inf, [], 0
    seen = {"all vs all-rotation sum": 0.0, "dedup vs upstream": 0.0, "all vs upstream": 0.0,
            "all vs upstream, r/n": 0.0}
    for label in b.radius_cases():
        cfg_u, cfg_v, rm, w0 = b.case(label)
        (n, _, _, r), nrep = _reference(label)
        sig = 0.5 * (cfg_u[11] + cfg_u[12])
        refs = {0: _all_rotations(cfg_u, cfg_v, rm, w0), 1: (n, r)}
        cases += 1
        for dedup in (0, 1):
            *got, stats = many.run(cfg_u, cfg_v, rm, w0, dedup=dedup)
            key = "dedup vs upstream" if dedup else "all vs all-rotation sum"
            for name, g, ref in zip(("n", "r", "sig_m"), got, (*refs[dedup], sig)):
                err = abs(g - ref)
                exc = err - (tol["abs"] + tol["rel"] * abs(ref))
                if not math.isfinite(err):
                    exc = math.inf
                worst = max(worst, exc)
                seen[key] = max(seen[key], err / abs(ref) if ref else err)
                if not (exc <= 0):
                    fails.append(f"{label} dedup={dedup} {name}: got {g!r} want {ref!r} (rel {err / abs(ref):.2e})")
            if not dedup:
                off = max(abs(got[0] / n - 1), abs(got[1] / r - 1))
                seen["all vs upstream"] = max(seen["all vs upstream"], off)
                seen["all vs upstream, r/n"] = max(seen["all vs upstream, r/n"], abs((got[1] / got[0]) / (r / n) - 1))
                if not (off <= MERGE_BOUND):
                    fails.append(f"{label}: all rotations differ from upstream by {off:.2e}")
            elif stats[2] != nrep:
                fails.append(f"{label}: {stats[2]} representatives, Python has {nrep}")
            if one.run(cfg_u, cfg_v, rm, w0, dedup=dedup)[:3] != tuple(got):
                fails.append(f"{label} dedup={dedup}: 1 and 3 threads differ")
    print(f"     golden: {cases} radius projections · max relative difference: " +
          " · ".join(f"{k} {v:.2e}" for k, v in seen.items()) + f" · failures {len(fails)}")
    return {"cases": cases, "worst": worst, "fails": fails[:5]}


DET8_BOUND = 5e-13  # n_acc, r_acc from the two preparations (spec.ilk, column rprep)


def _prep_cases(b):
    """Column rprep's golden set: every (core, factor) that is a bra or a ket in column rproj's."""
    out = []
    for label in b.radius_cases():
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


def golden_rprep(lib, symbol, ev) -> dict:
    """Column rprep against the upstream prep_su4_cfg: centred points, c c^T (normwise), |det c|, the two mean pocket
    eigenvalues, and column rproj's accumulators on euler(6,6,6) from each of the two preparations."""
    import numpy as np
    b = binding()
    m05, eng, _ = b.setup()
    prep, radius = prep_binding().RadiusPrep(lib=lib, symbol=symbol), b.RadiusKernel(nthreads=1)
    rm, w0 = b.grid(6)
    tol = ev["tol"]
    worst, fails, cases, seen = -math.inf, [], 0, {}
    for core, factor in _prep_cases(b):
        na, arch, sc = b.CORES[core]
        centres = m05.candidate_architectures(na)[arch][1](factor * sc)
        want, got = b.config(core, factor), prep(eng, centres)
        p, q = want[2] @ want[2].T, got[2] @ got[2].T
        a, c = radius.run(want, want, rm, w0), radius.run(got, got, rm, w0)
        scale = float(np.abs(want[0]).max())
        diffs = {"pts": float(np.abs(got[0] - want[0]).max()) / scale,
                 "c c^T": float(np.abs(q - p).max() / np.abs(p).max()),
                 "|det c|": abs(abs(np.linalg.det(got[2])) / abs(np.linalg.det(want[2])) - 1),
                 "mean_p": abs(got[11] / want[11] - 1), "mean_n": abs(got[12] / want[12] - 1),
                 "r_acc/n_acc": abs((c[1] / c[0]) / (a[1] / a[0]) - 1)}
        # the raw accumulators go as det(c)^8 on a diagonal pair, so they amplify both sides' rounding of det c
        for name, i in (("n_acc", 0), ("r_acc", 1)):
            err = abs(c[i] / a[i] - 1)
            seen[name] = max(seen.get(name, 0.0), err)
            if not (err <= DET8_BOUND):
                fails.append(f"{core} x{factor} {name}: relative difference {err:.2e}")
        cases += 1
        for name, err in diffs.items():
            exc = err - (tol["abs"] + tol["rel"])
            if not math.isfinite(err):
                exc = math.inf
            worst = max(worst, exc)
            seen[name] = max(seen.get(name, 0.0), err)
            if not (exc <= 0):
                fails.append(f"{core} x{factor} {name}: relative difference {err:.2e}")
    print(f"     golden: {cases} preparations · max relative difference vs prep_su4_cfg: " +
          " · ".join(f"{k} {v:.1e}" for k, v in seen.items()) + f" · failures {len(fails)}")
    return {"cases": cases, "worst": worst, "fails": fails[:5]}


def golden(lib, symbol, handle, ev, weights) -> dict:
    if symbol.startswith("ilk_rprep"):
        return golden_rprep(lib, symbol, ev)
    if symbol.startswith("ilk_rproj"):
        return golden_rproj(lib, symbol, ev)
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
