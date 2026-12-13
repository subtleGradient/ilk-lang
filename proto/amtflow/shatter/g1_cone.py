"""Sufficient G1 rest-frame cone test on exact invariants. See LAW-G1-CONE.md."""
from fractions import Fraction as F


def certificate(*, m, alpha, r, s, trace, chi, electric2, magnetic2):
    """Return proof margins for an already compatible physical state.

    Only `certified is True` licenses the cone test. Invalid/inexact inputs
    raise; callers must stop on exceptions too. No state repair.
    """
    raw = (m, alpha, r, s, trace, chi, electric2, magnetic2)
    if not all(type(x) in (int, F) for x in raw):
        raise TypeError("exact integers or Fractions required")
    m, alpha, r, s, T, chi, E2, B2 = map(F, raw)
    if not (m in (F(1, 2), 1) and 0 < alpha < F(1, 3) and 0 <= r < 1
            and s > 0 and T >= 3 and min(chi, E2, B2) >= 0):
        raise ValueError(f"outside G1 cone input domain: {raw}")
    d = 1-r
    D = ((s-1)**2+alpha*s*s*(T-3))/2
    eps, nu = alpha/2+2*D/alpha, alpha/2+2*r*D/alpha
    R, q = E2+B2, (E2-r*B2)/alpha
    a = 1-q
    W = (m+1+chi)*s
    L2 = s*s*(2+4*alpha*(5*T/3-1))
    H = 1-3*alpha+20*alpha*T/9
    Klo = s*s*alpha*3/T**2*(1-25*alpha*T/(9*H))
    Khi = s*s*(1-3*alpha+59*alpha*T/9)
    Mhi = s*s*((m+chi)/s+1-3*alpha+4*alpha*T/3)
    Mlo = Mhi-alpha*s*s*T

    # Half-reserve for time. For space use the bounding pair's det/trace.
    time_loss = 4*d*d*D**2*R/(alpha**2*eps)
    space_loss = 4*r*r*D*L2*R/(alpha**2*nu)
    time_min = min(eps/2, a*Mlo+q*W-2*time_loss)
    space_min = nu*(a*Klo-space_loss)/(a*Klo+nu) if a > 0 and Klo > 0 else None
    time_max = max(2*eps, a*Mhi+q*W+2*d*D*R/alpha+time_loss)
    space_max = max(2*nu, a*Khi+4*D*L2*R/(alpha**2*eps)+space_loss)

    # No division by D, including at D=0. Includes longitudinal Gauss work.
    null = (a*(Mlo-Khi)+q*W-d*(3*D+L2)*R/alpha
            -8*(L2+d*d*D)*R/(alpha*d))
    margins = dict(elastic=a, shape=Klo, time=time_min, space=space_min, light=null)
    ok = all(x is not None and x > 0 for x in margins.values())
    return dict(certified=ok, margins=margins,
                condition_bound=max(time_max, space_max)/min(time_min, space_min)
                if ok else None)
