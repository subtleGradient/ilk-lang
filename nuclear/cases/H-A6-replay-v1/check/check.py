#!/usr/bin/env python3
"""Exact external numerical checker for the H-A6 replay; see README.md."""

import argparse
import json
import math
import re
import struct
import sys
from decimal import Decimal
from fractions import Fraction as Q
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "policy"))
from score import accuracy, number


GRIDS = ((48, 32), (48, 64), (48, 128), (64, 128))
WIDTH = Q(15, 16 * 2**38)
BUDGET = 10**9
LABEL = "public replay; pilot-selected 1 GHz budget"
CENTROID = "1H-1S-2S-hyperfine-centroid"


class BadEvidence(ValueError):
    """A missing or failed numerical check."""


def require(condition, message):
    if not condition:
        raise BadEvidence(message)


def binary64(text):
    """Accept finite IEEE bit words or lossless C99 hex floats, never decimal."""
    require(isinstance(text, str), "binary64 must be a hex string")
    if re.fullmatch(r"(?:0[xX])?[0-9a-fA-F]{16}", text):
        value, = struct.unpack(">d", bytes.fromhex(text[-16:]))
        require(math.isfinite(value), "nonfinite binary64 word")
        return Q(value)
    m = re.fullmatch(r"([+-]?)0[xX]([0-9a-fA-F]+)(?:\.([0-9a-fA-F]*))?[pP]([+-]?\d+)", text)
    require(m, "invalid binary64 hex")
    mantissa = m[2] + (m[3] or "")
    exponent = int(m[4]) - 4 * len(m[3] or "")
    coefficient = int(mantissa, 16)
    if coefficient == 0:
        return Q(0)
    trailing_zeros = (coefficient & -coefficient).bit_length() - 1
    require(coefficient.bit_length() - trailing_zeros <= 53, "hex literal not exactly binary64")
    require(-1074 <= exponent + trailing_zeros
            and exponent + coefficient.bit_length() <= 1024, "outside binary64 range")
    return (-coefficient if m[1] == "-" else coefficient) * Q(2)**exponent


def array(data, size, name):
    require(type(data) is list and len(data) == size, f"expected {size} {name}")
    return data


def integer(value):
    require(type(value) is int, "expected an integer")
    return value


def grid_mids(grid):
    require(integer(grid["initial_lo_count"]) == 0 and integer(grid["initial_hi_count"]) == 2,
            "initial Sturm counts")
    mids = []
    previous_hi = None
    for n, rank in enumerate(array(grid["ranks"], 2, "rank records"), 1):
        lo, hi, mid = (binary64(rank[k]) for k in ("lo", "hi", "mid"))
        require(integer(rank["elo_count"]) == n-1 and integer(rank["ehi_count"]) == n,
                f"rank {n}: endpoint counts")
        require(-1 <= lo < hi <= Q(-1, 16) and hi-lo == WIDTH
                and ((lo+1)/WIDTH).denominator == 1, f"rank {n}: bisection bracket")
        require(mid == (lo+hi)/2, f"rank {n}: midpoint")
        require(previous_hi is None or previous_hi <= lo, "rank brackets out of order")
        previous_hi = hi
        mids.append(mid)
    return mids


def rounded_extrapolate(middle, fine):
    # Bisection mids share a power-of-two denominator and have <=43 fraction
    # bits. Multiplication by 4 and subtraction are exact here; only /3 rounds.
    value = (4*fine-middle)/3
    if not value:
        return value
    # The brackets imply normal range for every nonzero result. Determine
    # spacing from the exact value, then round its significand ties-to-even.
    exponent = abs(value.numerator).bit_length() - value.denominator.bit_length()
    if abs(value) < Q(2)**exponent:
        exponent -= 1
    spacing = Q(2)**(exponent-52)
    return round(value/spacing)*spacing


