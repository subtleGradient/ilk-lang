"""Alternate derivation from exact Coulomb factors on the printed decimals."""
import json
import sys
from fractions import Fraction as F


def check(rows, method, samples, metered):
    h, p, d = (F(rows[k]["value"]) for k in
               ("ref.h.1s2s", "ref.codata22.mp_me", "ref.codata22.md_me"))
    invariant = method == "upstream_invariant_leading_law"
    optical = h if invariant else h * (d / (1+d)) / (p / (1+p))
    expected = dict(setup=dict(cmp=12, add=0, sub=0, mul=0, div=0),
                    solve=dict(cmp=0, add=1 if invariant else 2,
                               sub=int(not invariant), mul=0 if invariant else 2,
                               div=int(not invariant)))
    counts = metered["counts"]
    gas = {phase: sum(n * (4 if op == "div" else 1) for op, n in v.items())
           for phase, v in counts.items()}
    raw = {k: v for k, v in metered.items() if k != "counts"}
    shift = F.from_float(float.fromhex(raw["shift_Hz"]))
    frequency = F.from_float(float.fromhex(raw["frequency_Hz"]))
    es, ef = abs(shift - (optical-h)), abs(frequency-optical)
    sign_ok = (shift == 0 if invariant or p == d else
               (shift > 0 if d > p else shift < 0))
    return dict(exact_shift_Hz=str(optical-h), exact_frequency_Hz=str(optical),
                shift_error_Hz=str(es), frequency_error_Hz=str(ef),
                arithmetic_ok=es <= F(1,100) and ef <= 1 and sign_ok,
                deliveries_identical=len(samples) == 6 and all(s == raw for s in samples),
                nulls_ok=raw["clean_prediction"] is None and raw["isotope_specific_method"] is None,
                counts_verified=counts == expected, gas=gas, within_gas=sum(gas.values()) <= 1000)


if __name__ == "__main__":
    print(json.dumps(check(**json.load(sys.stdin))))
