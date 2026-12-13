"""Cavitation Mechanics Lecture 1: intact baseline elastic displacement.

Cavitation Mechanics 141–151, constant isotropic coefficients. The box,
imposed face motion and discretization are ours. No defect or yield law.
"""
import argparse
from dataclasses import asdict, dataclass
import hashlib
import json
import math
from pathlib import Path

import numpy as np


# CM 152–159: units rho_tau = c = 1. Use the author's printed precision.
# The transverse EM inertia in CM 167 is a different specialization.
ALPHA = 1 / 137.036
CM_PATH = "repos/asymmetric-tensor/Cavitation Mechanics/Cavitation Mechanics.tex"
CM_BLOB = "47f8eb0ef90a773e2dd4dbacdae79758ca5af074"


def source():
    data = (Path(__file__).resolve().parents[3]/CM_PATH).read_bytes()
    if hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest() != CM_BLOB:
        raise ValueError("Cavitation Mechanics changed; review Lecture 1 before running")
    return dict(path=CM_PATH, blob=CM_BLOB, lines=[141, 167],
                equations=["navier_cauchy", "bulk_wave_speed", "shear_wave_speed", "modulus_ratio_alpha"],
                units="rho_tau=c=1; arbitrary length L, time L/c",
                Pc=.5, K_bulk=1., mu_s=ALPHA, Pi_shear=ALPHA/2)


@dataclass(frozen=True)
class Setup:
    n: int = 33                  # nodes, including the two faces on each axis
    dx: float = 1.
    dt: float = .25
    drive_steps: int = 16
    steps: int = 80
    stride: int = 4
    amplitude: float = .01       # peak imposed displacement, not a velocity
    offset: float = 0.           # signed separation of patch centres along z
    sides: str = "both"

    def validate(self):
        if any(type(i) is not int for i in (self.n, self.steps, self.drive_steps, self.stride)):
            raise ValueError("grid and step counts must be integers")
        if self.n < 5 or not 2 <= self.drive_steps < self.steps or self.stride < 1:
            raise ValueError("need >=5 nodes, a resolved drive and at least one undriven step")
        if self.sides not in ("none", "left", "right", "both"):
            raise ValueError("unknown face selection")
        for x in (self.dx, self.dt):
            if not math.isfinite(x) or x <= 0:
                raise ValueError("spacing and time step must be positive and finite")
        if not math.isfinite(self.amplitude) or self.amplitude < 0:
            raise ValueError("invalid amplitude")
        if not math.isfinite(self.offset) or abs(self.offset) > (self.n - 1)*self.dx/2:
            raise ValueError("drive patches must fit on the faces")
        # Three-axis explicit stencil bound, using both elastic terms.
        if not 3*(1 + 4*ALPHA/3)*(self.dt/self.dx)**2 < 1:
            raise ValueError("time step exceeds explicit stencil limit")


def acceleration(u, setup):
    """Interior only. Axis order x,y,z,component. Pure second differences
    use immediate neighbours; mixed derivatives use four diagonal nodes.
    """
    mid = (slice(1, -1),)*3
    centre = u[mid]
    lap = np.zeros_like(centre)
    grad_div = np.empty_like(centre)
    shifts = {-1: slice(None, -2), 1: slice(2, None)}
    for i in range(3):
        axis = list(mid)
        axis[i] = shifts[1]
        plus = u[tuple(axis)]
        axis[i] = shifts[-1]
        second = plus - 2*centre + u[tuple(axis)]
        lap += second
        grad_div[..., i] = second[..., i]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        def corner(a, b):
            index = list(mid)
            index[i], index[j] = shifts[a], shifts[b]
            return u[tuple(index)]

        mixed = (corner(1, 1) - corner(1, -1) - corner(-1, 1) + corner(-1, -1)) / 4
        grad_div[..., i] += mixed[..., j]
        grad_div[..., j] += mixed[..., i]
    return ((1 + ALPHA/3)*grad_div + ALPHA*lap) / setup.dx**2


