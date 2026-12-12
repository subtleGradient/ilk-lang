"""Replay the selected MEET history and manufactured split/recontact. CPU only."""
import argparse
from contextlib import chdir
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

from material_sample import ALPHA, deformation, frame, metric, read_frame, reference_gradient, response
import meet
from record3 import (digest, load, mesh_for, read_recipe, recipe, record,
                     restore, state_hash)


def compare(left, right, mode):
    """Discrete fields are exact even in close mode. No relative zero floor."""
    if left.keys() != right.keys():
        raise AssertionError("changed fields")
    if mode == "exact":
        if state_hash(left) != state_hash(right):
            raise AssertionError("changed state hash")
    elif mode == "close":
        for key in left:
            a, b = map(np.asarray, (left[key], right[key]))
            if a.shape != b.shape or a.dtype != b.dtype:
                raise AssertionError(key)
            if a.dtype.kind != "f" or key == "time":
                np.testing.assert_array_equal(a, b)
                continue
            scale = np.maximum(abs(a), abs(b))
            nz = scale != 0
            if not np.all(abs(a[nz]-b[nz])/scale[nz] < 1e-6):
                raise AssertionError(key)
    else:
        raise ValueError(mode)


def replay(a, b, mode):
    if a.keys() != b.keys():
        raise AssertionError("changed sample steps")
    for step in a:
        compare(a[step], b[step], mode)


def must_fail(fn, *args):
    try:
        fn(*args)
    except AssertionError:
        return
    raise AssertionError("broken replay went undetected")


def from_meet(spec, follow):
    # The original driver always writes the same basename. Isolate each run.
    dt = spec["dt"]
    with TemporaryDirectory() as tmp, chdir(tmp):
        result = meet.run(spec["seed"]["kick"], spec["rms"], dt, save=True, follow=follow)
        path = Path("meet-history.npz")
        samples = {}
        with np.load(path, allow_pickle=False) as data:
            for i in range(sum(k.endswith("/time") for k in data)):
                f = read_frame(data, i)
                samples[round(float(f["time"])/dt)] = f
        return samples, result, path.stat().st_size


def events(r):
    return r["trigger"], r["centers"], r["released"], r["stop"], [t[0] for t in r["trace"]]


def resume_meet(spec, start, f):
    """Full-step restart AFTER release. MEET follow suppresses all later breaks.

    The original run() closes over its integrator. Exercise an independent
    assembly here against its saved states; reuse the actual constitutive law.
    """
    if not len(f["seams"]) or "heat" not in f or start*spec["dt"] != f["time"]:
        raise ValueError("expected a post-release checkpoint")
    m = restore(spec, f)
    ref, vol, dt, heat = f["reference"], m.mass, spec["dt"], float(f["heat"])
    grad = reference_gradient(ref)
    group = m.groups()
    fixed = np.any((ref == 0) | (ref == 1), axis=2)
    mass = np.bincount(group.ravel(), np.repeat(vol/4, 4))[group]

    def fields():
        J = m.volumes()/vol
        F, strain, p = deformation(m.x, ref, grad, J)
        return F, J, p, strain-m.memory

    def relax():
        nonlocal heat
        diff = fields()[-1]
        heat += -np.expm1(-dt)*ALPHA*(vol@np.sum(diff**2, axis=(1, 2)))
        m.memory -= np.expm1(-dt/2)*diff

    def kick():
        P = response(*fields(), m.v, grad)[0]
        forces = -vol[:, None, None]*(grad@P.swapaxes(1, 2))
        a = np.stack([np.bincount(group.ravel(), z.ravel())[group]
                      for z in np.moveaxis(forces, 2, 0)], axis=-1)
        a /= mass[..., None]
        a[fixed] = 0
        m.v += .5*dt*a

    for step in range(start+1, round(spec["end"]/dt)+1):
        relax()
        kick()
        m.x += dt*m.v
        kick()
        relax()
        _, J, _, diff = fields()
        energy = vol@(-.5*(J-1)+J*np.log(J)-J+1+ALPHA*np.sum(diff**2, axis=(1, 2)))
        error = abs((energy+m.book()[-1]+heat)/(.5*spec["rms"]**2)-1)
        speed = np.linalg.norm(m.v, axis=2).max()
        gap = vol.sum()-m.volumes().sum()
        # Same oriented moving normals as MEET. No contact continuation.
        for face, jump in m.jumps():
            a, b = m.faces[face]
            x, y, z = m.x.reshape(-1, 3)[m.corners(a, face)]
            n = np.cross(y-x, z-x)
            if not (n@(m.x[b].mean(axis=0)-x))*(n@jump.mean(axis=0)) > 0:
                raise ArithmeticError("unresolved contact", step, face, jump)
        if not (error < .001 and speed < 1 and gap > 0):
            raise ArithmeticError("unresolved", step, error, speed, gap)
        yield step, frame(m, ref, step*dt), heat, gap


