"""Planted controls for sc1_exchange.py, -O safe.

    python -O sc1_exchange_check.py
"""
from fractions import Fraction as Q

import sc1_exchange as sx
from sc1_tangent import Fail, need


def expect_fail(fn, label):
    try:
        fn()
    except Fail:
        return True
    raise AssertionError(f"{label} passed")


def check():
    out = {}
    # 1. CM photon normalization (kappa = 2 P_c/alpha) must break X1 against AC-W2
    a0, g = sx.A0, sx.G
    try:
        sx.A0, sx.G = 2*a0, 2*g
        out["CM normalization caught"] = expect_fail(lambda: sx.x1_x6([sx.PC]), "CM normalization")
    finally:
        sx.A0, sx.G = a0, g
    # 2. flipping the coupling sign inside the A- formulas must break X3
    orig = sx.coeffs
    try:
        sx.coeffs = lambda R, sign, count=1: orig(R, -sign, count)
        out["sign flip caught"] = expect_fail(lambda: sx.dispersion([sx.PC]), "sign flip")
    finally:
        sx.coeffs = orig
    # 3. the ledger-as-energy claim must fail X6 (action energy differs from ledger)
    rows, x6 = sx.x1_x6([sx.PC])
    need(any(Q(r["H_minus_ledger"]) != 0 for r in x6), "X6 control")
    out["X6 nonzero"] = [r["H_minus_ledger"] for r in x6]
    out["probe"] = expect_fail(lambda: need(False, "probe"), "probe")
    print(out)
    print("PASS: CM normalization, coupling sign flip caught; action energy differs from ledger")


if __name__ == "__main__":
    check()