def radial(run, p, scale):
    levels = {}
    for grid in array(run["grids"], 4, "grids"):
        key = integer(grid["L"]), integer(grid["den"])
        require(key in GRIDS and key not in levels, "unexpected or duplicate grid")
        levels[key] = grid_mids(grid)
    extrap = list(map(binary64, array(run["extrap"], 2, "extrapolates")))
    require(extrap[0] < extrap[1] < 0, "expected ordered negative extrapolates")
    for i, e in enumerate(extrap):
        coarse, middle, fine, box = (levels[key][i] for key in GRIDS)
        first, second = middle-coarse, fine-middle
        require(second and 3 <= first/second <= 5, f"rank {i+1}: mesh convergence")
        require(abs(fine-box) <= Q(1, 10**9), f"rank {i+1}: box convergence")
        require(e == rounded_extrapolate(middle, fine), f"rank {i+1}: Richardson extrapolate")
        require(abs(e + Q(1, 2*(i+1)**2)) <= Q(1, 10**8), f"rank {i+1}: level error")
    require(abs(p - 2*scale*(extrap[1]-extrap[0])) <= 4, "extrapolate conversion")


def printed(facts, key, *, positive=False):
    value = number(facts.get(key), bound=True)
    if positive:
        require(value is not None and value > 0, f"expected positive {key}")
    return value


def formula(method, facts):
    k = printed(facts, "K", positive=True)
    uk = printed(facts, "uK")
    if method == "U":
        return k, None if uk is None else Q(3, 4)*uk
    m = printed(facts, "M", positive=True)
    um = printed(facts, "uM")
    q = m/(m+1)
    propagated = None
    if uk is not None and um is not None:
        propagated = Q(3, 4)*(q*uk + k*um/(m+1)**2)
    return k*q, propagated


def policy_status(p, r, margin, facts):
    values = (p, r, margin, Q(BUDGET))
    denominator = math.lcm(*(v.denominator for v in values if v is not None))
    counts = [None if v is None else int(v*denominator) for v in values]
    return accuracy(*counts, prereg=facts.get("prereg", "unknown"),
                    replay=facts.get("replay", "unknown"))["status"]


def evaluate(run, facts):
    """Evaluate one method. Audited facts and printed inputs are supplied externally."""
    result = dict(label=LABEL, fidelity="unknown", accuracy=None, signed_residual_hz=None,
                  model_hz=None, numerical_error_hz=None, margin_hz=None)
    method = run.get("method")
    require(method in ("C", "F", "U"), "unknown method")
    result["method"] = method
    p = None
    try:
        p = binary64(run["hz"])
        scale, propagated = formula(method, facts)
        model = Q(3, 4)*scale
        error = abs(p-model)
        result.update(model_hz=str(model), numerical_error_hz=str(error))
        require(p > 0, "expected positive ordinary frequency")
        if method == "F":
            radial(run, p, scale)
        require(error <= (10**7 if method == "F" else 4), "own-model frequency error")
        result["fidelity"] = "pass"
    except (ValueError, KeyError, TypeError, OverflowError) as exc:
        result.update(fidelity="fail", reason=str(exc))

    claims = ((facts.get("unit"), "Hz"), (facts.get("observable"), CENTROID),
              (facts.get("authorized_inputs"), True))
    ref_unit = facts.get("reference_unit")
    if (any(v is not None and (type(v) is not type(expected) or v != expected)
            for v, expected in claims) or ref_unit not in ("Hz", "kHz", None)):
        result["accuracy"] = "noncomparable"
        return result
    if ref_unit is None or any(v is None for v, _ in claims):
        if result["fidelity"] == "pass":
            result["accuracy"] = "unresolved"
        return result
    factor = 1000 if ref_unit == "kHz" else 1
    r = printed(facts, "reference")
    ur = printed(facts, "uReference")
    if r is not None:
        r *= factor
        if p is not None:
            result["signed_residual_hz"] = str(p - r)
    if result["fidelity"] == "pass":
        margin = None
        if ur is not None and propagated is not None:
            margin = error + 2*(factor*ur + propagated)
            result["margin_hz"] = str(margin)
        result["accuracy"] = policy_status(p, r, margin, facts)
    return result


def load(path):
    def unique(pairs):
        obj = {}
        for key, value in pairs:
            require(key not in obj, f"duplicate JSON key: {key}")
            obj[key] = value
        return obj

    with open(path, encoding="utf-8") as stream:
        obj = json.load(stream, object_pairs_hook=unique, parse_float=Decimal)
    require(isinstance(obj, dict), "expected a JSON object")
    return obj


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", help="one method's serialized output JSON")
    parser.add_argument("facts", help="scorer-only facts JSON")
    args = parser.parse_args()
    try:
        print(json.dumps(evaluate(load(args.run), load(args.facts)), sort_keys=True))
    except (ValueError, OSError, TypeError) as exc:
        sys.exit(f"invalid input: {exc}")
