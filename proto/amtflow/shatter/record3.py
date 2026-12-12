"""Single-epoch, lossless replay inputs for two fixed material controls."""
from contextlib import redirect_stdout
import hashlib
from io import StringIO
import json
import os
from pathlib import Path
import platform

import numpy as np

from check_material_faces import intact
from material_sample import frame
from meet import cube


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def recipe(case):
    sources = ("record3.py", "record3_check.py", "meet.py", "material_faces.py",
               "material_sample.py", "check_material_faces.py")
    threads = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
               "MKL_NUM_THREADS")
    if any(os.getenv(k) != "1" for k in threads):
        raise ValueError(f"set {threads} to 1 before starting Python")
    config = StringIO()
    with redirect_stdout(config):
        np.show_config()
    spec = dict(schema="record3/1", upstream="02617fb",
                meet_commit="5efda63eda95ab254b64015d157f1e5de9f25cb6",
                sources={f: digest(Path(__file__).with_name(f).read_bytes()) for f in sources},
                build=dict(host=platform.node(), os=platform.system(), cpu=platform.machine(),
                           python=platform.python_version(), numpy=np.__version__,
                           numpy_config=digest(config.getvalue().encode()),
                           precision="float64", threads=1),
                units=dict(length="c*t_r", time="t_r", density="rho_0"), case=case)
    if case == "meet":
        spec.update(variant="pinned cube(4), all-six, first release only",
                    seed=dict(block="MEET development", generator="PCG64", kick=12102),
                    rms=.2, dt=.00025, end=.070)
    elif case == "faces":
        spec.update(variant="prescribed octahedron", dt=1., end=4.)
    else:
        raise ValueError(case)
    return dict(spec, sha256=digest(canonical(spec)))


def read_recipe(directory):
    raw = (directory/"run.json").read_bytes()
    spec = recipe(json.loads(raw)["case"])
    if raw != canonical(spec):
        raise ValueError("recipe hash, source, build or parameters changed")
    return spec


def mesh_for(spec):
    return cube(4)[0] if spec["case"] == "meet" else intact()


def state_hash(state):
    h = hashlib.sha256()
    for k, a in sorted(state.items()):
        a = np.asarray(a)
        if not np.isfinite(a).all():
            raise ArithmeticError(f"nonfinite {k}")
        h.update(canonical([k, a.dtype.str, a.shape]))
        h.update(a.tobytes())
    return h.hexdigest()


def layout(mesh, ref, spec):
    # One vector per unconstrained DOF, in order of group id. Fixed walls
    # never move. Recompute only on a change of ties, including at zero gap.
    fixed = np.zeros(mesh.cells.shape, bool)
    if spec["case"] == "meet":
        fixed = np.any((ref == 0) | (ref == 1), axis=2)
    groups = mesh.groups() if mesh.seams else mesh.cells
    _, first, inverse = np.unique(groups[~fixed], return_index=True, return_inverse=True)
    return ~fixed, first, inverse.ravel()


I, J = np.triu_indices(3)


def record(directory, spec, samples):
    """samples maps full-step indices to detached material_sample frames.

    Initial state is the recipe's rest mesh. A missing mechanical field
    inherits its preceding value; missing PP channels NEVER inherit.
    """
    directory.mkdir()
    (directory/"run.json").write_bytes(canonical(spec))
    mesh = mesh_for(spec)
    ref = mesh.x.copy()
    free, first, _ = layout(mesh, ref, spec)
    payload = {"recipe": np.frombuffer(bytes.fromhex(spec["sha256"]), np.uint8),
               "steps": np.array(sorted(samples), dtype=np.int64)}
    for step in sorted(samples):
        f = samples[step]
        prefix = f"{step}/"
        seams = set(map(tuple, f["seams"]))
        if seams != mesh.seams:
            added = sorted(seams - mesh.seams)
            mesh.release(added)
            payload[prefix+"release"] = np.array(added, dtype=np.int64)
            free, first, _ = layout(mesh, ref, spec)
        for key in ("x", "v", "memory"):
            a = f[key]
            old = getattr(mesh, key)
            if a.tobytes() != old.tobytes():
                payload[prefix+key] = a[:, I, J] if key == "memory" else a[free][first]
                old[:] = a
        for key in ("q", "slip", "rotation", "heat"):
            if key in f:
                a = np.asarray(f[key])
                # Spatially uniform supplied channels need just one value.
                if a.ndim and np.broadcast_to(a[0], a.shape).tobytes() == a.tobytes():
                    a = a[:1]
                payload[prefix+key] = a
    np.savez_compressed(directory/"epoch.npz", **payload)
    # Reject any lossy projection, including inconsistent tied traces,
    # asymmetric memory, clock drift or an unexpected change of static data.
    restored = load(directory)
    for step, original in samples.items():
        if state_hash(original) != state_hash(restored[step]):
            raise ValueError(f"not a lossless {spec['case']} sample at step {step}")


def load(directory):
    spec = read_recipe(directory)
    mesh = mesh_for(spec)
    ref = mesh.x.copy()
    free, _, inverse = layout(mesh, ref, spec)
    samples = {}
    with np.load(directory/"epoch.npz", allow_pickle=False) as data:
        if data["recipe"].tobytes().hex() != spec["sha256"]:
            raise ValueError("wrong recipe for epoch")
        steps = data["steps"].tolist()
        if not steps or steps != sorted(set(steps)):
            raise ValueError("expected increasing full steps")
        for step in steps:
            p = f"{step}/"
            if p+"release" in data:
                mesh.release(data[p+"release"])
                free, _, inverse = layout(mesh, ref, spec)
            for k in ("x", "v"):
                if p+k in data:
                    getattr(mesh, k)[free] = data[p+k][inverse]
            if p+"memory" in data:
                mesh.memory[:, I, J] = mesh.memory[:, J, I] = data[p+"memory"]
            f = frame(mesh, ref, step*spec["dt"])
            for k, shape in (("q", ()), ("slip", (3,)), ("rotation", (3,))):
                if p+k in data:
                    f[k] = np.broadcast_to(data[p+k], mesh.mass.shape+shape).copy()
            if p+"heat" in data:
                f["heat"] = data[p+"heat"]
            samples[step] = f
    return samples


def restore(spec, f):
    mesh = mesh_for(spec)
    mesh.release(f["seams"])
    for name in ("x", "v", "memory"):
        getattr(mesh, name)[:] = f[name]
    mesh.volumes()
    return mesh
