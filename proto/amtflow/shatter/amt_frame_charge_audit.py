"""Frozen axial counterexamples for b93b2a6; CPU algebra, no evolution."""
import sys
from decimal import Decimal as D, localcontext
from fractions import Fraction as F

import numpy as np

import amt_frame_chart as chart
from amt_frame_load import frame_load
from amt_sample import frame_beta


def score(charge, margin, truth):
    ref = (truth, D(".5") - truth)
    measured = (D(float(charge)), D(float(margin)))
    accurate = all(abs(a-b) <= D("1e-12")*(1+abs(b))
                   for a, b in zip(measured, ref))
    return accurate, np.sign(float(margin)) == int(ref[1] > 0)-int(ref[1] < 0)


def audit(name, e, b):
    # Exact generating boost; p=d*beta/(1-beta²). Round coordinates once.
    beta = 1 - F(3, 2**54)*(1-F(1, 2**53))
    p = F(3, 2)*beta/(1-beta**2)
    s = np.array([.5, float(p), 0., 0., 0., e, 0., 0., 0., b])
    assert s[1] == 2**52
    result = frame_load(s, .5)
    v = frame_beta(s)[0]
    ds = s.copy()
    ds[0] = 1.5
    vector, t = chart.frame(ds)
    assert vector[0] == v and result.known
    # Hypothetical substitution only: chart.frame does not read charge.
    substituted = 8*((e + vector[0]*b)/np.sqrt(t))**2

    # Exact boost score, then independent represented-sample inversion:
    # solve p*u²+d*u-p=0 for the positive axial speed u.
    exact = 8*(F(e)+beta*F(b))**2/(1-beta**2)
    generated = D(exact.numerator)/D(exact.denominator)
    q, x, y, z = map(D.from_float, map(float, s[[0, 1, 5, 9]]))
    d = 1/q-q
    u = ((d*d+4*x*x).sqrt()-d)/(2*x)
    gap = 1-u*u
    reference = (y+u*z)**2/gap/D(".5")**3
    assert abs(reference-generated) < D("1e-14")
    assert abs(D(float(v))-u) < D("1e-16")
    assert abs(D(float(t))/gap-1) < D("1e-15")
    # Orthogonal e,b: minimum squared mixed norm is max(E²-B²,0)
    # (infimum for nonzero null). Here even the magnetic case passes.
    assert y*y <= z*z
    print(name, "beta", float(v), "gap", f"{gap:.18g}",
          "rounded gap", (1-v)*(1+v), "chart", t)
    for label, c, m in [
        ("exact", generated, D(".5")-generated),
        ("represented", reference, D(".5")-reference),
        ("reader", result.charge.item(), result.margin.item()),
        ("d/k only", substituted, .5-substituted),
    ]:
        print(f"  {label:12} {c:.18g} {m:+.18g}")
    for truth in (generated, reference):
        reader = score(result.charge.item(), result.margin.item(), truth)
        trial = score(substituted, .5-substituted, truth)
        assert reader == (True, True), (name, truth, reader)
        assert trial == (name in ("null+", "boundary"), name != "near")


if __name__ == "__main__":
    print(sys.version.split()[0], np.__version__)
    with localcontext() as ctx, np.errstate(all="raise"):
        ctx.prec = 100
        audit("null+", 1.25*2**-28, 1.25*2**-28)
        audit("boundary", 1.25*2**-29, 1.25*2**-29)
        audit("null-", 2.**25, -2.**25)
        audit("near", 2.**26-2.**-27, -2.**26)
