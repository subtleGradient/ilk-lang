"""Exact synthetic samples for ACOUSTIC-INC.md. Run with Python 3 + SymPy."""

from itertools import permutations

import sympy as s


t, x, y, z = coords = s.symbols("tau x y z", real=True)
eta = s.diag(-1, 1, 1, 1)
indices = range(4)
points = ((0, 1, 0), (3, 5, 0))


def lower_coefficients(w, correction):
    # Expand the normalized projector before inserting coordinate functions.
    e, load, cross, square = s.symbols("e L C S")
    q = 1 - e**2 * load - e**3 * cross - e**4 * square
    inv = s.series(1 / q, e, 0, 4).removeO()
    v = s.Matrix(s.symbols("v:3"))
    h = s.Matrix(s.symbols("h:3"))
    b = s.Matrix([-1, *(e * v + e**2 * h)])
    uu = inv * b * b.T
    deviation = -q * uu + inv * (eta + uu) - eta
    values = dict(zip([*v, *h], [*w, *correction]))
    values.update({load: w.dot(w), cross: 2*w.dot(correction),
                   square: correction.dot(correction)})
    return [deviation.applyfunc(
        lambda entry: s.simplify(entry.expand().coeff(e, k).xreplace(values))
    ) for k in indices]


def operators(lower):
    """No symmetry reduction, divergence substitution or wave equation."""
    first = [lower.diff(c) for c in coords]
    raised = [eta * d * eta for d in first]
    divergence = s.Matrix([sum(raised[i][i, j] for i in indices) for j in indices])
    second = [[d.diff(c) for c in coords] for d in first]
    eps = [(p, s.LeviCivita(*p)) for p in permutations(indices)]
    four_inc = s.zeros(4)
    for (mu, a, g, r), left in eps:
        for (nu, b, d, u), right in eps:
            four_inc[mu, nu] += left * right * eta[r, u] * second[a][b][g, d]
    return divergence, four_inc


def sample(matrix, point):
    return matrix.subs(dict(zip(coords, (*point, 0)))).applyfunc(s.simplify)


def measure():
    a = s.atan(y/x) + s.asin(t / s.sqrt(x*x + y*y))
    w = -s.Matrix([s.cos(a), s.sin(a), 0])
    radius = -w.dot(s.Matrix([x, y, z]))
    correction = s.Matrix([(-a * radius).diff(c) for c in coords[1:]])
    checks = s.Matrix([w.jacobian(coords[1:]).trace() + 1/radius,
                       2*w.dot(correction) - 2*a])
    for point in points:
        print("fixture residuals (div, cross)", point, sample(checks, point).T)
    results = {}
    for name, velocity, gradient in (("acoustic", w, correction),
                                     ("uniform", s.Matrix([-1, 0, 0]), s.zeros(3, 1))):
        for k, lower in enumerate(lower_coefficients(velocity, gradient)):
            div, inc = operators(lower)
            for point in points:
                measured = sample(div, point), sample(inc, point)
                results[name, k, point] = measured
                print(name, k, point, measured[0].T, measured[1])
    return results, checks


def compare(results, checks):
    expected = {
        points[0]: s.Matrix([[0, 4, 0, 0], [4, 0, -4, 0],
                             [0, -4, 0, 0], [0, 0, 0, 0]]),
        points[1]: s.Matrix([[75, 125, 0, 0], [125, 123, -64, 0],
                             [0, -64, -48, 0], [0, 0, 0, 0]]) / 400,
    }
    failures = []
    for point in points:
        if sample(checks, point) != s.zeros(2, 1):
            failures.append(("fixture", point))
    for (name, k, point), (div, inc) in results.items():
        target = expected[point] if name == "acoustic" and k == 3 else s.zeros(4)
        if div != s.zeros(4, 1) or inc != target:
            failures.append((name, k, point, div, inc-target))
    if failures:
        raise SystemExit(f"Residuals: {failures}")
    print(f"PASS {len(results)} coefficient samples (4 divergence + 16 double-dual each)")


if __name__ == "__main__":
    compare(*measure())
