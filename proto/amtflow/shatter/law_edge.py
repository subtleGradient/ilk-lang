"""Edge robustness under strain, shear and boosts (LAW-EDGE.md, freeze 027deb2). Exact Fractions.

ℒ = −e(s, Y) − αs²F + ½c_FF(s)F²   (c_FG = c_GG = 0: the edge ansatz),
e = ms + s²/2 + αs²Φ,  Φ = (tr γ⁻¹C − 3)/2,  C = s^{2/3}h⁻¹,  h = Ψg⁻¹Ψᵀ.
Background labels Ψ0 (3×4, rows = labels, cols = t,x,y,z) with s0 = √det h0 rational, and
s0^{2/3} rational (s0 = λ³). Amplitudes: 0..2 ζ′, 3..5 a′_i, 6 a′_0; ∂_μ q = k_μ q′, k_μ = (−v, k̂).
"""
from fractions import Fraction as Q

import law_finite as lf
import law_nonlinear as ln

ALPHA = ln.ALPHA
NV = 7


def var(i):
    j = lf.Jet(NV, 0)
    j.g[i] = Q(1)
    return j


def const(c):
    return lf.Jet(NV, c)


def powv(j, p, val):
    """j^p given val = (j.c)^p exactly."""
    p, c = Q(p), j.c
    return j.apply(val, p*val/c, p*(p - 1)*val/(c*c))


