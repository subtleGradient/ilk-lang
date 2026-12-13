"""Local derivative probes, not two global solutions or physical launches."""
import numpy as np

from amt_inc import inc
from amt_sample import lower, weak_divergence
from amt_step_check import candidates, stencil


H = (.5, 1., 1., 1.)


def residuals(a):
    return weak_divergence(a, H)[:, 0, 0, 0], inc(lower(a), H)


def volume_check(n):
    """Test every interior equation for a future change in U_i0 only.

    Fixed outer face samples. Each change is the difference between
    opposite p=e states, so only the lower i0 slot varies. Unit basis
    amplitudes normalize this linear difference operator, not the state.
    """
    shape = (n-2,)*3
    cells = list(np.ndindex(shape))
    response = np.zeros((len(cells), 16, len(cells), 3))
    for axis in range(3):
        for j in range(3):
            local = np.zeros((4, 4, 3, 3, 3, 3))
            index = [1, 1, 1]
            index[j] = 2
            local[axis+1, 0, 2, *index] = 1.
            plus = inc(local, H).ravel()
            for row, cell in enumerate(cells):
                for sign in (-1, 1):
                    at = list(cell)
                    at[j] += sign
                    if 0 <= at[j] < n-2:
                        col = np.ravel_multi_index(at, shape)
                        response[row, :, col, axis] += sign*plus
    matrix = response.reshape(16*len(cells), -1)
    missing = matrix.shape[1]-np.linalg.matrix_rank(matrix)
    print("fixed faces", n, "unknowns", matrix.shape[1], "numerical nullity", missing)
    if missing != (3 if n % 2 else 0):
        raise AssertionError("unexpected centered-stencil nullity")
    if n % 2:
        # Verify all three candidates on the actual non-linear decoder
        # and full local stencils, not just the assembled coefficient matrix.
        _, original = candidates(20)
        for axis in range(3):
            base = np.roll(original[1:4], axis)
            sample = original.copy()
            sample[1:4] = sample[4:7] = base
            a = np.broadcast_to(sample[:, None, None, None, None], (10, 3, n, n, n)).copy()
            a[1:7, 2, 1:-1:2, 1:-1:2, 1:-1:2] *= -1
            for i, j, k in cells:
                div, y = residuals(a[:, :, i:i+3, j:j+3, k:k+3])
                np.testing.assert_array_equal(div, 0.)
                np.testing.assert_array_equal(y, 0.)
            # Independent mixed difference at a spatial edge midpoint
            # (no additional state or smoothing). The odd-node pattern
            # cannot hide from consecutive-node differences.
            u = lower(a)[axis+1, 0]
            edge = np.diff(u[2]-u[0], axis=axis)/(2*H[0]*H[axis+1])
            expected = 4*abs(base[axis])/(2*H[0]*H[axis+1])
            np.testing.assert_equal(np.max(abs(edge)), expected)
            print("axis", axis, "edge mixed derivative peak", expected)


def main():
    for n in (10, 20, 30):
        first, second = candidates(n)
        d1, y1 = residuals(stencil(first))
        d2, y2 = residuals(stencil(second))
        # Only the future center changed. Its mixed derivative weights
        # vanish, leaving precisely the pure time block of the double dual.
        b = (lower(second)-lower(first))[1:, 1:]/H[0]**2
        expected = np.zeros((4, 4))
        expected[1:, 1:] = (np.eye(3)*b.trace()-b.T)/4
        np.testing.assert_allclose(y2-y1, expected, atol=1e-15, rtol=0)
        np.testing.assert_array_equal(y2[0], y1[0])
        np.testing.assert_array_equal(y2[:, 0], y1[:, 0])
        gap = np.max(abs(y2-y1))
        print(n, "div gap", np.max(abs(d2-d1)), "Inc gap", gap,
              "Inc norms", np.max(abs(y1)), np.max(abs(y2)))
        if not (np.max(abs(d2-d1)) < 1e-13 and gap > 1e-13):
            raise AssertionError("unexpected separation")

        # With p=e, changing both signs preserves the time row and
        # spatial block. Isolate that direction on a constant stencil.
        a = np.broadcast_to(second[:, None, None, None, None], (10, 3, 3, 3, 3)).copy()
        for sign in (1, -1):
            a[[1, 4], 2, 1, 1, 1] = sign*second[1]
            div, y = residuals(a)
            np.testing.assert_array_equal(div, 0.)
            np.testing.assert_array_equal(y, 0.)
        # Moving a changed sample onto the edge of a mixed stencil must
        # be detectable. One point's null space is not a domain null space.
        a[[1, 4], 2, 1, 2, 1] = -second[1]
        neighbor = np.max(abs(residuals(a)[1]))
        print(n, "sign flip center: both zero; mixed neighbor", neighbor)
        if not neighbor > 1e-13:
            raise AssertionError("neighbor change missed")
    for n in (5, 6):
        volume_check(n)


if __name__ == "__main__":
    main()
