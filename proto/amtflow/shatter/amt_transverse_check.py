"""Manufactured waves, not a discovery launch. PP §13.1 indexed equations."""
import math

import numpy as np

from amt_transverse import derivative, step


def wave(n, ct):
    # k=(1,1,1), transverse polarization (1,-1,0).
    # Propagation along +k requires b = -unit(k) cross e.
    x, y, z = np.ogrid[:n, :n, :n]
    phase = 2*math.pi*((x+y+z)/n-math.sqrt(3)*ct)
    w = np.cos(phase)
    s = w/math.sqrt(3)
    return np.stack((w, -w, 0*w, -s, -s, 2*s))


def div(a, dx):
    return sum(derivative(v, i, dx) for i, v in enumerate(a))


def main():
    flat = np.zeros((6, 5, 5, 5))
    np.testing.assert_array_equal(step(flat, .5, 1.), flat)
    # At the central node let only ∂1 A02 = 1. The lower 012 cycle
    # requires ∂0 A12 = 1. Reversing both RHS signs is equivalent to -h.
    # Linear data are exact here: the periodic seam is out of stencil reach.
    probe = np.zeros((6, 9, 9, 9))
    probe[1] = np.arange(-4, 5)[:, None, None]
    for sign in (1, -1):
        updated = step(probe, sign*.25, 1.)
        residual = updated[5, 4, 4, 4]/.25-1
        print("RHS sign", sign, "012 residual", residual)
        if residual != sign-1:
            raise AssertionError("ordered-plane sign control failed")
    previous = None
    for n in (16, 32, 64):
        dx, dct = 1/n, .5/n
        initial = wave(n, 0.)
        a = initial
        for _ in range(n//4):
            a = step(a, dct, dx)
        error = float(np.max(abs(a-wave(n, .125))))
        drift = max(float(np.max(abs(div(a[i:i+3]-initial[i:i+3], dx)))) for i in (0, 3))
        for _ in range(n//4):
            a = step(a, -dct, dx)
        reverse = float(np.max(abs(a-initial)))
        order = math.log2(previous/error) if previous is not None else None
        print(n, "error", error, "order", order, "div drift", drift, "reverse", reverse)
        if not (drift < 1e-12 and reverse < 1e-12 and (order is None or order >= 1.9)):
            raise AssertionError("transverse control failed")
        previous = error


if __name__ == "__main__":
    main()
