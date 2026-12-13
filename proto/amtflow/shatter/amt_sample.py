"""Tensor-only coordinates for PP §3's subcritical Minkowski-background form.

Axis 0: q (minus comoving temporal diagonal), S^0i in xyz order,
then lower A_0x,A_0y,A_0z,A_yz,A_zx,A_xy in the common sampling frame.
Other axes are sample axes. No velocity or local frame data are inputs.
"""
import numpy as np


PLANES = ((0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2))


def _array(data, prefix):
    data = np.asarray(data)
    if data.shape[:len(prefix)] != prefix or data.dtype != np.float64:
        raise ValueError(f"expected float64 tensor with leading dimensions {prefix}")
    if not np.isfinite(data).all():
        raise ValueError("nonfinite tensor sample")
    return data


def _symmetric(samples):
    a = _array(samples, (10,))
    q, p = a[0], a[1:4]
    if np.any((q <= 0) | (q > 1)):
        raise ValueError("outside the continuous chart: require 0 < q <= 1")
    if np.any((q == 1) & np.any(p != 0, axis=0)):
        raise ValueError("flat symmetric sector cannot carry mixed momentum")
    # PP 164–174: S^μν = η^μν/q + d u^μ u^ν, d=1/q-q.
    # k=d γ², p=k β, k²-d k-|p|²=0. No unique frame when d=0.
    d = (1-q)*(1+q)/q
    k = .5*d + np.hypot(.5*d, np.hypot.reduce(p, axis=0))
    return q, p, k


def validate(samples):
    """Check the tensor coordinate domain, without materializing 16 entries."""
    with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
        _symmetric(samples)


def frame_beta(samples):
    """Timelike eigenframe speed / c, not an assumed material velocity."""
    with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
        _, p, k = _symmetric(samples)
        if np.any(k == 0):
            raise ValueError("flat symmetric sector does not select a frame")
        beta = p/k
        if np.any(np.hypot.reduce(beta, axis=0) >= 1):
            raise ArithmeticError("timelike frame unresolved at this precision")
        return beta


def lower(samples):
    """Decode U_μν. The six skew components are signed tensor entries."""
    a = _array(samples, (10,))
    with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
        q, p, k = _symmetric(a)
        # At q=1 the entire rank-one term vanishes, irrespective of u.
        rank = np.zeros((3, 3, *q.shape))
        ratio = np.divide(p, k, out=np.zeros_like(p), where=k != 0)
        for i in range(3):
            for j in range(i, 3):
                rank[i, j] = rank[j, i] = p[i]*ratio[j]
        u = np.empty((4, 4, *q.shape))
        u[0, 0] = -q + rank.trace()
        u[0, 1:] = u[1:, 0] = -p
        u[1:, 1:] = rank
        for i in range(1, 4):
            u[i, i] += 1/q
        for value, (i, j) in zip(a[4:], PLANES):
            u[i, j] += value
            u[j, i] -= value
        return u


def encode(u, *, max_error):
    """Import a lower tensor, rejecting samples outside a caller's error budget.

    No projection/clipping. The bound is absolute per dimensionless entry.
    Preserve the original when a small skew difference is unresolved.
    """
    u = _array(u, (4, 4))
    if not np.isfinite(max_error) or max_error < 0:
        raise ValueError("finite nonnegative import error budget required")
    with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
        # Minkowski trace t=q+3/q. Choose the subcritical root.
        t = u[1:, 1:].trace() - u[0, 0]
        if np.any(t < 4):
            raise ValueError("trace outside the subcritical tensor family")
        a = np.empty((10, *u.shape[2:]))
        a[0] = 3/(.5*t + np.sqrt((.5*t)**2 - 3))
        a[1:4] = -.5*(u[0, 1:] + u[1:, 0])
        for i, (j, k) in enumerate(PLANES, 4):
            a[i] = .5*(u[j, k]-u[k, j])
        if np.any(np.abs(lower(a)-u) > max_error):
            raise ValueError("tensor reconstruction exceeds import budget")
        return a


def static_pressure(samples, pc):
    """PP 149–155: rest pressure, not -Pc times the common-frame U_00."""
    if not np.isfinite(pc) or pc <= 0:
        raise ValueError("positive finite reference pressure required")
    q, _, _ = _symmetric(samples)
    return pc*q


def weak_divergence(samples, spacing):
    """Interior ∂_μ T^μν for PP 225–231, 421–423 in the flat weak limit.

    Input [10, t, x, y, z], spacing (c dt, dx, dy, dz). This is a
    diagnostic on tensor history, not a law for advancing that history.
    Output divided by constant Pc. Keep skew separate so small signals
    need not survive subtraction of two much larger symmetric entries.
    """
    a = _array(samples, (10,))
    if a.ndim != 5 or min(a.shape[1:]) < 3:
        raise ValueError("need at least three samples along ct, x, y, z")
    h = np.asarray(spacing, dtype=np.float64)
    if h.shape != (4,) or not np.isfinite(h).all() or np.any(h <= 0):
        raise ValueError("need positive finite spacings in ct, x, y, z")

    def diff(field, axis):
        high = [slice(1, -1)]*4
        low = high.copy()
        high[axis], low[axis] = slice(2, None), slice(None, -2)
        return (field[tuple(high)] - field[tuple(low)])/(2*h[axis])

    with np.errstate(over="raise", divide="raise", invalid="raise", under="raise"):
        q, p, k = _symmetric(a)
        ratio = np.divide(p, k, out=np.zeros_like(p), where=k != 0)
        # Raised symmetric components; subtract η before differencing.
        result = np.empty((4, *(n-2 for n in q.shape)))
        result[0] = diff((1-q) + np.sum(p*ratio, axis=0), 0)
        for i in range(3):
            result[0] += diff(p[i], i+1)
            result[i+1] = diff(p[i], 0) + diff((1-q)/q, i+1)
            for j in range(3):
                result[i+1] += diff(p[min(i,j)]*ratio[max(i,j)], j+1)
        # Raising both indices reverses only the time-space signs.
        for value, (i, j) in zip(a[4:], PLANES):
            sign = -1 if i == 0 else 1
            result[j] += sign*diff(value, i)
            result[i] -= sign*diff(value, j)
        return result
