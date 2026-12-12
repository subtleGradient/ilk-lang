"""Planted controls for sc1_e1.py, -O safe.

    python -O sc1_e1_check.py
"""
from fractions import Fraction as Fr

import numpy as np

import sc1_e1 as se
import sc1_tangent as st
from sc1_tangent import ALPHA, Fail, need


def check():
    out = {}
    # 1. loaded inertia: ignoring q in w (the source's fixed rho_tau reading) must not match C1
    for v, m in (("1a", .5), ("1b", 1.)):
        c1 = st.rest_speeds(se.Loaded(v, .5).hessian(st.rest_psi(1.))[0], np.array([[0, 0, 1.]]))[0][0, 2]
        fixed = .5*(1+4*ALPHA/3)/(m+1)
        need(abs(c1-fixed) > 1e-3, "fixed-inertia reading not distinguished")
        out[f"{v} C1 vs fixed inertia"] = float(c1-fixed)
    # 2. a material-dependent "q" (velocity assigned to slip) must be rejected by construction:
    #    forward() has no material argument, and passing a material speed as slip changes q
    med = se.ac.Medium(Fr(1), Fr(1), Fr(1, 137), Fr(1))
    base = se.ac.Fields(Fr(0), (0, 0, 0), (0, 0, 0), Fr(0), (0, 0, 0), (0, 0, 0))
    need(se.ac.forward(med, base).q == 1, "unloaded channel q")
    bad = base._replace(slip=(Fr(1, 20), 0, 0))
    need(se.ac.forward(med, bad).q < 1, "assignment control")
    out["assigned_slip_q"] = str(se.ac.forward(med, bad).q)
    # 3. a wrong sign on the exchange term must fail the Noether check
    try:
        se.jet_check("1a", eq_sign=-1.)
    except Fail:
        out["flipped_exchange_caught"] = True
    else:
        raise AssertionError("flipped exchange passed the jet check")
    try:
        need(False, "probe")
    except Fail:
        pass
    else:
        raise AssertionError("need() did not raise")
    print(out)
    print("PASS: fixed-inertia reading, slip-assignment control, flipped exchange caught")


if __name__ == "__main__":
    check()
