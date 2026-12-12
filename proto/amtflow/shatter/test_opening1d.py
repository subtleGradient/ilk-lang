"""Instrument checks only. Run with python3 test_opening1d.py."""
import unittest
from math import exp, fsum, inf, log, nextafter, sqrt

if __package__:
    from .opening1d import State, pressure, release, solve
else:
    from opening1d import State, pressure, release, solve


def conserved_and_flux(law, state):
    # Independent EOS and specific internal energy: e' = P/rho^2, e(1) = 0.
    r, u = state.rho, state.u
    if r == 0:
        return (0.,) * 3, (0.,) * 3
    if law == "K":
        p = 0.5 + log(r)
        e = 1.5 - (1.5 + log(r)) / r
    else:
        p = r - 0.5
        e = log(r) + 0.5 / r - 0.5
    energy = r * (e + u*u/2)
    return (r, r*u, energy), (r*u, r*u*u + p, (energy + p)*u)


def integrate(solution, lo, hi):
    # Composite two-point Gauss on smooth pieces; never assign quadrature
    # weight to the choice of trace at a discontinuity.
    points = {lo, hi}
    for fan in (solution.left, solution.right):
        points.update(x for x in (fan.head, fan.tail, fan.inner.u) if lo < x < hi)
    points = sorted(points)
    terms = []
    for a, b in zip(points, points[1:]):
        h = (b - a) / 128
        for i in range(128):
            for node in (-1/sqrt(3), 1/sqrt(3)):
                xi = a + (i + (1 + node)/2)*h
                q, _ = conserved_and_flux(solution.law, solution.sample(xi))
                terms.append(tuple(v*h/2 for v in q))
    return tuple(map(fsum, zip(*terms)))


LAWS = ("K", "S")
CASES = (
    (State(1, -0.25), State(1, 0.25)),
    (State(1, -1), State(1, 1)),
    (State(1.4, -0.2), State(0.8, 0.6)),
    (State(0.8, -0.7), State(1.4, 1.5)),
)


class Opening(unittest.TestCase):
    def test_threshold(self):
        for law, cut, limit in (("K", exp(-0.5), 2*(exp(0.25)-1)), ("S", 0.5, log(2))):
            self.assertEqual(release(law, 1), limit)
            for speed in (nextafter(limit, 0), limit, nextafter(limit, inf)):
                s = solve(law, State(1, -speed), State(1, speed))
                if speed > limit:
                    self.assertEqual(s.gap, (limit-speed, speed-limit))
                    self.assertEqual(s.sample(0), State(0, None))
                else:
                    self.assertIsNone(s.gap)
                    self.assertEqual(s.sample(0).u, 0)
                    self.assertGreaterEqual(s.sample(0).rho, cut)
                if speed == limit:
                    self.assertEqual(s.sample(0), State(cut, 0))

    def test_unequal_threshold(self):
        for law in LAWS:
            # Densities 1 and 4: the additional release from 4 to 1
            # is one for K, log(4) for S.
            jl = 2*(exp(0.25)-1) if law == "K" else log(2)
            jr = jl + (1 if law == "K" else log(4))
            for jump in (jl + jr, jl + jr + 0.25):
                s = solve(law, State(1, 0), State(4, jump))
                self.assertAlmostEqual(s.left.inner.u, jl)
                self.assertAlmostEqual(s.right.inner.u, jump - jr)
                self.assertEqual(s.gap is None, jump == jl + jr)
                self.assertEqual(pressure(law, s.left.inner.rho), 0)

    def test_symmetric_fans(self):
        for law in LAWS:
            for speed in (0.25, 1):
                s = solve(law, State(1, -speed), State(1, speed))
                if speed == 0.25:
                    rho = (1 + speed/2)**-2 if law == "K" else exp(-speed)
                    self.assertAlmostEqual(s.sample(0).rho, rho)
                for sign in (-1, 1):
                    head = sign * (1 + speed)
                    self.assertEqual(s.sample(head), State(1, sign*speed))
                    q = s.sample(head - sign*0.1)
                    self.assertAlmostEqual(q.rho, 1/1.1**2 if law == "K" else exp(-0.1))
                    self.assertAlmostEqual(q.u, sign*(speed - (0.2 if law == "K" else 0.1)))

    def test_shelves_and_surface_traces(self):
        for law in LAWS:
            s = solve(law, *CASES[-1])
            for sign, fan, wall in zip((-1, 1), (s.left, s.right), s.gap):
                self.assertEqual(pressure(law, fan.inner.rho), 0)
                self.assertEqual(fan.inner.u, wall)
                sound = exp(0.25) if law == "K" else 1
                self.assertAlmostEqual(fan.tail, wall + sign*sound)
                for xi in (wall, (wall + fan.tail)/2, fan.tail):
                    self.assertEqual(s.sample(xi), fan.inner)
                for a, b in ((fan.tail, fan.head), (fan.head, fan.tail)):
                    q = s.sample(nextafter(a, b))
                    self.assertGreaterEqual(q.rho, fan.inner.rho)
                    self.assertLessEqual(q.rho, fan.outer.rho)
                self.assertEqual(s.sample(nextafter(wall, wall-sign)), State(0, None))

    def test_degenerate_and_unsupported(self):
        for law in LAWS:
            q = State(1, 0)
            self.assertEqual(solve(law, q, q).sample(0), q)
            one = solve(law, State(1, -release(law, 1)), State(0.5 if law == "S" else exp(-0.5), 0))
            self.assertEqual(one.right.head, one.right.tail)
            self.assertIsNone(one.gap)
            for other in (State(1, -1), State(2, 0.1), State(0.4, 1), State(0, None)):
                with self.assertRaises(ValueError):
                    solve(law, q, other)

    def test_boost_and_mirror(self):
        for law in LAWS:
            for l, r in CASES:
                s = solve(law, l, r)
                for sign, boost in ((-1, 0), (1, 1.75)):
                    pair = (l, r) if sign == 1 else (r, l)
                    transformed = solve(law, *(State(q.rho, sign*q.u + boost) for q in pair))
                    for i in range(-60, 61):
                        xi = i / 19
                        q, p = s.sample(xi), transformed.sample(sign*xi + boost)
                        self.assertAlmostEqual(p.rho, q.rho, places=13)
                        if q.u is None:
                            self.assertIsNone(p.u)
                        else:
                            self.assertAlmostEqual(p.u, sign*q.u + boost, places=13)

    def test_integral_balances(self):
        for law in LAWS:
            v = release(law, 1)
            for l, r in (*CASES, (State(1, -v), State(1, v))):
                s = solve(law, l, r)
                # Fixed control volumes at t=1. Split at xi=0 so errors
                # in the two fans cannot cancel, even for symmetric data.
                for a, b, initial in ((-5, 0, l), (0, 5, r)):
                    q, _ = conserved_and_flux(law, initial)
                    _, incoming = conserved_and_flux(law, s.sample(a))
                    _, outgoing = conserved_and_flux(law, s.sample(b))
                    actual = integrate(s, a, b)
                    for k, name in enumerate(("mass", "momentum", "energy")):
                        with self.subTest(law=law, l=l, r=r, a=a, balance=name):
                            expected = (b-a)*q[k] + incoming[k] - outgoing[k]
                            self.assertAlmostEqual(actual[k], expected, delta=2e-10)


if __name__ == "__main__":
    unittest.main()
