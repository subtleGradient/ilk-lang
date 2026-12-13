"""Periodic D6 control for PP 1847–1873, 701; see cm-front3/ORDER6.md."""
import math

import numpy as np

import amt_skew_order4 as d4


def symbol(theta):
    return 1.5*np.sin(theta) - .3*np.sin(2*theta) + np.sin(3*theta)/30


_COS = 1 - (5/2)**(1/3)
MAX_SYMBOL = float(symbol(math.acos(_COS)))
CFL = 2/(math.sqrt(3)*MAX_SYMBOL)


def derivative(a, axis, dx):
    def pair(r):
        return np.roll(a, -r, axis) - np.roll(a, r, axis)

    return (45*pair(1) - 9*pair(2) + pair(3))/(60*dx)


def curl(a, dx):
    return np.stack([derivative(a[k], j, dx) - derivative(a[j], k, dx)
                     for j, k in ((1, 2), (2, 0), (0, 1))])


def step(skew, dct, dx):
    """One symmetric split on lower [01,02,03,23,31,12] tensor samples."""
    if (skew.ndim != 4 or skew.shape[0] != 6 or min(skew.shape[1:]) < 7
            or skew.dtype != np.float64 or not np.isfinite(skew).all()):
        raise ValueError("expected six finite float64 skew planes, axes >= 7")
    if not (np.isscalar(dx) and np.isscalar(dct) and math.isfinite(dx)
            and dx > 0 and math.isfinite(dct) and abs(dct) < CFL*dx):
        raise ValueError("outside the periodic D6 curl stability interval")
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        half = skew[3:] + (.5*dct)*curl(skew[:3], dx)
        mixed = skew[:3] - dct*curl(half, dx)
        spatial = half + (.5*dct)*curl(mixed, dx)
        return np.concatenate((mixed, spatial))


def generator(a, dx):
    return np.concatenate((-curl(a[3:], dx), curl(a[:3], dx)))


def signed_checks():
    shape = (9, 12, 17)
    h = .25
    theta = 2*np.pi*np.array([2, -3, 4])/shape
    q = symbol(theta)/h
    carrier = np.exp(1j*sum(t*x for t, x in zip(theta, np.indices(shape))))

    def sample(e, b):
        return (np.r_[e, b][:, None, None, None]*carrier).real

    for i, basis in enumerate(np.eye(6)):
        e, b = basis[:3], basis[3:]
        start = sample(e, b)
        rate = sample(-1j*np.cross(q, b), 1j*np.cross(q, e))
        errors = [d4.relative(generator(start, h), rate)]
        for dt in (-.5*h, .5*h):
            half = b + .5j*dt*np.cross(q, e)
            mixed = e - 1j*dt*np.cross(q, half)
            end = sample(mixed, half + .5j*dt*np.cross(q, mixed))
            errors.append(d4.relative(step(start, dt, h), end))
        print("basis", i, "rate, backward, forward", *errors)
        d4.require(np.all(np.array(errors) <= 1e-12), f"signed basis {i}")
    for sign in (-1, 1):
        try:
            step(start, sign*CFL*h, h)
        except ValueError:
            continue
        d4.require(False, "accepted CFL equality")


def wave(n, mode):
    h = 1/n
    direction = mode/np.linalg.norm(mode)
    e = np.cross(direction, [0, 0, 1])
    e /= np.linalg.norm(e)
    polarization = np.r_[e, -np.cross(direction, e)][:, None, None, None]
    theta = 2*np.pi*mode*h
    angle = sum(t*x for t, x in zip(theta, np.ogrid[:n, :n, :n]))
    start = polarization*np.cos(angle)
    travel = 2*np.pi*np.linalg.norm(mode)
    target = polarization*np.cos(angle-travel)
    # Exact unit time on this Fourier pair, including any stationary part.
    omega = np.linalg.norm(symbol(theta))/h
    rate = generator(start, h)
    end = (start + np.sin(omega)/omega*rate
           + 2*(np.sin(omega/2)/omega)**2*generator(rate, h))
    coefficient = np.sum((end*polarization).sum(axis=0)*np.exp(-1j*angle))
    return d4.relative(end, target), abs(np.angle(coefficient*np.exp(1j*travel)))


if __name__ == "__main__":
    print("NumPy", np.__version__, "max symbol", MAX_SYMBOL, "CFL", CFL)
    signed_checks()
    for m in ((1, 2, 1), (2, -1, -2)):
        rows = np.array([wave(n, np.array(m)) for n in (16, 32, 64)])
        rates = np.log2(rows[:-1]/rows[1:])
        print(m, "L2, phase\n", rows, "\nrates\n", rates)
        d4.require(np.all(rates >= 5.7), f"{m} D6 order")
    d4.split_checks(step, derivative, CFL)
    if d4.failures:
        raise SystemExit(", ".join(d4.failures))
    print("PASS")
