"""Frozen MEET lattice challenge. Run single-threaded via ilk-remote; see MEET-MESH."""
from hashlib import sha256
import inspect
import json
import os
from pathlib import Path
import platform
import resource
import signal
import sys

if __name__ == "__main__":
    for lib in ("OMP", "OPENBLAS", "MKL", "BLIS"):
        os.environ[lib + "_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
    if sys.platform == "darwin":
        # cake rejects attempts to set RLIMIT_AS and DATA. ru_maxrss is bytes here.
        def check_memory(*_):
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss >= 2 << 30:
                raise MemoryError("MEET mesh: 2 GiB RSS guard")
        signal.signal(signal.SIGALRM, check_memory)
        signal.setitimer(signal.ITIMER_REAL, .1, .1)
    else:
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        cap = min([2 << 30] + [v for v in (soft, hard) if v != resource.RLIM_INFINITY])
        resource.setrlimit(resource.RLIMIT_AS, (cap, hard))

import numpy as np
import meet
from material_faces import Material
from material_sample import archive, frame

HERE = Path(__file__).resolve().parent
OUT = HERE / "receipts" / "meet-mesh.jsonl"
DT = .0005
SEED = 12102
PITCHES = (64, 128, 256)


def cases():
    for u in (.2, .15):
        for n in (4, 6, 8):
            yield SEED, u, n, "base", DT
            if n != 6:
                yield SEED, u, n, "base", DT/2
                yield SEED, u, n, "turn", DT
        for layout in ("cycle", "pad", "shift"):
            yield SEED, u, 4, layout, DT
    yield SEED, .2, 4, "base", DT/4
    for n in (4, 6, 8):
        for u in (0., .1):
            yield SEED, u, n, "base", DT
    yield SEED, 0., 4, "pad", DT
    for seed in (12101, 12103, 12104):
        for n in (4, 8):
            yield seed, .2, n, "base", DT


def lattice(n, layout):
    padded = layout in ("pad", "shift")
    size = n + 2 if padded else n
    mesh, patches = meet.cube(size)
    fixed = ((mesh.x == 0) | (mesh.x == 1)).any(axis=2)
    if layout != "base":
        xyz = np.empty((mesh.cells.max()+1, 3))
        xyz[mesh.cells] = mesh.x
        if padded:
            xyz = (size*xyz - 1)/n
            if layout == "shift":
                xyz[:, 0] += .5/n
        elif layout == "cycle":
            xyz = xyz[:, [1, 2, 0]]
        elif layout == "turn":
            xyz = np.column_stack((1-xyz[:, 1], xyz[:, 0], xyz[:, 2]))
        else:
            raise ValueError(layout)
        mesh = Material(xyz, mesh.cells)
    return mesh, patches, fixed, (size/n)**3


def gradient(x, seed):
    v = meet.kick(x, seed)
    v[((x <= 0) | (x >= 1)).any(axis=-1)] = 0
    return v


def launch_audit():
    mesh = meet.cube(4)[0]
    w = mesh.mass[:, None, None]/4
    for seed in range(12101, 12105):
        norm = float(np.sqrt(np.sum(w*gradient(mesh.x, seed)**2)))
        row = dict(seed=seed, norm4=norm, peak={}, rms={})
        for n in (16, 32, 64):
            for mid in ([False, True] if n != 16 else [False]):
                axis = (np.arange(n)+.5)/n if mid else np.arange(n+1)/n
                xyz = np.stack(np.meshgrid(axis, axis, axis, indexing="ij"), axis=-1)
                speed = np.linalg.norm(gradient(xyz, seed)*(.2/norm), axis=-1)
                if mid:
                    row["rms"][n] = float(np.sqrt(np.mean(speed**2)))
                else:
                    point = xyz.reshape(-1, 3)[speed.argmax()]
                    row["peak"][n] = [float(speed.max()), point.tolist()]
        yield row


def raster(rim, tips):
    """Integral of two piecewise-linear tents relative to the shared rim.

    On a projected triangle the tip shape function is min_i(lambda_i /
    lambda_i(tip)), using barycentric coordinates of the whole rim.
    """
    a, b, c = rim
    normal = np.cross(b-a, c-a)
    volume = abs(normal @ (tips[1]-tips[0]))/6
    normal /= np.linalg.norm(normal)
    e = (b-a)/np.linalg.norm(b-a)
    basis = np.stack((e, np.cross(normal, e)), axis=1)
    plane = (rim-a) @ basis
    inv = np.linalg.inv(np.column_stack((plane, np.ones(3))))
    bary = np.column_stack(((tips-a) @ basis, np.ones(2))) @ inv
    if not (bary > 0).all():
        return volume, None
    heights = (tips-a) @ normal
    values = {}
    for k in PITCHES:
        axes = [(np.arange(np.floor(v.min()*k), np.ceil(v.max()*k))+.5)/k for v in plane.T]
        pts = np.stack(np.meshgrid(*axes), axis=-1).reshape(-1, 2)
        lam = np.column_stack((pts, np.ones(len(pts)))) @ inv
        lam = lam[(lam >= 0).all(axis=1)]
        weights = np.min(lam[:, None, :]/bary, axis=2)
        values[k] = float(abs(weights @ (heights * [-1, 1])).sum()/k**2)
    return volume, values


class Audit:
    def __init__(self, mesh, patches, fixed, volume, dt, end):
        self.mesh, self.patches, self.fixed = mesh, patches, fixed
        self.ref = mesh.x.copy()
        self.dt = dt
        self.steps = round(end/dt)
        self.center = None
        self.previous = None
        self.work = 0.
        self.ke = 0.
        self.last = self.backup(-1)
        self.stats = dict(mass_error=abs(float(mesh.mass.sum())-volume), pin=0.,
                          first={}, sample={}, closure=0., min_p=.5)

    def backup(self, step):
        m = self.mesh
        return step, m.x.copy(), m.v.copy(), m.memory.copy(), m.seams.copy()

    def release(self, ready, traction, P, grad, allow):
        selected = np.flatnonzero(ready)
        self.stats["tension"] = float(traction.reshape(-1, 6)[ready].min())
        if not allow:
            return
        if len(selected) != 1:
            self.stats["unresolved"] = "multiple centers"
            return
        self.center = list(self.patches)[selected[0]]
        patch = self.patches[self.center]
        self.rim = sorted(set().union(*patch) - {self.center})
        # Each of the three paired triangles has one child of each parent;
        # meet.cube emits all children of a parent together.
        self.cells = np.array(list(patch.values())).T
        corner = (self.mesh.cells[self.cells] == self.center).argmax(axis=2)
        self.index = self.cells, corner
        self.axes = grad[self.index]
        self.mass = self.mesh.mass[self.cells].sum(axis=1)/4
        self.relative(P)

    def relative(self, P):
        pos, vel = [a[self.index] for a in (self.mesh.x, self.mesh.v)]
        if not ((pos == pos[:, :1]).all() and (vel == vel[:, :1]).all()):
            raise ArithmeticError("not two rigidly paired tips")
        tips = pos[:, 0]
        m, n = self.mass
        nodal = -self.mesh.mass[self.cells, None]*(P[self.cells] @ self.axes[..., None])[..., 0]
        f, g = nodal.sum(axis=1)
        force, sep = (m*g-n*f)/(m+n), tips[1]-tips[0]
        if self.previous is not None:
            old, delta = self.previous
            self.work += float(.5*(old+force) @ (sep-delta))
        self.previous = force, sep
        self.ke = float(.5*m*n/(m+n)*np.sum((vel[1, 0]-vel[0, 0])**2))
        return tips

    def observe(self, step, P, p):
        mesh, stats = self.mesh, self.stats
        if step == 0:
            speeds = np.linalg.norm(mesh.v, axis=2)
            stats["v0"] = float(speeds.max())
            stats["at"] = self.ref.reshape(-1, 3)[speeds.argmax()].tolist()
            stats["K0"] = float(mesh.book()[-1])
        stats["pin"] = max(stats["pin"], float(abs(mesh.v[self.fixed]).max()),
                           float(abs(mesh.x[self.fixed]-self.ref[self.fixed]).max()))
        stats["min_p"] = min(stats["min_p"], float(p.min()))
        tips = self.relative(P) if self.center is not None else None
        if step % round(.001/self.dt) == 0:
            gap = float(mesh.mass.sum()-mesh.volumes().sum())
            sample = dict(gap=gap, work=self.work, relative_ke=self.ke)
            if tips is not None:
                x = np.empty((mesh.cells.max()+1, 3))
                x[mesh.cells] = mesh.x
                changed = np.unique(mesh.cells[(x[mesh.cells] != mesh.x).any(axis=2)])
                if changed.tolist() != [self.center]:
                    raise ArithmeticError("unexpected split topology")
                geom, values = raster(x[self.rim], tips)
                stats["closure"] = max(stats["closure"], float(abs(geom-gap)))
                sample["raster"] = values
                if values is None:
                    stats["unresolved"] = "tip projection outside rim"
                else:
                    for cadence in (1, 5):
                        if step % round(cadence*.001/self.dt) == 0:
                            for k, value in values.items():
                                if value > 0:
                                    stats["first"].setdefault(f"{k}/{cadence}", step*self.dt)
            if step in (self.steps, self.steps-round(.005/self.dt)):
                stats["sample"][round(step*self.dt, 3)] = sample
        self.last = self.backup(step)

    def preserve(self, name):
        step, x, v, memory, seams = self.last
        self.mesh.x, self.mesh.v, self.mesh.memory, self.mesh.seams = x, v, memory, seams
        archive(OUT.with_name(f"meet-mesh-{name}.npz"), [frame(self.mesh, self.ref, step*self.dt)])
        self.stats["last_step"] = step


def instrument(audit, multiplier):
    """Bind the closed-over MEET experiment constants and insert two probes.

    run has no external mesh, clock or per-step API. Use its actual source
    locally, fail on changed anchors, never write or mutate the shared solver.
    """
    source = inspect.getsource(meet.run)
    for old, new in (
        ("cube(4)", "(audit.mesh, audit.patches)"),
        ("np.any((ref==0)|(ref==1),axis=2)", "audit.fixed"),
        ("kick(ref,seed)", "gradient(ref,seed)"),
        ("rms/np.sqrt(np.sum(weight[...,None]*mesh.v**2))",
         "multiplier\n    rms = np.sqrt(2*mesh.book()[-1])"),
        ("round((.070 if follow else .25)/dt)", "audit.steps"),
        ("if not follow or step==end or (allow and not positive):",
         "if not allow or positive:\n"
         "                audit.observe(step, P, p)\n"
         "            if not follow or step==end or (allow and not positive):"),
        ("if step==end:\n", "if not triggered:\n"
         "            audit.observe(step, P, p)\n"
         "        if step==end:\n"),
        ("relax(fields()[2])\n        P = evaluate()[0]",
         "if ready.any() and not triggered:\n"
         "            audit.release(ready, traction, P, grad, allow)\n"
         "        relax(fields()[2])\n        P = evaluate()[0]"),
    ):
        if source.count(old) != 1:
            raise RuntimeError(f"review MEET probe anchor: {old}")
        source = source.replace(old, new)
    env = dict(vars(meet), audit=audit, multiplier=multiplier, gradient=gradient)
    exec(compile(source, "<MEET-mesh>", "exec"), env)
    return env["run"]


def simulate(case, norm, allow):
    seed, u, n, layout, dt = case
    end = .090 if u == .15 else .070
    audit = Audit(*lattice(n, layout), dt, end)
    row = dict(seed=seed, u=u, n=n, layout=layout, dt=dt, allow=allow, end=end)
    name = "-".join(map(str, (*case, allow)))
    run = instrument(audit, u/norm)
    try:
        with np.errstate(divide="raise", invalid="raise", over="raise"):
            result = run(seed, u, dt, allow=allow, follow=True)
    except (ArithmeticError, np.linalg.LinAlgError) as exc:
        reason = str(exc.args[0])
        if len(exc.args) == 2 and isinstance(exc.args[1], np.ndarray):
            volumes = exc.args[1]
            bad = np.flatnonzero(~np.isfinite(volumes) | (volumes <= 0))[0]
            reason += f": cell {bad}, V={volumes[bad]}"
        audit.preserve(name)
        return dict(row, **audit.stats, stop="unresolved", reason=reason,
                    failed_step=audit.stats["last_step"]+1)
    if case == (SEED, .2, 4, "base", DT) and allow:
        original = meet.run(seed, u, dt, follow=True)
        for key in ("peak", "trigger", "trace", "heat"):
            if original[key] != result[key]:
                raise AssertionError(f"MEET control mismatch: {key}")
        row["original_exact"] = True
    for key in ("peak", "trigger", "released", "time", "stop", "error"):
        if key in result:
            row[key] = result[key]
    if not u:
        row.pop("error", None)
    if result.get("trace"):
        row["least_jump"] = min(s[2] for s in result["trace"])
        for t, gap, lo, hi in result["trace"]:
            if round(t, 9) in audit.stats["sample"]:
                audit.stats["sample"][round(t, 9)]["jump"] = [lo, hi]
    if result["stop"] in ("contact_unresolved", "energy", "speed"):
        speeds = np.linalg.norm(audit.mesh.v, axis=2)
        if result["stop"] == "speed":
            row["stop_at"] = audit.mesh.x.reshape(-1, 3)[speeds.argmax()].tolist()
        elif result["stop"] == "contact_unresolved":
            row["contact"] = [result["min_jump"], result["gap"], result["centers"]]
        if result["time"] == 0:
            row["v0"] = float(speeds.max())
            row["K0"] = float(audit.mesh.book()[-1])
        else:
            audit.preserve(name)
    return dict(row, **audit.stats)


def main():
    files = [Path(__file__), HERE/"meet.py", HERE/"material_faces.py", HERE/"material_sample.py",
             HERE.parent/"MEET-MESH.md"]
    metadata = dict(sha256={p.name: sha256(p.read_bytes()).hexdigest() for p in files},
                    python=platform.python_version(), machine=platform.machine(),
                    os=platform.system(), numpy=np.__version__)
    with OUT.open("w") as out:
        def emit(row):
            print(json.dumps(row, allow_nan=False), file=out, flush=True)
        emit(metadata)
        norms = {}
        for row in launch_audit():
            emit(row)
            norms[row["seed"]] = row["norm4"]
            print(row, flush=True)
        for case in cases():
            for allow in (True, False):
                row = simulate(case, norms[case[0]], allow)
                emit(row)
                print(case, allow, row["stop"], row.get("trigger"), row["sample"], flush=True)
                if not row.get("released"):
                    break
        print("peak RSS (native units)", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)


if __name__ == "__main__":
    main()
