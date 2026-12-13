"""Engineering control: report both − (left + right) as JSON lines.

Velocity uses all nodes and components (xyz, component index). Signed
derivatives and curl use interior xyz nodes. Each peak is independent.
"""
import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import re
from zipfile import BadZipFile

import numpy as np

import front3


def check_build(meta):
    if meta["schema"] == "front3/1":
        # Preserve the original, NumPy-only replay (commit 3f7e1f8).
        if (meta["source_sha256"] != "b9e0d94a5f8828b55bb8e52592d88034c17087096c29bf585609d99f5006f591"
                or "backend" in meta or "build" in meta):
            raise ValueError("unknown legacy driver")
        return
    if (meta["schema"] != "front3/2" or
            meta["source_sha256"] != hashlib.sha256(Path(front3.__file__).read_bytes()).hexdigest()):
        raise ValueError("source or schema mismatch")
    if not all(isinstance(meta[k], str) and meta[k].strip() for k in ("system", "machine")):
        raise ValueError("missing host architecture")
    build = meta["build"]
    if meta["backend"] == "numpy" and build == {}:
        return
    if meta["backend"] == "cpu" and isinstance(build, dict):
        import front3_cpu
        if (all(build[k] == v for k, v in front3_cpu.sources().items())
                and isinstance(build["compiler"], str) and build["compiler"].strip()
                and build["flags"] == front3_cpu.flags(meta["system"])
                and re.fullmatch("[0-9a-f]{64}", build["library_sha256"])):
            return
    raise ValueError("unknown backend or invalid build")


def load(path, side, provenance):
    with np.load(path, allow_pickle=False) as data:
        keys = {"metadata", "steps", "velocity", "dx", "dt", "drive_steps"}
        if set(data.files) != keys or len(data.files) != len(keys):
            raise ValueError("unexpected archive members")
        raw = data["metadata"]
        if raw.shape or raw.dtype.kind != "U":
            raise ValueError("expected scalar JSON metadata")
        meta = json.loads(raw.item())
        setup = meta["setup"]
        s = front3.Setup(**setup)
        if setup.keys() != asdict(s).keys() or s.sides != side:
            raise ValueError(f"expected complete {side} setup")
        if any(type(setup[k]) not in (int, float) for k in ("dx", "dt", "offset", "amplitude")):
            raise ValueError("expected numeric settings")
        s.validate()
        check_build(meta)
        if any(meta[k] != value for k, value in provenance.items()):
            raise ValueError("source or schema mismatch")
        if not isinstance(meta["numpy"], str) or not meta["numpy"].strip():
            raise ValueError("missing NumPy provenance")
        for key in ("dx", "dt", "drive_steps"):
            value = data[key]
            if value.shape or value.dtype.kind not in "ifu" or value.item() != setup[key]:
                raise ValueError(f"inconsistent {key}")

        steps = data["steps"]
        count = (1 + s.steps//s.stride + int(s.drive_steps % s.stride != 0)
                 + int(s.steps % s.stride != 0))
        if steps.dtype != np.int64 or steps.shape != (count,):
            raise ValueError("invalid step vector")
        expected = sorted(set(range(0, s.steps+1, s.stride)) | {s.drive_steps, s.steps})
        if steps.tolist() != expected:
            raise ValueError("steps disagree with recording schedule")
        v = data["velocity"]
        if v.dtype != np.float64 or v.shape != (count, s.n, s.n, s.n, 3):
            raise ValueError("invalid velocity layout")
        for step, frame in zip(steps, v):
            if not np.isfinite(frame).all():
                raise ValueError(f"nonfinite velocity at step {step}")
    del setup["sides"]
    return meta, steps, v


def fields(v, dx):
    # Differentiate each archive separately before comparing signed terms.
    dz_vx = (v[1:-1, 1:-1, 2:, 0] - v[1:-1, 1:-1, :-2, 0])/(2*dx)
    dx_vz = (v[2:, 1:-1, 1:-1, 2] - v[:-2, 1:-1, 1:-1, 2])/(2*dx)
    return dict(velocity=v, dz_vx=dz_vx, dx_vz=dx_vz, curl_y=dz_vx-dx_vz)


def residual(both, left, right):
    delta = both - (left + right)
    index = np.unravel_index(np.abs(delta).argmax(), delta.shape)
    origin = 1 if delta.ndim == 3 else 0
    value = float(delta[index])
    return dict(max_abs=abs(value), signed=value, site=[int(i)+origin for i in index])


def compare(both, left, right):
    provenance = dict(axes="xyz", physics=front3.source(),
                      scope="CM Lecture 1 linear control; imposed face displacement")
    velocities = []
    for path, side in zip((both, left, right), ("both", "left", "right")):
        try:
            meta, steps, v = load(path, side, provenance)
        except (ValueError, TypeError, KeyError, BadZipFile, EOFError, OverflowError) as error:
            raise ValueError(f"{path}: {error}") from error
        if not velocities:
            reference, schedule = meta, steps
        elif meta != reference or not np.array_equal(steps, schedule):
            raise ValueError(f"{path}: metadata or steps differ from paired drive")
        velocities.append(v)

    setup = reference["setup"]
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        for step, frames in zip(schedule, zip(*velocities)):
            try:
                traces = [fields(v, setup["dx"]) for v in frames]
                peaks = {k: residual(*(t[k] for t in traces)) for k in traces[0]}
            except FloatingPointError as error:
                raise ValueError(f"step {step}: {error}") from error
            yield dict(step=int(step), time=int(step)*setup["dt"], **peaks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for side in ("both", "left", "right"):
        parser.add_argument(side, type=Path)
    args = parser.parse_args()
    try:
        for row in compare(**vars(args)):
            print(json.dumps(row, allow_nan=False))
    except (ValueError, OSError) as error:
        parser.error(str(error))
