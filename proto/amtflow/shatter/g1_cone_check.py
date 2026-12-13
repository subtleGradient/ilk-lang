"""Independent 3D metric/action derivatives and exact Gauss reduction for C1/C2."""
from fractions import Fraction as F
import unittest

from g1_cone import certificate
from law_gradient_check import Jet


alpha, half = F(1, 137), F(1, 2)
masses = (half, F(1))
axes = [[F(i == j) for i in range(3)] for j in range(3)]
zero = [F(0)]*3
E, B = [0, F(1, 1000), 0], [0, 0, F(-2, 1000)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def cross(a, b):
    return [a[i]*b[j]+(-1)*a[j]*b[i] for i, j in ((1, 2), (2, 0), (0, 1))]


def mv(a, b):
    return [dot(row, b) for row in a]


def cof(a):
    return [cross(a[i], a[j]) for i, j in ((1, 2), (2, 0), (0, 1))]


def gram(a):
    return [[dot(x, y) for y in a] for x in a]


def trace(a):
    return sum(a[i][i] for i in range(3))


def data(m, s, shape=axes, e=E, b=B, chi=0, r=half):
    return dict(m=m, s=s, trace=trace(shape), electric2=dot(e, e),
                magnetic2=dot(b, b), chi=chi, r=r, alpha=alpha)


def action(state, n, t, x, freeze=False, material=False):
    """Differentiate original metric, frame normal and two-form contractions.

    Unit initial spatial label matrix after factoring out s^(1/3);
    shape is the inverse memory in these coordinates. x=(label, transverse
    potential in spatial coordinates, longitudinal electric variation).
    """
    m, s, shape, e, b, chi, r = state
    a, f, longitudinal = x[:3], x[3:6], x[6]
    P = [[Jet(i == j, a[i]*n[j]) for j in range(3)] for i in range(3)]
    q = [Jet(0, t*u) for u in a]
    h = [[dot(row, col)+(-1)*q[i]*q[j] for j, col in enumerate(P)]
         for i, row in enumerate(P)]
    adj = cof(h)
    det = dot(h[0], adj[0])
    density = s*det**half
    Y = det**F(-2, 3)*sum(dot(row, col) for row, col in zip(shape, adj))
    D = half*(density+(-1))*(density+(-1))+alpha*half*density*density*(Y+(-3))
    lag = (-m-1-chi)*density+half+(-1)*D
    if material:
        return lag.ddx

    # Normal from the dual of the three label gradients.
    cp = cof(P)
    u0 = dot(P[0], cp[0])*det**(-half)
    u = [(-1)*dot(col, q)*det**(-half) for col in zip(*cp)]
    if freeze:
        u0, u = Jet(1), [Jet(0)]*3
    ef = [Jet(y, t*z+longitudinal*w) for y, z, w in zip(e, f, n)]
    bf = [Jet(y, z) for y, z in zip(b, cross(n, f))]
    rest = [u0*y+(-1)*z for y, z in zip(ef, cross(u, bf))]
    esq = dot(rest, rest)+(-1)*dot(u, ef)*dot(u, ef)
    invariant = dot(ef, ef)+(-1)*dot(bf, bf)
    return (lag+alpha*half*half*invariant+D*((1-r)*esq+r*invariant)*(1/alpha)).ddx


def base_forms(state, n, t, a):
    m, s, shape, _, _, chi, _ = state
    T, z = trace(shape), dot(a, n)
    inertia = ((m+chi)/s+1-3*alpha+4*alpha*T/3)*dot(a, a)-alpha*dot(a, mv(shape, a))
    acoustic = ((1-3*alpha+20*alpha*T/9)*z*z-10*alpha*z*dot(a, mv(shape, n))/3
                +alpha*dot(a, a)*dot(n, mv(shape, n)))
    return s*s*(t*t*inertia-acoustic)


def reduced(state, frame, t):
    n, y, z = frame
    basis = [a+zero+[0] for a in axes]+[zero+y+[0], zero+z+[0], zero+zero+[1]]
    diag = [action(state, n, t, a) for a in basis]
    h = [[(action(state, n, t, [u+v for u, v in zip(a, b)])-diag[i]-diag[j])/2
          for j, b in enumerate(basis)] for i, a in enumerate(basis)]
    return h, [[h[i][j]-h[i][5]*h[5][j]/h[5][5] for j in range(5)] for i in range(5)]


def positive(matrix):
    while matrix:
        pivot = matrix[0][0]
        if pivot <= 0:
            return False
        matrix = [[x-row[0]*y/pivot for x, y in zip(row[1:], matrix[0][1:])]
                  for row in matrix[1:]]
    return True


def shifted(matrix, sign, bound):
    return [[sign*x-bound*(i == j) for j, x in enumerate(row)]
            for i, row in enumerate(matrix)]


class Cone(unittest.TestCase):
    def test_predicate(self):
        for m in masses:
            for s in (1+alpha/2, 1-alpha/2, F(1), 1+F(1, 10**60)):
                result = certificate(**data(m, s))
                self.assertTrue(result["certified"], result)
                self.assertLess(result["condition_bound"], 10000)
                if s == 1+alpha/2:
                    print("m", m, result)
            self.assertFalse(certificate(**data(m, F(1), r=1-F(1, 1000)))["certified"])
        with self.assertRaises(TypeError):
            certificate(**data(half, 1.0))
        with self.assertRaises(ValueError):
            certificate(**data(half, 1, r=1))

    def test_c1_miss(self):
        T = 3+F(1, 12)**2+F(1, 8)**2
        s = F(101, 100)
        D = ((s-1)**2+alpha*s*s*(T-3))/2
        nu = alpha/2+D/alpha
        L2 = s*s*(2+4*alpha*(5*T/3-1))
        c = certificate(**dict(data(half, s, chi=F(1, 7)), trace=T))
        old = c["margins"]["elastic"]*c["margins"]["shape"]-2*D*L2*F(5, 10**6)/(alpha**2*nu)
        self.assertEqual(old, F(-38542489334298084074379624017, 227299899447219324314160000000000))
        self.assertTrue(c["certified"])

    def test_three_dimensional(self):
        # Rational orthonormal oblique frame and non-coaxial inverse memory.
        n = [F(2, 3), F(-2, 3), F(1, 3)]
        y = [F(2, 3), F(1, 3), F(-2, 3)]
        frame = [n, y, cross(n, y)]
        self.assertEqual(gram(frame), axes)
        shape = gram([[1, F(1, 12), 0], [0, 1, F(-1, 8)], [0, 0, 1]])
        fresh = gram([[1, F(-1, 10), 0], [0, 1, F(1, 7)], [0, 0, 1]])
        v = F(1, 1000)
        for m in masses:
            for state in ((m, F(101, 100), shape, E, B, F(1, 7), F(0)),
                          (m, F(101, 100), shape, E, B, F(1, 7), half),
                          (m, F(99, 100), fresh, [v, v, 0], [0, -v, v], F(1, 9), half)):
                proof = certificate(**data(*state))
                self.assertTrue(proof["certified"], proof)
                for t in (0, 1, -1):
                    for a in frame+axes:
                        self.assertEqual(action(state, n, t, a+zero+[0], material=True),
                                         base_forms(state, n, t, a))
                    h, p = reduced(state, frame, t)
                    self.assertEqual(h[5][3:5], [0, 0])
                    self.assertGreater(h[5][5], 0)
                    # A static label variation cannot tilt u. Only dD * (n.E)
                    # then couples to the auxiliary; the fresh jet has n.E=0.
                    coupled = t != 0 or dot(n, state[3]) != 0
                    self.assertEqual(any(h[5][:3]), coupled)
                    self.assertEqual(any(p[i][i] < h[i][i] for i in range(3)), coupled)
                    if not coupled:
                        rotated, _ = reduced(state, [y, frame[2], n], t)
                        self.assertTrue(any(rotated[5][:3]))
                    self.assertTrue(positive(shifted(p, 1 if t else -1, 0)))
                    if t == 0:
                        self.assertTrue(positive(shifted(p, -1, proof["margins"]["space"])))
                x = axes[0]+y+[1]
                self.assertNotEqual(action(state, n, 1, x), action(state, n, 1, x, freeze=True))
                # Time coefficient by exact second differences of reduced pencils.
                ps = [reduced(state, frame, t)[1] for t in (-1, 0, 1)]
                A = [[(a+c)/2-b for a, b, c in zip(*rows)] for rows in zip(*ps)]
                self.assertTrue(positive(shifted(A, 1, proof["margins"]["time"])))

    def test_known_loss(self):
        for m in masses:
            state = (m, 1+alpha/2, axes, [0, F(1, 20), 0], zero, F(0), half)
            self.assertFalse(certificate(**data(*state))["certified"])
            _, p = reduced(state, axes, 1)
            self.assertTrue(all(p[i][i] > 0 for i in range(5)))
            self.assertLess(p[0][0]*p[3][3]-p[0][3]**2, 0)


if __name__ == "__main__":
    unittest.main()
