"""Exact ordered skew-jet controls for report/cm-front3/COLD-FLUX.md."""
from fractions import Fraction as F
from itertools import combinations, product


D = range(4)
ETA = (-1, 1, 1, 1)
PAIRS = tuple(product(D, repeat=2))
BASIS = tuple(combinations(D, 2))
TIME = (1, 0, 0, 0)


def skew(entries):
    """Independent lower entries, expanded to both ordered slots."""
    return {(a, b): entries.get((a, b), 0) - entries.get((b, a), 0)
            for a, b in PAIRS}


def raise_both(A):
    return {(a, b): ETA[a]*ETA[b]*A[a, b] for a, b in PAIRS}


def forms(A):
    up = raise_both(A)
    I = sum(A[p]*up[p] for p in PAIRS)
    Q = {(a, b): sum(up[a, l]*ETA[b]*A[b, l] for l in D) for a, b in PAIRS}
    return I, Q


def correction(I, Q, theta):
    return {(a, b): theta*Q[a, b] + (1-theta)*(a == b)*ETA[a]*F(I, 4)
            for a, b in PAIRS}


def check_jets():
    nonclosed = flip_j = flip_time = omit_z = 0
    for value, r, slope in product(BASIS, D, BASIS):
        A = skew({value: 1})
        d = [skew({slope: int(a == r)}) for a in D]
        up = raise_both(A)
        du = [raise_both(h) for h in d]
        j = [sum(du[a][a, l] for a in D) for l in D]
        V = {(l, b): ETA[l]*up[l, b] for l, b in PAIRS}
        Z = {(a, h, l): d[a][h, l] + d[h][l, a] + d[l][a, h]
             for a, h, l in product(D, repeat=3)}
        nonclosed += any(Z.values())

        # Only derivative r is active. Odd part at ±1 differentiates
        # each quadratic exactly, without the product-rule expansion.
        ip, qp = forms({p: A[p] + d[r][p] for p in PAIRS})
        im, qm = forms({p: A[p] - d[r][p] for p in PAIRS})
        for b in D:
            J = sum(j[l]*V[l, b] for l in D)
            G = (b == r)*ETA[b]*F(ip-im, 8)
            W = ETA[b]*F(sum(up[a, l]*Z[a, b, l] for a, l in PAIRS), 2)
            div = F(qp[r, b]-qm[r, b], 2)
            case = value, r, slope, b, (J, G, W, div)
            # Independent contractions of the leading torsion ∂^b A_al.
            assert J == sum(ETA[a]*d[a][a, l]*up[l, b] for a, l in PAIRS), case
            assert G == F(sum(ETA[b]*d[b][p]*up[p] for p in PAIRS), 2), case
            assert div == -J + G + W, case
            flip_j += div != J + G + W
            flip_time += div != -J + ETA[b]*G + W
            omit_z += div != -J + G
            if value == slope and r == b == 0:
                if value == (1, 2):
                    assert (J, G, W, div) == (0, -1, 1, 0), case
                if value == (0, 1):
                    assert (J, G, W, div) == (-1, 1, 0, 2), case

            for theta in (0, 1, 2):
                plus = correction(ip, qp, theta)
                minus = correction(im, qm, theta)
                dc = (plus[r, b] - minus[r, b])/2
                for k in (F(1, 2), 1):
                    residual = -k*J - G + dc + (k+theta)*J
                    assert residual == theta*W, (case, theta, k, residual)
    assert nonclosed == 72
    assert flip_j and flip_time and omit_z
    print(f"144 basis jets ({nonclosed} nonclosed); θ=0,1,2; k=1/2,1")
    print("failed components (flip J, unraise G, omit W):", flip_j, flip_time, omit_z)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i]*y[j] - x[j]*y[i] for i, j in ((1, 2), (2, 0), (0, 1)))


def null_test(A, u):
    I, Q = forms(A)
    C = correction(I, Q, 2)

    def pair(m, n):
        return sum(m[a]*C[a, b]*n[b] for a, b in PAIRS)

    rays = [(1, *(s*x for x in u)) for s in (1, -1)]
    squares = tuple(pair(n, n) for n in rays)
    times = tuple(pair(n, TIME) for n in rays)
    opposite = pair(*rays)

    # Compare the ordered 4D contractions with spatial expressions.
    e = (A[0, 1], A[0, 2], A[0, 3])
    b = (A[2, 3], A[3, 1], A[1, 2])
    case = e, b, u, squares, times, opposite
    assert dot(u, u) == 1
    assert I == 2*(dot(b, b) - dot(e, e)), case
    assert C[0, 0] == F(3*dot(e, e) + dot(b, b), 2), case
    for i, s in enumerate((1, -1)):
        w = tuple(x-y*dot(u, e)+s*z for x, y, z in zip(e, u, cross(u, b)))
        assert squares[i] == 2*dot(w, w), case
        assert times[i] == C[0, 0] - 2*s*dot(u, cross(e, b)), case
    assert opposite == 2*(dot(u, e)**2 + dot(u, b)**2) + dot(e, e) - dot(b, b), case
    assert opposite == 2*times[0] - squares[0], case
    return C[0, 0], squares, times, opposite


def check_null():
    x, y, z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    axes = (x, y, z)
    oblique = [tuple(F(3*a + 4*b, 5) for a, b in zip(i, j))
               for i, j in combinations(axes, 2)]
    for size in (1, 2):
        for support in combinations(BASIS, size):
            for u in (*axes, *oblique):
                null_test(skew(dict.fromkeys(support, 1)), u)
    print("21 polarized values × 6 direction pairs passed")

    # Original mixed-pair prediction was 1, missing the common e term.
    assert null_test(skew({(0, 1): 1}), x)[3] == 3
    # b_y = A_31, hence the minus in the independent 13 entry.
    for h, expected in ((1, (0, 8)), (-1, (8, 0)), (2, (2, 18))):
        A = skew({(0, 1): 1, (1, 3): -h})
        result = null_test(A, z)
        print(f"e=x b={h}y along z:", result)
        assert result[1] == expected, result
        assert correction(*forms(A), 2)[0, 3] == -2*h, result
        if h == 2:
            assert result[2:] == ((F(-1, 2), F(15, 2)), -3), result
    rotation = skew({(1, 2): 1})
    C = correction(*forms(rotation), 2)
    assert tuple(2*C[i, i] for i in D) == (1, 3, 3, -1), C
    for u, square, mixed in ((z, 0, 1), (x, 2, -1), (y, 2, -1)):
        result = null_test(rotation, u)
        print(f"pure b=z along {u}:", result)
        assert result == (F(1, 2), (square,)*2, (F(1, 2),)*2, mixed), result


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_jets()
    check_null()
