"""I-A/I-B luminal solid × invariant field with t-dependent normalization (LAW-COINCIDENT.md, freeze cb285f7).

ℒ = −e_c(h) − κ(t)F + ½c_FF(t)F² + ½c_GG(t)G² + θ(t)G,   t = det h = s².
e_c = A det h + B tr h + C I₂(h) (LAW-INERTIA §5, frozen identity memory). Exact Fractions.
Amplitudes as law_edge: 0..2 ζ′, 3..5 a′_i, 6 a′_0; k_μ = (−v, k̂).
"""
from fractions import Fraction as Q

import law_edge as le
import law_finite as lf
import law_nonlinear as ln

ALPHA = ln.ALPHA
B_ = 4*ALPHA/3


def material(row):
    """(A, B, C) for I-A or I-B."""
    if row == "I-A":
        mu, w = ALPHA, 1 + B_
    else:
        mu, w = ALPHA/(1 - B_), 1/(1 - B_)
    assert w == 1 + 4*mu/3
    return w/2 - 5*mu/6, mu/6, mu/3


def taylor(x, x0, coeffs):
    c0, c1, c2 = (Q(c) for c in coeffs)
    d = x - x0
    return le.const(c0) + d*c1 + d*d*(c2/2)


def lagrangian(v, k, bg, row, kappa, cFF=(0, 0, 0), cGG=(0, 0, 0), theta=(0, 0, 0)):
    """Jet of ℒ; kappa, cFF, cGG, theta are Taylor triples in t about t0 = s0²."""
    v = Q(v)
    kl = [-v] + [Q(x) for x in k]
    z = [le.var(i) for i in range(le.NV)]
    zeta, a = z[0:3], [z[6]] + z[3:6]
    ginv = [-1, 1, 1, 1]
    Psi = [[le.const(bg.Psi0[A][mu]) + zeta[A]*kl[mu] for mu in range(4)] for A in range(3)]
    h = [[sum((Psi[A][mu]*Psi[B][mu]*ginv[mu] for mu in range(4)), le.const(0)) for B in range(3)]
         for A in range(3)]
    t = ln.det3(h)
    tr = h[0][0] + h[1][1] + h[2][2]
    tr2 = sum((h[i][j]*h[j][i] for i in range(3) for j in range(3)), le.const(0))
    A, Bc, C = material(row)
    e = t*A + tr*Bc + (tr*tr - tr2)*(C/2)
    F0 = [[Q(0)]*4 for _ in range(4)]
    for i in range(3):
        F0[0][i + 1], F0[i + 1][0] = bg.E0[i], -bg.E0[i]
    for (i, j), b in zip(((2, 3), (3, 1), (1, 2)), bg.B0):
        F0[i][j], F0[j][i] = b, -b
    Fm = [[a[nu]*kl[mu] - a[mu]*kl[nu] + F0[mu][nu] for nu in range(4)] for mu in range(4)]
    E = [Fm[0][i] for i in (1, 2, 3)]
    Bv = [Fm[2][3], Fm[3][1], Fm[1][2]]
    dot = lambda x, y: sum((p*q for p, q in zip(x, y)), le.const(0))
    F = (dot(Bv, Bv) - dot(E, E))*Q(1, 2)
    G = dot(E, Bv)
    t0 = bg.s0**2
    f = (-taylor(t, t0, kappa)*F + taylor(t, t0, cFF)*F*F*Q(1, 2) + taylor(t, t0, cGG)*G*G*Q(1, 2)
         + taylor(t, t0, theta)*G)
    return -e + f


def P(v, k, bg, row, **kw):
    return lagrangian(v, k, bg, row, **kw).H


def census(k, bg, row, **kw):
    xs = [Q(i) for i in range(13)]
    p = lf.interpolate(xs, [ln.det(le.temporal(P(x, k, bg, row, **kw))) for x in xs])
    return lf.root_report(p)


def congruent(M, u, w):
    return sum(u[i]*M[i][j]*w[j] for i in range(len(u)) for j in range(len(w)))


def null_block(k, bg, row, pol, **kw):
    """The {ζ_L, a_pol} block of P(1): ζ′ = P0 k̂ (longitudinal label amplitude), a′ = pol."""
    M = P(1, k, bg, row, **kw)
    P0 = [r[1:4] for r in bg.Psi0]
    zl = [sum(P0[A][i]*Q(k[i]) for i in range(3)) for A in range(3)] + [Q(0)]*4
    ap = [Q(0)]*3 + [Q(x) for x in pol] + [Q(0)]
    return congruent(M, zl, zl), congruent(M, zl, ap), congruent(M, ap, ap)


def dispersion(eps, nu, k, w):
    """N(ω) = ω²ε + [k]×ν[k]× for a rest medium ½E·εE − ½B·νB (plane wave, temporal gauge)."""
    kx = [[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]
    kx = [[Q(x) for x in r] for r in kx]
    m = lambda A, B: [[sum(A[i][t]*B[t][j] for t in range(3)) for j in range(3)] for i in range(3)]
    KnK = m(m(kx, [[Q(x) for x in r] for r in nu]), kx)
    return [[Q(w)**2*Q(eps[i][j]) + KnK[i][j] for j in range(3)] for i in range(3)]
