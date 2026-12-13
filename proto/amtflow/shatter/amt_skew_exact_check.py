"""Frozen synthetic controls only: same space grid, fixed final ct, refine time."""
import numpy as np

from amt_skew_exact import evolve
from amt_transverse import curl, derivative, step


def check_modes():
    # A02 varying along x drives A12 with positive derivative. Starting
    # instead from A12 also drives A02 positively (raised divergence).
    x = np.arange(8)[:, None, None]
    for source, target in ((1, 5), (5, 1)):
        a = np.zeros((6, 8, 6, 4))
        a[source] = np.sin(np.pi*x/4)
        expected = np.zeros_like(a)
        phase = np.sin(np.pi/4)*1.5
        expected[source] = a[source]*np.cos(phase)
        expected[target] = np.cos(np.pi*x/4)*np.sin(phase)
        np.testing.assert_allclose(evolve(a, .25, .5, 3), expected, atol=2e-14, rtol=0)

    # Centered gradient and all DC/Nyquist corners are stationary.
    grid = np.indices(a.shape[1:])
    scalar = np.random.default_rng(17).normal(size=a.shape[1:])
    grad = np.stack([derivative(scalar, i, .5) for i in range(3)])
    stationary = np.concatenate((grad, -grad))
    for i, bits in enumerate(np.ndindex(2, 2, 2)):
        stationary[i % 6] += (-1.)**np.einsum("i,ixyz->xyz", bits, grid)
    np.testing.assert_allclose(evolve(stationary, .25, .5, 1000), stationary,
                               atol=2e-14, rtol=0)


def check_time():
    dx, final = .5, 1.
    for seed in (13, 29, 47):
        raw = np.random.default_rng(seed).normal(size=(6, 8, 9, 10))
        solenoidal = np.concatenate((curl(raw[:3], dx), curl(raw[3:], dx)))
        for label, initial in (("raw", raw), ("solenoidal", solenoidal)):
            exact = evolve(initial, final, dx, 1)
            errors = []
            for steps in (8, 16, 32, 64):
                state = initial.copy()
                for _ in range(steps):
                    state = step(state, final/steps, dx)
                errors.append(np.linalg.norm(state-exact)/np.linalg.norm(exact))
            orders = np.log2(np.array(errors[:-1])/errors[1:])
            print(seed, label, "relative L2", errors, "orders", orders)
            np.testing.assert_allclose(orders, 2, atol=.08, rtol=0)


if __name__ == "__main__":
    check_modes()
    check_time()
