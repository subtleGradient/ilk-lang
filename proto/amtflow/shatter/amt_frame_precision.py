"""Synthetic conditioning audit only. Run next to amt_sample.py."""
from decimal import Decimal as D, getcontext
import platform

import numpy as np

import amt_sample as codec


LIMIT = D("1e-8")
DIRECTIONS = [(1, 0, 0), (-2, 3, 6)]
SCALES = (D("1e-7"), D(2)**-11, D(1))


def truth(q, direction, skew=D(0)):
    """Boost the rest matrix by congruence, independently of the inverse chart."""
    norm = sum(D(x)**2 for x in direction).sqrt()
    n = [D(x)/norm for x in direction]
    beta = [(1-q).sqrt()*x for x in n]
    gamma = 1/q.sqrt()
    boost = [[gamma, *(-gamma*x for x in beta)]]
    for i, x in enumerate(n):
        boost.append([-gamma*beta[i], *(D(i == j)+(gamma-1)*x*y
                                        for j, y in enumerate(n))])
    diagonal = [-q, 1/q, 1/q, 1/q]
    u = np.array([[sum(x*d*y for x, d, y in zip(row, diagonal, col))
                   for col in boost] for row in boost])
    a = [q, *(-u[0, 1:]), skew, 0, 0, 0, 0, 0]
    # Separate algebraic stress probe; not a shear-free physical load.
    u[0, 1] += skew
    u[1, 0] -= skew
    return np.array(a, dtype=float), u, beta


def exact(x):
    return D.from_float(float(x))


def evaluate(q, direction, via_matrix, skew=D(0)):
    a, u, beta = truth(q, direction, skew)
    scale = abs(u).max()
    errors = {}
    stage = "import"
    try:
        if via_matrix:
            a = codec.encode(u.astype(float), max_error=float(scale*LIMIT))
        stage = "lower"
        decoded = codec.lower(a)
        errors["matrix"] = max(abs(exact(x)-y) for x, y in zip(decoded.flat, u.flat))/scale
        errors["q"] = abs(exact(a[0])-q)/q
        errors["load"] = abs(exact(a[0])-q)/(1-q)
        if skew:
            errors["A"] = abs(exact(a[4])-skew)/skew
            p = -(u[1, 0]+u[0, 1])/2
            errors["p"] = abs(exact(a[1])-p)/abs(p)
        stage = "frame"
        b = list(map(exact, codec.frame_beta(a)))
        errors["beta"] = (sum((x-y)**2 for x, y in zip(b, beta))/(1-q)).sqrt()
        errors["margin"] = abs(1-sum(x*x for x in b)-q)/q
    except (ValueError, ArithmeticError) as exc:
        return errors, f"{stage}: {exc}"
    return errors, " ".join(k for k, v in errors.items() if v > LIMIT) or "pass"


def main():
    getcontext().prec = 400
    print(platform.python_version(), np.__version__)
    cases = [(f"b={b}", 1-D(b)**2) for b in
             ("0.1", "1e-3", "1e-4", "1e-5", "1e-6", "1e-7", "1e-8", "1e-9")]
    cases += [(f"load=2^-{i}", 1-D(2)**-i) for i in (52, 53, 54)]
    cases += [(f"q=1e-{i}", D(10)**-i) for i in
              (1, 4, 6, 8, 10, 12, 14, 16, 17, 80, 154, 155)]
    for direction in DIRECTIONS:
        for via_matrix in (False, True):
            print(direction, "import" if via_matrix else "direct")
            for label, q in cases:
                errors, status = evaluate(q, direction, via_matrix)
                print(label, *(f"{k}={v:.3g}" for k, v in errors.items()), status)
    for skew in SCALES:
        for q in (1-D("1e-14"), D(".5"), D("1e-4"), D("1e-6"), D("1e-8")):
            for via_matrix in (False, True):
                errors, status = evaluate(q, DIRECTIONS[0], via_matrix, skew)
                print("skew", skew, q, via_matrix,
                      *(f"{k}={v:.3g}" for k, v in errors.items()), status)


if __name__ == "__main__":
    main()
