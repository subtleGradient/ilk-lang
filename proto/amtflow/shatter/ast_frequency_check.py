"""Exact kinematic controls for AST-FREQUENCY. No evolution or mass input."""

from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path


def pins():
    root = Path(__file__).resolve().parents[3] / "repos/asymmetric-tensor"
    ast = root / "AsymmetricTensor"
    sources = {
        ast / "Asymmetric Tensor Preprint.tex": "3b6aecf48d0be69b9f684bbd260aed74b2e4e771a61e5e150247940346971ad8",
        ast / "Asymmetric Tensor v6.1.lean": "45fd7de4adbdc00d3a4c3982d26e67a46131a4c953ee710c970f62a0d6c621ff",
        ast / "FutureTargets.lean": "ed12dd573d85a22dbd42d60a1378472c06c514344ae842782e08663ac54336e8",
        ast / "Applications/MechanicsMass.lean": "3d3bb0cb39d79a67f8b9dfd123667fb351262f37d4563ab0c621d737f115e55b",
        ast / "Applications/WavesForces.lean": "34cb4bf977de8fbc9a303cf89739f95e576145fedcc7160cb4806d54003d5afa",
        root / "Cavitation Mechanics/Cavitation Mechanics.tex": "95fa069a0bbae4a38246097fff0616fd31b2156a1ecff4b14b76e626e6d8fda0",
    }
    for path, digest in sources.items():
        assert sha256(path.read_bytes()).hexdigest() == digest, path


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def boost(t, x, v, g):
    return g*(t+dot(v, x)), tuple(
        xi + vi*(g*t+(g-1)*dot(v, x)/dot(v, v)) for xi, vi in zip(x, v)
    )


def phases():
    zero = (0, 0, 0)
    g, h = F(5, 4), F(13, 12)
    for axis in [(1, 0, 0), (0, 0, 1), (F(3, 5), F(4, 5), 0)]:
        for sign in [-1, 1]:
            v = tuple(sign*F(3, 5)*n for n in axis)
            dt, dx = boost(1, zero, v, g)  # unit center cycle or full orbit
            assert dt == g and dt**2-dot(dx, dx) == 1
            for direction in [-1, 0, 1]:
                w, k = boost(1, tuple(direction*n for n in axis), v, g)
                assert w == g + direction*sign*F(3, 4)
                assert w**2-dot(k, k) == 1-direction**2
                assert w-dot(k, v) == 1/g
                assert w*dt-dot(k, dx) == 1 != w*dt
            # Ring tangent along y. R=1, rest m=±1 and omega=5/13.
            for m in [-1, 1]:
                w, k = boost(F(5, 13), (0, m, 0), v, g)
                ut, ux = boost(h, (0, F(5, 12), 0), v, g)
                assert ut**2-dot(ux, ux) == 1
                assert w*ut-dot(k, ux) == (1-m)*F(5, 12)
                assert (w == g*F(5, 13)) == (v[1] == 0)


def ring():
    # Local rest line energy 1, tension b². Drop common 2πR, set R=1.
    for b in [F(5, 13), F(3, 5)]:
        g2 = 1/(1-b*b)
        for u in [b, -b]:
            energy = g2*(1-u*u*b*b)
            spin = g2*u*(1-b*b)
            assert g2*(u*u-b*b) == 0
            assert energy == 1+b*b and spin == u
            assert energy-u*spin == 1
    # lambda=a*r², beta=phi-s*t. Recover spatial derivatives by exact
    # centered differences (quadratic and affine), at r=1.
    a = F(1, 100)
    rates = set()
    for s in (-a, 0, a):
        def beta(phi, t):
            return phi-s*t

        dphi = (beta(a, 1)-beta(-a, 1))/(2*a)
        dt = (beta(0, 1)-beta(0, -1))/2
        dr = a*((1+a)**2-(1-a)**2)/(2*a)
        rates.add((a*dphi, dr*dphi, -dt))
    assert len({(speed, curl) for speed, curl, _ in rates}) == 1
    assert len({tick for _, _, tick in rates}) == 3


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    pins()
    phases()
    ring()
    print("PASS: six pins; six boosts; carrier, null pair, helical modes, ring and Clebsch controls")
