"""Reconstruct a RECORD3 compact input (run.json + epoch.npz) into an amtstream run for the replay viewer.

Nothing here invents a channel. A reconstruction contains
  * `exterior` and `seams` meshes: actual material-corner positions, vertex = mechanical constraint group
    (never coordinate equality), new topology epoch whenever the released-seam set changes;
  * `elements` particles (one per tetrahedron, Lagrangian centroid) with the channels that are either stored
    state or a read-time product of stored state: volume ratio J, speed, memory (6), and, for the MEET
    case only, F (9), vorticity from the stored velocity gradient, and pressure/rate/stress from the MEET law.
    The prescribed octahedron control has no constitutive law: no stress is computed for it.
  * `diag` scalars (occupied/missing volume, mass, momentum, kinetic energy, seams, open faces, heat when stored);
  * events derived from the states (release, opening, recontact, reopening, resume, verify, unresolved).
PP tensor channels (q, slip, rotation) appear only where the compact input stores them (the MEET rest sample).

Modes: stored (decode the epoch), checkpoint (stored prefix, then every step regenerated from the last stored
checkpoint), recipe (regenerate the whole history from the generator and compare with the stored epoch),
lost-seams (faces only: a deliberate failure injection that must stop unresolved).
Run with OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1 (the recipe refuses otherwise), on the host/build that wrote
the epoch (read_recipe refuses a different build, as RECORD3 requires).
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SHATTER = HERE.parents[1]/"amtflow"/"shatter"
sys.path[:0] = [str(SHATTER), str(HERE.parent)]

import amtstream  # noqa: E402
import custody3  # noqa: E402
import record3  # noqa: E402
import record3_check as rc  # noqa: E402
from material_sample import mechanics, metric, reference_gradient  # noqa: E402

MODES = ("stored", "checkpoint", "recipe", "lost-seams")
CONTROL = {
    "meet": "historical engineering control: MEET, selected first opening. Its law failed causality "
            "(MEET-CAUSAL) and mesh refinement. Not physical evidence.",
    "faces": "manufactured control: prescribed octahedron, positions and payloads set by hand, no impact law. "
             "Not physical evidence.",
}
T_UNITS = {"meet": "t_r", "faces": "tick"}


def sym6(a):
    i, j = np.triu_indices(3)
    return a[..., i, j]


class Emitter:
    def __init__(self, root, spec, mode, rng, origin_note, run_id, custody):
        self.spec, self.mode = spec, mode
        self.case = spec["case"]
        self.mesh = record3.mesh_for(spec)
        self.ref = self.mesh.x.copy()
        self.seams_key = None
        self.epoch = {}
        self.state = "intact"
        self.opened_before = False
        self.last = None
        units = {"length": spec["units"]["length"], "time": spec["units"]["time"], "velocity": "c"}
        params = dict(recipe=spec["sha256"], case=self.case, mode=mode, range=list(rng), origin=origin_note,
                      build=spec["build"], upstream=spec["upstream"], schema=spec["schema"],
                      sources=spec["sources"], meet_commit=spec["meet_commit"], dt=spec["dt"],
                      variant=spec["variant"], seed=spec.get("seed"),
                      physical_time=self.case == "meet")
        self.w = amtstream.Writer(
            root, f"replay {self.case} {mode}", params, synthetic=True, run_id=run_id,
            solver=f"{spec['schema']} reconstruct.py", seed=(spec.get("seed") or {}).get("kick"),
            series="replay", t_units=T_UNITS[self.case], units=units, compress=True,
            extra=dict(custody=custody, control=CONTROL[self.case], recipe=spec["sha256"], replay_mode=mode,
                       physical_time=self.case == "meet",
                       channels_note="PP channels q, slip, rotation exist only in samples that list them; "
                                     "everything else is stored state or a read-time product."))
        self.units = spec["units"]["length"]

    # ------------------------------------------------------------------ one sample
    def surface(self, f):
        m = record3.restore(self.spec, f)
        groups = m.groups().ravel()
        ext, seam = [], []
        for face, owners in m.faces.items():
            if len(owners) == 1:
                ext.append(m.corners(owners[0], face))
            elif face in m.seams:
                seam.extend(m.corners(c, face) for c in owners)
        out = {}
        for name, corners in (("exterior", ext), ("seams", seam)):
            if not corners:
                continue
            corners = np.asarray(corners)
            ids, idx = np.unique(groups[corners], return_inverse=True)
            out[name] = (ids, idx.reshape(-1, 3))
        return m, out

    def sample(self, step, f, origin, heat=None):
        spec, w = self.spec, self.w
        t = float(f["time"])
        key = f["seams"].tobytes()
        if key != self.seams_key:
            self.m, self.topo = self.surface(f)
            self.seams_key = key
            self.epoch = {}
        m = self.m
        for k in ("x", "v", "memory"):
            getattr(m, k)[:] = f[k]
        vol = m.volumes()
        jumps = [j for _, j in m.jumps()]
        opened = any(j.any() for j in jumps)
        # events from state, not from the generator's log
        nseam = len(f["seams"])
        new = []
        if nseam and self.state == "intact":
            new.append("release")
            self.state = "closed"
        if opened and self.state != "open":
            new.append("reopening" if self.opened_before else "opening")
            self.state, self.opened_before = "open", True
        elif nseam and not opened and self.state == "open":
            new.append("recontact")
            self.state = "closed"
        for name in new:
            w.event(name, {"seams": nseam, "origin": origin}, t=t, step=step)
        pos = f["x"].reshape(-1, 3)
        for name, (ids, tri) in self.topo.items():
            first = self.epoch.get(name) is None
            attrs = f["v"].reshape(-1, 3)[ids]
            w.mesh(name, pos[ids], tri if first else None, t=t, step=step, units=self.units,
                   attrs_v=attrs, attr_names=("vx", "vy", "vz"), origin=origin)
            self.epoch[name] = True
        # elements
        mass = m.mass
        ctr = f["x"].mean(axis=1)
        cols = {"J": vol/mass, "speed": np.linalg.norm(f["v"].mean(axis=1), axis=1)}  # unit density: mass == ref volume
        for n, c in zip(("mxx", "mxy", "mxz", "myy", "myz", "mzz"), sym6(f["memory"]).T):
            cols["memory_"+n[1:]] = c
        law = []
        if self.case == "meet":
            r = mechanics(f["reference"], f["x"], f["v"], f["memory"])
            F = r["F"].reshape(-1, 9)
            for k in range(9):
                cols[f"F_{k//3}{k%3}"] = F[:, k]
            for n, c in zip(("xx", "xy", "xz", "yy", "yz", "zz"), sym6(r["stress"]).T):
                cols["stress_"+n] = c
            cols["pressure"], cols["rate"] = r["pressure"], r["rate"]
            grad = reference_gradient(f["reference"])
            L = f["v"].swapaxes(-1, -2)@grad@np.linalg.inv(r["F"])
            W = (L-L.swapaxes(-1, -2))/2
            cols["vorticity"] = np.sqrt(2*np.sum(W**2, axis=(1, 2)))
            law = ["pressure", "rate", "stress_*"]
        present = ["J", "speed", "memory_*"] + (["F_*", "vorticity"] + law if self.case == "meet" else [])
        pp = [k for k in ("q", "slip", "rotation") if k in f]
        if "q" in f:
            cols["q"] = f["q"]
            for k, n in (("slip", "slip"), ("rotation", "rot")):
                if k in f:
                    for a, c in zip("xyz", f[k].T):
                        cols[f"{n}_{a}"] = c
        names = list(cols)
        arr = np.column_stack([np.asarray(cols[n], float) for n in names])
        # f32 display copy of the element channels (the mesh traces above stay binary64)
        w.particles("elements", np.arange(len(arr), dtype=np.int32), ctr, t=t, step=step,
                    units=self.units, attrs=arr, attr_names=names, origin=origin,
                    channels_present=present+pp, channels_law=law)
        self.scalars(step, f, origin, heat)
        self.last = step

    def scalars(self, step, f, origin, heat=None):
        m = self.m
        vol = m.volumes()
        book = m.book()
        jumps = [j for _, j in m.jumps()]
        d = {"occupied_volume": float(vol.sum()), "missing_volume": float(m.mass.sum()-vol.sum()),
             "mass": float(book[0]), "px": float(book[1]), "py": float(book[2]), "pz": float(book[3]),
             "kinetic_energy": float(book[4]), "seams": int(len(f["seams"])),
             "open_faces": int(sum(bool(j.any()) for j in jumps)),
             "max_speed": float(np.linalg.norm(f["v"], axis=2).max())}
        if heat is not None:
            d["heat"] = float(heat)
        self.w.scalars(d, t=float(f["time"]), step=step, units={"occupied_volume": "L^3", "kinetic_energy": "rho0 c^2 L^3"})

    def close(self, status="ok", **data):
        self.w.close(status, **data)


# ---------------------------------------------------------------------------------------------- drivers
def run_id_for(spec, mode, lo, hi):
    return f"{spec['case']}-{spec['sha256'][:12]}-{mode}-{lo}-{hi}"


def archive_info(directory):
    """Description of one compact input; never raises for a foreign or untrusted input, it reports why.

    Only the verified snapshot feeds the fields that claim custody; the unverified labels are shown as labels."""
    directory = Path(directory)
    info = dict(name=directory.name, readable=False)
    try:
        raw = json.loads((directory/"run.json").read_bytes())
        info.update(case=raw["case"], recipe=raw["sha256"], build=raw["build"], control=CONTROL[raw["case"]],
                    variant=raw.get("variant"),
                    bytes={p.name: p.stat().st_size for p in directory.iterdir() if p.is_file()})
    except Exception as e:
        info.update(why=f"{type(e).__name__}: {e}")
        return info
    try:
        with custody3.snapshot(directory) as snap:
            spec = record3.read_recipe(snap.dir)
            info.update(readable=True, custody=snap.custody, steps=sorted(snap.frames), dt=spec["dt"],
                        end=spec["end"], units=spec["units"])
    except Exception as e:  # missing custody, build or source mismatch, as RECORD3 intends
        info.update(why=f"{type(e).__name__}: {e}")
    return info


def reconstruct(directory, out_root, mode="stored", lo=None, hi=None):
    """Write (or reuse) an amtstream run. Returns {run, status, ...}.

    The input is snapshotted and verified once (custody3); everything below reads only that snapshot, so the
    custody record in the run describes exactly the bytes reconstructed."""
    directory, out_root = Path(directory), Path(out_root)
    with custody3.snapshot(directory) as snap:
        return _reconstruct(snap, directory.name, out_root, mode, lo, hi)


def _reconstruct(snap, name, out_root, mode, lo, hi):
    directory, custody, saved = snap.dir, snap.custody, snap.frames
    spec = record3.read_recipe(directory)
    case = spec["case"]
    if mode not in MODES or (mode == "lost-seams" and case != "faces"):
        raise ValueError(f"mode {mode} not available for {case}")
    steps = sorted(saved)
    lo = steps[0] if lo is None else int(lo)
    hi = steps[-1] if hi is None else int(hi)
    rid = run_id_for(spec, mode, lo, hi)
    if (out_root/rid/"run.json").exists():
        r = amtstream.open_run(out_root/rid)
        if r.end is not None:
            return dict(run=rid, status=r.end["data"]["status"], reused=True)
        raise FileExistsError(f"{rid} exists without an end record (a crashed or running job)")
    # a start-up of an unfinished run of the same id is stale: refuse rather than overwrite
    em = Emitter(out_root, spec, mode, (lo, hi), f"{mode} from {name}", rid, custody)
    status, extra = "ok", {}
    try:
        em.w.event("input", dict(stored_steps=steps, bytes={p.name: p.stat().st_size for p in directory.iterdir()},
                                 recipe=spec["sha256"], custody=custody,
                                 state_digest=record3.digest("".join(record3.state_hash(saved[k]) for k in steps).encode())),
                   t=None, step=None)
        stored = {s: f for s, f in saved.items() if lo <= s <= hi}
        if mode == "stored":
            for s, f in stored.items():
                em.sample(s, f, "stored", float(f["heat"]) if "heat" in f else None)
        elif mode == "checkpoint":
            if case == "meet":
                cp = max(s for s in steps if "heat" in saved[s])
                for s, f in stored.items():
                    if s <= cp:
                        em.sample(s, f, "stored", float(f["heat"]) if "heat" in f else None)
                em.w.event("resume", dict(checkpoint=cp, how="independent fixed-topology stepper, no rate latch, "
                                          "no contact continuation"), t=float(saved[cp]["time"]), step=cp)
                diff = 0.
                try:
                    for s, f, heat, gap in rc.resume_meet(spec, cp, saved[cp]):
                        if s > hi:
                            break
                        em.sample(s, f, f"regenerated from checkpoint {cp}", heat)
                        if s in saved:   # later stored samples are the exact check
                            diff = max(diff, 0 if record3.state_hash(f) == record3.state_hash(saved[s]) else 1)
                            em.w.event("verify", dict(step=s, exact_match=bool(diff == 0)), t=float(f["time"]), step=s)
                except ArithmeticError as e:
                    status = "unresolved"
                    extra = dict(reason=str(e), last_valid_step=em.last)
                    em.w.event("unresolved", dict(reason=str(e)), t=None, step=None)
            else:
                cp = min(max(s for s in steps if s <= 3), hi)
                for s, f in stored.items():
                    if s < cp:
                        em.sample(s, f, "stored")
                regen = rc.faces(spec, cp, saved[cp] if cp else None)
                em.w.event("resume", dict(checkpoint=cp, how="faces() continuation from the stored checkpoint"),
                           t=float(saved[cp]["time"]), step=cp)
                for s, f in sorted(regen.items()):
                    if lo <= s <= hi:
                        same = record3.state_hash(f) == record3.state_hash(saved[s])
                        em.sample(s, f, f"regenerated from checkpoint {cp}")
                        em.w.event("verify", dict(step=s, exact_match=bool(same)), t=float(f["time"]), step=s)
        elif mode == "recipe":
            if case == "meet":
                regen, r, _ = rc.from_meet(spec, True)
                cp = max(s for s in steps if "heat" in saved[s])
                extra["trace_events"] = dict(trigger=r["trigger"], centers=r["centers"], stop=r["stop"])
            else:
                regen = rc.faces(spec)
            for s, f in sorted(regen.items()):
                if lo <= s <= hi:
                    same = s in saved and record3.state_hash(f) == record3.state_hash(saved[s])
                    em.sample(s, f, "regenerated from recipe",
                              float(saved[s]["heat"]) if s in saved and "heat" in saved[s] else None)
                    em.w.event("verify", dict(step=s, exact_match=bool(same), stored=s in saved),
                               t=float(f["time"]), step=s)
        else:  # lost-seams: the continuation with the seams erased must stop, not rebond
            for s, f in stored.items():
                if s <= 3:
                    em.sample(s, f, "stored")
            broken = dict(saved[3], seams=saved[0]["seams"])
            em.w.event("injected", dict(fault="seams erased at recontact (step 3)",
                                        expect="rc.faces must refuse to rebond on contact"), t=3., step=3)
            try:
                rc.faces(spec, 3, broken)
                status = "error"
                em.w.event("undetected", {"note": "continuation did not stop"}, t=None, step=None)
            except AssertionError as e:
                status = "unresolved"
                extra = dict(reason=str(e) or "rebonded on contact", last_valid_step=3)
                em.w.event("unresolved", dict(reason=extra["reason"], last_valid_step=3), t=3., step=4)
    except BaseException as e:
        em.close(f"error: {type(e).__name__}: {e}")
        raise
    em.close(status, **extra)
    return dict(run=rid, status=status, reused=False, **extra)


if __name__ == "__main__":
    import argparse
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("archive", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--mode", default="stored", choices=MODES)
    p.add_argument("--lo", type=int)
    p.add_argument("--hi", type=int)
    a = p.parse_args()
    print(json.dumps(reconstruct(a.archive, a.out, a.mode, a.lo, a.hi), sort_keys=True))
