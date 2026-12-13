"""Exact Maxwell probes and SC-1 invariant block for AST-UNLOADED, freeze 3480e61."""
from fractions import Fraction as Q

import law_finite as lf
import law_nonlinear as ln

I = range(3)
J = range(4)
ETA = (-1, 1, 1, 1)
AXES = tuple(tuple(Q(i == j) for j in I) for i in I)
PAIRS = [(i, j) for i in I for j in I if i <= j]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def sym(a, b):
    return [[x*v+y*u for u, v in zip(a, b)] for x, y in zip(a, b)]


def flux(n, E, B, dm):
    """k_μ δ(√−m F^μν) at fixed covariant field in m-orthonormal coordinates."""
    k = (-1, *n)
    F = [[Q(0)]*4 for _ in J]
    for (i, j), x in zip(((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)), (*E, *B)):
        F[i][j], F[j][i] = x, -x
    trace = sum(ETA[i]*dm[i][i] for i in J)
    def delta(i, j):
        raised = sum(ETA[l]*(dm[i][l]*F[l][j]+dm[j][l]*F[i][l]) for l in J)
        return ETA[i]*ETA[j]*(Q(trace)*F[i][j]/2-raised)
    return [sum(k[i]*delta(i, j) for i in J) for j in J]


def probe_rows(n, P, scales):
    """Linear rows on 36 entries of dC. P=Ψ_spatial in η frame; m_spatial=diag(scales²)."""
    assert dot(n, n) == 1
    # p is raised with η, not m. U gives the spatial labels in the m tetrad.
    p = [dot(row, [a*b for a, b in zip(n, scales)]) for row in P]
    U = [[x/s for x, s in zip(row, scales)] for row in P]
    metrics = []
    for i, j in PAIRS:
        dm = [[Q(0)]*4 for _ in J]
        for l in I:
            for m in I:
                dm[l+1][m+1] = U[i][l]*U[j][m] + (U[j][l]*U[i][m] if i != j else 0)
        metrics.append(dm)
    zero = (0, 0, 0)
    for a in ln.transverse_basis(n):
        b = ln.cross(n, a)
        for kind, E, B in (("null", tuple(-x for x in a), b), ("electric", n, zero),
                           ("magnetic", zero, n), ("counter", a, b),
                           ("counter", b, ln.cross(n, b))):
            out = [dot(a, flux(n, E, B, dm)[1:]) for dm in metrics]
            for z in AXES:
                dh = sym(z, p)
                yield kind, out, [x*dh[i][j] for x in out for i, j in PAIRS]


def speed(lam):
    """m=η+c(t)ΨᵀΨ with c(t)=[(1+(t−1)²)²−1]/t^(1/3) at λI."""
    return 1/(1+(lam**6-1)**2)


def witness(v, lam, mass, eps, frozen=False):
    """Even block (ζx, a_y), co-propagating background. Freeze c, not m, in the control."""
    z = lf.Jet(2, 0, [Q(1), Q(0)])
    a = lf.Jet(2, 0, [Q(0), Q(1)])
    L = 1+2*z+(1-v*v)*z*z
    t = lam**6*L
    shape = L.pow1(Q(1, 3))*(2+L.recip())-3
    energy = mass*lam**3*L.pow1(Q(1, 2)) + t/2 + ln.ALPHA*t*shape/2
    # b=λ²c(t); exact inverse of tx block and cancellation of transverse volume.
    b = ((1+(t-1)*(t-1))*(1+(t-1)*(t-1))-1)*L.pow1(Q(-1, 3))
    if frozen:
        b = z.lift(b.c)
    mtt, mtx, mxx = -1+b*v*v*z*z, -b*v*z*(1+z), 1+b*(1+z)*(1+z)
    determinant = mtx*mtx-mtt*mxx
    r = speed(lam)
    assert determinant.c*r*r == 1
    inv_volume = determinant.apply(r, -r**3/2, 3*r**5/4)
    E, B = -r*eps-v*a, eps+a
    field = ln.ALPHA*inv_volume*(mxx*E*E-2*mtx*E*B+mtt*B*B)/2
    return (field-energy).H
