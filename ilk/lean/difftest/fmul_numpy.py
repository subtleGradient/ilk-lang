#!/usr/bin/env python3
"""Write an FMUL bulk stream whose products are NumPy's float32 multiply on this host (x86-64: tosh).

    ilk-python ilk/lean/difftest/fmul_numpy.py N > stream        (NumPy; light: a few seconds for 12,000,000)

A second vendor's hardware for the model's fpMul32: Intel's SSE multiply under the default MXCSR is IEEE 754
round-to-nearest-even with gradual underflow, as Arm's FMUL is with FPCR = 0. They differ on NaNs (which operand's
payload survives, and the sign of the NaN made by infinity times zero), so fmul.sh --numpy compares NaNs as NaNs.
The stream is a64native --fmul's (FmulDiff.lean reads it); FPCR is written as 0, since there is none here.
The cases: every ordered pair of a64native.c's pool (read from that file), then the same eight kinds as its fpair,
generated here with NumPy's generator (the same kinds, not the same pairs).
"""
import re
import sys
from pathlib import Path

import numpy as np


def main(argv) -> int:
    n = int(argv[1]) if len(argv) > 1 else 12_000_000
    src = (Path(__file__).resolve().parent / "a64native.c").read_text()
    words = re.search(r"static const uint32_t fpool\[\] = \{(.*?)\};", src, re.S).group(1)
    pos = np.array([int(w, 16) for w in re.findall(r"0x[0-9a-f]{8}", words)], dtype=np.uint32)
    pool = np.stack([pos, pos | np.uint32(1 << 31)], axis=1).reshape(-1)
    rng = np.random.default_rng(20261211)
    a, b = [np.repeat(pool, len(pool))], [np.tile(pool, len(pool))]
    m = max(0, n - len(pool) ** 2) // 8 + 1
    u32 = lambda k=m: rng.integers(0, 2 ** 32, k, dtype=np.uint64).astype(np.uint32)
    sign = lambda: rng.integers(0, 2, m, dtype=np.uint64).astype(np.uint32) << np.uint32(31)

    def frac():
        k = rng.integers(1, 24, m).astype(np.uint32)
        short = (u32() & ((np.uint32(1) << k) - np.uint32(1))) << (np.uint32(23) - k)
        choices = [np.zeros(m, np.uint32), np.full(m, 0x7fffff, np.uint32), (u32() & np.uint32(2047)) << np.uint32(12), short,
                   np.uint32(1) << rng.integers(0, 23, m).astype(np.uint32), u32() & np.uint32(0x7fffff)]
        return np.choose(rng.integers(0, 6, m), choices)

    def swap(x, y):
        s = rng.integers(0, 2, m).astype(bool)
        return np.where(s, y, x), np.where(s, x, y)

    pick = lambda: pool[rng.integers(0, len(pool), m)]
    for x, y in ((pick(), pick()), (pick(), u32()), (u32(), pick()), (u32(), u32())):
        a.append(x), b.append(y)
    # kind 4: ties in the normal range by construction, and one unit either side
    j = rng.integers(1, 24, m).astype(np.uint32)
    f = (u32() & np.uint32(0x7fffff) & ~((np.uint32(1) << j) - np.uint32(1))) | (np.uint32(1) << (j - np.uint32(1)))
    nudge = rng.integers(0, 4, m)
    f = np.where(nudge == 0, f + np.uint32(1), np.where(nudge == 1, f - np.uint32(1), f)) & np.uint32(0x7fffff)
    ea = rng.integers(1, 255, m)
    lo, hi = np.maximum(1, 129 - ea), np.minimum(254, 379 - ea)
    eb = lo + rng.integers(0, 2 ** 31, m) % (hi - lo + 1)
    x, y = swap(ea.astype(np.uint32) << np.uint32(23) | f, eb.astype(np.uint32) << np.uint32(23) | (np.uint32(1) << (np.uint32(23) - j)))
    a.append(sign() | x), b.append(sign() | y)
    # kinds 5, 6, 7: results around the subnormal border, around the overflow border, anywhere; short fractions
    for target in (rng.integers(-30, 4, m), rng.integers(250, 258, m), rng.integers(1, 254, m)):
        e = np.where(rng.integers(0, 2, m) == 1, rng.integers(1, 255, m), rng.integers(1, 128, m))
        o = np.clip(target + 127 - e, 0, 254)
        x, y = swap(e.astype(np.uint32) << np.uint32(23) | frac(), o.astype(np.uint32) << np.uint32(23) | frac())
        a.append(sign() | x), b.append(sign() | y)
    a, b = np.concatenate(a), np.concatenate(b)
    cases = len(a) // 4
    a, b = a[:4 * cases], b[:4 * cases]
    with np.errstate(all="ignore"):
        y = (a.view(np.float32) * b.view(np.float32)).view(np.uint32)
    rec = np.zeros(cases, dtype=[("a", "<u4", 4), ("b", "<u4", 4), ("y", "<u4", 4), ("seen", "<u8", 2)])
    rec["a"], rec["b"], rec["y"] = a.reshape(-1, 4), b.reshape(-1, 4), y.reshape(-1, 4)
    out = sys.stdout.buffer
    out.write(np.array([0x46343641, 1, cases], dtype="<u4").tobytes())
    out.write(rec.tobytes())
    print(f"fmul_numpy: {4 * cases} lane products, NumPy {np.__version__} float32 multiply on this host", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
