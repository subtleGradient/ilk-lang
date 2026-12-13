"""Comparison cone versus a fed common metric (AST-SPLIT.md, freeze 2065052). Exact Fractions.

Fed model: ℒ = √−g [ −e_c(h_g) − κ(t)F_g + ½c F_g² ],  h_g = Ψ g⁻¹ Ψᵀ,  t = det(Ψ η⁻¹ Ψᵀ),
g_μν = Ω(t)² [ η_μν + D(t) u_μ u_ν + β (u_μ E_ν + E_μ u_ν) ],  E_μ = F_μν u^ν,
u the η-normalized material velocity from the labels. e_c from law_coincident (I-A/I-B).
"""
from fractions import Fraction as Q

import law_coincident as lc
import law_edge as le
import law_finite as lf
import law_nonlinear as ln

ALPHA = ln.ALPHA


def det4(m):
    def minor(r, c):
        return [[m[i][j] for j in range(4) if j != c] for i in range(4) if i != r]
    return sum((m[0][j]*ln.det3(minor(0, j))*(1 if j % 2 == 0 else -1) for j in range(4)), le.const(0))


def inv4(m, d):
    def minor(r, c):
        return [[m[i][j] for j in range(4) if j != c] for i in range(4) if i != r]
    return [[ln.det3(minor(j, i))*((1 if (i + j) % 2 == 0 else -1)) / d for j in range(4)] for i in range(4)]


def lagrangian(v, k, bg, row, kappa=(1, 0, 0), D=(0, 0, 0), Om2=(1, 0, 0), beta=0, c=0, sqrt_mg=None,
               metric_u="dynamic"):
    """Jet of ℒ at speed v along k̂ (rest backgrounds). sqrt_mg: exact √(−det g) at the background."""
    v = Q(v)
    kl = [-v] + [Q(x) for x in k]
    z = [le.var(i) for i in range(le.NV)]
    zeta, a = z[0:3], [z[6]] + z[3:6]
    eta = [-1, 1, 1, 1]
    Psi = [[le.const(bg.Psi0[A][mu]) + zeta[A]*kl[mu] for mu in range(4)] for A in range(3)]
    h_eta = [[sum((Psi[A][mu]*Psi[B][mu]*eta[mu] for mu in range(4)), le.const(0)) for B in range(3)]
             for A in range(3)]
    t = ln.det3(h_eta)
    t0 = bg.s0**2
    # Material velocity: Ψ_A0 + Σ_i Ψ_Ai a_i = 0, u = n(1, a), η-normalized.
    Pm = [[Psi[A][i] for i in (1, 2, 3)] for A in range(3)]
    Pinv, _ = le.adj_inv(Pm)
    av = [-sum((Pinv[i][A]*Psi[A][0] for A in range(3)), le.const(0)) for i in range(3)]
    n = le.powv(1 - sum((x*x for x in av), le.const(0)), Q(-1, 2), Q(1))
    uu = [n] + [n*x for x in av]                       # u^μ
    ul = [uu[0]*(-1)] + uu[1:]                         # u_μ
    F0 = [[Q(0)]*4 for _ in range(4)]
    for i in range(3):
        F0[0][i + 1], F0[i + 1][0] = bg.E0[i], -bg.E0[i]
    for (i, j), b in zip(((2, 3), (3, 1), (1, 2)), bg.B0):
        F0[i][j], F0[j][i] = b, -b
    F = [[a[nu]*kl[mu] - a[mu]*kl[nu] + F0[mu][nu] for nu in range(4)] for mu in range(4)]
    if metric_u not in ("dynamic", "fixed"):
        raise ValueError(metric_u)
    if metric_u == "fixed":                            # external rest frame u0 = ∂_t (preferred frame)
        uu = [le.const(1), le.const(0), le.const(0), le.const(0)]
        ul = [le.const(-1), le.const(0), le.const(0), le.const(0)]
    E = [sum((F[mu][nu]*uu[nu] for nu in range(4)), le.const(0)) for mu in range(4)]
    Dj = lc.taylor(t, t0, D)
    W = lc.taylor(t, t0, Om2)
    g = [[(le.const(eta[mu] if mu == nu else 0) + Dj*ul[mu]*ul[nu] + (ul[mu]*E[nu] + E[mu]*ul[nu])*Q(beta))*W
          for nu in range(4)] for mu in range(4)]
    dg = det4(g)
    gi = inv4(g, dg)
    if sqrt_mg is None or sqrt_mg <= 0:
        raise ValueError("give the exact background √(−det g)")
    assert -dg.c == Q(sqrt_mg)**2, (dg.c, sqrt_mg)
    sg = le.powv(-dg, Q(1, 2), Q(sqrt_mg))
    h = [[sum((Psi[A][mu]*gi[mu][nu]*Psi[B][nu] for mu in range(4) for nu in range(4)), le.const(0))
          for B in range(3)] for A in range(3)]
    A_, B_, C_ = lc.material(row)
    tr = h[0][0] + h[1][1] + h[2][2]
    tr2 = sum((h[i][j]*h[j][i] for i in range(3) for j in range(3)), le.const(0))
    e = ln.det3(h)*A_ + tr*B_ + (tr*tr - tr2)*(C_/2)
    Fg = sum((gi[m][p]*gi[nn][q]*F[m][nn]*F[p][q] for m in range(4) for nn in range(4)
              for p in range(4) for q in range(4) if F[m][nn].c or any(F[m][nn].g)), le.const(0))*Q(1, 4)
    K = lc.taylor(t, t0, kappa)
    return sg*(-e - K*Fg + Fg*Fg*(Q(c)/2))


