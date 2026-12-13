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
import platform

import numpy as np


# CM 152–159: units rho_tau = c = 1. Use the author's printed precision.
# The transverse EM inertia in CM 167 is a different specialization.
ALPHA = 1 / 137.036
CM_PATH = "repos/asymmetric-tensor/Cavitation Mechanics/Cavitation Mechanics.tex"
CM_BLOB = "47f8eb0ef90a773e2dd4dbacdae79758ca5af074"
BACKENDS = ("numpy", "cpu")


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


def spatial(backend):
    if backend == "numpy":
        return acceleration, {}
    if backend != "cpu":
        raise ValueError(f"unknown backend: {backend}")
    if __package__:
        from . import front3_cpu
    else:
        import front3_cpu
    return front3_cpu.acceleration, front3_cpu.build()


def check_finite(field, name, interior=False):
    finite = np.isfinite(field)
    if not finite.all():
        index = np.unravel_index(finite.argmin(), field.shape)
        site = [int(i) + int(interior) for i in index[:3]]
        raise FloatingPointError(f"{name} at {site} component {index[3]}: {field[index]}")


class InvalidStep(ArithmeticError):
    """The failed candidate is discarded. Only the previous full state is valid."""

    def __init__(self, step, s, error, u, v):
        super().__init__(f"step {step}, dt={s.dt}, n={s.n}: {error}")
        self.step, self.u, self.v = step, u, v


def frames(s, backend="numpy"):
    """Stream full-step (step, displacement, velocity); views valid until next step."""
    source()
    s.validate()
    evaluate, _ = spatial(backend)
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        faces = tuple(patches(s))
        u = np.zeros((s.n, s.n, s.n, 3))
        v = np.zeros_like(u)
        next_u, next_v = np.zeros_like(u), np.zeros_like(v)
        inside = np.s_[1:-1, 1:-1, 1:-1]
        a = np.zeros_like(u[inside])
        yield 0, u, v
        for step in range(1, s.steps+1):
            try:
                # Inspect candidate arrays explicitly to locate an overflow
                # before committing either field. C has no NumPy error flags.
                with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
                    next_v[inside] = v[inside] + (.5*s.dt)*a
                    next_u[inside] = u[inside] + s.dt*next_v[inside]
                    impose(next_u, next_v, faces, step, s)
                    check_finite(next_u, "displacement")
                    a = evaluate(next_u, s)
                    if backend == "numpy":
                        check_finite(a, "acceleration", interior=True)
                    next_v[inside] += (.5*s.dt)*a
                    check_finite(next_v, "velocity")
            except FloatingPointError as error:
                raise InvalidStep(step, s, error, u, v) from error
            u, next_u = next_u, u
            v, next_v = next_v, v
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


def record(s, output, backend="numpy"):
    """Velocity-only replay. Displacements and derived fields are not archived."""
    s.validate()
    output = Path(output)
    failure = output.with_suffix(output.suffix + ".failed.npz")
    if output.exists() or failure.exists():
        raise FileExistsError(f"choose a new replay path: {output}")
    physics = source()
    _, build = spatial(backend)
    meta = dict(schema="front3/2", scope="CM Lecture 1 linear control; imposed face displacement",
                physics=physics, backend=backend, build=build,
                machine=platform.machine(), system=platform.system(),
                setup=asdict(s), axes="xyz", numpy=np.__version__,
                source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    count = 1 + s.steps//s.stride + int(s.drive_steps % s.stride != 0) + int(s.steps % s.stride != 0)
    velocity = np.empty((count, s.n, s.n, s.n, 3))
    steps = np.empty(count, dtype=np.int64)
    try:
        for index, (step, _, v) in enumerate(frames(s, backend)):
            steps[index] = step
            velocity[index] = v
    except InvalidStep as error:
        meta.update(schema="front3/failure/1", error=str(error), failed_step=error.step,
                    failed_time=error.step*s.dt, last_step=error.step-1)
        with failure.open("xb") as f:
            np.savez_compressed(f, displacement=error.u, velocity=error.v,
                                metadata=json.dumps(meta, allow_nan=False))
        raise
    with output.open("xb") as f:
        np.savez_compressed(f, velocity=velocity, steps=steps, dx=s.dx, dt=s.dt,
                            drive_steps=s.drive_steps, metadata=json.dumps(meta, allow_nan=False))
    return steps, velocity


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new .npz file")
    parser.add_argument("--backend", choices=BACKENDS, default="numpy")
    for field, default in asdict(Setup()).items():
        parser.add_argument("--"+field.replace("_", "-"), type=type(default), default=default)
    args = vars(parser.parse_args())
    output = args.pop("output")
    backend = args.pop("backend")
    setup = Setup(**args)
    steps, velocity = record(setup, output, backend)
    for step, v in zip(steps, velocity):
        step = int(step)
        print(json.dumps(dict(step=step, time=step*setup.dt,
                              driving=0 < step < setup.drive_steps, **rotation(v, setup.dx)),
                         allow_nan=False))
