"""Spin currents and stress improvements for PP's skew field current. See AMT-SPIN-FLUX.md.

Exact Fractions. Units as AMT-JOINT-CURRENT: c = ρ_τ = 1, t_p = 1, so
ℓ = l_p = 1 and P_c = 1/2. x⁰ = t, first index transports. Fields come
from a Clebsch 4-potential a_μ = -α t_p λ ∂_μβ (+ ∂_μχ) with jets to third
order, so A = da and its first two derivatives are exact.
"""
from fractions import Fraction as Q
from typing import NamedTuple

import amt_joint_current as jc
import amt_wave_current as w

M, PC, ALPHA, KAPPA = jc.M, jc.PC, jc.ALPHA, jc.KAPPA
TP = Q(M.tp)
ELL = Q(M.c*M.tp)
ETA = jc.ETA
R4 = range(4)
# PP 275: P_c (4π l_p²) = c⁴/G, and t_p = l_p/c, so c⁴/(8πG) = P_c l_p²/2.
CHI_PP = PC*ELL**2/2


class Field(NamedTuple):
    a: tuple      # a_μ
    da: tuple     # da[μ][ν] = ∂_ν a_μ
    dda: tuple    # dda[μ][ν][ρ]
    ddda: tuple   # ddda[μ][ν][ρ][σ], or None after a remap


def tensor(rank, f):
    if rank == 1:
        return tuple(f(i) for i in R4)
    return tuple(tensor(rank-1, lambda *r, i=i: f(i, *r)) for i in R4)


def lam_jets(waves):
    """λ = Σ f(k·x): waves are (n, sense, (f, f′, f″, f‴)); sense +1 is
    (n·x - t)/ℓ, -1 is (n·x + t)/ℓ."""
    ks = [((-1 if s > 0 else 1)/ELL, *(Q(x)/ELL for x in n)) for n, s, _ in waves]
    jets = [f for _, _, f in waves]
    l0 = sum(f[0] for f in jets)
    l1 = tensor(1, lambda m: sum(f[1]*k[m] for f, k in zip(jets, ks)))
    l2 = tensor(2, lambda m, n: sum(f[2]*k[m]*k[n] for f, k in zip(jets, ks)))
    l3 = tensor(3, lambda m, n, r: sum(f[3]*k[m]*k[n]*k[r] for f, k in zip(jets, ks)))
    return l0, l1, l2, l3


def field(waves, pol):
    """Potential a = -α t_p λ dβ with β = pol·x, at the spatial origin (β = 0)."""
    l0, l1, l2, l3 = lam_jets(waves)
    eps = (0, *pol)
    s = -ALPHA*TP
    return Field(tuple(s*l0*eps[m] for m in R4),
                 tensor(2, lambda m, n: s*l1[n]*eps[m]),
                 tensor(3, lambda m, n, r: s*l2[n][r]*eps[m]),
                 tensor(4, lambda m, n, r, q: s*l3[n][r][q]*eps[m]))


def gauge(f, c1, c2, c3):
    """a → a + ∂χ with χ jets (∂χ, ∂∂χ, ∂∂∂χ). A is unchanged; third order dropped."""
    return Field(tuple(f.a[m]+c1[m] for m in R4),
                 tensor(2, lambda m, n: f.da[m][n]+c2[m][n]),
                 tensor(3, lambda m, n, r: f.dda[m][n][r]+c3[m][n][r]), None)


def remap_lambda(f, waves, c4):
    """Same-A remap (λ, β) → (λ, β + 2c₄λ): same Ω and A, R gains d(c₄λ²).
    It changes |R|, hence q: a different U, not a gauge (AMT-TOPOLOGY).
    Potential change χ = -α t_p c₄ λ²."""
    l0, l1, l2, l3 = lam_jets(waves)
    f1, f2, f3 = -2*ALPHA*TP*c4*l0, -2*ALPHA*TP*c4, 0
    return gauge(f, tensor(1, lambda m: f1*l1[m]),
                 tensor(2, lambda m, n: f2*l1[m]*l1[n] + f1*l2[m][n]),
                 tensor(3, lambda m, n, r: f3*l1[m]*l1[n]*l1[r]
                        + f2*(l2[m][n]*l1[r] + l2[m][r]*l1[n] + l2[n][r]*l1[m]) + f1*l3[m][n][r]))


