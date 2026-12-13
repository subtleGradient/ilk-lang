"""Exact first-jet control; see ../report/cm-front3/WEAK-PATCH.md."""

from itertools import product

I, J = range(4), range(3)
eta = (-1, 1, 1, 1)


class P(tuple):
    """Z[epsilon] modulo epsilon**6."""

    def __new__(cls, *xs):
        return tuple.__new__(cls, xs + (0,) * (6 - len(xs)))

    def __add__(self, b):
        return P(*(x + y for x, y in zip(self, b if isinstance(b, P) else P(b))))

    __radd__ = __add__

    def __mul__(self, b):
        if isinstance(b, int):
            return P(*(x*b for x in self))
        return P(*(sum(self[j]*b[i-j] for j in range(i+1)) for i in range(6)))

    __rmul__ = __mul__


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def projector(W, dW):
    # u_lower u_lower = n n / q. Differentiate each lower factor.
    n = (P(-1), *W)
    s = dot(W, W)
    q, inv = 1 + (-1)*s, 1 + s + s*s
    R, dS = {}, {}
    E = P()
    for k, z in enumerate(dW):
        dn = (P(), *z)
        ds = 2*dot(W, z)
        di = inv*inv*ds
        E += ds if not k else ds*W[k-1] + s*z[k-1]
        for a, b in product(I, repeat=2):
            g = eta[a] if a == b else 0
            uu = n[a]*n[b]*inv
            du = (dn[a]*n[b] + n[a]*dn[b])*inv + n[a]*n[b]*di
            S = (-1)*q*uu + inv*(g + uu)
            R[a,b] = eta[a]*eta[b]*(S + (-g))
            dS[k,a,b] = ds*uu + (-1)*q*du + di*(g + uu) + inv*du

    flat = [sum(eta[a]*eta[b]*dS[a,a,b] for a in I) for b in I]
    # Twice LC. Inverse S minus eta costs two extra powers in Gamma R (>=6).
    G = {(c,a,b): eta[c]*(dS[a,b,c] + dS[b,a,c] + (-1)*dS[c,a,b])
         for c,a,b in product(I, repeat=3)}
    delta2 = [sum(G[a,a,b]*R[b,c] + G[c,a,b]*R[a,b]
                  for a,b in product(I, repeat=2)) for c in I]
    return flat, E, delta2


def check(w, v, dw, dv, slow):
    W = tuple(P(0, x, y) for x,y in zip(w, v))
    dW = [tuple(P(0, x, y)*(P(0, 1) if slow and not k else 1)
                for x,y in zip(dw[k], dv[k])) for k in I]
    flat, E, delta2 = projector(W, dW)
    A, B = dot(w, w), 2*dot(w, v)
    t, *grad = [2*dot(w, x) for x in dw]
    u, *cross = [2*(dot(v, x) + dot(w, y)) for x,y in zip(dw, dv)]
    D = dot(w, grad) + A*sum(dw[i+1][i] for i in J)
    M = [2*A*x for x in w]
    Mt = [2*(t*w[i] + A*dw[0][i]) for i in J]
    expected = [(0, 0, 0 if slow else t, (t if slow else u) + 2*D)]
    expected.extend((0, 0, grad[i], cross[i] + (0 if slow else Mt[i])) for i in J)
    assert [p[:4] for p in flat] == expected, (flat, expected)
    assert E[:4] == (*expected[0][:3], expected[0][3] - D)
    fourth = 0 if slow else 2*A*t
    fifth = 2*A*D + (2*A*t if slow else 2*(t*B + A*u))
    correction = [P(0, 0, 0, 0, fourth, fifth)]
    correction.extend(P(0, 0, 0, 0, 0, 0 if slow else 2*t*M[i] - A*Mt[i]) for i in J)
    assert delta2 == [2*p for p in correction], (delta2, correction)
    if not any(Wi != P() for Wi in W):
        assert not any(map(any, flat + delta2 + [E]))
    else:
        assert D and (fifth if slow else fourth)
    print("slow" if slow else "acoustic", w, "cubic rows/E", [x[3] for x in flat + [E]],
          "LC-flat time (4,5)", correction[0][4:])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    dw = ((3,-1,2), (2,-3,1), (-3,4,5), (1,5,-2))
    dv = ((-2,4,1), (-1,3,2), (3,-2,-4), (2,-4,6))
    for slow in (False, True):
        for w,v in [((1,-2,3), (-3,1,2)), ((-2,3,-1), (4,-2,3)), ((0,)*3, (0,)*3)]:
            check(w, v, dw, dv, slow)
    print("PASS")
