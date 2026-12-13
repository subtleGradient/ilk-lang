"""Exact indexed controls for TENSOR-MIXED-ORDER (SymPy 1.14)."""

from itertools import combinations, product

import sympy as sp


indices = range(4)
sign = (-1, 1, 1, 1)
eta = sp.diag(*sign)
coords = sp.symbols("t x y z")
s, r, eps, h = sp.symbols("s r eps h")
f, g = sp.Function("f")(s), sp.Function("g")(r)
ds, dr, dy = map(sp.Matrix, ((1, -1, 0, 0), (1, 1, 0, 0), (0, 0, 1, 0)))
B = sp.zeros(4)
for i, j in combinations(indices, 2):
    B[i, j] = sp.Function(f"B{i}{j}")(*coords)
    B[j, i] = -B[i, j]


def d(a, expr):
    # Profiles use s=t-x and r=t+x; B and general D use chart coordinates.
    return (sp.diff(expr, coords[a]) + ds[a]*sp.diff(expr, s)
            + dr[a]*sp.diff(expr, r))


def equal(label, actual, expected=0):
    difference = sp.expand(actual - expected)
    if difference != 0:
        raise AssertionError(f"{label}: difference {difference}")


def connection(F, compatible):
    """Lower output first; middle index is derivative direction."""
    triples = list(product(indices, repeat=3))
    T = {(l, a, b): d(l, F[a, b]) for l, a, b in triples}
    K = {}
    for l, a, b in triples:
        K[l, a, b] = T[l, a, b]/2
        if compatible:
            K[l, a, b] += (T[b, l, a] - T[a, b, l])/2
    for l, a, b in triples:
        equal("torsion", K[l, a, b] - K[l, b, a], T[l, a, b])
        partner = K[b, a, l] if compatible else K[l, b, a]
        equal("K symmetry", K[l, a, b] + partner)
    return {(l, a, b): sign[l]*K[l, a, b] for l, a, b in triples}


def check(crossing):
    wave = f*ds + (g*dr if crossing else sp.zeros(4, 1))
    F = wave*dy.T - dy*wave.T
    D = sp.Function("D")(*coords) if crossing else sp.Function("D")(s)
    for a, b, c in combinations(indices, 3):
        equal("closure", d(a, F[b, c]) + d(b, F[c, a]) + d(c, F[a, b]))

    U = eta + eps*F + eps**2*(D*sp.eye(4) + B)
    raised = eta*U*eta
    invariant = sum(U[a, b]*raised[a, b] for a, b in product(indices, repeat=2))
    I = -8*f*g if crossing else 0
    equal("I2 vacuum", invariant.subs(eps, 0), 4)
    equal("I2 linear", invariant.expand().coeff(eps, 1))
    equal("I2 quadratic", invariant.expand().coeff(eps, 2), 4*D + I)
    Bup = eta*B*eta
    skew = [sum(d(a, Bup[a, b]) for a in indices) for b in indices]
    equal("double divergence B", sum(d(b, skew[b]) for b in indices))

    for strength in (0, h):
        stress = raised - eta + strength*(invariant - 4)*raised
        first, second = (stress.applyfunc(lambda x: x.expand().coeff(eps, n))
                         for n in (1, 2))
        for b in indices:
            equal("first divergence", sum(d(a, first[a, b]) for a in indices))
        for compatible in (False, True):
            K = connection(F, compatible)
            for l in indices:
                equal("trace", sum(K[a, a, l] for a in indices))
            residual = []
            for b in indices:
                partial = sum(d(a, second[a, b]) for a in indices)
                affine = sum(K[a, a, l]*first[l, b] + K[b, a, l]*first[a, l]
                             for a, l in product(indices, repeat=2))
                equal("affine", affine, sign[b]*d(b, I)/4)
                residual.append(partial + affine)
                equal("quadratic vector", residual[b], skew[b] + d(b, D)
                      + sign[b]*d(b, strength*(4*D + I) + I/4))
            scalar = sum(d(b, residual[b]) for b in indices).expand()
            if crossing:
                spatial = sum(sp.diff(D, x, 2) for x in coords[1:])
                temporal = sp.diff(D, coords[0], 2)
                # Preserve the original half-sized comparison as a negative control.
                mixed = f.diff(s)*g.diff(r)
                frozen = (spatial + temporal + 4*strength*(spatial - temporal)
                          + (4 + 16*strength)*mixed)
                equal("frozen discrepancy", scalar - frozen, (4 + 16*strength)*mixed)
                target = (spatial + temporal + 4*strength*(spatial - temporal)
                          + (8 + 32*strength)*mixed)
            else:
                target = 2*D.diff(s, 2)
            equal("scalar", scalar, target)
            print("cross" if crossing else "null", "metric" if compatible else "half",
                  f"h={strength} PASS:", scalar)


if __name__ == "__main__":
    check(False)
    check(True)
