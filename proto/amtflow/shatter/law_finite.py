"""Finite-field characteristics, static energy and rest-solution checks (LAW-FINITE.md, freeze edfe299).

Model as law_nonlinear: ℒ = −e(s) − αs²F + ½c_FF F² + c_FG FG + ½c_GG G². Exact Fractions throughout.
Run `python law_finite.py` for the scan report.
"""
from fractions import Fraction as Q
from itertools import combinations
import sys

import law_nonlinear as ln

ALPHA = ln.ALPHA


# ---------- exact polynomials (coefficient lists, low → high) ----------

def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def pmul(a, b):
    out = [Q(0)]*(len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x*y
    return trim(out)


def pdivmod(a, b):
    a, b = trim(a), trim(b)
    q = [Q(0)]*max(len(a) - len(b) + 1, 0)
    r = list(a)
    while len(trim(r)) >= len(b) and trim(r):
        r = trim(r)
        f = r[-1]/b[-1]
        d = len(r) - len(b)
        q[d] = f
        for i, y in enumerate(b):
            r[i + d] -= f*y
    return trim(q), trim(r)


def deriv(p):
    return trim([i*c for i, c in enumerate(p)][1:])


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, pdivmod(a, b)[1]
    return [c/a[-1] for c in a]


def peval(p, x):
    out = Q(0)
    for c in reversed(p):
        out = out*x + c
    return out


def interpolate(xs, ys):
    """Exact Newton interpolation, returned in monomial form."""
    n = len(xs)
    coef = list(ys)
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1])/(xs[i] - xs[i - j])
    poly = [coef[n - 1]]
    for i in range(n - 2, -1, -1):
        poly = pmul(poly, [-xs[i], Q(1)]) if trim(poly) else []
        poly = (poly or [Q(0)])
        poly[0] += coef[i]
    return trim(poly)


def sturm(p):
    seq = [p, deriv(p)]
    while trim(seq[-1]):
        r = pdivmod(seq[-2], seq[-1])[1]
        if not r:
            break
        seq.append([-c for c in r])
    return [s for s in seq if s]


def changes(seq, x):
    """Sign changes at x (x = ±inf allowed)."""
    vals = []
    for s in seq:
        if x == "inf":
            v = s[-1]
        elif x == "-inf":
            v = s[-1]*(-1)**(len(s) - 1)
        else:
            v = peval(s, x)
        if v != 0:
            vals.append(v > 0)
    return sum(1 for a, b in zip(vals, vals[1:]) if a != b)


def multiplicity(p, r):
    n = 0
    while p and peval(p, r) == 0:
        p = pdivmod(p, [-r, Q(1)])[0]
        n += 1
    return n, p


def root_report(p):
    """Distinct-root census of p: real count, roots beyond ±1, multiplicities at 0, ±1."""
    p = trim(p)
    g = pgcd(p, deriv(p))
    q = pdivmod(p, g)[0]                                  # square-free, same distinct roots
    mult = {r: multiplicity(p, Q(r))[0] for r in (0, 1, -1)}
    qq = q
    for r in (0, 1, -1):
        if peval(qq, Q(r)) == 0:
            qq = pdivmod(qq, [-Q(r), Q(1)])[0]
    st = sturm(qq) if len(qq) > 1 else [qq]
    real = (changes(st, "-inf") - changes(st, "inf")) if len(qq) > 1 else 0
    above = changes(st, Q(1)) - changes(st, "inf") if len(qq) > 1 else 0
    below = changes(st, "-inf") - changes(st, Q(-1)) if len(qq) > 1 else 0
    special = sum(1 for r in (0, 1, -1) if mult[r])
    distinct = len(q) - 1
    return dict(degree=len(p) - 1, distinct=distinct, real=real + special,
                hyperbolic=(real + special == distinct), above=above, below=below,
                mult=mult, repeated=len(g) - 1)


# ---------- characteristics ----------

def char_poly(k, E0, B0, m, cs):
    xs = [Q(i) for i in range(13)]
    ys = [ln.det(ln.temporal(ln.principal_form(x, k, E0, B0, m, *cs))) for x in xs]
    return interpolate(xs, ys)


