"""Exact state as a function of inverse-memory eigenvalue, not a time stepper."""
from fractions import Fraction as F


alpha, r = F(1, 137), F(1, 2)
s, initial = 1+alpha/2, F(5, 4)
weak, middle, strong = F(1, 1000), F(7, 1000), F(1, 20)
witness = F(1001, 1000)


def trace(x):
    return F(1)/(x*x)+2*x


def increment(x):
    return ((s-1)**2+alpha*s*s*(trace(x)-3))/2


def epsilon(x):
    return alpha/2+2*increment(x)/alpha


def state(x, limit):
    """P1 exact analytic comparison, including x=1 only as a limit."""
    if type(x) not in (F, int) or type(limit) not in (F, int):
        raise TypeError("exact fractions or integers only")
    x, limit = F(x), F(limit)
    if not (1 <= x <= initial and 0 < limit and limit**2 < alpha):
        raise ValueError((x, limit))
    displacement = epsilon(F(1))*limit
    field = displacement/epsilon(x)
    heat = (increment(initial)-increment(x))*(1-field*displacement/(alpha*epsilon(initial)))/s
    return field, heat


def uniform_bounds(limit, *, pure_electric=False):
    """Lower bounds for P1 at either mass, derived in LAW-G1-PATH."""
    if type(limit) not in (F, int) or not (0 < limit and limit**2 < alpha):
        raise ValueError(limit)
    T, D = trace(initial), increment(initial)
    R = limit**2
    a = 1-R/alpha
    L2 = s*s*(2+4*alpha*(5*T/3-1))
    H = 1-3*alpha+20*alpha*T/9
    Klo = s*s*alpha*3/T**2*(1-25*alpha*T/(9*H))
    Mlo = s/2+s*s*(1-3*alpha+alpha)
    gap = s/2-s*s*56*alpha*T/9
    if min(Mlo, gap, Klo) <= 0:
        raise ArithmeticError("P1 lower-bound hypotheses failed")
    # delta=r=1/2. Use epsilon >= 2D/alpha and nu >= 2rD/alpha.
    time = min(alpha/4, a*Mlo-D*R/alpha)
    space_sign = a*Klo-(0 if pure_electric else L2*R/alpha)
    light = a*gap-(3*D+L2)*R/(2*alpha)-16*(L2+D/4)*R/alpha
    return dict(time=time, space_sign=space_sign, light=light)