def check_meet(directory):
    spec = recipe("meet")
    samples, r, old_bytes = from_meet(spec, True)
    if (len(samples), r["trigger"], r["centers"], r["stop"]) != (17, .06225, [774], "separated"):
        raise AssertionError(r)
    # Unlike --follow, the one-drift control stops exactly at first opening
    # and exposes accumulated heat there. No rate latch is live after release.
    short, first, _ = from_meet(spec, False)
    start = max(short)
    if first["stop"] != "separated" or first["trigger"] != r["trigger"]:
        raise AssertionError(first)
    checkpoint = short[start]
    checkpoint["heat"] = np.asarray(first["heat"])
    record(directory, spec, {**samples, start: checkpoint})
    spec = read_recipe(directory)
    saved = load(directory)
    checkpoint = saved.pop(start)
    metric(*(saved[-1][k] for k in ("q", "slip", "rotation")))
    if any({"q", "slip", "rotation"} & f.keys() for i, f in saved.items() if i >= 0):
        raise AssertionError("invented channel")
    repeated, other, _ = from_meet(spec, True)
    if events(r) != events(other):
        raise AssertionError("event log changed")
    book = ("heat", "error", "gap", "trace")
    for mode in ("exact", "close"):
        replay(saved, repeated, mode)
        compare({k: r[k] for k in book}, {k: other[k] for k in book}, mode)
    trace = {row[0]: row[1] for row in r["trace"]}
    compare({"gap": trace[float(checkpoint["time"])]}, {"gap": first["gap"]}, "exact")
    resumed = {}
    for step, f, heat, gap in resume_meet(spec, start, checkpoint):
        compare({"gap": trace[float(f["time"])]}, {"gap": gap}, "exact")
        if step in saved:
            resumed[step] = f
    replay({s: f for s, f in saved.items() if s > start}, resumed, "exact")
    compare({"heat": r["heat"]}, {"heat": heat}, "exact")
    return dict(compact_bytes=old_bytes, trigger=r["trigger"], center=r["centers"],
                checkpoint=start, resumed_samples=len(resumed), final_gap=gap,
                heat=heat, peak_relative_energy_error=r["error"])


def faces(spec, start=0, sample=None):
    """Prescribed octahedron control, including a second opening after touch."""
    m = mesh_for(spec) if sample is None else restore(spec, sample)
    if sample is None:
        m.memory[:] = np.diag([1., -1., 0.])
        m.v[:] = np.array([.125, .25, -.25])
    ref = m.x.copy() if sample is None else sample["reference"]
    samples = {start: frame(m, ref, start*spec["dt"])}
    for step in range(start+1, int(spec["end"])+1):
        if step == 1:
            m.release([k for k, owners in m.faces.items() if len(owners) == 2])
        elif step in (2, 4):
            if len(np.unique(m.groups()[:, 0])) != 8:
                raise AssertionError("rebonded on contact")
            m.x[:, 0] = m.x[:, 1:].sum(axis=1)/6
        elif step == 3:
            m.x[:] = ref
        samples[step] = frame(m, ref, step*spec["dt"])
    return samples


def face_audit(spec, samples):
    events, books = [], {}
    for s, f in sorted(samples.items()):
        m = restore(spec, f)
        opened = any(jump.any() for _, jump in m.jumps())
        events.append((s, len(m.seams), opened))
        books[str(s)] = m.book()
        np.testing.assert_allclose(m.volumes().sum(), 2/3 if opened else 4/3, rtol=0, atol=1e-15)
    return events, books


def check_faces(directory):
    spec = recipe("faces")
    record(directory, spec, faces(spec))
    spec = read_recipe(directory)
    saved = load(directory)
    log, books = face_audit(spec, saved)
    if log != [(0, 0, False), (1, 12, False), (2, 12, True), (3, 12, False), (4, 12, True)]:
        raise AssertionError(log)
    compare(books, {k: books["0"] for k in books}, "exact")
    for start in (0, 1, 2, 3):
        repeat = faces(spec, start, saved[start] if start else None)
        log2, books2 = face_audit(spec, repeat)
        if log[start:] != log2:
            raise AssertionError(log2)
        for mode in ("exact", "close"):
            replay({s: saved[s] for s in repeat}, repeat, mode)
            compare({s: books[s] for s in books2}, books2, mode)
    # Wrongly treating coincident sides as tied breaks a real continuation.
    broken = dict(saved[3], seams=saved[0]["seams"])
    must_fail(faces, spec, 3, broken)
    for mode in ("exact", "close"):
        must_fail(compare, saved[3], broken, mode)
    changed = dict(saved[3], v=saved[3]["v"]*(1+1e-8))
    compare(saved[3], changed, "close")
    must_fail(compare, saved[3], changed, "exact")
    must_fail(compare, saved[3], dict(saved[3], v=changed["v"]*1.001), "close")
    return dict(events=log, conserved_mass_p_kinetic=books["0"].tolist(),
                broken_rebond_detected=True)


def check(root):
    for name, test in (("faces", check_faces), ("meet", check_meet)):
        directory = root/name
        result = test(directory)
        spec = read_recipe(directory)
        states = load(directory)
        result.update(case=name, build=spec["build"], recipe=spec["sha256"],
                      state=digest("".join(state_hash(f) for f in states.values()).encode()),
                      bytes={p.name: p.stat().st_size for p in directory.iterdir()})
        print(json.dumps(result, sort_keys=True, allow_nan=False), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--keep", type=Path, help="new output directory, otherwise temporary")
    args = parser.parse_args()
    if args.keep:
        args.keep.mkdir()
        check(args.keep)
    else:
        with TemporaryDirectory() as tmp:
            check(Path(tmp))
