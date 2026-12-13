"""Independent second-order expansion of the LAW-SLOPE action (freeze 78d4cde). Exact Fractions.

ℒ = −e(s) + I(s)X/2 − K(s)Y/2 + ½f_XX X² + f_XY XY + ½f_YY Y²,   X = E′², Y = B′²,
with E′, B′ in the frame of the material four-velocity u derived from the labels.
SC-1 with isotropic memory γ = I and heat χ: e = (m+χ)s + s²/2 + αs²Φ, Φ = (s^{2/3} tr h⁻¹ − 3)/2.
Signature −+++, c = 1. Background: identity labels at rest, s = 1, F_0y = E0.

Perturbation slots (constant first derivatives; the principal symbol only needs these):
  0 ξ_t  1 ξ_x    (ψ¹ = x + ξ, longitudinal label)
  2 η_t  3 η_x    (ψ² = y + η, transverse label)
  4 w_t  5 w_x    (δA_y, polarization ∥ E0)
  6 w2_t 7 w2_x   (δA_z, polarization ⟂ E0)
  8 e_x           (δF_0x: the Gauss/constraint direction, no time derivative of its own)
"""
from fractions import Fraction as Q

N = 9
ALPHA = Q(1, 137)


class Jet:
    """Second-order Taylor jet in N variables at 0: c + g·z + ½ zᵀHz."""

    def __init__(self, c, g=None, H=None):
        self.c = Q(c)
        self.g = g or [Q(0)]*N
        self.H = H or [[Q(0)]*N for _ in range(N)]

    @staticmethod
    def var(i, c=0):
        j = Jet(c)
        j.g[i] = Q(1)
        return j

    @staticmethod
    def of(x):
        return x if isinstance(x, Jet) else Jet(x)

    def __add__(self, o):
        o = Jet.of(o)
        return Jet(self.c + o.c, [a + b for a, b in zip(self.g, o.g)],
                   [[a + b for a, b in zip(r, s)] for r, s in zip(self.H, o.H)])

    __radd__ = __add__

    def __neg__(self):
        return self*(-1)

    def __sub__(self, o):
        return self + (-Jet.of(o))

    def __rsub__(self, o):
        return Jet.of(o) - self

    def __mul__(self, o):
        if not isinstance(o, Jet):
            o = Q(o)
            return Jet(self.c*o, [a*o for a in self.g], [[a*o for a in r] for r in self.H])
        g = [self.c*b + o.c*a for a, b in zip(self.g, o.g)]
        H = [[self.c*o.H[i][j] + o.c*self.H[i][j] + self.g[i]*o.g[j] + self.g[j]*o.g[i]
              for j in range(N)] for i in range(N)]
        return Jet(self.c*o.c, g, H)

    __rmul__ = __mul__

    def apply(self, f0, f1, f2):
        """f(self) from f, f′, f″ at self.c."""
        return Jet(f0, [f1*a for a in self.g],
                   [[f1*self.H[i][j] + f2*self.g[i]*self.g[j] for j in range(N)] for i in range(N)])

    def recip(self):
        c = self.c
        return self.apply(1/c, -1/c**2, 2/c**3)

    def __truediv__(self, o):
        return self*Jet.of(o).recip()

    def power_at_one(self, p):
        assert self.c == 1
        return self.apply(Q(1), Q(p), Q(p)*(Q(p) - 1))

    def sqrt_at_one(self):
        return self.power_at_one(Q(1, 2))


def taylor(j, coeffs):
    """f(s) = c0 + c1 δ + c2 δ²/2 with δ = s − 1 (exact polynomial; j.c must be 1)."""
    c0, c1, c2 = coeffs
    d = j - 1
    return Jet(c0) + d*c1 + d*d*(Q(c2)/2)


def det3(a):
    return (a[0][0]*(a[1][1]*a[2][2] - a[1][2]*a[2][1])
            - a[0][1]*(a[1][0]*a[2][2] - a[1][2]*a[2][0])
            + a[0][2]*(a[1][0]*a[2][1] - a[1][1]*a[2][0]))


