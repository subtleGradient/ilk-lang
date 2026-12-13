"""Synthetic spatial convergence only, PP §13.1 (1847–1873) and raising (701).

In the weak defect-free indexed control, raised divergence gives e'=-curl b
and lower closure gives b'=curl e for [01,02,03] and [23,31,12], time ct.
Periodic unit box and random transverse coefficients are numerical fixtures.
Frozen: both relative L2 orders in [1.9, 2.1], final relative L2 below 1%.
"""
from itertools import product

import numpy as np

from amt_skew_exact import evolve


def samples(n, indices, coefficients):
    """Evaluate the same real trigonometric polynomial on each grid."""
    spectrum = np.zeros((6, n, n, n), dtype=np.complex128)
    for (x, y, z), pair in zip(indices, coefficients):
        spectrum[:, x, y, z] = pair.ravel()
        spectrum[:, -x, -y, -z] = pair.conj().ravel()
    return np.fft.ifftn(spectrum, axes=(1, 2, 3), norm="forward").real.copy()


def main():
    # One independent complex draw per conjugate pair, no DC or Nyquist.
    indices = np.array([m for m in product(range(-2, 3), repeat=3) if m > (0, 0, 0)])
    k = 2*np.pi*indices[:, None, :]
    omega = np.linalg.norm(k, axis=-1, keepdims=True)
    direction = k/omega
    rng = np.random.default_rng(1847)
    real, imag = rng.standard_normal((2, len(indices), 2, 3))
    initial = real + 1j*imag
    initial -= direction*np.sum(direction*initial, axis=-1, keepdims=True)

    # Continuous comparison only: each transverse mode solves a harmonic
    # oscillator with initial derivative fixed by the two indexed curls.
    final = .125
    derivative = 1j*np.cross(k, initial[:, ::-1])
    derivative[:, 0] *= -1
    target = np.cos(omega*final)*initial + np.sin(omega*final)*derivative/omega

    errors = []
    for n in (24, 48, 96):
        # Transverse to k need not mean transverse to q. The centered
        # generator leaves this longitudinal part stationary; retain it
        # rather than changing the input polynomial with resolution.
        q = n*np.sin(k/n)
        longitudinal = np.sum(q*initial, axis=-1)/np.linalg.norm(q, axis=-1)
        fraction = np.linalg.norm(longitudinal)/np.linalg.norm(initial)
        actual = evolve(samples(n, indices, initial), final, 1/n, 1)
        expected = samples(n, indices, target)
        error = np.linalg.norm(actual-expected)/np.linalg.norm(expected)
        print(n, "centered longitudinal L2 fraction", fraction, "relative L2", error)
        errors.append(error)

    orders = np.log2(np.array(errors[:-1])/errors[1:])
    print("orders", orders)
    if not (np.all((1.9 <= orders) & (orders <= 2.1)) and errors[-1] < .01):
        raise AssertionError("spatial convergence outside frozen limits")


if __name__ == "__main__":
    main()
