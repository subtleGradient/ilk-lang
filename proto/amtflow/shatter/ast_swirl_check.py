"""S1 manufactured local states. c = R = ambient e = ambient p = 1."""
from fractions import Fraction as F


def boost(e, hoop, b):
    y = 1 - b*b
    return ((e + hoop*b*b)/y, (e + hoop)*b/y, (hoop + e*b*b)/y)


def check(B, r):
    b = B*r
    y, d = 1 - b*b, 1 - B*B
    p = d/y
    E, g, H = boost(p, p, b)
    assert boost(p, p, -b) == (E, -g, H)
    assert E*E - g*g == p*p
    assert E - b*g == p and H == p + b*g
    slope = 2*d*B*B*r/y**2
    assert r*slope == H - p > 0
    assert (p == 1) == (r == 1)  # axial cap traction
    assert boost(1, 1, b)[2] > 1  # zero slope fails
    # Radial/axial fluxes vanish; angular and energy currents along phi.
    assert r*H == r*E and abs(r*g) < E

    hoop = 1 - 2*b*b
    E, g, H = boost(1, hoop, b)
    assert -1 < hoop < 1 and H == 1
    assert g == 2*b and E == 1 + 2*b*b
    assert boost(1, hoop, -b) == (E, -g, H)
    assert E - b*g == 1 and H - b*g == hoop
    assert 0 < E - 1 < abs(r*g) < E


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    for speed in (F(1, 10), F(3, 5), F(999999, 1000000)):
        for sign in (-1, 1):
            for radius in (F(1, 4), F(3, 4), F(1)):
                check(sign*speed, radius)
    print("S1: 18 signed pairs passed")
