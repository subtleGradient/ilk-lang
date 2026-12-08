"""Fixed-nucleus, nonrelativistic two-electron thresholds in Hartree.

No reference catalogue or measured threshold is an input. Not a finite-mass
or relativistic calculation. The vendor's numerical example is Z=2.
"""
from fractions import Fraction as Q


def thresholds(z):
    if type(z) is not int or z < 2:
        raise ValueError("expected integer nuclear charge >=2")
    screened = (z - Q(5, 16))**2 - Q(z*z, 2)
    return {"screened": screened, "sheet_extension": screened + Q(9, 160)}


if __name__ == "__main__":
    # Target-free identity checks; do not score the transfer pair here.
    assert thresholds(2)["sheet_extension"] == Q(1157, 1280)
    for z in (2, 7, 13):
        a, b = thresholds(z), thresholds(z+1)
        assert a["sheet_extension"] - a["screened"] == Q(9, 160)
        assert b["sheet_extension"] - a["sheet_extension"] == z + Q(1, 2) - Q(5, 8)
