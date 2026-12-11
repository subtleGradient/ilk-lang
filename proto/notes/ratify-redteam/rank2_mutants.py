"""How far does rank 1 pin rank 2? Mutate the mask logic of the NumPy reference and ask the golden logits.

    tools/ilk-remote tosh -- ilk-python proto/notes/ratify-redteam/rank2_mutants.py     # NumPy only; ~2 min

Red-team evidence for RATIFY.md (task-lawdd-ratify-redteam, attack A2) and the prototype of gate G3's
"anchor reach" check. Each mutant is one textual change to `masks` in proto/ref/spec.py. The mutated spec runs
all 22 golden items (float64) and its logits are compared with the onnxruntime logits in golden/items.jsonl
under the `decide` column's own tolerance (abs 1e-4). A mutant that stays inside the tolerance on every item is
a part of the reference that rank 1 does not pin: the law's matching clause rests on the reference alone.
Weights come from golden/weights.f32, so the ONNX file is not needed."""
from __future__ import annotations

import json
import sys
import tomllib
import types
from pathlib import Path

import numpy as np

PROTO = Path(__file__).resolve().parents[2]
SRC = (PROTO / "ref" / "spec.py").read_text()
TOL = 1e-4                                     # spec.ilk, col decide: `golden 22 ... tol abs 1e-4, rel 0`

MUTANTS = [                                    # (name, old text, new text); each old text occurs exactly once
    ("baseline", "", ""),
    ("window <= -> <", "- pos[None, :]) <= WIN)", "- pos[None, :]) < WIN)"),
    ("window 64 -> 63", "- pos[None, :]) <= WIN)", "- pos[None, :]) <= WIN - 1)"),
    ("window 64 -> 65", "- pos[None, :]) <= WIN)", "- pos[None, :]) <= WIN + 1)"),
    ("window 64 -> 128", "- pos[None, :]) <= WIN)", "- pos[None, :]) <= 2 * WIN)"),
    ("window on row index, not position", "np.abs(pos[:, None] - pos[None, :])",
     "np.abs(np.arange(len(seg))[:, None] - np.arange(len(seg))[None, :])"),
    ("drop: same option", "(si == 0) | (sj == 0) | (si == sj))", "(si == 0) | (sj == 0))"),
    ("drop: column is shared", "(si == 0) | (sj == 0) | (si == sj))", "(si == 0) | (si == sj))"),
    ("drop: row is shared", "(si == 0) | (sj == 0) | (si == sj))", "(sj == 0) | (si == sj))"),
    ("seg >= 0 -> seg > 0 (row)", "(si >= 0) &", "(si > 0) &"),
    ("padding: drop self-edge in global", "g = ok | eye", "g = ok"),
    ("padding: drop self-edge in local", "<= WIN) | eye)", "<= WIN))"),
    ("padding: seg >= 0 -> seg >= -1", "(si >= 0) & (sj >= 0)", "(si >= -1) & (sj >= -1)"),
]


def load(src: str):
    if "onnx" not in sys.modules:              # spec.py imports onnx at the top; this script never calls it
        try:
            import onnx  # noqa: F401
        except ImportError:
            stub = types.ModuleType("onnx")
            stub.numpy_helper = types.ModuleType("onnx.numpy_helper")
            sys.modules["onnx"], sys.modules["onnx.numpy_helper"] = stub, stub.numpy_helper
    mod = types.ModuleType("spec_mutant")
    mod.__file__ = str(PROTO / "ref" / "spec.py")
    exec(compile(src, mod.__file__, "exec"), mod.__dict__)
    return mod


def weights() -> dict:
    lay = tomllib.loads((PROTO / "golden" / "weights.toml").read_text())
    blob = np.fromfile(PROTO / "golden" / "weights.f32", "<f4")
    return {k: blob[t["offset"]: t["offset"] + int(np.prod(t["shape"]))].reshape(t["shape"])
            for k, t in lay["tensors"].items()}


def main() -> int:
    w = weights()
    items = [json.loads(l) for l in (PROTO / "golden" / "items.jsonl").read_text().splitlines()]
    print(f"{'mutant of ref/spec.py masks()':38} {'max |dlogit|':>12} {'items > tol':>11} {'argmax flips':>12}  verdict")
    for name, old, new in MUTANTS:
        if old:
            assert SRC.count(old) == 1, (name, SRC.count(old))
        spec = load(SRC.replace(old, new) if old else SRC)
        worst, over, flips = 0.0, 0, 0
        for it in items:
            z = spec.forward(w, it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                             it["opt_start"], it["opt_end"])
            ref = np.asarray(it["logits"])
            d = float(np.abs(z - ref).max())
            worst, over, flips = max(worst, d), over + (d > TOL), flips + int(np.argmax(z) != np.argmax(ref))
        verdict = "reference" if not old else ("killed by rank 1" if over else "SURVIVES: rank 1 does not pin this")
        print(f"{name:38} {worst:12.2e} {over:8d}/{len(items)} {flips:9d}/{len(items)}  {verdict}", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
