"""Diagnostic-only admission for the historical, pinned, all-six MEET experiment."""
import argparse
from contextlib import chdir
from io import BytesIO
import json
from pathlib import Path
from zipfile import ZipFile

import numpy as np

import meet
from material_sample import ALPHA, deformation, frame, read_frame, reference_gradient, response
from record3 import canonical, digest, recipe as record_recipe, state_hash


SCHEMA = "meet-diagnostic/1"
HISTORY = "meet-history.npz"
SOURCES = {  # 1aab784: refuse a different generator under this schema.
    "meet.py": "af360023198babdb36c423cdf46545edc4c0b8afda579656727efa0a05b32d97",
    "material_sample.py": "e99c0274c253534d7ebb711fcf61fa69ccca375125e4dc468f4c3e3a2dbccf2e",
    "material_faces.py": "9f74cb581b664f4c49b9dacae23ff629b37a3bb84338d23dc6ee261811d1966b",
}


def require(ok, why):
    if not ok:
        raise ValueError(why)


def rest_tangent():
    """Frozen-memory longitudinal dP11/dF11 for unit reference density."""
    ref = np.vstack((np.zeros(3), np.eye(3)))[None]
    grad = reference_gradient(ref)

    def stress(h):
        x = ref.copy()
        x[0, 1, 0] += h
        J = np.linalg.det(x[:, 1:]-x[:, :1])
        F, strain, p = deformation(x, ref, grad, J)
        return response(F, J, p, strain, np.zeros_like(x), grad)[0][0, 0, 0]

    h = 1e-5
    measured = float((stress(h)-stress(-h))/(2*h))
    expected = 1+4*ALPHA/3
    require(measured > 1 and abs(measured-expected) < 1e-9, "review rest stress tangent")
    return dict(measured_c2=measured, analytic_c2=expected, causal_admission=False)


def recipe(seed, rms, dt, *, allow, follow, work=False):
    require(work is False, "unsupported work timing: trigger frame not guaranteed")
    require(type(allow) is bool and type(follow) is bool, "ambiguous mode")
    require(type(seed) is int and seed in range(12101, 12105) and rms in (.1, .15, .2)
            and dt in (.0005, .00025, .000125), "outside development recipe")
    for name, expected in SOURCES.items():
        require(digest(Path(__file__).with_name(name).read_bytes()) == expected, f"stale {name}")
    args = dict(seed=seed, rms=rms, dt=dt, allow=allow, follow=follow, work=work, save=True)
    return dict(schema=SCHEMA, sources=SOURCES, build=record_recipe("meet")["build"],
                n=4, args=args)


def manifest(spec, result, raw):
    body = dict(recipe=spec, result=result, history_sha256=digest(raw))
    return canonical(dict(body, sha256=digest(canonical(body))))


def capture(directory, **params):
    """Run in a fresh directory (single-process CLI); keep even a refused stop."""
    spec = recipe(**params)
    directory = Path(directory)
    directory.mkdir()
    with chdir(directory):
        result = meet.run(**spec["args"])
        raw = Path(HISTORY).read_bytes()
        Path("run.json").write_bytes(manifest(spec, result, raw))


def schedule(args, r):
    """Only a complete, single-trigger history is a candidate."""
    allow, follow, dt = args["allow"], args["follow"], args["dt"]
    require(r.get("stop") == ("separated" if allow else "tied"),
            f"unresolved or unsupported stop: {r.get('stop')}")
    require(0 <= r["peak"] < 1 and 0 <= r["error"] < .001 and r["heat"] >= 0,
            "failed speed, energy or heat gate")
    if not allow and not follow:
        require(0 <= r["error_after"] < .001, "tied final energy gate")
        raise ValueError("tied one-drift exit has no saved final frame")
    echoed = {k: v for k, v in args.items() if k not in ("follow", "save")}
    require(canonical({k: r[k] for k in echoed}) == canonical(echoed), "result/recipe mismatch")
    numbers = {"peak", "error", "heat", "trigger", "time", "gap", "min_jump", "max_jump",
               "min_pressure", "max_min_traction", "peak_rate"}
    fields = set(echoed) | numbers | {"released", "stop", "rate_ready"}
    if follow:
        fields.update(("centers", "trace"))
    require(set(r) == fields and all(type(r[k]) is float for k in numbers)
            and type(r["rate_ready"]) is int, "ambiguous stop record")
    require(type(r["released"]) is int and r["released"] == int(allow), "ambiguous release")
    trigger = round(r["trigger"]/dt)
    end = round(.070/dt) if follow else trigger+1
    require(0 <= trigger < end <= round(.25/dt) and trigger*dt == r["trigger"]
            and end*dt == r["time"], "invalid trigger or stop time")
    steps = {-1, trigger, *range(0, end+1, round((.01 if follow else .05)/dt))}
    if allow:
        steps.update(i for i in range(trigger+1, end+1)
                     if not follow or i % round(.001/dt) == 0)
    require(end in steps, "missing terminal observation")
    if follow:
        require(len(r["centers"]) == 1 and type(r["centers"][0]) is int, "ambiguous parent")
        require(len(r["trace"]) == end-trigger and
                all(len(row) == 4 and all(type(x) is float for x in row) for row in r["trace"]),
                "incomplete trace")
    return trigger, end, {step: i for i, step in enumerate(sorted(steps))}


