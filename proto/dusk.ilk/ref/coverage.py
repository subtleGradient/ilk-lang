#!/usr/bin/env python3
"""Does `ilk check` try dusk on everything it can be asked? Needs the checker's Python (NumPy); run it anywhere.

    tools/ilk-remote tosh -- ilk-python proto/dusk.ilk/ref/coverage.py

A result byte depends on one input byte and which of the four it is: 256 × 4 = 1,024 cases. This draws the pixels of \\ev line 1 with
the checker's own function and seed, and counts the cases among them. It also works out, exactly, how near any case comes to the
middle between two whole numbers, where chips may round differently: that is why four kinds of chip can be asked for the same bytes.
"""
import ctypes
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np

PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parent.parent / "ilk"))
import ilk  # noqa: E402

LIGHT, TINT = ("1.6", "1.6", "1.6", "1"), ("0.8", "0.49", "0.45", "1")


def drawn() -> np.ndarray:
    """seen[which byte of the pixel, its value], from the arguments the checker would hand a cell."""
    prog = ilk.parse(PKG)
    c, seen = next(c for c in prog.columns if c.name == "dusk"), np.zeros((4, 256), bool)

    def spy(lib, sym, kind):
        def call(args):
            px = np.ctypeslib.as_array(ctypes.cast(args[0], ctypes.POINTER(ctypes.c_uint8)), (args[1].value, 4))
            for k in range(4):
                seen[k, px[:, k]] = True
            return 0, None
        return call
    ilk.cell_call = spy
    ilk.run_cell(None, c, "c99", ilk.parse_ev(c.cell("ev"))[0], ilk.law_namespace(c.home), seed=1000)
    return seen


def main() -> int:
    seen = drawn()
    edge = min(abs(Fraction(v) * Fraction(a) * Fraction(b) % 1 - Fraction(1, 2)) for a, b in zip(LIGHT, TINT) for v in range(256))
    print(f"\\ev line 1 meets {int(seen.sum())} of 1024 cases; the nearest any comes to a half is {float(edge):.4f}")
    return 0 if seen.all() and edge > Fraction(1, 1000) else 1


if __name__ == "__main__":
    sys.exit(main())
