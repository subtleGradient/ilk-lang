"""Offline AMTGRID1 ball moment of flat partial total divergence. See COLD-BALL.md."""
import argparse
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

if __package__:
    from . import amt_record, amt_sample
else:
    import amt_record
    import amt_sample


def _terms(samples, indices, center, steps, radius):
    # Validate all ten coordinates, even outside support. p is already raised.
    q, p, k = amt_sample._symmetric(samples)
    t = (indices[0]-center[0])*steps[0]/radius
    if abs(t) >= 1:
        return 0., 0.
    x = np.array([(i-c)*steps[1]/radius for i, c in zip(indices[1:], center[1:])])
    s = t*t + np.sum(x*x, axis=0)
    # At q=1, validation requires p=0. H vanishes without a frame.
    use = (s < 1) & (q < 1)
    if not use.any():
        return 0., 0.
    q, p, k, x = q[use], p[:, use], k[use], x[:, use]
    a = 1-q
    b = a/q
    m = np.hypot.reduce(p, axis=0)
    rank = m*(m/k)
    trace = a + 3*b + 2*rank

    # Time/parallel block [[a+rank,m],[m,b+rank]] has determinant a*b.
    # Complete the square; for p=0 treat all spatial directions as transverse.
    axis = np.divide(p, m, out=np.zeros_like(p), where=m != 0)
    along = np.sum(axis*x, axis=0)
    transverse = x-axis*along
    h = b+rank
    quadratic = (a*(b/h)*t*t + h*(along+(m/h)*t)**2
                 + b*np.sum(transverse**2, axis=0))
    u = 1-s[use]
    return np.sum(trace*u**4), np.sum(8*quadratic*u**3)


def ball(path, center, radius):
    """Nonnegative bulk, radial and signed bulk−radial (minus source moment), m⁴.

    center: zero-based (t,x,y,z) node. radius: metres in (ct,x,y,z).
    """
    grid, (dct, dx) = amt_record.read(path)
    nt, _, nx, ny, nz = grid.shape
    shape = nt, nx, ny, nz
    steps = dct, dx, dx, dx
    if not math.isfinite(radius) or radius <= 0:
        raise ValueError("need a positive finite radius")
    if len(center) != 4 or any(type(i) is not int or not 0 <= i < n
                               for i, n in zip(center, shape)):
        raise ValueError("need a grid node in t,x,y,z")
    if any(min(i, n-1-i)*h < radius for i, n, h in zip(center, shape, steps)):
        raise ValueError("clipped ball support")

    with np.errstate(all="raise"):
        volume = np.prod(steps)
        sums = np.zeros(2)
        for t, frame in enumerate(grid):
            flat = frame.reshape(10, -1)
            for start in range(0, flat.shape[1], 8192):
                samples = np.asarray(flat[:, start:start+8192], dtype=np.float64)
                xyz = np.unravel_index(np.arange(start, start+samples.shape[1]), shape[1:])
                try:
                    sums += _terms(samples, (t, *xyz), center, steps, radius)
                except (ValueError, ArithmeticError) as exc:
                    raise ValueError(f"frame {t}, spatial block at {start}: {exc}") from exc
        bulk, radial = sums*volume
        if not np.isfinite([bulk, radial]).all():
            raise ArithmeticError("nonfinite ball integral")
        return dict(bulk=float(bulk), radial=float(radial), residual=float(bulk-radial))


def _fixture(path, n, radius, case):
    """Isolated comparison records, one frame at a time."""
    x = np.arange(-n, n+1)/n
    xyz = np.ix_(x, x, x)
    r2 = sum(v*v for v in xyz)
    e = np.array([2., -1., 2.])/3
    projection = sum(i*v for i, v in zip(e, xyz))

    def frames():
        for i in range(-2*n, 2*n+1):
            t = i/(2*n)
            a = np.zeros((10, *r2.shape))
            a[0] = .8
            if case == "rest":
                a[0] = 1.
            elif case == "load":
                a[0] = 1/(1+.5*(t*t+r2))
            elif case in ("boost", "skew"):
                a[1:4] = np.array([.2, -.1, .2])[:, None, None, None]
                if case == "skew":
                    a[4:] = 2.**90
            elif case in ("plus", "minus"):
                b = .25 if case == "plus" else -.25
                a[1:4] = e[:, None, None, None]*(b*t*projection)
            else:
                raise ValueError(case)
            yield a

    amt_record.write(path, frames(), shape=(4*n+1, *r2.shape), dct=radius/(2*n), dx=radius/n)


