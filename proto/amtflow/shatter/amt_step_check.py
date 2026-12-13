"""What does the weak stress divergence constrain on a tensor stencil?

PP §§3–5. Coordinate directions here are algebraic probes, not admissible
physical motions. In particular the flat sample is not an interior point.
"""
import numpy as np

import amt_sample


def stencil(future):
    # Centered stencil with fixed past and nontrivial spatial neighbors.
    a = np.zeros((10, 3, 3, 3, 3))
    a[0] = 1.
    a[0, 1, 2, 1, 1] = .999
    a[9, 1, 1, 2, 1] = 1e-6
    a[:, 2, 1, 1, 1] = future
    return a


def divergence(future):
    return amt_sample.weak_divergence(stencil(future), (.5, 1., 1., 1.))[:, 0, 0, 0, 0]


def candidates(exponent):
    q, beta = 1-2.**-exponent, .125
    k = (1/q-q)/(1-beta**2)
    first, second = np.zeros((2, 10))
    first[0] = q-k*beta**2
    second[0] = q
    second[1] = second[4] = k*beta
    return first, second


def main():
    # Around q<1, p=0, the p²/k contribution to T^00 has zero derivative.
    # T^0i/Pc = p_i - A_0i. Central probes cancel the even energy term.
    a = np.zeros(10)
    a[0] = 1-2**-10
    h = 2**-20
    rows = np.stack([(divergence(a+d)-divergence(a-d))/(2*h)
                     for d in np.eye(10)*h], axis=1)
    expected = np.zeros((4, 10))
    expected[0, 0] = -1
    expected[1:, 1:4] = np.eye(3)
    expected[1:, 4:7] = -np.eye(3)
    np.testing.assert_allclose(rows, expected, rtol=0, atol=1e-13)
    cyclic = np.eye(10)[7:10]
    skew = -np.eye(10)[4:7]
    ranks = [np.linalg.matrix_rank(m) for m in
             (rows, np.vstack((rows, cyclic)), np.vstack((rows, cyclic, skew)))]
    np.testing.assert_array_equal(ranks, [4, 7, 10])
    print("loaded time rows: full / +cyclic / +separate skew", *ranks)

    # Two distinct algebraic future samples even at finite increments.
    # Their temporal stress rows coincide; no claim of full compatibility.
    for exponent in (10, 20, 30):
        first, second = candidates(exponent)
        error = np.max(abs(divergence(first)-divergence(second)))
        print("q", second[0], "mixed difference", second[1], "residual difference", error)
        if not error < 1e-13 or not second[1] > 1e-13:
            raise AssertionError("failed finite ambiguity check")

    flat = np.zeros(10)
    flat[0] = 1.
    np.testing.assert_array_equal(amt_sample.lower(flat), np.diag([-1., 1., 1., 1.]))
    try:
        amt_sample.frame_beta(flat)
    except ValueError:
        print("flat frame indeterminate; no interior-rank extrapolation")
    else:
        raise AssertionError("frame inferred at flat rest")


if __name__ == "__main__":
    main()
