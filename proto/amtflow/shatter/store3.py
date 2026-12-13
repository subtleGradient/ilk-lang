"""Single-writer RECORD3 tier policy. Only a newly created store can be managed."""
from collections import Counter
from dataclasses import asdict, dataclass
import json
import math
from pathlib import Path
import shutil
import sys
from tempfile import TemporaryDirectory

import numpy as np

import custody3
import record3

sys.path.insert(0, str(Path(__file__).resolve().parents[2]/"amtstream"))
import amtstream


GB = 10**9
CAPS = {"tosh": (20, 130, 250), "cake": (0, 5, 5)}


@dataclass(frozen=True)
class Evidence:
    outcome: str
    probability: float  # scheduler prediction frozen before observing the result
    block: str = "development"
    judgement: bool = False
    gate: str = ""
    razor: str = ""
    citation: str = ""  # kill or nearest survivor, paired by razor
    control: bool = False
    irreplaceable: bool = False
    failure: str = ""
    collision: tuple = ()  # unordered class pair, only for qualifying debris
    unexplained: bool = False
    labelled_copy: bool = False  # a pressure-test replica, not evidence, even when it carries evidence-like labels

    def __post_init__(self):
        if not self.outcome or not 0 < self.probability <= 1:
            raise ValueError("need outcome and a pre-run probability in (0,1]")
        if self.block not in ("development", "fresh", "holdout"):
            raise ValueError("unknown seed policy")
        if self.citation and (not self.razor or self.citation not in ("kill", "nearest")):
            raise ValueError("need a razor and kill or nearest")
        if self.collision and len(self.collision) != 2:
            raise ValueError("need two colliding classes")

    @property
    def pinned(self):
        return bool(self.gate or self.razor or self.control or self.irreplaceable or self.failure
                    or self.block == "holdout" or (self.block == "fresh" and self.judgement))


def flag(e, full):
    """Admission against currently retained T2 evidence, not historic totals."""
    if e.citation and any((x.razor, x.citation) == (e.razor, e.citation) for x in full):
        raise ValueError("duplicate citation slot")
    if e.pinned:
        return "protected"
    if sum(x.outcome == e.outcome for x in full) < 3:
        return "rare"
    if e.collision and sum(sorted(x.collision) == sorted(e.collision) for x in full) < 5:
        return "collision"
    if e.unexplained and sum(x.unexplained for x in full) < 20:
        return "books"
    return None


def state_digest(frames):
    return record3.digest("".join(record3.state_hash(frames[k]) for k in sorted(frames)).encode())


def preview(root, spec, frames):
    """T1: sample only the released material traces. Identity is NOT xyz equality."""
    with amtstream.Writer(root, "sided traces", {"recipe": spec["sha256"]}, run_id="traces",
                          synthetic=True, solver=spec["schema"], compress=True,
                          t_units=spec["units"]["time"], units={"velocity": "c"}) as w:
        previous = None
        for step, f in sorted(frames.items()):
            seams = f["seams"]
            if not len(seams):
                continue
            triangles = None
            if not np.array_equal(previous, seams):
                m = record3.restore(spec, f)
                groups = m.groups().ravel()
                corners = np.asarray([m.corners(c, face) for face in map(tuple, seams)
                                      for c in m.faces[face]])
                ids, idx = np.unique(groups[corners], return_inverse=True)
                triangles = idx.reshape(-1, 3)
                previous = seams
            w.mesh("seams", f["x"].reshape(-1, 3)[ids], triangles, t=float(f["time"]),
                   step=step, units=spec["units"]["length"], attrs_v=f["v"].reshape(-1, 3)[ids],
                   attr_names=("vx", "vy", "vz"))
    run = amtstream.open_run(root/"traces")
    if run.verify() or run.end["data"]["status"] != "ok":
        raise ValueError("incomplete preview")


def byte_count(directory):
    return sum(p.stat().st_size for p in directory.rglob("*") if p.is_file())


def fingerprint(directory):
    return {str(p.relative_to(directory)): record3.digest(p.read_bytes())
            for p in directory.rglob("*") if p.is_file()}