def signed_opening(mesh):
    """Centroid jumps and swept volumes of paired triangles with a common rim."""
    widths, gap = [], 0.
    for face, jump in mesh.jumps():
        owner = mesh.faces[face][0]
        a, b, c = mesh.x.reshape(-1, 3)[mesh.corners(owner, face)]
        opposite, = mesh.x[owner, ~np.isin(mesh.cells[owner], face)]
        n = np.cross(b-a, c-a)
        side = n @ (opposite-a)
        require(np.isfinite(side) and side != 0, f"degenerate owner at {face}")
        if side > 0:
            n = -n
        swept = n @ jump.mean(axis=0)
        width = swept/np.linalg.norm(n)
        require(np.isfinite(width) and width > 0, f"unresolved contact {face}: width={width}")
        widths.append(float(width))
        gap += swept/2
    require(len(widths) == 3 and np.isfinite(gap) and gap > 0, "not one open patch")
    return widths, float(gap)


def clearance(mesh, center):
    """Midpoint-to-separating-plane lower bound, including the pinned box."""
    tips = np.unique(mesh.x[mesh.cells == center], axis=0)
    require(tips.shape == (2, 3), "not two distinct tips")
    point = tips.mean(axis=0)
    grad = reference_gradient(mesh.x)
    bary = np.einsum("ij,ikj->ik", point-mesh.x[:, 0], grad)
    bary[:, 0] += 1
    distances = -bary/np.linalg.norm(grad, axis=2)
    radius = float(distances.max(axis=1).min())
    require(np.isfinite(radius) and radius > 0 and (point > radius).all()
            and (point < 1-radius).all(), "no interior clearance")
    return radius


