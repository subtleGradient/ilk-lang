"""flight.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

The laws in spec.ilk are the executable reference's functions (ref/flight_ref.py), which ref/xcheck.py shows equal to
Lean's definitions in laws/_flight.ilk.lean on WTF-8 and which ref/conform.py shows equal to React's own encoder. Byte
strings travel as i32 words, four bytes each, little-endian. The checker hands a law every array as int64 values of the
i32s it held before the call, and the cell's return value as `ret`.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

REF = Path(__file__).resolve().parent / "ref" / "flight_ref.py"


def _ref():
    if "flight_ref" not in sys.modules:
        spec = importlib.util.spec_from_file_location("flight_ref", REF)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["flight_ref"] = mod
        spec.loader.exec_module(mod)
    return sys.modules["flight_ref"]


def _bytes(np, w, n) -> bytes:
    return (np.asarray(w, np.int64) & 0xFFFFFFFF).astype("<u4").tobytes()[:int(n)]


def _words(np, b: bytes):
    """The text, then the zero word the cell writes after it, as the i32 words that cover the text."""
    k = (len(b) + 3) // 4
    padded = (b + b"\0" * 4)[:4 * k]
    return np.frombuffer(padded, "<i4").astype(np.float64)


def law_helpers(np) -> dict:
    r = _ref()

    def number_words(bits):
        return _words(np, r.number_text(int(bits) & (2**64 - 1)))

    def quote_words(s, n, dollar):
        b = _bytes(np, s, n)
        return _words(np, r.quote((b"$" if int(dollar) else b"") + b))

    def textrow_ret(s, n):
        return np.array([1.0 if r.is_text_row(_bytes(np, s, n)) else 0.0])

    def encode_ret(a, n, cap):
        b = _bytes(np, a, n)
        if r.validate(b) is not None:
            return np.array([-1.0])            # a random array: never an arena the cell could take
        need = r.bound(b) + 64
        return np.array([float(len(r.encode(b))) if need <= int(cap) else -2.0])

    return {"number_words": number_words, "quote_words": quote_words, "textrow_ret": textrow_ret,
            "encode_ret": encode_ret}


def law_sources() -> list:
    return [REF]
