"""Local rational potential jets. See report/cm-front3/COMPRESSION-PATCH.md."""
from itertools import combinations_with_replacement, product

from sympy import Matrix, Rational, diag, symbols, zeros


D = range(4)
I = range(3)
ETA = diag(-1, 1, 1, 1)


def basis():
    """Columns of dW are derivatives in the common chart (time first)."""
    for i in I:
        dw = zeros(3, 4)
        dw[i, 0] = 1
        yield dw
    for i, j in combinations_with_replacement(I, 2):
        dw = zeros(3, 4)
        dw[i, j+1] = dw[j, i+1] = 1
        yield dw


def samples(w):
    # Differentiate the lower projector itself before inserting the point.
    x = Matrix(symbols("x:3"))
    q = 1-x.dot(x)
    lower = ETA * Matrix([1, *x])
    uu = lower*lower.T/q
    S = -q*uu + (ETA+uu)/q
    point = dict(zip(x, w))
    return S.subs(point), [S.diff(t).subs(point) for t in x]


def indexed(w):
    s = w.dot(w)
    if s >= 1:
        raise ValueError("outside the subcritical projector domain")
    S, jac = samples(w)
    inverse = S.inv()
    T = ETA*(S-ETA)*ETA
    assert S.det() == -1/(1-s)**2
    assert T[1:, 0] == ((1-s)**-2 - 1)*w
    coords, flat, lc = [], [], []
    for dw in basis():
        ds = 2*w.T*dw
        coords.append(Matrix([ds[0], ds[:, 1:].dot(w), dw[:, 1:].trace()]))
        envelope = ds[0] + sum(ds[i+1]*w[i] + s*dw[i, i+1] for i in I)
        dS = [sum((jac[i]*dw[i, a] for i in I), zeros(4)) for a in D]
        dT = [ETA*m*ETA for m in dS]
        gamma = {(r, a, b): sum(inverse[r, k]*(dS[a][b, k] + dS[b][a, k]
                                               - dS[k][a, b]) for k in D)/2
                 for r, a, b in product(D, repeat=3)}
        partial = Matrix([sum(dT[a][a, n] for a in D) for n in D])
        connection = Matrix([sum(gamma[a, a, b]*T[b, n] + gamma[n, a, b]*T[a, b]
                                 for a, b in product(D, repeat=2)) for n in D])
        flat.append(partial.col_join(Matrix([envelope])))
        lc.append((partial+connection).col_join(Matrix([envelope])))
    return Matrix.hstack(*coords), Matrix.hstack(*flat), Matrix.hstack(*lc)


def predictions(s):
    q = 1-s
    b, h = q**-2-1, s**2-s+1
    flat = Matrix([[(1+s)/q**3, 2/q**3, b],
                   [s*(s**2-3*s+6)/(2*q**3), (s**3-3*s**2+4*s+2)/(2*q**3), s*b],
                   [1, 1, s]])
    lc = Matrix([[(1+q**2)*(s**5-4*s**4+5*s**3-s**2+2*s+1)/(2*q**5),
                  2*h/q**5, b*h/q**2],
                 [s*h*(s**4-5*s**3+9*s**2-7*s+6)/(2*q**5),
                  (1-2*s**2+4*s**3-s**4)/q**5, s*b*h/q**2],
                 [1, 1, s]])
    return ((flat, -s*(s**2-4*s+2)/(2*q**4)),
            (lc, -s*(2+s*(1-q**3))*(1-3*s-s*q**3)/(2*q**6)))


def check(w, axial=False):
    coords, flat, lc = indexed(w)
    s = w.dot(w)
    if not s:
        assert coords.rank() == 1 and flat == lc == zeros(5, 9)
        print("rest: coordinate, flat, LC ranks", coords.rank(), flat.rank(), lc.rank())
        return
    pivots = coords.rref()[1]
    assert len(pivots) == 3
    print("W", tuple(w), "s", s)
    determinants = []
    for label, raw, (expected, det) in zip(("partial", "LC"), (flat, lc), predictions(s)):
        projected = raw[0, :].col_join(w.T*raw[1:4, :]).col_join(raw[4, :])
        recovered = projected[:, pivots]*coords[:, pivots].inv()
        assert recovered*coords == projected
        assert recovered == expected and recovered.det() == det
        assert raw.rank() == 5 and projected.rank() == 3
        determinants.append(det)
        print(label, "det", det, "ranks", raw.rank(), projected.rank())
        if axial:
            g = w[0]
            original = raw.extract([0, 1, 4], [0, 3])
            assert original == diag(1, 1/g, 1)*expected*Matrix([[2*g, 0], [0, 2*s], [0, 1]])
            print("axial time/momentum minor", original[:2, :].det(),
                  "envelope", tuple(original[2, :]))
    return tuple(determinants)


if __name__ == "__main__":
    check(zeros(3, 1))
    for n, direction in ((8, [1, -2, 2]), (32, [-2, 1, -2])):
        reference = check(Matrix(direction)/(3*n))
        assert all(d < 0 for d in reference)
        for sign in (-1, 1):
            result = check(Matrix([Rational(sign, n), 0, 0]), axial=True)
            assert result == reference
    for index, low, high in ((1, Matrix([1, 0, 0])/2, Matrix([1, 1, 1])/3),
                             (0, Matrix([1, 1, 0])/2, Matrix([1, 1, 2])/3)):
        left, right = check(low), check(high)
        assert left[index] < 0 < right[index]
    print("PASS: 11 points x 9 independent potential jets, both divergences")