def _replay(data, args, result, trigger, end, indices):
    """Reassemble the two kicks and rate latch, without calling meet.run."""
    mesh, patches = meet.cube(4)
    dt, rms = args["dt"], args["rms"]
    ref, vol = mesh.x.copy(), mesh.mass
    fixed = ((ref == 0) | (ref == 1)).any(axis=2)
    grad = reference_gradient(ref)
    groups = mesh.cells
    weights = np.broadcast_to(vol[:, None]/4, groups.shape)
    owners = np.array([list(p.values()) for p in patches.values()])
    corners = np.array([mesh.corners(pair[0], face)
                        for patch in patches.values() for face, pair in patch.items()])
    seen = np.zeros(len(vol), bool)
    heat = peak = error = peak_rate = 0.
    min_pressure = .5
    center = None
    observations = []

    def compare(step, channels=None):
        if step in indices:
            saved = read_frame(data, indices[step])
            expected = frame(mesh, ref, step*dt, channels)
            require(state_hash(saved) == state_hash(expected), f"lineage mismatch at step {step}")

    def fields():
        J = mesh.volumes()/vol
        F, strain, p = deformation(mesh.x, ref, grad, J)
        return F, J, p, strain-mesh.memory

    def relax(diff):
        nonlocal heat
        heat += -np.expm1(-dt)*ALPHA*(vol @ np.sum(diff**2, axis=(1, 2)))
        mesh.memory -= np.expm1(-dt/2)*diff

    def half_kick():
        P = response(*fields(), mesh.v, grad)[0]
        force = -vol[:, None, None]*(grad @ P.swapaxes(1, 2))
        mass = np.bincount(groups.ravel(), weights.ravel())[groups]
        a = np.stack([np.bincount(groups.ravel(), f.ravel())[groups]
                      for f in np.moveaxis(force, 2, 0)], axis=2)
        a /= mass[..., None]
        a[fixed] = 0
        mesh.v += .5*dt*a

    compare(-1, (np.ones(len(vol)), np.zeros((len(vol), 3)), np.zeros((len(vol), 3))))
    mesh.v[:] = meet.kick(ref, args["seed"])
    mesh.v[fixed] = 0
    mesh.v *= rms/np.sqrt(np.sum(weights[..., None]*mesh.v**2))
    for step in range(end+1):
        compare(step)
        F, J, p, diff = fields()
        energy = vol @ (-.5*(J-1)+J*np.log(J)-J+1+ALPHA*np.sum(diff**2, axis=(1, 2)))
        residual = abs((energy+mesh.book()[-1]+heat)/(.5*rms*rms)-1)
        speed = np.linalg.norm(mesh.v, axis=2).max()
        require(residual < .001 and speed < 1, f"step {step}: speed={speed}, error={residual}")
        peak, error = max(peak, speed), max(error, residual)
        missing = float(vol.sum()-mesh.volumes().sum())
        lo = hi = 0.
        if mesh.seams:
            widths, local = signed_opening(mesh)
            require(missing > 0 and abs(local-missing) < 1e-12, f"volume closure at {step}")
            lo, hi = min(widths), max(widths)
            observations.append(dict(step=step, widths=widths, gap=missing,
                                     radius=clearance(mesh, center)))
        else:
            require(abs(missing) < 1e-12, f"intact volume at {step}")
        if step > trigger and args["follow"]:
            t, gap, low, high = result["trace"][step-trigger-1]
            require(t == step*dt and gap == missing and
                    np.allclose([low, high], [lo, hi], atol=0, rtol=1e-12),
                    f"trace mismatch at step {step}")
        if step == end:
            break
        _, stress, rate = response(F, J, p, diff, mesh.v, grad)
        seen |= rate >= 1
        xyz = mesh.x.reshape(-1, 3)[corners]
        n = np.cross(xyz[:, 1]-xyz[:, 0], xyz[:, 2]-xyz[:, 0])
        n /= np.linalg.norm(n, axis=1)[:, None]
        # Traction is invariant to the sign of the normal.
        traction = np.einsum("ij,ibjk,ik->ib", n, stress[owners.reshape(-1, 2)], n)
        best = traction.reshape(-1, 6).min(axis=1).max()
        max_min = best if step == 0 else max(max_min, best)
        min_pressure = min(min_pressure, p.min())
        peak_rate = max(peak_rate, rate.max())
        if step <= trigger:
            ready = (seen[owners] & (traction.reshape(owners.shape) > 0)).all(axis=(1, 2))
            require(ready.sum() == int(step == trigger), f"wrong first all-six trigger at {step}")
            if step == trigger:
                center = int(list(patches)[ready.argmax()])
                if args["follow"]:
                    require(result["centers"] == [center], "wrong parent")
                if args["allow"]:
                    mesh.release(patches[center])
                    groups = mesh.groups()
        relax(diff)
        half_kick()
        mesh.x += dt*mesh.v
        half_kick()
        relax(fields()[-1])

    require((peak, error, heat, missing) == tuple(result[k] for k in ("peak", "error", "heat", "gap")),
            "final book mismatch")
    require((min_pressure, peak_rate, max_min, seen[owners].all(axis=(1, 2)).sum()) ==
            tuple(result[k] for k in ("min_pressure", "peak_rate", "max_min_traction", "rate_ready")),
            "stale trigger telemetry")
    require(np.allclose([result["min_jump"], result["max_jump"]], [lo, hi], atol=0, rtol=1e-12),
            "final jump mismatch")
    return dict(schema=SCHEMA, diagnostic=result["stop"], center=center, samples=len(indices),
                observations=observations, **rest_tangent())


def validate(directory, **params):
    """Check a snapshot against an independently supplied recipe; fail by exception."""
    spec = recipe(**params)
    directory = Path(directory)
    raw = (directory/HISTORY).read_bytes()
    receipt = (directory/"run.json").read_bytes()
    result = json.loads(receipt)["result"]
    require(receipt == manifest(spec, result, raw), "stale or ambiguous history/recipe/stop")
    trigger, end, indices = schedule(spec["args"], result)
    keys = {"cells", "reference", "mass", "0/q", "0/slip", "0/rotation"}
    keys.update(f"{i}/{k}" for i in indices.values() for k in ("time", "x", "v", "memory", "seams"))
    with ZipFile(BytesIO(raw)) as archive:
        require(sorted(archive.namelist()) == sorted(k+".npy" for k in keys),
                "ambiguous or incomplete archive layout")
    with np.load(BytesIO(raw), allow_pickle=False) as data, np.errstate(
            invalid="raise", divide="raise", over="raise"):
        verdict = _replay(data, spec["args"], result, trigger, end, indices)
    return dict(verdict, receipt_sha256=digest(receipt), trigger=result["trigger"], time=result["time"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--capture", action="store_true", help="generate in a new directory first")
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--rms", type=float, required=True)
    parser.add_argument("--dt", type=float, required=True)
    parser.add_argument("--follow", action="store_true")
    parser.add_argument("--tied", action="store_true")
    options = parser.parse_args()
    params = dict(seed=options.seed, rms=options.rms, dt=options.dt,
                  allow=not options.tied, follow=options.follow)
    if options.capture:
        capture(options.directory, **params)
    print(json.dumps(validate(options.directory, **params), allow_nan=False))
