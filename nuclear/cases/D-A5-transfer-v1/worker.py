"""Isolated scalar deliveries. Only stdin supplies case data."""
import json
import operator
import sys


IDS = ("ref.h.1s2s", "ref.codata22.mp_me", "ref.codata22.md_me")
OPS = dict(cmp=operator.lt, add=operator.add, sub=operator.sub,
           mul=operator.mul, div=operator.truediv)


def deliver(rows, method, meter=False):
    counts = {phase: dict.fromkeys(OPS, 0) for phase in ("setup", "solve")}
    phase = "setup"

    def counted(name):
        def apply(a, b):
            counts[phase][name] += 1
            return OPS[name](a, b)
        return apply

    lt, add, sub, mul, div = (counted(k) if meter else OPS[k] for k in OPS)
    if set(rows) != set(IDS):
        raise ValueError("unexpected input IDs")
    values = []
    for key, unit in zip(IDS, ("Hz", "1", "1")):
        row = rows[key]
        if set(row) != {"value", "unit", "u"} or row["unit"] != unit:
            raise ValueError("invalid fields or unit: " + key)
        for field in ("value", "u"):
            if not isinstance(row[field], str):
                raise ValueError("expected decimal string")
            x = float(row[field])
            if not (lt(0., x) and lt(x, float("inf"))):
                raise ValueError("nonpositive or nonfinite: " + key)
            if field == "value":
                values.append(x)
    h, p, d = values
    phase = "solve"
    if method == "exposed_reduced_mass":
        q = div(sub(d, p), mul(p, add(d, 1.)))
        shift = mul(h, q)
    elif method == "upstream_invariant_leading_law":
        q = shift = 0.
    else:
        raise ValueError(method)
    frequency = add(h, shift)
    result = dict(q=q.hex(), shift_Hz=shift.hex(), frequency_Hz=frequency.hex(),
                  clean_prediction=None, isotope_specific_method=None)
    if method == "upstream_invariant_leading_law":
        result["leading_shift_Hz"] = shift.hex()
    if meter:
        result["counts"] = counts
    return result


if __name__ == "__main__":
    print(json.dumps(deliver(json.load(sys.stdin), sys.argv[1],
                             sys.argv[2:] == ["--meter"])))
