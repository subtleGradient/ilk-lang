"""Numerical work balance for front3.frames (NumPy), not physical evidence.

CM 141–167: isotropic dilation and distortion give both grad-div and
Laplacian terms against baseline inertia. The box and budget are ours.

Write interior acceleration a = -K q + f, where K is minus the zero-face
stencil and f is the stencil on face data alone. K is symmetric: pure
differences pair opposite neighbours, and mixed differences pair opposite
corners with the same sign and transpose component coupling. Restricting
both rows and columns to the interior preserves symmetry. Inner products
include cell volume (rho_tau = 1); prescribed nodes carry no kinetic term.

For a step of size h and drift velocity w = (q' - q)/h, Verlet gives
v = w - h a/2 and v' = w + h a'/2. Expanding the two squares gives
    delta (|v|²/2 - h²|a|²/8) = <q' - q, (a' + a)/2>.
Adding delta <q,Kq>/2 cancels the homogeneous contribution exactly.
Thus the modified energy changes by <q' - q, (f' + f)/2>, including
the last interval into shutoff. Only thereafter is it a free invariant.
This is effective interior work, not a continuum boundary flux estimate.
"""
from dataclasses import asdict
import json

import numpy as np

if __package__:
    from . import front3
else:
    import front3


# Frozen before running: offset drive, non-unit spacing, every full step.
CASE = front3.Setup(n=13, dx=.75, dt=.25, drive_steps=16, steps=80,
                    stride=1, amplitude=.01, offset=1.5, sides="both")
LIMIT = 1e-12
CONTROL_MIN = 1e-6
INSIDE = np.s_[1:-1, 1:-1, 1:-1]


def check():
    s = CASE

    def dot(x, y):
        return float(np.sum(x*y)*s.dx**3)

    work = balance = drift = uncorrected_drift = 0.
    previous = None
    expected = 0
    for step, u, v in front3.frames(s):
        if step != expected:
            raise AssertionError(f"expected step {expected}, got {step}")
        expected += 1
        q = u[INSIDE]
        boundary = u.copy()
        boundary[INSIDE] = 0.
        if (step == 0 or step >= s.drive_steps) and boundary.any():
            raise AssertionError(f"moving displacement boundary at step {step}")
        f = front3.acceleration(boundary, s)
        homogeneous = front3.acceleration(u - boundary, s)
        a = homogeneous + f
        raw = .5*(dot(v[INSIDE], v[INSIDE]) - dot(q, homogeneous))
        energy = raw - s.dt**2/8*dot(a, a)
        if previous is None:
            if q.any() or v[INSIDE].any():
                raise AssertionError("expected initial rest")
        else:
            old_q, old_f = previous
            work += .5*dot(q - old_q, f + old_f)
        previous = q.copy(), f  # frames reuses its displacement buffer
        if not np.isfinite([raw, energy, work]).all():
            raise ArithmeticError(f"step {step}, {s}: raw={raw}, E={energy}, W={work}")
        balance = max(balance, abs(energy - work))
        if step == s.drive_steps:
            if work <= 0:
                raise AssertionError(f"expected positive net drive work, got {work}")
            release, raw_release = energy, raw
        elif step > s.drive_steps:
            drift = max(drift, abs(energy - release))
            uncorrected_drift = max(uncorrected_drift, abs(raw - raw_release))

    if expected != s.steps + 1:
        raise AssertionError(f"incomplete stream: {expected} frames")
    result = dict(scope="numerical Verlet control only", setup=asdict(s),
                  numpy=np.__version__, work=work, release_energy=release,
                  max_relative_balance=balance/work, max_relative_free_drift=drift/work,
                  uncorrected_relative_free_drift=uncorrected_drift/work,
                  limit=LIMIT, control_min=CONTROL_MIN)
    if not (max(balance, drift)/work <= LIMIT and uncorrected_drift/work > CONTROL_MIN):
        raise AssertionError(result)
    return result


if __name__ == "__main__":
    print(json.dumps(check(), allow_nan=False))
