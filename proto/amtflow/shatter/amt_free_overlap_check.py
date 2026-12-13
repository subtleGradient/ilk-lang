"""Synthetic constraint propagation, frozen in 635635b. No physical admission."""
import numpy as np

import amt_sample
from amt_frame_load import frame_load


N, Q, ALPHA, AMP = 16, .5, .25, 1/16
ETA = np.array([-1, 1, 1, 1])


def fixture(right, left):
    samples = np.zeros((10, N))
    samples[0] = Q
    samples[5, [right, left]] = AMP
    samples[9, [right, left]] = -AMP, AMP
    return amt_sample.lower(samples)


def advance(previous, current):
    """Unit Courant, periodic x; advance every lower entry independently."""
    return np.roll(current, 1, axis=-1) + np.roll(current, -1, axis=-1) - previous


def skew(u):
    return (u - u.swapaxes(0, 1))/2


def check_cell(previous, current):
    # Unit spacings in s=ct and x. Average along the other cell axis.
    delta = current - previous
    total = current + previous
    ds = (delta + np.roll(delta, -1, axis=-1))/2
    dx = (np.roll(total, -1, axis=-1) - total)/2
    a_s, a_x = skew(ds), skew(dx)
    for name, t, x in (("full", ds, dx), ("skew", a_s, a_x)):
        divergence = ETA[:, None]*(-t[0] + x[1])
        np.testing.assert_array_equal(divergence, 0, err_msg=name)
    # Lower cyclic sums in 012, 013, 023, 123 order; no y,z dependence.
    closure = np.stack([a_s[1, 2] - a_x[0, 2], a_s[1, 3] - a_x[0, 3],
                        a_s[2, 3], a_x[2, 3]])
    np.testing.assert_array_equal(closure, 0, err_msg="closure")


def check_slice(step, u):
    # Exact shift oracle, never used by advance.
    f = AMP*(np.arange(N) == (4 + step) % N)
    g = AMP*(np.arange(N) == (12 - step) % N)
    expected = np.zeros_like(u)
    expected[0, 0] = -Q
    expected[1, 1] = expected[2, 2] = expected[3, 3] = 1/Q
    expected[0, 2], expected[2, 0] = f + g, -f - g
    expected[1, 2], expected[2, 1] = g - f, f - g
    np.testing.assert_array_equal(u, expected, err_msg=f"step {step}")
    q = -u[0, 0]
    np.testing.assert_array_equal(q*u[1:, 1:].diagonal().T, 1)
    a = skew(u)
    cost = np.sum(a[0, 1:]**2, axis=0)/ALPHA**3
    margin = 1 - q - cost
    frame = frame_load(amt_sample.encode(u, max_error=0), ALPHA)
    np.testing.assert_array_equal(frame.known, True)
    np.testing.assert_array_equal(frame.charge, cost)
    np.testing.assert_array_equal(frame.margin, margin)
    normalized = margin/(1 - q)
    bad = np.flatnonzero(normalized < 0)
    print(f"step={step} min={normalized.min()} negative={bad.tolist()}")
    if bad.size:
        np.testing.assert_equal(step, 4)
        np.testing.assert_array_equal(bad, [8])
        np.testing.assert_array_equal(a[:2, 2, 8]/AMP, [2, 0])
        np.testing.assert_equal(normalized[8], -1)
        print(f"STOP site=8 pair/a={a[:2, 2, 8]/AMP} "
              f"charge={cost[8]} margin={margin[8]}")
        return True
    np.testing.assert_equal(normalized.min(), .5)
    return False


def main():
    previous, current = fixture(3, 13), fixture(4, 12)
    check_slice(-1, previous)
    for step in range(5):
        check_cell(previous, current)
        if check_slice(step, current):
            return
        if step < 4:
            previous, current = current, advance(previous, current)
    raise AssertionError("no negative margin by step 4")


if __name__ == "__main__":
    main()