def patches(s):
    """Compact normal displacement profiles. No velocity added to the interior."""
    x = (np.arange(s.n) - (s.n-1)/2)*s.dx
    radius = (s.n-1)*s.dx/4
    for face, name, sign in ((0, "left", 1), (-1, "right", -1)):
        if s.sides in (name, "both"):
            r2 = (x[:, None]/radius)**2 + ((x[None, :] - sign*s.offset/2)/radius)**2
            yield face, sign*s.amplitude*np.where(r2 < 1, (1-r2)**3, 0.)


def impose(u, v, faces, step, s):
    # Exact zero at both endpoints; after shutoff all six faces are fixed.
    value = rate = 0.
    if 0 < step < s.drive_steps:
        phase = math.pi*step/s.drive_steps
        value = math.sin(phase)**2
        rate = math.pi*math.sin(2*phase)/(s.drive_steps*s.dt)
    for face, profile in faces:
        u[face, :, :, 0] = value*profile
        v[face, :, :, 0] = rate*profile


def frames(s):
    """Stream full-step (step, displacement, velocity); views valid until next step."""
    source()
    s.validate()
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        faces = tuple(patches(s))
        u = np.zeros((s.n, s.n, s.n, 3))
        v = np.zeros_like(u)
        inside = np.s_[1:-1, 1:-1, 1:-1]
        a = np.zeros_like(u[inside])
        yield 0, u, v
        for step in range(1, s.steps+1):
            try:
                v[inside] += (.5*s.dt)*a
                u[inside] += s.dt*v[inside]
                impose(u, v, faces, step, s)
                a = acceleration(u, s)
                v[inside] += (.5*s.dt)*a
            except FloatingPointError as error:
                raise ArithmeticError(f"step {step}, dt={s.dt}, n={s.n}: {error}") from error
            if step % s.stride == 0 or step in (s.drive_steps, s.steps):
                yield step, u, v


def rotation(v, dx):
    """Signed y-curl terms at the largest absolute interior y-curl sample."""
    dz_vx = (v[1:-1, 1:-1, 2:, 0] - v[1:-1, 1:-1, :-2, 0])/(2*dx)
    dx_vz = (v[2:, 1:-1, 1:-1, 2] - v[:-2, 1:-1, 1:-1, 2])/(2*dx)
    curl = dz_vx - dx_vz
    site = np.unravel_index(np.abs(curl).argmax(), curl.shape)
    return dict(site=[int(i)+1 for i in site], dz_vx=float(dz_vx[site]),
                dx_vz=float(dx_vz[site]), curl_y=float(curl[site]))


def record(s, output):
    """Velocity-only replay. Displacements and derived fields are not archived."""
    s.validate()
    count = 1 + s.steps//s.stride + int(s.drive_steps % s.stride != 0) + int(s.steps % s.stride != 0)
    velocity = np.empty((count, s.n, s.n, s.n, 3))
    steps = np.empty(count, dtype=np.int64)
    for index, (step, _, v) in enumerate(frames(s)):
        steps[index] = step
        velocity[index] = v
    meta = dict(schema="front3/1", scope="CM Lecture 1 linear control; imposed face displacement",
                physics=source(),
                setup=asdict(s), axes="xyz", numpy=np.__version__,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    with Path(output).open("xb") as f:
        np.savez_compressed(f, velocity=velocity, steps=steps, dx=s.dx, dt=s.dt,
                            drive_steps=s.drive_steps, metadata=json.dumps(meta, allow_nan=False))
    return steps, velocity


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new .npz file")
    for field, default in asdict(Setup()).items():
        parser.add_argument("--"+field.replace("_", "-"), type=type(default), default=default)
    args = vars(parser.parse_args())
    output = args.pop("output")
    setup = Setup(**args)
    steps, velocity = record(setup, output)
    for step, v in zip(steps, velocity):
        step = int(step)
        print(json.dumps(dict(step=step, time=step*setup.dt,
                              driving=0 < step < setup.drive_steps, **rotation(v, setup.dx)),
                         allow_nan=False))
