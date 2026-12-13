"""Manufactured interior convergence for front3.acceleration (CM 141–167).

Baseline inertia, rho_tau = c = 1. Fields and tolerances are numerical
fixtures only; no boundary update or time integration.
"""
import argparse
import math

import numpy as np

import front3


NODES = (17, 33, 65)
MIN_ORDER = 1.9
MAX_FINE_ERROR = .002
MU = 1 / 137.036  # CM 159, independent of the implementation under test


def fields(n):
    x, y, z = np.ogrid[0:1:n*1j, 0:1:n*1j, 0:1:n*1j]
    # Each component is independent of its own coordinate, so div u = 0.
    u = np.empty((n, n, n, 3))
    for i, coord in enumerate((y, z, x)):
        u[..., i] = np.cos(2*math.pi*coord)
    yield "transverse", u, -MU*(2*math.pi)**2*u

    # u = e_j cos(k.x): grad div u = -k k_j cos(k.x). Off-axis
    # outputs have no Laplacian contribution; the diagonal has both.
    k = math.pi*np.array([1., -1.5, 2.])
    wave = np.cos(k[0]*x + k[1]*y + k[2]*z)[..., None]
    for j, axis in enumerate(np.eye(3)):
        exact = -((1 + MU/3)*k*k[j] + MU*(k @ k)*axis)*wave
        yield "oblique-" + "xyz"[j], axis*wave, exact


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refine", action="store_true",
                        help="extend the original 65-node check by one doubling, same thresholds")
    nodes = NODES + (129,) if parser.parse_args().refine else NODES
    front3.source()
    previous = {}
    passed = True
    for n in nodes:
        dx = 1/(n-1)
        setup = front3.Setup(n=n, dx=dx, dt=dx/4)
        for name, u, exact in fields(n):
            target = exact[1:-1, 1:-1, 1:-1]
            actual = front3.acceleration(u, setup)
            error = float(np.max(np.abs(actual-target)) / np.max(np.abs(target)))
            if not math.isfinite(error) or error <= 0:
                raise ArithmeticError(f"{name} n={n}: undefined order, error={error}")
            print(f"{name} n={n} relative_Linf={error!r}", end="")
            if name in previous:
                order = math.log2(previous[name]/error)
                print(f" order={order!r}", end="")
                passed &= order >= MIN_ORDER
            print()
            if n == nodes[-1]:
                passed &= error < MAX_FINE_ERROR
            previous[name] = error
    if not passed:
        raise SystemExit("FAIL: spatial convergence")
    print("PASS: spatial convergence")


if __name__ == "__main__":
    main()