def lagrangian(E0, m, Icoef, Kcoef, fXX=0, fXY=0, fYY=0, heat=0, frame=True):
    """Return the jet of ℒ. frame=False uses lab-frame E, B (control only)."""
    z = [Jet.var(i) for i in range(N)]
    xt, xx, et, ex_, wt, wx, w2t, w2x, Ex = z
    ginv = [-1, 1, 1, 1]
    Psi = [[xt, xx + 1, Jet(0), Jet(0)],
           [et, ex_, Jet(1), Jet(0)],
           [Jet(0), Jet(0), Jet(0), Jet(1)]]
    h = [[sum((Psi[a][mu]*Psi[b][mu]*ginv[mu] for mu in range(4)), Jet(0)) for b in range(3)]
         for a in range(3)]
    dh = det3(h)
    s = dh.sqrt_at_one()
    # tr h⁻¹ = sum of principal 2×2 minors / det
    minors = (h[1][1]*h[2][2] - h[1][2]*h[2][1]) + (h[0][0]*h[2][2] - h[0][2]*h[2][0]) \
        + (h[0][0]*h[1][1] - h[0][1]*h[1][0])
    phi = (s.power_at_one(Q(2, 3))*(minors/dh) - 3)*Q(1, 2)
    e = s*(Q(m) + heat) + s*s*Q(1, 2) + s*s*phi*ALPHA
    # Material velocity: Ψ u = 0, u⁰ = n.
    a1 = -xt/(xx + 1)
    a2 = -et - ex_*a1
    n = (1 - a1*a1 - a2*a2).power_at_one(Q(-1, 2))
    u = [n, n*a1, n*a2, Jet(0)] if frame else [Jet(1), Jet(0), Jet(0), Jet(0)]
    F = [[Jet(0)]*4 for _ in range(4)]

    def put(i, j, v):
        F[i][j] = v
        F[j][i] = -v
    put(0, 1, Ex)
    put(0, 2, wt + E0)
    put(0, 3, w2t)
    put(1, 2, wx)
    put(1, 3, w2x)
    Ep = [sum((F[mu][nu]*u[nu] for nu in range(4)), Jet(0)) for mu in range(4)]
    X = sum((Ep[mu]*Ep[mu]*ginv[mu] for mu in range(4)), Jet(0))
    FF = sum((F[mu][nu]*F[mu][nu]*(ginv[mu]*ginv[nu]) for mu in range(4) for nu in range(4)), Jet(0))
    Y = X + FF*Q(1, 2)                      # F:F = 2(B′² − E′²)
    I, K = taylor(s, Icoef), taylor(s, Kcoef)
    return (-e + I*X*Q(1, 2) - K*Y*Q(1, 2) + X*X*(Q(fXX)/2) + X*Y*Q(fXY) + Y*Y*(Q(fYY)/2))


FIELDS = {"xi": (0, 1), "eta": (2, 3), "w": (4, 5), "w2": (6, 7)}


def symbol(L, v2, fields=("xi", "eta", "w", "w2")):
    """Action principal form at phase speed² v2, with the speed's sign folded in.

    For ℒ₂ = ½zᵀHz and a plane wave, z_t = −v·amp, z_x = amp. Diagonal entries use v², and
    off-diagonal entries are odd in v, so they are returned as (even part, part ∝ v)."""
    H = L.H
    out = {}
    for a in fields:
        for b in fields:
            ta, xa = FIELDS[a]
            tb, xb = FIELDS[b]
            even = H[ta][tb]*v2 + H[xa][xb]          # (−v)(−v) and 1·1
            odd = -(H[ta][xb] + H[xa][tb])           # coefficient of v
            out[a, b] = (even, odd)
    return out


def det2(sym, a, b, v2):
    """det of the a–b block at speed² v2: (off-diagonal)² = odd²·v2 when the even parts vanish."""
    (paa, oaa), (pbb, obb), (pab, oab) = sym[a, a], sym[b, b], sym[a, b]
    assert oaa == 0 and obb == 0 and pab == 0
    return paa*pbb - oab*oab*v2


def block_quadratic(L, a="xi", b="w"):
    """D(u) = det of the a–b block as a quadratic in u = v²: coefficients (A2, A1, A0)."""
    H = L.H
    ta, xa = FIELDS[a]
    tb, xb = FIELDS[b]
    Aa, Ca = H[ta][ta], -H[xa][xa]
    Ab, Cb = H[tb][tb], -H[xb][xb]
    assert H[ta][tb] == 0 and H[xa][xb] == 0, "even mixed terms present"
    mix = -(H[ta][xb] + H[xa][tb])
    # (Aa u − Ca)(Ab u − Cb) − mix² u
    return Aa*Ab, -(Aa*Cb + Ab*Ca) - mix*mix, Ca*Cb


def causal_quadratic(coeffs):
    """True iff both roots u = v² of a u² + b u + c are real and in [0, 1] (a > 0):
    hyperbolic (real speeds) and causal."""
    a, b, c = coeffs
    assert a > 0
    disc = b*b - 4*a*c
    return disc >= 0 and a + b + c >= 0 and -b <= 2*a and c >= 0 and -b >= 0
