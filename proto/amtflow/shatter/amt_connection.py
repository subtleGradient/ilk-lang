"""Exact local affine equations for the packet in AMT-CHANNELS.

All derivatives, Γ and T include a factor ℓ; J is divided by P_c.
A connection is keyed by (output, derivative, transported index).
"""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product

import amt_channels as a
from amt_channels_check import alpha, c, delta, ell, m, packet, scale, zero


I = range(4)
ETA = (-1, 1, 1, 1)
K = delta**2/(alpha*c**2)
EPS = alpha*delta/c
PROFILES = {
    "affine": ((1, 1, 0), zero),         # p=z, g=0 at z=1
    "constant": ((Q(3, 5), Q(4, 5), Q(-3, 5)), zero),  # p=sin z
    "rest": (zero, zero),
}


class Jet:
    def __init__(self, profile, orientation, sign, zeta=Q(1), w=Q(1)):
        """orientation +1: PP/L6, -1: modular. sign selects the wave pair."""
        if orientation not in (-1, 1) or sign not in (-1, 1):
            raise ValueError("orientation and wave sign must be ±1")
        if profile in ("cross", "right"):
            right = (zeta**2, 2*zeta, 2)
            left = (w**3, 3*w**2, 6*w) if profile == "cross" else zero
        else:
            if (zeta, w) != (1, 1):
                raise ValueError("control defined at one event only")
            right, left = PROFILES[profile]
        right, left = scale(delta, right), scale(delta, left)
        z, dz = packet(sign, right, left)
        self.q = q = z.q
        self.dq = tuple(ell*d.q for d in dz)
        self.s = (-q, 1/q, 1/q, 1/q)
        self.inv = tuple(1/x for x in self.s)
        self.ds = tuple((-d, -d/q**2, -d/q**2, -d/q**2) for d in self.dq)

        def skew(d, factor):
            oriented = scale(orientation*factor, d.omega)
            return a.skew(m, a.Channels(d.q, scale(factor, d.slip), oriented))

        self.a = skew(z, 1)
        self.da = tuple(skew(d, ell) for d in dz)

        # Build the FULL Clebsch wedge from λ's spacetime gradient and
        # Hessian independently of the slip slots in U_hat. β = y.
        def wedge(dt, dx):
            dl = (dt, dx, 0, 0)
            db = (0, 0, 1, 0)
            return a.matrix(lambda i, j: -orientation*alpha/c*(dl[i]*db[j]-dl[j]*db[i]))

        self.w = wedge(sign*(left[1]-right[1]), sign*(left[1]+right[1]))
        tt = sign*(left[2]+right[2])
        tx = sign*(left[2]-right[2])
        self.dw = (wedge(tt, tx), wedge(tx, tt), wedge(0, 0), wedge(0, 0))

    def lc(self, r, i, j):
        return self.inv[r]/2 * ((self.ds[i][j] if j == r else 0)
                                + (self.ds[j][i] if i == r else 0)
                                - (self.ds[r][i] if i == j else 0))

    def lower_part(self, part):
        """Unit-coefficient terms, so no boundary coefficient needs guessing."""
        u = a.matrix(lambda i, j: self.s[i] if i == j else self.a[i][j])
        du = tuple(a.matrix(lambda i, j: self.ds[r][i] if i == j else self.da[r][i][j])
                   for r in I)
        if part == "linear":
            return a.combine(1, u, -1, a.ETA), du
        if part == "U":
            return u, du
        if part == "PP":
            f = a.contract(u, u) - 4
            return (a.matrix(lambda i, j: f*u[i][j]),
                    tuple(a.combine(f, d, 2*a.contract(u, d), u) for d in du))
        if part == "modular":
            def mul(x, y):
                return a.matrix(lambda i, j: sum(x[i][b]*ETA[b]*y[b][j] for b in I))

            return (a.combine(1, mul(u, u), -1, a.ETA),
                    tuple(a.combine(1, mul(d, u), 1, mul(u, d)) for d in du))
        raise ValueError(part)

    def current(self, lift="eta", part="linear"):
        """Return J and its partial divergence, differentiating the lift too."""
        upper = {"eta": ETA, "S": self.inv, "raw": (1,)*4}[lift]
        low, dl = self.lower_part(part)
        current = a.matrix(lambda i, j: upper[i]*upper[j]*low[i][j])

        def derivative(i, j):
            du = dl[i][i][j]
            if lift == "S":
                du -= low[i][j]*(self.ds[i][i]*upper[i] + self.ds[i][j]*upper[j])
            return upper[i]*upper[j]*du

        return current, tuple(sum(derivative(i, j) for i in I) for j in I)