def _reject(path):
    center = (4, 2, 2, 2)
    _fixture(path, 2, 1., "rest")
    for r in (0., -1., math.nan, math.inf, 1.01):
        np.testing.assert_raises(ValueError, ball, path, center, r)
    for node in ((-1, 2, 2, 2), (4, 2., 2, 2), (3, 2, 2, 2), (4, 2, 2, 3)):
        np.testing.assert_raises(ValueError, ball, path, node, 1.)
    data = np.memmap(path, dtype=amt_record.F64, mode="r+", offset=amt_record.HEADER.size,
                     shape=(9, 10, 5, 5, 5))
    for channel, value in ((0, 0.), (0, 1.1), (1, .1), (3, np.inf), (9, np.nan)):
        entry = (0, channel, 0, 0, 0)  # outside support
        original = data[entry]
        data[entry] = value
        np.testing.assert_raises(ValueError, ball, path, center, 1.)
        data[entry] = original
    del data
    with path.open("r+b") as f:
        for magic in (b"PENDING", amt_record.SKEW):
            f.seek(0)
            f.write(magic)
            f.flush()
            np.testing.assert_raises(ValueError, ball, path, center, 1.)
        f.seek(0)
        f.write(amt_record.MAGIC)
        f.truncate(path.stat().st_size-1)
    np.testing.assert_raises_regex(ValueError, "payload size", ball, path, center, 1.)


def check():
    radius = 1.5
    scale = math.pi**2*radius**4
    constant = 1.25*scale/30
    # Independent integrated source, not the sampled test gradient.
    x, weights = np.polynomial.legendre.leggauss(48)
    s = (x+1)/2
    load = -scale/4*np.dot(weights/2, s**2*(1-s)**4*(3+(1+s/2)**-2))
    difference = -scale/(4*105)
    print("reference constant, load, difference", constant, load, difference)
    errors = []
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/"control.amt"
        for n in (3, 6, 12):
            results = {}
            for case in ("rest", "boost", "skew", "load", "plus", "minus"):
                _fixture(path, n, radius, case)
                result = ball(path, (2*n, n, n, n), radius)
                print(n, case, result)
                results[case] = result
                path.unlink()
            boost = results["boost"]
            np.testing.assert_equal(list(results["rest"].values()), [0., 0., 0.])
            np.testing.assert_equal(results["skew"], boost)
            np.testing.assert_equal(results["plus"]["bulk"], results["minus"]["bulk"])
            delta = results["plus"]["residual"]-results["minus"]["residual"]
            err = np.abs([boost["bulk"]/constant-1, boost["radial"]/constant-1,
                          boost["residual"]/constant, results["load"]["residual"]/load-1,
                          delta/difference-1])
            print(n, "difference", delta, "errors", err)
            errors.append(err)
        _reject(path)
    np.testing.assert_array_less(errors[-1], 1e-4)
    np.testing.assert_array_less(10*errors[-1], errors[0])
    print("refinement, skew invariance, mixed signs and rejection checks passed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_subparsers(required=True, dest="command")
    command.add_parser("check")
    read = command.add_parser("ball")
    read.add_argument("path")
    read.add_argument("center", type=int, nargs=4, help="t x y z indices")
    read.add_argument("radius", type=float, help="metres")
    args = parser.parse_args()
    if args.command == "check":
        check()
    else:
        print(json.dumps(ball(args.path, args.center, args.radius), allow_nan=False))
