"""tick.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

The laws in spec.ilk are the executable reference's functions (ref/tick_ref.py: step, verdict, render), which
ref/xcheck.py shows equal to Lean's definitions in laws/_tick.ilk.lean. Byte strings travel as i32 words, four bytes
each, little-endian. The checker hands a law every array as int64 values of the i32s it held before the call.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent / "ref" / "tick_ref.py"


def _ref():
    if "tick_ref" not in sys.modules:
        spec = importlib.util.spec_from_file_location("tick_ref", REF)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["tick_ref"] = mod
        spec.loader.exec_module(mod)
    return sys.modules["tick_ref"]


def _i32(u: int) -> int:
    u &= 0xFFFFFFFF
    return u - (1 << 32) if u >> 31 else u


def _state(w) -> tuple:
    u = int(w) & 0xFFFFFFFF
    return (u & 0xFF, (u >> 8) & 0xFF, u >> 16)


def _bytes(np, b, n) -> bytes:
    return (np.asarray(b, np.int64) & 0xFFFFFFFF).astype("<u4").tobytes()[:int(n)]


def law_helpers(np) -> dict:
    r = _ref()

    def feed_word(st, b, n):
        k, h, m = r.feed(_state(st[0]), _bytes(np, b, n))
        return np.array([_i32(k | h << 8 | m << 16)], np.float64)

    def verdict_word(st, b, n):
        return np.array([r.verdict(r.feed(_state(st[0]), _bytes(np, b, n)))], np.float64)

    def render_words(t, c):
        bs = r.render(int(t), int(c)) + b"\0"
        return np.array([_i32(w) for w in np.frombuffer(bs, "<u4")], np.float64)

    return {"feed_word": feed_word, "verdict_word": verdict_word, "render_words": render_words}


def law_sources() -> list:
    return [REF]
