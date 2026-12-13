"""Synthetic stencil controls only; freeze absolute fraction error before runs."""
import json

import numpy as np

from amt_skew_modes import fractions
from amt_transverse import curl, derivative


ATOL = 1e-13


def check(a, dc, checker, longitudinal, propagating):
    before = a.copy()
    a.setflags(write=False)
    result = fractions(a, .25)
    np.testing.assert_array_equal(a, before)
    expected = dict(zero_frequency=dc, checkerboard=checker,
                    longitudinal=longitudinal, frozen=dc+checker+longitudinal,
                    propagating=propagating)
    print(a.shape, json.dumps(result, allow_nan=False))
    for key, target in expected.items():
        np.testing.assert_allclose(result[key], target, atol=ATOL, rtol=0, err_msg=key)


def main():
    x, y, z = np.ogrid[:8, :6, :10]
    a = np.zeros((6, 8, 6, 10))
    # Squared norms per site: DC 1, checkerboards 4+1, longitudinal 2,
    # transverse 8 (Nyquist x but non-null y).
    a[0] = 1
    a[1] = 2*(-1.)**x
    a[4] = (-1.)**(x+y+z)
    a[5] = 2*np.cos(2*np.pi*z/10)
    a[3] = 4*(-1.)**x*np.sin(2*np.pi*y/6)
    check(a, 1/16, 5/16, 2/16, 8/16)

    # Highest odd-grid bins are not Nyquist. Use the real-space stencil
    # independently: gradients are parallel, curls perpendicular, even
    # when the continuum wavevector points in a different direction.
    x, y, z = np.ogrid[:7, :9, :5]
    wave = np.cos(2*np.pi*(3*x/7-2*y/9+z/5))
    gradient = np.stack([derivative(wave, i, .25) for i in range(3)])
    transverse = curl(np.stack((wave, -wave, wave)), .25)
    zero = np.zeros_like(gradient)
    check(np.concatenate((gradient, zero)), 0, 0, 1, 0)
    check(np.concatenate((zero, transverse))*1e-200, 0, 0, 0, 1)
    with np.testing.assert_raises(ValueError):
        fractions(np.zeros_like(a), .25)


if __name__ == "__main__":
    main()
