#!/usr/bin/env python3
"""Write test/MayazBiasAarch64.vectors.txt: inputs for mayaz:bias and the bits its law's NumPy reference gives.

    ilk-python ilk/lean/test/gen_bias_vectors.py        (needs NumPy: proto/.venv-ref, or ilk-python on a dev host)

The reference is `mask_bias` from proto/mayaz.ilk/hooks.py (law_helpers), the function the column's \\law names:
    bg[:, :Lq] = mask_bias(pos, seg, L, Lq, False)      bl[:, :Lq] = mask_bias(pos, seg, L, Lq, True)
Each value is 0.0 or -inf; the file holds its float32 bit pattern as a decimal uint32 (0 or 4286578688).

Format, one case per five lines:  case NAME L Lq ld / pos ... / seg ... / bg (Lq*Lq, row-major) / bl (same)
"""
import importlib.util
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent.parent


def main() -> int:
    spec = importlib.util.spec_from_file_location("ilk_hooks_mayaz", REPO / "proto" / "mayaz.ilk" / "hooks.py")
    hooks = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = hooks
    spec.loader.exec_module(hooks)
    mask_bias = hooks.law_helpers(np)["mask_bias"]
    rng = np.random.default_rng(20261209)

    def rand(L, hi):
        return rng.integers(0, hi + 1, L).tolist(), rng.integers(-1, 5, L).tolist()

    cases = [
        # the window edge: |pos difference| of 64 is local, 65 is not
        ("window", 3, 4, 4, [0, 64, 65], [0, 1, 1]),
        # every kind of seg pair, and ld > Lq: the padding columns must stay untouched
        ("segs-pad", 4, 4, 8, [5, 5, 200, 69], [-1, 0, 2, 3]),
        # the largest positions \cap allows (0 <= pos < 2^30)
        ("pos-max", 4, 4, 4, [0, 2 ** 30 - 1, 2 ** 30 - 65, 64], [0, 0, 3, 3]),
        # the column's own \ev shapes: Lq = ceil16(L), ld = Lq, pos ~ ints(0, 140), seg ~ ints(-1, 4)
        ("ev-L1", 1, 16, 16, *rand(1, 140)),
        ("ev-L5", 5, 16, 16, *rand(5, 140)),
        ("ev-L16", 16, 16, 16, *rand(16, 140)),
        ("ev-L17", 17, 32, 32, *rand(17, 140)),
    ]
    out = []
    for name, L, Lq, ld, pos, seg in cases:
        p, s = np.asarray(pos, np.int32), np.asarray(seg, np.int32)
        bg = mask_bias(p, s, L, Lq, False).astype(np.float32).view(np.uint32)
        bl = mask_bias(p, s, L, Lq, True).astype(np.float32).view(np.uint32)
        assert bg.shape == bl.shape == (Lq, Lq) and set(np.unique(bg)) | set(np.unique(bl)) <= {0, 0xFF800000}
        out += [f"case {name} {L} {Lq} {ld}", "pos " + " ".join(map(str, pos)), "seg " + " ".join(map(str, seg)),
                "bg " + " ".join(map(str, bg.ravel().tolist())), "bl " + " ".join(map(str, bl.ravel().tolist()))]
    path = HERE / "MayazBiasAarch64.vectors.txt"
    path.write_text("\n".join(out) + "\n")
    print(f"wrote {path.relative_to(REPO)}: {len(cases)} cases, NumPy {np.__version__}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