def shear_beta(f, pol, c2):
    """Same-A remap (λ, β) → (λ + c₂β, β): same Ω and A, different q away from β = 0
    (AMT-TOPOLOGY). χ = -α t_p c₂ β²/2 (β = 0 here)."""
    eps = (0, *pol)
    zero1, zero3 = tensor(1, lambda m: 0), tensor(3, lambda m, n, r: 0)
    return gauge(f, zero1, tensor(2, lambda m, n: -ALPHA*TP*c2*eps[m]*eps[n]), zero3)


def add_fields(*fs):
    """Sum of potentials (e.g. two Clebsch pairs with different polarizations)."""
    def total(get, rank):
        return sf_sum([get(f) for f in fs], rank)
    third = None if any(f.ddda is None for f in fs) else total(lambda f: f.ddda, 4)
    return Field(total(lambda f: f.a, 1), total(lambda f: f.da, 2), total(lambda f: f.dda, 3), third)


def sf_sum(ts, rank):
    if rank == 1:
        return tuple(sum(t[i] for t in ts) for i in R4)
    return tuple(sf_sum([t[i] for t in ts], rank-1) for i in R4)


def spatial(x):
    """The rotation block x[i][j], i, j = 1..3, of a rank-2 face flux."""
    return tuple(tuple(x[i][j] for j in (1, 2, 3)) for i in (1, 2, 3))


def up(v):
    return tuple(ETA[i][i]*v[i] for i in R4)


def A_low(f):
    """A_μν = ∂_μ a_ν - ∂_ν a_μ."""
    return tensor(2, lambda m, n: f.da[n][m] - f.da[m][n])


def dA_low(f, r):
    return tensor(2, lambda m, n: f.dda[n][m][r] - f.dda[m][n][r])


def ddA_low(f, r, q):
    return tensor(2, lambda m, n: f.ddda[n][m][r][q] - f.ddda[m][n][r][q])


def upper(x):
    return w.raise2(x)


def div(dx):
    """dx[ρ] = ∂_ρ X with first index transported; returns ∂_ρ X^{ρ...}."""
    first = dx[0]
    if not isinstance(first[0], tuple):
        return sum(dx[r][r] for r in R4)
    if not isinstance(first[0][0], tuple):
        return tuple(sum(dx[r][r][n] for r in R4) for n in R4)
    return tensor(2, lambda n, q: sum(dx[r][r][n][q] for r in R4))


def shift(f, r):
    """The potential ∂_r a as a Field-like jet (one order lower)."""
    return Field(tuple(f.da[m][r] for m in R4),
                 tensor(2, lambda m, n: f.dda[m][n][r]),
                 None if f.ddda is None else tensor(3, lambda m, n, q: f.ddda[m][n][r][q]),
                 None)


# ---- currents (upper; first index transported) ----

def linear(x):
    return w.times(PC, upper(x))


def potential_spin(av):
    """S_a^{λαβ} = -2P_c(η^{λα} a^β - η^{λβ} a^α): ∂_λ S_a = -2P_c (da)^{αβ}."""
    au = up(av)
    return tensor(3, lambda l, p, q: -2*PC*(ETA[l][p]*au[q] - ETA[l][q]*au[p]))


def belinfante_linear(dav):
    """P_c A improved with S_a: P_c(∂^μa^ν + ∂^νa^μ - 2η^{μν}∂·a). Linear in ∂a."""
    g = tensor(2, lambda m, n: ETA[m][m]*ETA[n][n]*dav[n][m])   # ∂^μ a^ν
    trace = sum(ETA[r][r]*dav[r][r] for r in R4)
    return tensor(2, lambda m, n: PC*(g[m][n] + g[n][m] - 2*ETA[m][n]*trace))


