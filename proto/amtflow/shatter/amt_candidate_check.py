"""Pointwise PP §2–3 load test on the actual finite probes of amt_step_check."""
from fractions import Fraction
from unittest.mock import patch

import numpy as np

import amt_sample
import amt_step_check


def check(sample):
    eta = np.diag([-1., 1., 1., 1.])
    q = sample[0]
    beta = amt_sample.frame_beta(sample)
    u = np.r_[1., beta] / np.sqrt(1 - beta @ beta)
    lower = amt_sample.lower(sample)
    s = (lower + lower.T) / 2
    np.testing.assert_allclose(eta @ s @ u, q*u, atol=1e-15, rtol=0)
    e = u @ ((lower - lower.T) / 2)
    # Only the 01 plane is present; a boost along x preserves this area form.
    assert np.all(sample[[2, 3, 5, 6, 7, 8, 9]] == 0)
    np.testing.assert_allclose(e @ eta @ e, sample[4]**2, atol=0, rtol=1e-15)
    for inverse_alpha in (137, Fraction("137.036")):
        # Exact sign on the stored binary64 coordinates, independent of boost rounding.
        margin = 1 - Fraction(float(q)) - inverse_alpha**3 * Fraction(float(sample[4]))**2
        print(f"1/alpha={float(inverse_alpha):g} beta_x={beta[0]:.10g} "
              f"R={float(margin):+.8e} R-beta²={float(margin)-beta@beta:+.8e}")


def main():
    # Observe inputs without changing the probe or using its residuals.
    with patch.object(amt_step_check, "divergence", wraps=amt_step_check.divergence) as probe:
        amt_step_check.main()
    pairs = probe.call_args_list[-6:]
    for i, n in enumerate((10, 20, 30)):
        first, second = (call.args[0] for call in pairs[2*i:2*i+2])
        assert second[0] == 1 - 2.**-n and second[1] == second[4] > 0
        assert first[0] < second[0] and np.all(first[1:] == 0)
        print("n =", n, "first then second")
        check(first)
        check(second)


if __name__ == "__main__":
    main()