def rank(M):
    M = [list(map(Q, r)) for r in M]
    rk, rows, cols = 0, len(M), len(M[0])
    for c in range(cols):
        p = next((r for r in range(rk, rows) if M[r][c] != 0), None)
        if p is None:
            continue
        M[rk], M[p] = M[p], M[rk]
        for r in range(rows):
            if r != rk and M[r][c] != 0:
                f = M[r][c]/M[rk][c]
                M[r] = [x - f*y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk


def kernel_dim(k, E0, B0, m, cs, v):
    return 6 - rank(ln.temporal(ln.principal_form(v, k, E0, B0, m, *cs)))


# ---------- static energy ----------

class Jet:
    """c + g·z + ½zᵀHz in n variables."""

    def __init__(self, n, c, g=None, H=None):
        self.n, self.c = n, Q(c)
        self.g = g or [Q(0)]*n
        self.H = H or [[Q(0)]*n for _ in range(n)]

    def lift(self, x):
        return x if isinstance(x, Jet) else Jet(self.n, x)

    def __add__(self, o):
        o = self.lift(o)
        return Jet(self.n, self.c + o.c, [a + b for a, b in zip(self.g, o.g)],
                   [[a + b for a, b in zip(r, s)] for r, s in zip(self.H, o.H)])

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, o):
        return self + (-self.lift(o))

    def __rsub__(self, o):
        return self.lift(o) - self

    def __mul__(self, o):
        n = self.n
        if not isinstance(o, Jet):
            o = Q(o)
            return Jet(n, self.c*o, [a*o for a in self.g], [[a*o for a in r] for r in self.H])
        return Jet(n, self.c*o.c, [self.c*b + o.c*a for a, b in zip(self.g, o.g)],
                   [[self.c*o.H[i][j] + o.c*self.H[i][j] + self.g[i]*o.g[j] + self.g[j]*o.g[i]
                     for j in range(n)] for i in range(n)])

    __rmul__ = __mul__

    def apply(self, f0, f1, f2):
        n = self.n
        return Jet(n, f0, [f1*a for a in self.g],
                   [[f1*self.H[i][j] + f2*self.g[i]*self.g[j] for j in range(n)] for i in range(n)])

    def recip(self):
        c = self.c
        return self.apply(1/c, -1/c**2, 2/c**3)

    def __truediv__(self, o):
        return self*self.lift(o).recip()

    def pow1(self, p):
        assert self.c == 1
        p = Q(p)
        return self.apply(Q(1), p, p*(p - 1))


def static_lagrangian_jet(k, E0, B0, m, cs):
    """Jet of ℒ in (δE[3], δB[3], ζ′[3]) for a static plane perturbation along k̂ (rest, s = 1)."""
    n = 9
    z = []
    for i in range(n):
        j = Jet(n, 0)
        j.g[i] = Q(1)
        z.append(j)
    dE, dB, zeta = z[0:3], z[3:6], z[6:9]
    kl = [Q(0)] + [Q(x) for x in k]
    one, zero = Jet(n, 1), Jet(n, 0)
    Psi = [[(one if mu == A + 1 else zero) + zeta[A]*kl[mu] for mu in range(4)] for A in range(3)]
    ginv = [-1, 1, 1, 1]
    h = [[sum((Psi[A][mu]*Psi[B][mu]*ginv[mu] for mu in range(4)), zero) for B in range(3)] for A in range(3)]
    dh = ln.det3(h)
    s = dh.pow1(Q(1, 2))
    minors = (h[1][1]*h[2][2] - h[1][2]*h[2][1]) + (h[0][0]*h[2][2] - h[0][2]*h[2][0]) \
        + (h[0][0]*h[1][1] - h[0][1]*h[1][0])
    phi = (s.pow1(Q(2, 3))*(minors/dh) - 3)*Q(1, 2)
    e = s*Q(m) + s*s*Q(1, 2) + s*s*phi*ALPHA
    E = [dE[i] + Q(E0[i]) for i in range(3)]
    B = [dB[i] + Q(B0[i]) for i in range(3)]
    dot = lambda x, y: sum((p*q for p, q in zip(x, y)), zero)
    F = (dot(B, B) - dot(E, E))*Q(1, 2)
    G = dot(E, B)
    cFF, cFG, cGG = (Q(c) for c in cs)
    return -e - s*s*ALPHA*F + F*F*(cFF/2) + F*G*cFG + G*G*(cGG/2)