def pp_spin(f, chi=CHI_PP):
    """PP 12.4 / L6 4613: s^{λμν} = (c⁴/8πG) ∇^λ A^{μν}, flat."""
    d = [upper(dA_low(f, r)) for r in R4]
    return tensor(3, lambda l, m, n: chi*ETA[l][l]*d[l][m][n])


def box(f):
    """□A^{μν} from third-order jets."""
    return tensor(2, lambda m, n: sum(ETA[r][r]*upper(ddA_low(f, r, r))[m][n] for r in R4))


def canonical(f, kappa=KAPPA):
    """Canonical Noether pair of L = -(κ/4) A:A with A = da (PP 6.1 Maxwell reading):
    T_c^{μν} = κ(A^{μα} ∂^ν a_α - η^{μν} A:A/4),  S_c^{λμν} = κ(A^{λμ}a^ν - A^{λν}a^μ)."""
    x = A_low(f)
    xu = upper(x)
    au = up(f.a)
    trace = Q(sum(x[i][j]*xu[i][j] for i in R4 for j in R4), 4)
    t = tensor(2, lambda m, n: kappa*(sum(xu[m][al]*ETA[n][n]*f.da[al][n] for al in R4)
                                      - ETA[m][n]*trace))
    s = tensor(3, lambda l, m, n: kappa*(xu[l][m]*au[n] - xu[l][n]*au[m]))
    return t, s


def canonical_derivative(f, r, kappa=KAPPA):
    """∂_r of (T_c, S_c) by the product rule."""
    x, dx = A_low(f), dA_low(f, r)
    xu, dxu = upper(x), upper(dx)
    au, dau = up(f.a), up(tuple(f.da[m][r] for m in R4))
    dtrace = Q(sum(2*x[i][j]*dxu[i][j] for i in R4 for j in R4), 4)
    t = tensor(2, lambda m, n: kappa*(sum(dxu[m][al]*ETA[n][n]*f.da[al][n]
                                          + xu[m][al]*ETA[n][n]*f.dda[al][n][r] for al in R4)
                                      - ETA[m][n]*dtrace))
    s = tensor(3, lambda l, m, n: kappa*(dxu[l][m]*au[n] + xu[l][m]*dau[n]
                                         - dxu[l][n]*au[m] - xu[l][n]*dau[m]))
    return t, s


def y_spin(dav):
    """Y^{ρλαβ} = η^{ρα}∂^λa^β - η^{λα}∂^ρa^β - η^{ρβ}∂^λa^α + η^{λβ}∂^ρa^α.
    ∂_ρ Y^{ρλαβ} is identically conserved: a spin current with zero divergence."""
    g = tensor(2, lambda m, n: ETA[m][m]*ETA[n][n]*dav[n][m])   # ∂^m a^n
    return tensor(4, lambda r, l, p, q: ETA[r][p]*g[l][q] - ETA[l][p]*g[r][q]
                  - ETA[r][q]*g[l][p] + ETA[l][q]*g[r][p])


def flux(normal, speed, x):
    """Outgoing N_μ X^{μ...} through a face moving at `speed` along unit `normal`."""
    nl = (-speed, *normal)
    return sum_first(nl, x)


def sum_first(nl, x):
    if not isinstance(x[0], tuple):
        return sum(nl[r]*x[r] for r in R4)
    if not isinstance(x[0][0], tuple):
        return tuple(sum(nl[r]*x[r][n] for r in R4) for n in R4)
    return tensor(2, lambda n, q: sum(nl[r]*x[r][n][q] for r in R4))


def levi(*idx):
    """ε^{0123} = +1."""
    if len(set(idx)) < 4:
        return 0
    perm = list(idx)
    sign = 1
    for i in range(4):
        while perm[i] != i:
            j = perm[i]
            perm[i], perm[j] = perm[j], perm[i]
            sign = -sign
    return sign


def dual_superpotential(fd, sign):
    """∂_ρ Ψ^{ρμν}, Ψ^{ρμν} = sign P_c ε^{μνρσ} ã_σ, from the dual potential jets fd."""
    return tensor(2, lambda m, n: sign*PC*sum(levi(m, n, r, q)*fd.da[q][r]
                                               for r in R4 for q in R4))