class Store:
    """One batch in a fresh directory. No scan/adoption of prior research runs."""
    def __init__(self, root, host, unit=GB):
        if not isinstance(unit, int) or not 0 < unit <= GB:
            raise ValueError("unit is bytes per scaled GB")
        self.caps = tuple(n*unit for n in CAPS[host])
        self.root = Path(root)
        self.root.mkdir()
        # Cake has no permanent T0 allowance. Model the receiver as a distinct
        # tosh allocation; no implicit network or permission to prune a source.
        self.t0 = self.root/("shipped-to-tosh" if host == "cake" else "T0")
        self.tiers = (self.t0, self.root/"T1", self.root/"T2")
        for directory in self.tiers:
            directory.mkdir()
        self.archive_limit = CAPS["tosh"][0]*unit
        self.log = self.t0/"evictions.jsonl"
        self.entries = {}

    def usage(self):
        return tuple(map(byte_count, self.tiers))

    def _room(self, tier, extra):
        cap = self.caps[tier] if tier else self.archive_limit
        if byte_count(self.tiers[tier])+extra > cap:
            raise BufferError(f"T{tier} capacity: stop intake")

    def add(self, source, evidence):
        """Import a checked epoch. Never rename, remove or edit the caller's copy."""
        key = f"{len(self.entries):06d}"
        full = [e for t, e in self.entries.values() if t == 2]
        reason = flag(evidence, full)
        tier = 2 if reason else 1
        claims = evidence.block == "holdout" or (evidence.block == "fresh" and evidence.judgement)
        if claims and not evidence.labelled_copy:
            raise ValueError("custody C4: RECORD3 control data cannot be fresh or holdout evidence")
        # Everything below consumes one private, verified snapshot; the caller's path is never read again.
        with custody3.snapshot(source) as snap, TemporaryDirectory(dir=self.root) as tmp:
            spec, frames, custody = record3.read_recipe(snap.dir), snap.frames, snap.custody
            archive, payload = Path(tmp)/"archive", Path(tmp)/"payload"
            archive.mkdir()
            shutil.copyfile(snap.dir/"run.json", archive/"run.json")
            if tier == 2:
                payload.mkdir()
                shutil.copyfile(snap.dir/"epoch.npz", payload/"epoch.npz")
            else:
                preview(payload, spec, frames)
            kept = {"run.json": archive/"run.json", "epoch.npz": payload/"epoch.npz"}
            for name, path in kept.items():
                if path.exists() and record3.digest(path.read_bytes()) != custody["files"][name]:
                    raise OSError(f"staged {name} differs from the verified snapshot")
            receipt = dict(evidence=asdict(evidence), custody=custody, flag=reason, state=state_digest(frames),
                           recipe=spec["sha256"])
            (archive/"receipt.json").write_bytes(record3.canonical(receipt))
            self._room(0, byte_count(archive))
            self._room(tier, byte_count(payload))
            expected = fingerprint(archive)
            archive.rename(self.t0/key)
            if fingerprint(self.t0/key) != expected:
                raise OSError("archive receipt mismatch")
            payload.rename(self.tiers[tier]/key)
        self.entries[key] = (tier, evidence)
        return key

    def receipt(self, key):
        return json.loads((self.t0/key/"receipt.json").read_bytes())

    def verify_replay(self, key, frames):
        if state_digest(frames) != self.receipt(key)["state"]:
            raise ValueError("replay state mismatch")

    def _demote(self, key, tier, score):
        old = self.tiers[tier]/key
        spec = record3.read_recipe(self.t0/key)
        if spec["sha256"] != self.receipt(key)["recipe"]:
            raise ValueError("recipe mismatch")
        with TemporaryDirectory(dir=self.root) as tmp:
            if tier == 2:
                # RECORD3 reads these two files side by side. Reconstruct from
                # the retained data, never a cached in-memory solver result.
                for p in (self.t0/key/"run.json", old/"epoch.npz"):
                    (Path(tmp)/p.name).hardlink_to(p)
                frames = record3.load(Path(tmp))
                self.verify_replay(key, frames)
                summary = Path(tmp)/"preview"
                preview(summary, spec, frames)
                self._room(1, byte_count(summary))
            row = dict(key=key, recipe=spec["sha256"], tier=tier, to=tier-1,
                       bytes=byte_count(old), bits_per_GB=score)
            line = record3.canonical(row)+b"\n"
            self._room(0, len(line))
            if tier == 2:
                summary.rename(self.tiers[1]/key)
            with self.log.open("ab") as f:
                f.write(line)
            shutil.rmtree(old)
        self.entries[key] = (tier-1, self.entries[key][1])

    def settle(self):
        """Batch boundary: T2 first, then T1. Never sacrifice a protected run."""
        for tier in (2, 1):
            while 100*byte_count(self.tiers[tier]) > 85*self.caps[tier]:
                current = {k: e for k, (t, e) in self.entries.items() if t == tier}
                counts = Counter(e.outcome for e in current.values())
                eligible = [(-math.log2(e.probability)*GB/byte_count(self.tiers[tier]/key), key)
                            for key, e in current.items() if not e.pinned and counts[e.outcome] > 1]
                if not eligible:
                    raise BufferError(f"T{tier} pressure: all remaining examples protected")
                score, key = min(eligible)
                self._demote(key, tier, score)