def static_lagrangian_hessian(k, E0, B0, m, cs):
    return static_lagrangian_jet(k, E0, B0, m, cs).H


def static_lagrangian_gradient(k, E0, B0, m, cs):
    return static_lagrangian_jet(k, E0, B0, m, cs).g


def inverse(M):
    n = len(M)
    A = [list(map(Q, r)) + [Q(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        piv = A[c][c]
        A[c] = [x/piv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [x - f*y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]


def static_energy_hessian(k, E0, B0, m, cs):
    """Hessian of H(D, B, ζ′) on δD ⟂ k̂, δB ⟂ k̂, all ζ′ (7×7), and ℒ_EE. None if ℒ_EE singular."""
    L = static_lagrangian_hessian(k, E0, B0, m, cs)
    LEE = [r[0:3] for r in L[0:3]]
    if ln.det(LEE) == 0:
        return None, LEE
    inv = inverse(LEE)
    LEX = [r[3:9] for r in L[0:3]]
    LXX = [r[3:9] for r in L[3:9]]
    mul = lambda A, B: [[sum(A[i][t]*B[t][j] for t in range(len(B))) for j in range(len(B[0]))]
                        for i in range(len(A))]
    tr = lambda A: [list(r) for r in zip(*A)]
    HDD = inv
    HDX = [[-x for x in r] for r in mul(inv, LEX)]
    HXX = [[-a + b for a, b in zip(r1, r2)] for r1, r2 in zip(LXX, mul(tr(LEX), mul(inv, LEX)))]
    full = [HDD[i] + HDX[i] for i in range(3)] + [tr(HDX)[i] + HXX[i] for i in range(6)]
    t1, t2 = ln.transverse_basis(k)
    vec = lambda block, v: [Q(0)]*block + [Q(x) for x in v] + [Q(0)]*(6 - block)
    basis = [vec(0, t1), vec(0, t2), vec(3, t1), vec(3, t2)]
    basis += [[Q(0)]*6 + [Q(int(i == j)) for j in range(3)] for i in range(3)]
    R = [[sum(u[i]*full[i][j]*w[j] for i in range(9) for j in range(9)) for w in basis] for u in basis]
    return R, LEE


# ---------- scan ----------

def choices(m):
    nd = ln.need(m)
    return {"edge": (nd, 0, 0), "interior": (2*nd, 0, nd), "none": (0, 0, 0)}


def backgrounds(e):
    return {"magnetic": ((0, 0, 0), (0, 0, e)), "electric": ((e, 0, 0), (0, 0, 0)),
            "crossed null": ((e, 0, 0), (0, e, 0)), "generic oblique": ((e, 2*e, 0), (2*e, 0, e))}


DIRS = [(1, 0, 0), (0, 0, 1), (0, 0, -1), (Q(3, 5), Q(4, 5), 0), (Q(4, 5), 0, Q(3, 5)),
        (Q(2, 7), Q(3, 7), Q(6, 7)), (Q(-2, 3), Q(1, 3), Q(2, 3))]
EPSILONS = (Q(1, 10), Q(1, 2), Q(1), Q(2), Q(3), Q(5))


def scan(out=sys.stdout):
    rows = []
    for m in (Q(1, 2), Q(1)):
        for cname, cs in choices(m).items():
            for bname, _ in backgrounds(1).items():
                for e in EPSILONS:
                    E0, B0 = backgrounds(e)[bname]
                    bad_h, bad_c, static_bad = [], [], []
                    for k in DIRS:
                        rep = root_report(char_poly(k, E0, B0, m, cs))
                        if not rep["hyperbolic"]:
                            bad_h.append(k)
                        if rep["above"] or rep["below"]:
                            bad_c.append(k)
                        R, LEE = static_energy_hessian(k, E0, B0, m, cs)
                        if R is None or not ln.psd(R):
                            static_bad.append(k)
                    row = (str(m), cname, bname, str(e), len(bad_h), len(bad_c), len(static_bad))
                    rows.append(row)
                    print(*row, sep="\t", file=out, flush=True)
    return rows


if __name__ == "__main__":
    print("m\tchoice\tbackground\teps\tnon-hyperbolic dirs\tsuperluminal dirs\tstatic non-min dirs")
    scan()
