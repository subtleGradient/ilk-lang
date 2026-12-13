"""Fixed-lattice time control for front3.frames, not a spatial or physics test.

CM 141–167: displacement strain supplies bulk and deviatoric stresses;
both act against baseline inertia, not the isochoric EM specialization.
The driven box, clocks and acceptance criteria are numerical fixtures.
"""
import argparse
import math

import numpy as np

import front3


TIMES = (2, 4, 8)
DRIVE = 4
RATES = (8, 16, 32, 64)
MIN_ORDER = 1.9
MAX_ERROR = .001
REFERENCE_LIMIT = 1e-8
INSIDE = np.s_[1:-1, 1:-1, 1:-1]


def setup(rate):
    return front3.Setup(n=7, dx=1., offset=1., amplitude=.01, sides="both",
                        dt=1/rate, drive_steps=DRIVE*rate, steps=TIMES[-1]*rate,
                        stride=TIMES[0]*rate)


def reference(rate):
    """RK4 on the interior first-order system with continuous face forcing."""
    s = setup(rate)
    grid = np.zeros((s.n, s.n, s.n, 3))
    for face, profile in front3.patches(s):
        grid[face, :, :, 0] = profile
    # Linearity splits the fixed stencil into homogeneous and driven parts.
    forcing = front3.acceleration(grid, s)
    grid.fill(0.)

    def rhs(t, state):
        grid[INSIDE] = state[0]
        a = front3.acceleration(grid, s)
        if 0 < t < DRIVE:
            a += math.sin(math.pi*t/DRIVE)**2 * forcing
        return np.stack((state[1], a))

    h = s.dt
    state = np.zeros((2, *forcing.shape))
    samples = {}
    for step in range(s.steps):
        t = step*h
        k1 = rhs(t, state)
        k2 = rhs(t+h/2, state+h/2*k1)
        k3 = rhs(t+h/2, state+h/2*k2)
        k4 = rhs(t+h, state+h*k3)
        state += h/6*(k1 + 2*k2 + 2*k3 + k4)
        if (step+1)*h in TIMES:
            samples[(step+1)*h] = state.copy()
    return samples


def sampled(rate, backend):
    s = setup(rate)
    samples = {}
    for step, u, v in front3.frames(s, backend):
        t = step*s.dt
        if t in TIMES:
            samples[t] = np.stack((u[INSIDE], v[INSIDE]))
    if set(samples) != set(TIMES):
        raise ValueError(f"dt={s.dt}: expected {TIMES}, got {tuple(samples)}")
    return samples


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--backend", choices=front3.BACKENDS, default="numpy")
    backend = parser.parse_args().backend
    front3.source()
    target = reference(256)
    previous = {}
    failures = []
    for rate in (128, *RATES):
        check_ref = rate == 128
        actual = reference(rate) if check_ref else sampled(rate, backend)
        for t in TIMES:
            for i, field in enumerate(("u", "v")):
                expected = target[t][i]
                scale = float(np.max(np.abs(expected)))
                label = f"{'RK4' if check_ref else 'frames'} dt={1/rate} t={t} {field}"
                if not 0 < scale < math.inf:
                    raise ArithmeticError(f"{label}: invalid reference norm {scale}")
                error = float(np.max(np.abs(actual[t][i]-expected))) / scale
                if not math.isfinite(error):
                    raise ArithmeticError(f"{label}: relative_Linf={error}")
                row = f"{label} relative_Linf={error!r}"
                if check_ref:
                    passed = error < REFERENCE_LIMIT
                else:
                    passed = error > 0 and (rate != RATES[-1] or error < MAX_ERROR)
                    if (t, i) in previous:
                        prior = previous[t, i]
                        order = math.log2(prior/error) if prior and error else None
                        row += f" order={order}"
                        passed &= order is not None and order >= MIN_ORDER
                    previous[t, i] = error
                print(row, "PASS" if passed else "FAIL")
                if not passed:
                    failures.append(label)
        if check_ref and failures:
            raise SystemExit("Unresolved reference: " + ", ".join(failures))
    if failures:
        raise SystemExit("FAIL: " + ", ".join(failures))
    print("PASS: fixed-lattice time convergence")


if __name__ == "__main__":
    main()
