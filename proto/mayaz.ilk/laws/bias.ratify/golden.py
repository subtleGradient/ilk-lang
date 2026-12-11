"""G3(c) for mayaz:bias: does a (mutated) reference still give upstream's logits? ilk ratify runs this once per mutant.

    ILK_REACH_ANCHOR=<original> ILK_REACH_SOURCE=<mutated copy> python golden.py      exit 0 golden holds, 1 it fails

This is the check `python ref/spec.py` makes: the 22 golden items through `forward` (float64), their logits against the
onnxruntime logits in golden/items.jsonl, tolerance abs 1e-4 (spec.ilk, col decide). One thing is added, because the
law's reference is `mask_bias` and not `masks`: `forward` gets its masks from hooks.py's `mask_bias`, at Lq = L, so a
mutant of hooks.py is asked too. The items are unpadded and have no negative segment, so nothing about padding can show
here (xcheck.py asks upstream's own mask nodes about that). Weights: golden/weights.f32; the 67 MB model is not needed.
Items run shortest first among those that reach past the 64-position window, then the rest; the first miss ends the run."""
from __future__ import annotations

import os

for k in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):     # ilk ratify runs 4 of these at a time
    os.environ.setdefault(k, "2")

import json  # noqa: E402
import sys  # noqa: E402
import tomllib  # noqa: E402
import types  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

PKG = Path(__file__).resolve().parents[2]
PROTO = PKG.parent
TOL = 1e-4


def module(name, path):
    """The module at `path`, from the mutated copy when this run mutates that file; __file__ stays the original."""
    src = path
    if os.environ.get("ILK_REACH_ANCHOR") and Path(os.environ["ILK_REACH_ANCHOR"]).resolve() == path.resolve():
        src = Path(os.environ["ILK_REACH_SOURCE"])
    mod = types.ModuleType(name)
    mod.__file__ = str(path)
    sys.modules[name] = mod
    exec(compile(src.read_text(), str(path), "exec"), mod.__dict__)    # noqa: S102 - our own reference
    return mod


def main() -> int:
    spec = module("mayaz_ref_spec", PROTO / "ref" / "spec.py")          # the name hooks.py looks for: it reuses this one
    hooks = module("ilk_hooks_mayaz", PKG / "hooks.py")
    mask_bias = hooks.law_helpers(np)["mask_bias"]
    fwd = module("mayaz_ref_forward", PROTO / "ref" / "spec.py")        # a second copy, whose masks come from mask_bias
    assert hooks.law_helpers(np)["spec"] is spec
    fwd.masks = lambda pos, seg: tuple(mask_bias(pos, seg, len(pos), len(pos), loc) == 0 for loc in (False, True))
    lay = tomllib.loads((PROTO / "golden" / "weights.toml").read_text())
    blob = np.fromfile(PROTO / "golden" / "weights.f32", "<f4")
    w = {k: blob[t["offset"]: t["offset"] + int(np.prod(t["shape"]))].reshape(t["shape"]) for k, t in lay["tensors"].items()}
    items = [json.loads(x) for x in (PROTO / "golden" / "items.jsonl").read_text().splitlines()]
    items.sort(key=lambda it: (max(it["position_ids"]) < 64, it["n"]))
    worst = 0.0
    for it in items:
        z = fwd.forward(w, it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                        it["opt_start"], it["opt_end"])
        d = float(np.abs(z - np.asarray(it["logits"])).max())
        worst = max(worst, d)
        if not d <= TOL:                                                # NaN fails too
            print(f"golden fails on {it['id']}: max |dlogit| {d:.2e}")
            return 1
    print(f"golden holds: {len(items)} items, max |dlogit| {worst:.2e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