def block(v, k, bg, row, pol, **kw):
    """{ζ_L, a_pol} block of P(v): (D_m, X, D_f)."""
    M = lagrangian(v, k, bg, row, **kw).H
    P0 = [r[1:4] for r in bg.Psi0]
    zl = [sum(P0[A][i]*Q(k[i]) for i in range(3)) for A in range(3)] + [Q(0)]*4
    ap = [Q(0)]*3 + [Q(x) for x in pol] + [Q(0)]
    return lc.congruent(M, zl, zl), lc.congruent(M, zl, ap), lc.congruent(M, ap, ap)


def count_in(p, lo, hi):
    """Distinct real roots of p in (lo, hi); endpoint roots excluded."""
    p = lf.trim(p)
    g = lf.pgcd(p, lf.deriv(p))
    q = lf.pdivmod(p, g)[0]
    for r in (Q(lo), Q(hi)):
        while lf.peval(q, r) == 0:                     # exclude endpoint roots (e.g. exact luminal modes)
            q = lf.pdivmod(q, [-r, Q(1)])[0]
    st = lf.sturm(q)
    return lf.changes(st, Q(lo)) - lf.changes(st, Q(hi))


def char_poly_coincident(k, bg, row, **kw):
    xs = [Q(i) for i in range(13)]
    return lf.interpolate(xs, [ln.det(le.temporal(lc.P(x, k, bg, row, **kw))) for x in xs])


def pythag(root_a, m):
    """x, y with root_a² + x² = y² (rational): x = root_a(m²−1)/(2m)."""
    m = Q(m)
    return root_a*(m*m - 1)/(2*m), root_a*(m*m + 1)/(2*m)


def fresnel(k1, k2):
    """Normal incidence for ℒ = κ(E² − B²)/2: E and H = κB continuous, unit speed both sides."""
    k1, k2 = Q(k1), Q(k2)
    r = (k1 - k2)/(k1 + k2)
    tau = 2*k1/(k1 + k2)
    return r, tau


def oriented_mixing(row, electric, kappa1, beta):
    """Exact coefficient of signed load in X at v=1 (identity labels, transverse E_y or B_z).

    For this slice ℒ=N/√H with H=1+β²E_rest² and N at most quadratic in F (c=0).
    H^(5/2) ∂ζ∂a ℒ has field degree ≤5; H(0)=1, H'(0)=0. Interpolate its odd part.
    """
    xs, ys = [], []
    for m in (2, 3, 4):
        x, y = pythag(Q(1), m)
        x /= Q(beta)
        for e in (x, -x):
            root = y if electric else Q(1)
            bg = le.iso(1, (0, e if electric else 0, 0), (0, 0, 0 if electric else e))
            X = block(1, (1, 0, 0), bg, row, (0, 1, 0), kappa=(ALPHA, kappa1, 0),
                      beta=beta, sqrt_mg=root)[1]
            xs.append(e)
            ys.append(root**5*X)
    return lf.peval(lf.deriv(lf.interpolate(xs, ys)), Q(0))
