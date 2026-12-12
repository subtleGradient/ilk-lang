#!/usr/bin/env python3
"""mutants: does conform catch a plausibly wrong encoder? Each mutant patches one rule of flight_ref (the mistakes a
machine-code encoder could make), and is run on the hand-made values and N generated ones against React's bytes
(encode.mjs, once). A mutant is caught when some value's bytes differ from React's. Runs on tosh.

    python3 proto/flight.ilk/ref/mutants.py [--count N] [--out proto/flight.ilk/ref/results/mutants.json]
"""
from __future__ import annotations

import argparse
import base64
import json
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conform as C  # noqa: E402
import flight_ref as F  # noqa: E402

orig = {k: getattr(F, k) for k in ("to_string", "quote", "is_text_row", "number_text", "shortest", "pieces", "hexid",
                                    "utf16_units", "well_formed")}


def to_string_m(lim_hi=21, lim_lo=-6, plus=True):
    def f(s, n):
        d = str(s)
        k = len(d)
        if k <= n <= lim_hi:
            return (d + "0" * (n - k)).encode()
        if 0 < n <= lim_hi:
            return (d[:n] + "." + d[n:]).encode()
        if lim_lo < n <= 0:
            return ("0." + "0" * (-n) + d).encode()
        ex = n - 1
        es = ("+" if ex >= 0 and plus else "-" if ex < 0 else "") + str(abs(ex))
        return (d + "e" + es if k == 1 else d[0] + "." + d[1:] + "e" + es).encode()
    return f


def quote_upper(b):
    import re
    return re.sub(rb"\\u([0-9a-f]{4})", lambda m: b"\\u" + m.group(1).upper(), orig["quote"](b))


def quote_2028(b):
    return orig["quote"](b).replace(" ".encode(), b"\\u2028")


def quote_fffd(b):
    import re
    return re.sub(rb"\\ud[89a-f][0-9a-f]{2}", "�".encode(), orig["quote"](b))


def quote_slash(b):
    return orig["quote"](b).replace(b"/", b"\\/")


def num_neg0(bits):
    return b"0" if bits == 1 << 63 else orig["number_text"](bits)


def num_nan_payload(bits):
    E, Fr = (bits >> 52) & 0x7FF, bits & ((1 << 52) - 1)
    if E == 0x7FF and Fr and Fr != 1 << 51:
        return b'"$Infinity"'
    return orig["number_text"](bits)


def shortest_no_asym(m, e):
    # treat every interval as symmetric
    saved = m
    if m == 1 << 52 and e > -1074:
        # emulate by shifting to a scale where the asymmetry vanishes: use the symmetric interval explicitly
        return _shortest_sym(m, e)
    return orig["shortest"](saved, e)