def adj_inv(h):
    """h⁻¹ via adjugate (jets)."""
    d = ln.det3(h)
    cof = [[None]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r = [x for x in range(3) if x != i]
            c = [x for x in range(3) if x != j]
            minor = h[r[0]][c[0]]*h[r[1]][c[1]] - h[r[0]][c[1]]*h[r[1]][c[0]]
            cof[i][j] = minor*(1 if (i + j) % 2 == 0 else -1)
    inv = [[cof[j][i]/d for j in range(3)] for i in range(3)]
    return inv, d


class Background:
    def __init__(self, Psi0, s0, lam, gamma_inv=None, E0=(0, 0, 0), B0=(0, 0, 0)):
        self.Psi0 = [[Q(x) for x in r] for r in Psi0]
        self.s0, self.lam = Q(s0), Q(lam)           # s0 = lam³
        assert self.s0 == self.lam**3
        self.gi = [[Q(x) for x in r] for r in (gamma_inv or [[1, 0, 0], [0, 1, 0], [0, 0, 1]])]
        self.E0, self.B0 = tuple(map(Q, E0)), tuple(map(Q, B0))
        ginv = [-1, 1, 1, 1]
        h0 = [[sum(self.Psi0[a][mu]*self.Psi0[b][mu]*ginv[mu] for mu in range(4)) for b in range(3)]
              for a in range(3)]
        assert ln.det(h0) == self.s0**2, "s0 must equal √det h0"

    def with_field(self, E0, B0):
        b = Background.__new__(Background)
        b.__dict__.update(self.__dict__)
        b.E0, b.B0 = tuple(map(Q, E0)), tuple(map(Q, B0))
        return b


def lagrangian(v, k, bg, m, c_taylor):
    """Jet of ℒ. c_taylor = (c0, c1, c2): c_FF(s) = c0 + c1(s−s0) + c2(s−s0)²/2."""
    v = Q(v)
    kl = [-v] + [Q(x) for x in k]
    z = [var(i) for i in range(NV)]
    zeta, a = z[0:3], [z[6]] + z[3:6]
    ginv = [-1, 1, 1, 1]
    Psi = [[const(bg.Psi0[A][mu]) + zeta[A]*kl[mu] for mu in range(4)] for A in range(3)]
    h = [[sum((Psi[A][mu]*Psi[B][mu]*ginv[mu] for mu in range(4)), const(0)) for B in range(3)]
         for A in range(3)]
    hinv, dh = adj_inv(h)
    s = powv(dh, Q(1, 2), bg.s0)
    s23 = powv(s, Q(2, 3), bg.lam**2)
    trY = sum((bg.gi[i][j]*hinv[j][i] for i in range(3) for j in range(3)), const(0))*s23
    phi = (trY - 3)*Q(1, 2)
    e = s*Q(m) + s*s*Q(1, 2) + s*s*phi*ALPHA
    F0 = [[Q(0)]*4 for _ in range(4)]
    for i in range(3):
        F0[0][i + 1], F0[i + 1][0] = bg.E0[i], -bg.E0[i]
    for (i, j), b in zip(((2, 3), (3, 1), (1, 2)), bg.B0):
        F0[i][j], F0[j][i] = b, -b
    Fm = [[a[nu]*kl[mu] - a[mu]*kl[nu] + F0[mu][nu] for nu in range(4)] for mu in range(4)]
    E = [Fm[0][i] for i in (1, 2, 3)]
    B = [Fm[2][3], Fm[3][1], Fm[1][2]]
    dot = lambda x, y: sum((p*q for p, q in zip(x, y)), const(0))
    F = (dot(B, B) - dot(E, E))*Q(1, 2)
    c0, c1, c2 = (Q(c) for c in c_taylor)
    d = s - bg.s0
    c = const(c0) + d*c1 + d*d*(c2/2)
    K = s*s*ALPHA
    return -e - K*F + c*F*F*Q(1, 2), K


def P(v, k, bg, m, c_taylor):
    return lagrangian(v, k, bg, m, c_taylor)[0].H


def temporal(M):
    return [r[:6] for r in M[:6]]


def char_poly(k, bg, m, c_taylor):
    xs = [Q(i) for i in range(13)]
    return lf.interpolate(xs, [ln.det(temporal(P(x, k, bg, m, c_taylor))) for x in xs])


def census(k, bg, m, c_taylor):
    return lf.root_report(char_poly(k, bg, m, c_taylor))


def need_dir(k, bg, m):
    """κᵀQ⁻¹κ at zero field on the null cone v = 1, in the rest frame of bg's labels."""
    bz = bg.with_field((0, 0, 0), (0, 0, 0))
    L, K = lagrangian(1, k, bz, m, (0, 0, 0))
    Qm = [r[0:3] for r in L.H[0:3]]
    kap = K.g[0:3]
    inv = lf.inverse(Qm)
    return sum(kap[i]*inv[i][j]*kap[j] for i in range(3) for j in range(3)), Qm


def need_iso(s, m):
    """Closed form for isotropic strain: 4α²s³/(m − 4αs/3), with first and second s-derivatives."""
    s, m, a = Q(s), Q(m), ALPHA
    N, N1, N2 = 4*a*a*s**3, 12*a*a*s**2, 24*a*a*s
    D, D1 = m - 4*a*s/3, -4*a/3
    f = N/D
    f1 = (N1*D - N*D1)/D**2
    f2 = (N2*D - N*0)/D**2 - 2*N1*D1/D**2 + 2*N*D1*D1/D**3
    return f, f1, f2


# ---- backgrounds ----

def iso(lam, E0=(0, 0, 0), B0=(0, 0, 0)):
    lam = Q(lam)
    return Background([[0, lam, 0, 0], [0, 0, lam, 0], [0, 0, 0, lam]], lam**3, lam, None, E0, B0)


def shear(gs, relaxed=False, E0=(0, 0, 0), B0=(0, 0, 0)):
    gs = Q(gs)
    Psi0 = [[0, 1, gs, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    h0 = [[1 + gs*gs, gs, 0], [gs, 1, 0], [0, 0, 1]]
    gi = h0 if relaxed else None                          # γ = C0 = h0⁻¹ ⇒ γ⁻¹ = h0
    return Background(Psi0, 1, 1, gi, E0, B0)


def boosted(lam=1, E0=(0, 0, 0), B0=(0, 0, 0)):
    """Material moving at β = 3/5 along x (γ_β = 5/4), optionally compressed by λ."""
    lam = Q(lam)
    return Background([[lam*Q(-3, 4), lam*Q(5, 4), 0, 0], [0, 0, lam, 0], [0, 0, 0, lam]],
                      lam**3, lam, None, E0, B0)