def torsion_rows(p, law, wedge=False):
    """24 equations T = grad C. PP uses Γ itself on the RHS."""
    if law not in ("PP-S", "PP-eta", "Lean", "raised-partial"):
        raise ValueError(law)
    if law in ("Lean", "raised-partial"):
        wedge = True
    field, df = (p.w, p.dw) if wedge else (p.a, p.da)
    for r in I:
        factor = {"PP-S": p.inv[r], "PP-eta": ETA[r], "Lean": 1, "raised-partial": ETA[r]}[law]
        for i, j in combinations(I, 2):
            terms = [(1, (r, i, j)), (-1, (r, j, i))]
            if law.startswith("PP"):
                for b in I:
                    terms.append((factor*field[b][j], (b, r, i)))
                    terms.append((factor*field[i][b], (b, r, j)))
            yield terms, factor*df[r][i][j]


def closure_rows(p, closure):
    """Two distinct choices, or impose both to test total antisymmetry."""
    if closure not in ("metric", "half", "both", "free"):
        raise ValueError(closure)
    for i in I:
        for r, j in combinations_with_replacement(I, 2):
            if closure in ("metric", "both"):  # ∇_i S_rj = 0
                yield [(p.s[j], (j, i, r)), (p.s[r], (r, i, j))], p.ds[i][r] if r == j else 0
            if closure in ("half", "both"):  # Γ^i_(rj) = LC^i_rj
                yield [(1, (i, r, j)), (1, (i, j, r))], 2*p.lc(i, r, j)


def conservation_rows(p, lift="eta"):
    j, partial = p.current(lift)
    for r in I:
        terms = []
        for i, b in product(I, repeat=2):
            terms.append((j[b][r], (i, i, b)))
            terms.append((j[i][b], (r, i, b)))
        yield terms, -partial[r]


def volume_rows(p):
    """PP §5.1 trace only, not the trace in ∇·J."""
    for b in I:
        yield [(1, (i, b, i)) for i in I], -p.dq[b]/p.q


def solve(rows):
    """Exact sparse elimination. No representative picked for a free connection."""
    pivots = {}
    consistent = True
    for terms, rhs in rows:
        row = {}
        for value, key in terms:
            if value:
                row[key] = row.get(key, 0) + Q(value)
        while row:
            i = min(row)
            value = row.pop(i)
            if not value:
                continue
            if i not in pivots:
                pivots[i] = {k: x/value for k, x in row.items() if x}, rhs/value
                break
            coeff, target = pivots[i]
            for k, x in coeff.items():
                row[k] = row.get(k, 0) - value*x
            rhs -= value*target
        else:
            if rhs:
                consistent = False
    gamma = None
    if consistent and len(pivots) == 64:
        gamma = {}
        for i in sorted(pivots, reverse=True):
            coeff, target = pivots[i]
            gamma[i] = target - sum(x*gamma[k] for k, x in coeff.items())
    return len(pivots), consistent, gamma


def divergence(p, gamma, lift="eta", part="linear"):
    """Direct contraction, no trace substitution or symmetry of the current."""
    j, partial = p.current(lift, part)
    return tuple(partial[r] + sum(gamma[i, i, b]*j[b][r] + gamma[r, i, b]*j[i][b]
                                  for i, b in product(I, repeat=2)) for r in I)


def connection(p, law, closure):
    rank, consistent, gamma = solve((*torsion_rows(p, law), *closure_rows(p, closure)))
    if gamma is None:
        raise ArithmeticError((law, closure, rank, consistent))
    return gamma


def quadratic(p, law, closure):
    """Known O(δ²) divergence from the leading wave; omit unknown ∂A₂.

    Compute K₁ explicitly from T₁ at S=η, independently of elimination.
    Return the time and normal parts, including δ².
    """
    def torsion(r, i, j):
        # Lower first index with η. Lean's partial was not raised.
        if law == "Lean":
            return ETA[r]*p.dw[r][i][j]
        if law == "raised-partial":
            return p.dw[r][i][j]
        return p.da[r][i][j]

    def contortion(r, i, j):
        t = torsion(r, i, j)
        if closure == "metric":
            t += torsion(j, r, i)-torsion(i, j, r)
        return Q(ETA[r]*t, 2)

    skew = a.transform(a.ETA, p.a)
    return tuple(-p.dq[r] + sum(contortion(i, i, j)*skew[j][r] + contortion(r, i, j)*skew[i][j]
                                for i, j in product(I, repeat=2)) for r in (0, 1))
