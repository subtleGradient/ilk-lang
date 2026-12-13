"""Exact local amplitude coefficients; see report/cm-front3/CURVATURE-JET.md."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, permutations, product

D = range(4)
eta = (-1, 1, 1, 1)
pair = tuple(product(D, repeat=2))
triple = tuple(product(D, repeat=3))
quad = tuple(product(D, repeat=4))
half = Q(1, 2)


def inc(hessian):
    # PP 376: both epsilons upper, shared final slot (diagonal metric).
    eps = [(p, (-1)**sum(a > b for a, b in combinations(p, 2)))
           for p in permutations(D)]
    out = dict.fromkeys(pair, Q(0))
    for (i, a, g, r), s in eps:
        for (j, b, d, k), t in eps:
            if k == r:
                out[i, j] += Q(eta[i]*eta[j]*eta[r]*s*t*hessian[a, b, g, d], 4)
    return out


def connection(ds, torsion, metric):
    # All inputs lower. Raise only after assembling LC and K.
    out = {}
    for r, i, j in triple:
        lc2 = ds[i, j, r] + ds[j, i, r] - ds[r, i, j]
        k2 = torsion[r, i, j]
        if metric:
            k2 += torsion[j, r, i] - torsion[i, j, r]
        out[r, i, j] = eta[r]*half*(lc2 + k2)
    for r, i, j in triple:
        assert out[r, i, j] - out[r, j, i] == eta[r]*torsion[r, i, j]
        if metric:
            assert eta[r]*out[r, i, j] + eta[j]*out[j, i, r] == ds[i, j, r]
    return out


def first(du, metric):
    ds = {(r, i, j): half*(du[r, i, j] + du[r, j, i]) for r, i, j in triple}
    return connection(ds, {p: du[p] - ds[p] for p in triple}, metric)


def curl(dg):
    return {(r, s, i, j): dg[i][r, j, s] - dg[j][r, i, s] for r, s, i, j in quad}


def bridge(curvature):
    ric = {(i, j): sum(curvature[r, i, r, j] for r in D) for i, j in pair}
    trace = sum(eta[i]*ric[i, i] for i in D)
    return {(i, j): -half*(ric[j, i] - (half*eta[i]*trace if i == j else 0))
            for i, j in pair}


def support(values):
    return " ".join("".join(map(str, p)) + ":" + str(v)
                    for p, v in values.items() if v) or "0"


def linear():
    wrong_order = wrong_half = count = 0
    for a, b in combinations_with_replacement(D, 2):
        for g, d in pair:
            h = dict.fromkeys(quad, 0)
            h[a, b, g, d] = h[b, a, g, d] = 1
            target = inc(h)
            rows = [{p: h[(i,) + p] for p in triple} for i in D]
            full, alt = [bridge(curl([first(row, m) for row in rows]))
                         for m in (True, False)]
            assert full == target, (a, b, g, d)
            wrong_order += any(full[j, i] != target[i, j] for i, j in pair)
            wrong_half += alt != target
            count += 1
    print("basis, no transpose failures, half failures:", count, wrong_order, wrong_half)
    assert count == 160 and wrong_order and wrong_half
    h = dict.fromkeys(quad, 0)
    h[1, 1, 1, 2], h[1, 1, 2, 1] = 1, -1
    assert not any(inc(h).values())
    for metric in (True, False):
        r = curl([first({p: h[(i,) + p] for p in triple}, metric) for i in D])
        print("closed metric", metric, "R", support(r), "bridge", support(bridge(r)))
        assert any(bridge(r).values()) != metric


minus, plus, space = (1, -1, 0, 0), (1, 1, 0, 0), (0, 1, 0, 0)


def skew_jet(waves):
    def component(indices):
        *derivatives, i, j = indices
        total = 0
        for q, pol, profile in waves:
            v = profile[len(derivatives)] * (q[i]*(j == pol) - q[j]*(i == pol))
            for d in derivatives:
                v *= q[d]
            total += v
        return total
    return [{p: component(p) for p in keys} for keys in (pair, triple, quad)]


def quadratic(waves, metric=True, offset=False, verbose=False):
    # S = eta exactly. T2 lowered = -Gamma1 acting on both slots of A1.
    a, da, dda = skew_jet(waves)
    if offset:
        a[1, 3], a[3, 1] = 1, -1
    gamma = first(da, metric)
    dg = [first({p: dda[(i,) + p] for p in triple}, metric) for i in D]
    assert not any(inc(dda).values())
    if metric:
        assert not any(curl(dg).values())
    if verbose:
        print("linear R", support(curl(dg)), "bridge", support(bridge(curl(dg))))

    def response(g, field):
        t = {(r, i, j): -sum(g[k, r, i]*field[k, j] + g[k, r, j]*field[i, k]
                             for k in D) for r, i, j in triple}
        return connection(dict.fromkeys(triple, 0), t, metric)

    terms = {
        "dG*A": curl([response(row, a) for row in dg]),
        "G*dA": curl([response(gamma, {(i, j): da[d, i, j] for i, j in pair})
                      for d in D]),
        "GG": {(r, s, i, j): sum(gamma[r, i, k]*gamma[k, j, s]
                                  - gamma[r, j, k]*gamma[k, i, s] for k in D)
               for r, s, i, j in quad},
    }
    total = {p: sum(term[p] for term in terms.values()) for p in quad}
    if verbose:
        print("R2", support(total), "bridge", support(bridge(total)))
        for name, term in terms.items():
            omitted = bridge({p: total[p]-term[p] for p in quad})
            print("omit", name, "bridge", support(omitted))
    return total, terms


def rank(rows):
    pivots = {}
    for row in rows:
        v = dict(row)
        for key, basis in pivots.items():
            if v[key]:
                v = {k: x-v[key]*basis[k] for k, x in v.items()}
        for key, value in v.items():
            if value:
                pivots[key] = {k: Q(x, value) for k, x in v.items()}
                break
    return len(pivots)


def projections(r):
    b = bridge(r)
    sym = {(i, j): half*(b[i, j]+b[j, i]) for i, j in pair}
    mean = sum(sym[i, i] for i in (1, 2, 3))/3
    stf = {(i, j): sym[i, j] - (mean if i == j else 0) for i, j in pair if i and j}
    return r, b, sym, stf


def basis_check():
    labels = list(product((2, 3), range(3)))
    waves = [(q, pol, tuple(int(i == d) for i in range(3)))
             for q in (minus, plus) for pol, d in labels]
    singles = [quadratic([w])[0] for w in waves]
    rows = {}
    for i, j in combinations(range(len(waves)), 2):
        total, _ = quadratic([waves[i], waves[j]])
        mixed = {p: total[p]-singles[i][p]-singles[j][p] for p in quad}
        if i < 6 <= j:
            rows[i, j-6] = projections(mixed)
            if any(mixed.values()):
                print(labels[i], labels[j-6], *(support(v) for v in rows[i, j-6]))
        else:
            assert not any(mixed.values())
    assert all(not any(r.values()) for r in singles)
    for name, column in zip(("R", "B", "sym", "STF"), zip(*rows.values())):
        stats = sum(any(v.values()) for v in column), rank(column)
        print(name, "nonzero, rank", stats)
        assert stats == ((8, 4) if name == "R" else (2, 1))
    for (i, j), (r, b, sym, stf) in rows.items():
        pol, d = labels[i]
        other, e = labels[j]
        dot = int(pol == other and d == e == 1)
        assert any(r.values()) == bool(dot or (pol != other and d+e == 2))
        assert b == sym == {(a, c): -2*dot if a == c >= 2 else 0 for a, c in pair}
        assert stf == {(a, c): Q(dot*((4 if a == 1 else -2) if a == c else 0), 3)
                       for a, c in stf}
    assert rank([{j: rows[i, j][1][2, 2] for j in range(6)} for i in range(6)]) == 2

    # Held out of the unit-jet calculation: two unequal vector profiles.
    f, g = (2, -3, 5, 7, 4, -1), (-2, 6, 3, 1, 2, -5)
    direct, _ = quadratic([(minus, 2, f[:3]), (minus, 3, f[3:]),
                           (plus, 2, g[:3]), (plus, 3, g[3:])])
    assert direct == {p: sum(f[i]*g[j]*row[0][p] for (i, j), row in rows.items())
                      for p in quad}
    print("held out B, STF", support(bridge(direct)), support(projections(direct)[3]))


if __name__ == "__main__":
    linear()
    basis_check()
    for metric in (True, False):
        detected = set()
        for qs in ((minus,), (space,), (minus, plus)):
            print("metric", metric, "q", qs)
            waves = [(q, 2, (1, 2, 3)) for q in qs]
            total, terms = quadratic(waves, metric, verbose=True)
            if qs == (minus,):
                assert not any(total.values())
            if qs == (minus, plus):
                diag = (0, 0, -8, -8) if metric else (-half, Q(7, 2), 0, 4)
                assert bridge(total) == {(i, j): diag[i] if i == j else 0 for i, j in pair}
                if metric:
                    assert {p: v for p, v in total.items() if v} == {
                        (0, 1, 0, 1): -16, (0, 1, 1, 0): 16,
                        (1, 0, 0, 1): -16, (1, 0, 1, 0): 16}
                    for key, value in (("dG*A", -8), ("G*dA", 8), ("GG", -16)):
                        omitted = bridge({p: total[p]-terms[key][p] for p in quad})
                        assert omitted == {(i, j): value if i == j >= 2 else 0 for i, j in pair}
                else:
                    assert {p: v for p, v in total.items() if v} == {
                        (0, 2, 0, 2): 4, (0, 2, 2, 0): -4,
                        (1, 2, 1, 2): 4, (1, 2, 2, 1): -4,
                        (2, 0, 0, 2): 7, (2, 0, 2, 0): -7,
                        (2, 1, 1, 2): -1, (2, 1, 2, 1): 1}
            detected.update(k for k, v in terms.items() if any(bridge(v).values()))
        if metric:
            print("additional spatial control with constant dx wedge dz")
            _, terms = quadratic([(space, 2, (1, 2, 3))], offset=True, verbose=True)
            detected.update(k for k, v in terms.items() if any(bridge(v).values()))
        print("detectable omissions", sorted(detected))
        assert detected == set(terms)