def _shortest_sym(m, e):
    X = 4 * m
    hi, lo = X + 2, X - 2
    sh = e - 2
    num, den = (m << e, 1) if e >= 0 else (m, 1 << -e)
    n0 = len(str(num // den)) if num >= den else 0
    if num < den:
        while num * 10 ** (1 - n0) < den:
            n0 -= 1

    def val_cmp(s, p, u):
        a, b = s, u
        if p >= 0:
            a *= 10 ** p
        else:
            b *= 10 ** (-p)
        if sh >= 0:
            b <<= sh
        else:
            a <<= -sh
        return (a > b) - (a < b)
    for k in range(1, 18):
        p = n0 - k
        fl = num // (den * 10 ** p) if p >= 0 else (num * 10 ** (-p)) // den
        for s in (fl, fl + 1):
            if s > 0 and val_cmp(s, p, lo) >= 0 and val_cmp(s, p, hi) <= 0:
                while s % 10 == 0:
                    s //= 10
                    p += 1
                return s, p + len(str(s))
    raise AssertionError


def shortest_first(m, e):
    """Takes the first candidate that rounds, not the closest."""
    s, n = orig["shortest"](m, e)
    k = len(str(s))
    for cand in (s - 1, s + 1):
        if cand > 0 and len(str(cand)) == k and cand % 10:
            x = float(f"{cand}e{n - k}")
            if F.f64_bits(x) == F.f64_bits(float(f"{s}e{n - k}")):
                return min(s, cand), n
    return s, n


def text_by_bytes(b):
    return len(b) >= 1024 and orig["well_formed"](b)


def text_by_points(b):
    return len(list(F.wtf8_points(b))) >= 1024 and orig["well_formed"](b)


def text_1023(b):
    return orig["utf16_units"](b) >= 1023 and orig["well_formed"](b)


def text_no_wf(b):
    return orig["utf16_units"](b) >= 1024


def pieces_model_first(a):
    ps = list(orig["pieces"](a))
    i = ps.index(b"0:")
    return iter(ps[i:] + ps[:i])


def hexid_upper(i):
    return (b"%X" % i)


def pieces_no_dollar(a):
    for p in orig["pieces"](a):
        yield p.replace(b'"$$', b'"$') if p.startswith(b'"$$') else p


MUTANTS = {
    "N1 exponent form from 1e22 (n <= 22 written out)": ("to_string", to_string_m(lim_hi=22)),
    "N2 exponent form from 1e-6 (0.0000001 written out)": ("to_string", to_string_m(lim_lo=-7)),
    "N3 positive exponent without +": ("to_string", to_string_m(plus=False)),
    "N4 -0 written as 0": ("number_text", num_neg0),
    "N5 a NaN with an unusual payload read as Infinity": ("number_text", num_nan_payload),
    "N6 the asymmetric interval at powers of two ignored": ("shortest", shortest_no_asym),
    "N7 a rounding candidate, not the closest": ("shortest", shortest_first),
    "S1 uppercase hex in \\u escapes": ("quote", quote_upper),
    "S2 U+2028 escaped": ("quote", quote_2028),
    "S3 a lone surrogate as U+FFFD": ("quote", quote_fffd),
    "S4 / escaped": ("quote", quote_slash),
    "S5 a $ string not escaped": ("pieces", pieces_no_dollar),
    "T1 text rows from 1024 bytes": ("is_text_row", text_by_bytes),
    "T2 text rows from 1024 code points": ("is_text_row", text_by_points),
    "T3 text rows from 1023 units": ("is_text_row", text_1023),
    "T4 a lone surrogate in a text row": ("is_text_row", text_no_wf),
    "R1 the model row before the text rows": ("pieces", pieces_model_first),
    "R2 uppercase hex row ids": ("hexid", hexid_upper),
}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=20000)
    ap.add_argument("--seed", default="mutants-1")
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    vals = C.hand() + C.gen(a.seed, a.count)
    arenas = [F.arena(v) for v in vals]
    b64 = [base64.b64encode(x).decode() for x in arenas]
    react = [base64.b64decode(x) for x in
             C.run_node(["encode.mjs", "node"], ("\n".join(b64) + "\n").encode(), True).decode().split()]
    base = sum(F.encode(x) == r for x, r in zip(arenas, react))
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "values": len(arenas), "reference_equal": base,
           "mutants": {}}
    for name, (fn, repl) in MUTANTS.items():
        setattr(F, fn, repl)
        try:
            diff = [i for i, (x, r) in enumerate(zip(arenas, react)) if F.encode(x) != r]
        finally:
            setattr(F, fn, orig[fn])
        res["mutants"][name] = {"caught": bool(diff), "values_differing": len(diff),
                                "first": diff[0] if diff else None}
        print(f"{'caught' if diff else 'MISSED'}  {name}: {len(diff)} values", flush=True)
    caught = sum(m["caught"] for m in res["mutants"].values())
    res["verdict"] = f"conform catches {caught} of {len(MUTANTS)} mutants (reference == React on {base}/{len(arenas)})"
    res["seconds"] = round(time.time() - t0, 1)
    print(res["verdict"])
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    return 0 if caught == len(MUTANTS) and base == len(arenas) else 1


if __name__ == "__main__":
    sys.exit(main())
