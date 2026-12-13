"""Independent material-frame, Coulomb-gauge jet for AST-DRIFT, freeze de61ede."""
from fractions import Fraction as Q

import law_finite as lf
import law_nonlinear as ln

K = ln.ALPHA
I = range(3)
ID = tuple(tuple(int(i == j) for j in I) for i in I)
ZERO = (0, 0, 0)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def hessian(v, r, E=ZERO, B=ZERO, n=1, pp=False, P=ID, shear=ZERO, nonlinear=True):
    """ζx,y,z, a_y,z, a_0. δΨ=Pζ⊗(−v,n,0,0); det P=1. Constant r witness."""
    assert ln.det3(P) == 1 and n in (-1, 1)
    v, r = Q(v), Q(r)
    z = [lf.Jet(6, 0, [Q(i == j) for j in range(6)]) for i in range(6)]
    # Exact material velocity from the perturbed label gradients.
    u = [v*a/(1+n*z[0]) for a in z[:3]]
    gamma = (1-dot(u, u)).pow1(Q(-1, 2))
    e = [E[0]-n*z[5], E[1]-v*z[3], E[2]-v*z[4]]
    b = [B[0]+0*z[0], B[1]-n*z[4], B[2]+n*z[3]]

    def boost(x, y, sign):
        cross = ln.cross(u, y)
        parallel = gamma*gamma*dot(u, x)/(gamma+1)
        return [gamma*(x[i]+sign*cross[i])-u[i]*parallel for i in I]

    e, b = boost(e, b, -1), boost(b, e, 1)
    # Spatial label gradients in the same boosted tetrad. Ψ u_four = 0.
    p = [[P[i][j]+n*ID[0][j]*dot(P[i], z[:3]) for j in I] for i in I]
    rest = [[p[i][j]-gamma*dot(p[i], u)*u[j]/(gamma+1) for j in I] for i in I]
    cols = list(zip(*rest))
    gram = [[dot(a, bcol) for bcol in cols] for a in cols]
    mean = sum(gram[i][i] for i in I)/3
    H = [[gram[i][j]-ID[i][j]*mean for j in I] for i in I]
    s = ln.det3(rest)
    t = s*s
    # Independent gapped witness, η-volume. No metric-dependent material calibration.
    material = -s-t/2-K*sum(dot(row, row) for row in H)/4
    volume = 1/r if pp else r
    F = (dot(b, b)-dot(e, e)/(r*r))*r/(2*volume)
    G = dot(e, b)/volume
    field = -t*F
    if nonlinear:
        field += (2*t-1)*G + F*F/2 + F*G + G*G

    def contract(x, y):
        return sum(x[i]*dot(H[i], y) for i in I)

    a, bcoef, d = shear
    extra = (a*contract(e, e)+bcoef*contract(b, b))/2 + d*contract(e, b)
    return (material + K*volume*field + extra).H


def reduce_gauss(M):
    pivot = M[5][5]
    if pivot <= 0:
        raise ValueError("nonpositive electric pivot")
    return [[M[i][j]-M[i][5]*M[5][j]/pivot for j in range(5)] for i in range(5)]


def census(r, **kw):
    """Exact quadratic pencil in v/r after Gauss; count roots outside ±1."""
    def reduced(x):
        return reduce_gauss(hessian(x*r, r, **kw))

    A, P, N = (reduced(x) for x in (0, 1, -1))
    J = [[(p-n)/2 for p, n in zip(pr, nr)] for pr, nr in zip(P, N)]
    M = [[p-j-a for p, j, a in zip(pr, jr, ar)] for pr, jr, ar in zip(P, J, A)]
    minors = [ln.det([row[:i] for row in M[:i]]) for i in range(1, 6)]
    xs = list(map(Q, range(-5, 6)))
    def pencil(x):
        return [[a+x*j+x*x*m for a, j, m in zip(ar, jr, mr)] for ar, jr, mr in zip(A, J, M)]
    assert pencil(2) == reduced(2)
    poly = lf.interpolate(xs, [ln.det(pencil(x)) for x in xs])
    return minors, lf.root_report(poly)


def pullback_flux(k, labels, c, E, B, z, compensate):
    """kμ δ(√−g F^μν)/√−g for g=η+c ΨᵀΨ, Ψ=diag spatial labels.
    Vary the inverse and volume explicitly, with or without the potential shift.
    """
    m = range(4)
    inverse = [-Q(1)] + [Q(1)/(1+c*l*l) for l in labels]
    F = [[Q(0)]*4 for _ in m]
    for (i, j), f in zip(((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)), E+B):
        F[i][j], F[j][i] = f, -f
    xi = [Q(0)] + [c*l*a for l, a in zip(labels, z)]
    dg = [[k[i]*xi[j]+xi[i]*k[j] for j in m] for i in m]
    dvol = sum(inverse[i]*dg[i][i] for i in m)/2
    di = [[-inverse[i]*inverse[j]*dg[i][j] for j in m] for i in m]
    a = [sum(inverse[i]*xi[i]*F[i][j] for i in m) if compensate else 0 for j in m]

    def variation(i, j):
        dF = k[i]*a[j]-k[j]*a[i]
        return (inverse[i]*inverse[j]*(dF+dvol*F[i][j])
                + sum(di[i][p]*inverse[j]*F[p][j]+inverse[i]*di[j][p]*F[i][p] for p in m))

    return [sum(k[i]*variation(i, j) for i in m) for j in m]
