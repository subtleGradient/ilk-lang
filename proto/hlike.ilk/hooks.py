"""hlike: law helpers for the hydrogenic-1s property machine.

The reference is the machine itself: nuclear/theory/machines/hydrogenic_1s.py (stdlib), loaded by path, and the
cards it wrote: nuclear/cards/data/derived/hydrogenic-1s.json (used only to pick evidence nuclides). No measured
value is read.
"""
from functools import lru_cache
from pathlib import Path
import importlib.util
import json
import math
import struct
import sys

ROOT = Path(__file__).resolve().parents[2]
MACHINE = ROOT / "nuclear/theory/machines/hydrogenic_1s.py"
CARDS = ROOT / "nuclear/cards/data/derived/hydrogenic-1s.json"


@lru_cache(maxsize=1)
def machine():
    spec = importlib.util.spec_from_file_location("hlike_machine_hydrogenic_1s", MACHINE)
    mod = importlib.util.module_from_spec(spec)
    dont = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dont
    return mod


@lru_cache(maxsize=1)
def cards():
    """[(Z, N, published value)], sorted by (Z, N), from the machine's own card file."""
    vals = json.loads(CARDS.read_text())["values"]
    out = []
    for cid, v in vals.items():
        if cid.startswith("atom-1-"):
            z, n = 1, int(cid.split("-")[2])
        else:
            _, z, n, _ = cid.split("-")
            z, n = int(z), int(n)
        out.append((z, n, v["value"]))
    return sorted(out)


def cz(i):
    c = cards()
    return c[int(i) % len(c)][0]


def cn(i):
    c = cards()
    return c[int(i) % len(c)][1]


def words(x):
    if x is None:
        return [1, 0, 0]
    lo, hi = struct.unpack("<ii", struct.pack("<d", x))
    return [0, lo, hi]


def ref_words(z, n):
    """The machine's binary64 value of E_bind(Z, N) in eV, as [status, low word, high word]."""
    return words(machine().e_bind_ev(int(z), int(n)))


@lru_cache(maxsize=4)
def _grid(zm, nm):
    e = machine().e_bind_ev
    return tuple(tuple(tuple(words(e(z, n))) for n in range(nm)) for z in range(1, zm + 1))


def grid_words(zm, nm):
    """ref_words over 1 <= Z <= zm, 0 <= N < nm, shape (zm, nm, 3)."""
    return [[list(t) for t in row] for row in _grid(int(zm), int(nm))]


def card_gap(z, n):
    """0 when the machine's value, printed as the machine prints it (9 significant digits), is the published card
    value; NaN otherwise (no card, or a different value). Used by nuclear/ilk-machines/hlike_bench.py."""
    pub = {(a, b): v for a, b, v in cards()}.get((int(z), int(n)))
    e = machine().e_bind_ev(int(z), int(n))
    return 0.0 if (pub is not None and e is not None and float(f"{e:.9g}") == pub) else math.nan


def closed_nr(z, n):
    """The same law without the cancellation in 1 - sqrt(1 - x^2): mu m_e x^2 / (1 + sqrt(1 - x^2)). Used to
    measure the reference's own rounding error (nuclear/ilk-machines/hlike_bench.py); 0.0 where undefined."""
    m = machine()
    x = int(z) * m.ALPHA
    if x >= 1.0:
        return 0.0
    mu = 1.0 / (1.0 + m.M_E / (int(z) * m.M_P + int(n) * m.M_N))
    return mu * m.M_E * 1.0e6 * x * x / (1.0 + math.sqrt(1.0 - x * x))


def counts(z):
    """Operation classes executed by the cell: fadd/sub, fmul, fdiv, fcmp, integer data, libm (sqrt)."""
    if int(z) * machine().ALPHA >= 1.0:
        return [0, 1, 0, 1, 0, 0]
    return [4, 7, 2, 1, 0, 1]


def law_sources():
    return [MACHINE, CARDS]


def law_helpers(np):
    return {"ref_words": ref_words, "grid_words": grid_words, "cz": cz, "cn": cn, "counts": counts}
