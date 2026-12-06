"""mayaz.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

Its files live beside the package, in proto/:
- the executable spec: ref/spec.py
- the golden data: golden/
- the binding: mayaz_ctypes.py
- the weights resolver: mayaz_paths.py

ilk imports this module by path, under its own name (ilk_hooks_mayaz). It never puts proto/ on sys.path for any
package. The functions here do that, and load the files they name.
"""
from __future__ import annotations

import importlib.util
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent          # proto/: ref/, golden/, mayaz_ctypes.py, mayaz_paths.py
SPEC = ROOT / "ref" / "spec.py"
ITEMS = ROOT / "golden" / "items.jsonl"


def _module(name: str, path: Path):
    """A module of this package, by path. Loaded once per process. Its folder goes on sys.path, for its own
    imports."""
    if name in sys.modules:
        return sys.modules[name]
    if str(path.parent) not in sys.path:
        sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def _ctypes():
    return _module("mayaz_ctypes", ROOT / "mayaz_ctypes.py")


def _paths():
    return _module("mayaz_paths", ROOT / "mayaz_paths.py")


def law_helpers(np) -> dict:
    """Mayaz's names for its laws:
    - spec: the executable spec, ref/spec.py (the laws call it `spec`)
    - rope_rows: 8 heads of 64 features
    - mask_bias: the segment and window mask"""
    spec = _module("mayaz_ref_spec", SPEC)   # a name of its own: another package may have a ref/spec.py

    def rope_rows(x, cos, sin, heads):
        """x: [heads*64, L] feature-major; cos, sin: [32, L]. Rotate-half per head."""
        y = x.copy()
        for h in range(heads):
            a, b = x[h * 64: h * 64 + 32], x[h * 64 + 32: h * 64 + 64]
            y[h * 64: h * 64 + 32] = a * cos - b * sin
            y[h * 64 + 32: h * 64 + 64] = b * cos + a * sin
        return y

    def mask_bias(pos, seg, L, Lp, local):
        """[Lp, Lp] additive bias: 0 where allowed, -inf elsewhere; pad tokens see only themselves."""
        p = np.zeros(Lp, np.int64); s = np.full(Lp, -1, np.int64)
        p[:L], s[:L] = pos[:L], seg[:L]
        g, l = spec.masks(p, s)
        m = l if local else g
        return np.where(m, 0.0, -np.inf)

    return dict(spec=spec, rope_rows=rope_rows, mask_bias=mask_bias)


def law_sources() -> list:
    return [SPEC]


def unit_sources() -> list:
    """What a decision's end-to-end evidence runs through besides the package: the binding and the golden items."""
    return [ROOT / "mayaz_ctypes.py", ITEMS]


def weights_file() -> Path:
    """mayaz_paths' order: $MAYAZ_WEIGHTS, $MAYAZ_DATA/weights.f32, golden/weights.f32, the model directory.
    WeightsNotFound is a FileNotFoundError."""
    return _paths().weights_file()


def weights_index() -> Path:
    return ROOT / "golden" / "weights.toml"


def _items() -> list:
    return [json.loads(l) for l in ITEMS.read_text().splitlines()]


def golden(lib, symbol, handle, ev, weights) -> dict:
    """End-to-end evidence for a driver cell, against onnxruntime fp32 logits:
    - golden N: the items in file order, on one handle
    - golden-poisoned N: the arena is NaN before every call
    - pairs N: every ordered pair (a, b) on one handle, with b checked (a decision must not depend on the one
      before)"""
    import numpy as np
    items = _items()
    tol = ev["tol"]
    m = _ctypes().Model(lib, weights, symbol=symbol, handle=handle)
    worst, fails, flips, maxerr = -math.inf, [], 0, 0.0
    poison = ev["kind"].startswith("golden-poisoned")
    runs = [(None, it) for it in items]
    if ev["kind"].startswith("pairs"):
        runs = [(a, b) for a in items for b in items if a is not b]
    for prev, it in runs:
        if prev is not None:
            m.logits(prev)
        if poison:
            m.poison()
        z = m.logits(it)
        ref = np.asarray(it["logits"])
        err = np.abs(z - ref)
        exc = float((err - (tol["abs"] + tol["rel"] * np.abs(ref))).max())
        worst = max(worst, exc)
        maxerr = max(maxerr, float(err.max()))
        flips += int(np.argmax(z) != np.argmax(ref))
        if not (exc <= 0):
            fails.append(f"{(prev or {}).get('id', '-')} then {it['id']}: max |dlogit| {err.max():.2e}")
    if flips:
        fails.append(f"argmax flips {flips}/{len(runs)}")
    print(f"     {ev['kind'].split()[0]}: {len(runs)} checked decisions · max |dlogit| {maxerr:.2e} vs onnxruntime fp32 · "
          f"argmax flips {flips} · failures {len(fails)}")
    m.close()
    return {"cases": len(runs), "worst": worst, "fails": fails[:5]}


def workload(lib, symbol, ident, weights):
    """One golden item to time, for `ilk profile` and `ilk bud`. Returns (label, run, close)."""
    it = {i["id"]: i for i in _items()}[ident]
    m = _ctypes().Model(lib, weights, symbol=symbol)
    return f"{it['n']} tokens, {it['k']} options", lambda: m.logits(it), m.close
