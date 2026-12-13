"""Periodic D4 control for PP 1847–1873, 701; see cm-front3/ORDER4.md."""
import numpy as np

import amt_skew_exact
import amt_transverse as d2


_COS = 1 - np.sqrt(6)/2
MAX_SYMBOL = np.sqrt(1 - _COS**2)*(4 - _COS)/3
CFL = 2/(np.sqrt(3)*MAX_SYMBOL)


def derivative(a, axis, dx):
    near = np.roll(a, -1, axis) - np.roll(a, 1, axis)
    far = np.roll(a, -2, axis) - np.roll(a, 2, axis)
    return (8*near - far)/(12*dx)


def curl(a, dx):
    return np.stack([derivative(a[k], j, dx) - derivative(a[j], k, dx)
                     for j, k in ((1, 2), (2, 0), (0, 1))])


def step(skew, dct, dx):
    """Symmetric split on lower [01,02,03,23,31,12] tensor samples."""
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 5
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew planes, axes >= 5")
    if not (np.isfinite(dx) and dx > 0 and np.isfinite(dct) and abs(dct) < CFL*dx):
        raise ValueError("outside the periodic D4 curl stability interval")
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        half = skew[3:] + (.5*dct)*curl(skew[:3], dx)
        mixed = skew[:3] - dct*curl(half, dx)
        spatial = half + (.5*dct)*curl(mixed, dx)
        return np.concatenate((mixed, spatial))


def relative(a, reference):
    return np.linalg.norm(a-reference)/np.linalg.norm(reference)


def wave(n, m, order):
    h = 1/n
    direction = m/np.linalg.norm(m)
    e = np.cross(direction, [0, 0, 1])
    e /= np.linalg.norm(e)
    polarization = np.r_[e, -np.cross(direction, e)][:, None, None, None]
    theta = 2*np.pi*m*h
    angle = sum(t*x for t, x in zip(theta, np.ogrid[:n, :n, :n]))
    start = polarization*np.cos(angle)
    travel = 2*np.pi*np.linalg.norm(m)
    target = polarization*np.cos(angle-travel)

    rotation = d2.curl if order == 2 else curl

    def generator(a):
        return np.concatenate((-rotation(a[3:], h), rotation(a[:3], h)))

    # Exact in time only on this single pair of wave numbers.
    q = np.sin(theta)
    if order == 4:
        q *= (4-np.cos(theta))/3
    omega = np.linalg.norm(q)/h
    rate = generator(start)
    end = (start + np.sin(omega)/omega*rate
           + 2*(np.sin(omega/2)/omega)**2*generator(rate))
    coefficient = np.sum((end*polarization).sum(axis=0)*np.exp(-1j*angle))
    phase = abs(np.angle(coefficient*np.exp(1j*travel)))
    if order == 2:
        fft_error = relative(end, amt_skew_exact.evolve(start, 1., h, 1))
        print("D2 FFT difference", fft_error)
        require(fft_error <= 1e-11, "D2 FFT")
    return relative(end, target), phase


def split_checks(advance, diff, limit):
    n = 12
    h = 1/n
    grid = np.indices((n, n, n))
    weights = np.arange(1., 7.)[:, None, None, None]
    for bits in np.ndindex(2, 2, 2):
        corner = weights*(-1.)**sum(b*x for b, x in zip(bits, grid))
        require(np.array_equal(advance(corner, h/2, h), corner), str(bits))
    mixed = weights*(-1.)**grid[0]*np.cos(2*np.pi*grid[1]/n)
    motion = relative(advance(mixed, h/2, h), mixed)
    rng = np.random.default_rng(413)
    initial = rng.standard_normal((6, n, n, n))
    gradients = np.stack([diff(a, i, h) for a in initial[:2] for i in range(3)])
    state = gradients
    for _ in range(32):
        state = advance(state, h/2, h)
    drift = relative(state, gradients)

    dt = .99*limit*h
    state = initial
    peak = 0.
    for _ in range(128):
        state = advance(state, dt, h)
        peak = np.maximum(peak, np.linalg.norm(state)/np.linalg.norm(initial))
    for _ in range(128):
        state = advance(state, -dt, h)
    reversal = relative(state, initial)
    print("limit, motion, drift, peak, reversal", limit, motion, drift, peak, reversal)
    require(motion > .01 and drift <= 1e-12, "stationary modes")
    require(peak < 8 and reversal <= 1e-11, "split stability/reversal")
    for sign in (-1, 1):
        try:
            advance(initial, sign*1.01*limit*h, h)
        except ValueError:
            continue
        require(False, "accepted unstable step")


failures = []


def require(ok, label):
    if not ok:
        print("FAIL", label)
        failures.append(label)


if __name__ == "__main__":
    for mode in ((1, 2, 1), (2, -1, -2)):
        errors = {}
        for degree in (2, 4):
            rows = np.array([wave(n, np.array(mode), degree) for n in (16, 32, 64)])
            rates = np.log2(rows[:-1]/rows[1:])
            print(mode, degree, "L2, phase\n", rows, "\nrates\n", rates)
            require(np.all(rates >= (1.8 if degree == 2 else 3.7)), f"{mode} D{degree} order")
            errors[degree] = rows
        require(np.all(errors[4] < errors[2]), "dispersion")
    split_checks(d2.step, d2.derivative, 2/np.sqrt(3))
    split_checks(step, derivative, CFL)
    if failures:
        raise SystemExit(", ".join(failures))
    print("PASS")
