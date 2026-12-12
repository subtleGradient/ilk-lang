#!/usr/bin/env python3
"""amtstream: chunked, append-only streams of AMT continuum data (the Python reference of proto/amtstream.ilk).

Format (schema "amtstream/1"; README.md has the why and copy-paste examples):

  ROOT/runs.json                    the runs under ROOT (for HTTP readers, which cannot list folders); rebuilt by
                                    every Writer and by `amtstream reindex ROOT`
  ROOT/<run>/run.json               written once, before any record: provenance, parameters, synthetic flag, units
  ROOT/<run>/records.jsonl          append-only, one JSON object per line, fsync'd. A record's chunk files are
                                    complete (written to a temp name, fsync'd, renamed) before its line is appended,
                                    so a crash loses at most the record in flight. A torn last line is ignored.
  ROOT/<run>/chunks/<seq>-<name>.<part>.npy[.gz]   one NumPy .npy file per array ("part") of a record; .gz = gzip

Record line: {seq, kind, name, t, t_units, step, wall, synthetic, units, attrs, ...kind fields, parts:
  {part: {file, bytes, sha256, dtype, shape, enc, gz, quant?}}}. Kinds: field (comp_shape + grid shape; grid is
  {shape, spacing, origin, periodic, units}), slice (2D plane of a field: axis, index, position), polylines (verts
  (V,3), offsets (L+1,), attrs (V,k) + attr_names), particles (ids (N,), pos (N,3), attrs (N,k)), scalars (inline
  values), mesh (verts, triangle faces once per epoch, optional vertex attributes), hist (counts, edges),
  event (inline data), end (written by close()).
Encodings (enc): raw (dtype kept; ints), f32, f16, q16 (int16 = rint((x - offset) / scale) per leading component;
  decoded = q * scale + offset in float64, then float32). quant.max_abs_err is the stated bound, quant.measured the
  chunk's actual worst error against the float input. f32 from float32 input and raw are lossless.
Non-finite floats in JSON are written as the strings "nan", "inf", "-inf".

Library: Writer(root, ...) .field .slice .polylines .mesh .particles .scalars .hist .event .close;
         Stream(root).runs(), open_run(path) -> Run .records(kind, name, t0, t1) .scalars() .events() .verify();
         Record .array(part, stride) .arrays() .grid(stride).
CLI: amtstream.py {ls,info,verify,cat,events,catalog,locate,reindex,frames} (--help). Only numpy is needed, and the
CLI's ls/info/verify/cat/events/catalog/locate/reindex run without it.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import math
import os
import re
import secrets
import socket
import subprocess
import sys
import time
from pathlib import Path

SCHEMA = "amtstream/1"
VERSION = "0.1.0"
KINDS = ("field", "slice", "polylines", "mesh", "particles", "scalars", "hist", "event", "end")
Q16 = 32767                       # q16 code range: [-32767, 32767] (the -32768 code is unused, symmetric)
REPO = Path(__file__).resolve().parents[2]
UPSTREAM_DIR = "repos/asymmetric-tensor"


# ------------------------------------------------------------------------------------------------- JSON helpers

def _jsonable(x):
    """float('nan') -> "nan" and friends, numpy scalars and arrays -> Python, recursively."""
    if isinstance(x, dict):
        return {str(k): _jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_jsonable(v) for v in x]
    if hasattr(x, "tolist") and not isinstance(x, (str, bytes)):
        return _jsonable(x.tolist())
    if isinstance(x, float) and not math.isfinite(x):
        return "nan" if x != x else ("inf" if x > 0 else "-inf")
    return x


def dumps(obj) -> str:
    return json.dumps(_jsonable(obj), sort_keys=True, separators=(",", ":"), allow_nan=False)


def num(v):
    """The inverse of _jsonable for one number."""
    if isinstance(v, str):
        return {"nan": math.nan, "inf": math.inf, "-inf": -math.inf}[v]
    return v


def params_hash(params) -> str:
    return hashlib.sha256(dumps(params).encode()).hexdigest()


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def _slug(s: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.+-]+", "_", s)[:64] or "x"


# ------------------------------------------------------------------------------------------------- provenance

def _git(*args, cwd=REPO):
    try:
        return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=10).stdout.strip()
    except Exception:  # noqa: BLE001 (no git here: provenance says so)
        return ""


def provenance(repo: Path | None = None) -> dict:
    """What the code was: this repo's commit and dirtiness, and the upstream revision of repos/asymmetric-tensor
    (the git-subtree-split of its last subtree merge, i.e. the commit in Binyamin's repository).

    Hosts that run a synced copy without .git: the commit comes from $AMTFLOW_COMMIT (as proto/amtflow/prov.py reads
    it) or $AMTSTREAM_COMMIT, the upstream revision from $AMTFLOW_UPSTREAM; `commit_source` says which."""
    repo = Path(repo or REPO)
    commit = _git("rev-parse", "HEAD", cwd=repo)
    src = "git" if commit else None
    if not commit:
        commit = os.environ.get("AMTFLOW_COMMIT") or os.environ.get("AMTSTREAM_COMMIT") or ""
        src = "env" if commit else None
    dirty = bool(_git("status", "--porcelain", "--untracked-files=no", cwd=repo)) if src == "git" else None
    msg = _git("log", "-1", f"--grep=git-subtree-dir: {UPSTREAM_DIR}", "--format=%B", cwd=repo) if src == "git" else ""
    m = re.search(r"git-subtree-split:\s*([0-9a-f]{7,40})", msg)
    upstream = m.group(1) if m else os.environ.get("AMTFLOW_UPSTREAM")
    return {"git_commit": commit or None, "commit_source": src, "git_dirty": dirty,
            "branch": (_git("rev-parse", "--abbrev-ref", "HEAD", cwd=repo) or None) if src == "git" else os.environ.get("AMTFLOW_BRANCH"),
            "upstream": {"path": UPSTREAM_DIR, "revision": upstream,
                         "local_commit": (_git("log", "-1", "--format=%H", "--", UPSTREAM_DIR, cwd=repo) or None) if src == "git" else None}}


# ------------------------------------------------------------------------------------------------- codecs

def _np():
    import numpy as np
    return np


def q16enc(x, offset, scale):
    """The q16 code of x for one (offset, scale): rint((x - offset) / scale) in float64, clipped to +-32767.
    The law of the q16enc column (c99 tier: same float64 operations, round half to even)."""
    np = _np()
    q = np.rint((np.asarray(x, np.float64) - float(offset)) / float(scale))
    return np.clip(q, -Q16, Q16).astype(np.int32)


def q16dec(q, offset, scale):
    """q * scale + offset in float64, rounded once to float32 (the law of q16dec)."""
    np = _np()
    return (np.asarray(q, np.float64) * float(scale) + float(offset)).astype(np.float32)


def q16range(lo, hi):
    """offset and scale that map [lo, hi] onto [-32767, 32767]; a constant chunk gets scale 1 (codes all 0)."""
    off = (float(hi) + float(lo)) / 2.0
    s = (float(hi) - float(lo)) / (2.0 * Q16)
    return off, (s if s > 0 else 1.0)


def q16rt(x):
    """The whole round trip of one chunk through q16 (law q16rt: decoded = x within max_abs_err)."""
    np = _np()
    x = np.asarray(x, np.float64)
    off, s = q16range(x.min(), x.max())
    return q16dec(q16enc(x, off, s), off, s)


def encode(arr, enc: str, ncomp_axes: int = 0):
    """arr -> (stored array, quant metadata or None). ncomp_axes leading axes are components: q16 gives each
    component its own offset and scale."""
    np = _np()
    a = np.asarray(arr)
    if enc == "raw":
        return np.ascontiguousarray(a), None
    if a.dtype.kind not in "fiu":
        raise ValueError(f"enc {enc} needs a numeric array, not {a.dtype}")
    x = a.astype(np.float64)
    finite = bool(np.isfinite(x).all())
    if enc == "f32":
        y = a.astype(np.float32)
        if not np.array_equal(np.isfinite(y), np.isfinite(x)):
            raise ValueError("f32: values overflow float32")
        err = float(np.nanmax(np.abs(y.astype(np.float64) - x))) if a.dtype != np.float32 and finite and x.size else 0.0
        return np.ascontiguousarray(y), {"mode": "f32", "max_abs_err": err if a.dtype != np.float32 else 0.0,
                                         "measured": err, "lossless": a.dtype == np.float32 or err == 0.0}
    if enc == "f16":
        if not finite or (x.size and np.abs(x).max() > 65504.0):
            raise ValueError("f16: values non-finite or beyond 65504; use f32")
        y = a.astype(np.float16)
        err = float(np.abs(y.astype(np.float64) - x).max()) if x.size else 0.0
        return np.ascontiguousarray(y), {"mode": "f16", "max_abs_err": err, "measured": err,
                                         "rel_bound": 2.0 ** -11, "note": "max_abs_err is this chunk's measured error"}
    if enc == "q16":
        if not finite:
            raise ValueError("q16: non-finite values cannot be quantized; use f32")
        comp = a.shape[:ncomp_axes]
        C = int(np.prod(comp)) if ncomp_axes else 1
        xs = x.reshape(C, -1) if x.size else x.reshape(C, 0)
        q = np.empty(xs.shape, np.int16)
        offs, scales, bound, meas = [], [], 0.0, 0.0
        for c in range(C):
            row = xs[c]
            off, s = q16range(row.min(), row.max()) if row.size else (0.0, 1.0)
            qc = q16enc(row, off, s)
            q[c] = qc
            y = q16dec(qc, off, s).astype(np.float64)
            amax = float(np.abs(row).max()) if row.size else 0.0
            bound = max(bound, (s / 2.0) * (1 + 1e-12) + amax * 2.0 ** -24)
            meas = max(meas, float(np.abs(y - row).max()) if row.size else 0.0)
            offs.append(off)
            scales.append(s)
        return q.reshape(a.shape), {"mode": "q16", "offset": offs, "scale": scales, "comp_axes": ncomp_axes,
                                    "max_abs_err": bound, "measured": meas}
    raise ValueError(f"unknown enc {enc!r} (raw, f32, f16, q16)")


def decode(stored, quant):
    """stored array + quant metadata -> float32 (or the raw array). Works on strided views of the stored array:
    q16 scales broadcast over the leading component axes."""
    np = _np()
    if not quant:
        return stored
    mode = quant["mode"]
    if mode in ("f32", "f16"):
        return np.asarray(stored, np.float32)
    if mode == "q16":
        k = quant.get("comp_axes", 0)
        off = np.asarray(quant["offset"], np.float64)
        s = np.asarray(quant["scale"], np.float64)
        shp = stored.shape[:k] + (1,) * (stored.ndim - k) if k else ()
        if k:
            off, s = off.reshape(shp), s.reshape(shp)
        else:
            off, s = float(off[0]), float(s[0])
        return (np.asarray(stored, np.float64) * s + off).astype(np.float32)
    raise ValueError(f"unknown quant mode {mode!r}")


# ------------------------------------------------------------------------------------------------- writer

def _fsync_dir(d: Path):
    try:
        fd = os.open(d, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
    except OSError:
        pass


def _atomic_write(path: Path, data: bytes):
    tmp = path.with_name(f".{path.name}.tmp{os.getpid()}")
    with open(tmp, "wb") as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, path)


def grid(shape, spacing=1.0, origin=0.0, periodic=False, units="1", axes=("x", "y", "z")):
    """A grid descriptor: point (i, j, k) sits at origin + (i, j, k) * spacing; array axis 0 is x."""
    n = len(shape)
    rep = lambda v: [float(u) for u in v] if isinstance(v, (list, tuple)) else [float(v)] * n  # noqa: E731
    per = list(periodic) if isinstance(periodic, (list, tuple)) else [bool(periodic)] * n
    return {"shape": [int(s) for s in shape], "spacing": rep(spacing), "origin": rep(origin), "periodic": per,
            "units": units, "axes": list(axes[:n]), "layout": "C order, comp axes first, then axis 0 = x"}


class Writer:
    """Append records to a new run. Every method writes its chunks, then one fsync'd line; nothing is rewritten.

    w = Writer(root, label="proton-a", params={...}, synthetic=True, solver="amtflow 0.3", device="RTX 4090",
               seed=7, t_units="tau0 = h/c", units={"length": "fm"})
    w.field("U", U, t=0.1, step=10, grid=g, units="1", enc="q16")       # U.shape == (3, 3, *g["shape"])
    w.close()
    """

    def __init__(self, root, label: str, params: dict, *, synthetic: bool, solver: str, device: str | None = None,
                 seed=None, run_id: str | None = None, series: str | None = None, t_units: str = "1",
                 units: dict | None = None, compress: bool = False, notes: str = "", extra: dict | None = None,
                 repo: Path | None = None):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)
        host = socket.gethostname()
        stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
        self.id = run_id or f"{stamp}-{_slug(label)}-{host}-{secrets.token_hex(2)}"
        self.dir = self.root / self.id
        if (self.dir / "run.json").exists():
            raise FileExistsError(f"run {self.id} exists; runs are append-once, open a new one")
        (self.dir / "chunks").mkdir(parents=True, exist_ok=True)
        self.synthetic, self.compress, self.t_units = bool(synthetic), bool(compress), t_units
        self.seq, self.t0 = 0, time.time()
        self._meshes = {}
        self.meta = {"schema": SCHEMA, "writer": f"amtstream.py {VERSION}", "run": self.id, "label": label,
                     "series": series, "synthetic": self.synthetic, "created": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                     "host": host, "path": str(self.dir.resolve()), "pid": os.getpid(), "device": device, "seed": seed,
                     "solver": solver, "params": params, "params_sha256": params_hash(params), "t_units": t_units,
                     "units": units or {}, "notes": notes, "provenance": provenance(repo), **(extra or {})}
        _atomic_write(self.dir / "run.json", (json.dumps(_jsonable(self.meta), indent=1, sort_keys=True) + "\n").encode())
        self._log = open(self.dir / "records.jsonl", "ab")
        _fsync_dir(self.dir)
        reindex(self.root)

    @classmethod
    def reopen(cls, run_dir, *, resume_from_t=None, note=""):
        """Continue a run after a crash (checkpoint/resume). The torn last line, if any, is cut off; chunk files
        without a record line are left as orphans (verify lists them). A `resume` event records the time the
        solver restarted from: records written earlier with a later t are superseded (Run.records drops them),
        so readers see one history. Never used to change a finished run (one with an `end` record)."""
        self = cls.__new__(cls)
        self.dir = Path(run_dir)
        self.root = self.dir.parent
        self.meta = json.loads((self.dir / "run.json").read_text())
        self.id = self.meta["run"]
        log = self.dir / "records.jsonl"
        raw = log.read_bytes() if log.exists() else b""
        cut = raw.rfind(b"\n") + 1
        if cut != len(raw):
            with open(log, "r+b") as f:
                f.truncate(cut)
        recs, _ = read_lines(log)
        if any(r.get("kind") == "end" for r in recs):
            raise ValueError(f"run {self.id} is closed; it cannot be resumed")
        self.synthetic, self.compress, self.t_units = bool(self.meta["synthetic"]), False, self.meta.get("t_units", "1")
        self.seq = max((r["seq"] for r in recs), default=-1) + 1
        last_wall = max((r.get("wall", 0) for r in recs), default=0)
        self.t0 = time.time() - last_wall
        self._log = open(log, "ab")
        self.event("resume", {"from_t": resume_from_t, "host": socket.gethostname(), "pid": os.getpid(), "note": note},
                   t=resume_from_t)
        self._meshes = {r.name: r.meta for r in Run(self.dir).records("mesh") if "faces" in r.meta["parts"]}
        return self

    # -- the one primitive
    def append(self, kind: str, name: str, parts: dict | None = None, *, t=None, step=None, units=None,
               attrs=None, synthetic=None, compress=None, **fields) -> dict:
        """parts: {part: (array, enc[, ncomp_axes])}. Returns the record written."""
        if kind not in KINDS:
            raise ValueError(f"kind {kind!r} not in {KINDS}")
        np = _np() if parts else None
        gz = self.compress if compress is None else compress
        rec = {"seq": self.seq, "kind": kind, "name": name, "t": t, "t_units": self.t_units, "step": step,
               "wall": round(time.time() - self.t0, 6), "synthetic": self.synthetic if synthetic is None else bool(synthetic),
               "units": units, "attrs": attrs or {}, **fields, "parts": {}}
        for part, spec in (parts or {}).items():
            arr, enc, k = (tuple(spec) + (0,))[:3]
            stored, quant = encode(arr, enc, k)
            buf = io.BytesIO()
            np.lib.format.write_array(buf, stored, allow_pickle=False)
            data = buf.getvalue()
            if gz:
                data = gzip.compress(data, compresslevel=1, mtime=0)
            fname = f"{self.seq:08d}-{_slug(name)}.{_slug(part)}.npy" + (".gz" if gz else "")
            _atomic_write(self.dir / "chunks" / fname, data)
            rec["parts"][part] = {"file": f"chunks/{fname}", "bytes": len(data), "sha256": _sha(data),
                                  "dtype": stored.dtype.str, "shape": list(stored.shape), "enc": enc, "gz": gz,
                                  **({"quant": quant} if quant else {})}
        if rec["parts"]:
            _fsync_dir(self.dir / "chunks")
        self._log.write((dumps(rec) + "\n").encode())
        self._log.flush()
        os.fsync(self._log.fileno())
        self.seq += 1
        return rec

    # -- record types
    def field(self, name, data, *, t, step, grid, units, enc="f32", comp_shape=None, components=None, **kw):
        """A dense field: data.shape == comp_shape + grid["shape"]. comp_shape [3, 3] for the AMT tensor
        (U[a, b] = row a, column b; NOT assumed symmetric), [3] for vectors, [] for scalars."""
        a = data
        gs = list(grid["shape"])
        cs = list(comp_shape) if comp_shape is not None else list(a.shape[: a.ndim - len(gs)])
        if list(a.shape) != cs + gs:
            raise ValueError(f"field {name}: shape {list(a.shape)} != comp_shape {cs} + grid {gs}")
        return self.append("field", name, {"data": (a, enc, len(cs))}, t=t, step=step, units=units, grid=grid,
                           comp_shape=cs, components=components, **kw)

    def slice(self, name, data, *, t, step, axis: str, index: int, position: float, grid, units, enc="f32",
              comp_shape=None, components=None, **kw):
        """A 2D slice: data.shape == comp_shape + grid["shape"] (2 axes, the plane's own grid, grid["axes"] names
        them), cut at array index `index` (coordinate `position`) along `axis` of the parent grid."""
        gs = list(grid["shape"])
        if len(gs) != 2:
            raise ValueError("slice grid must be 2D")
        cs = list(comp_shape) if comp_shape is not None else list(data.shape[: data.ndim - 2])
        if list(data.shape) != cs + gs:
            raise ValueError(f"slice {name}: shape {list(data.shape)} != {cs} + {gs}")
        return self.append("slice", name, {"data": (data, enc, len(cs))}, t=t, step=step, units=units, grid=grid,
                           axis=axis, index=int(index), position=float(position), comp_shape=cs,
                           components=components, **kw)

    def polylines(self, name, verts, offsets, *, t, step, units, attrs_v=None, attr_names=(), line_ids=None,
                  closed=None, enc="f32", **kw):
        """Polylines (e.g. vortex cores): verts (V, 3); line l is verts[offsets[l]:offsets[l+1]]; attrs_v (V, k)
        per-vertex attributes named attr_names; line_ids (L,) stable ids; closed (L,) 0/1 for loops."""
        np = _np()
        verts = np.asarray(verts)
        offsets = np.asarray(offsets, np.int32)
        if verts.ndim != 2 or verts.shape[1] != 3 or offsets.ndim != 1 or offsets[0] != 0 or offsets[-1] != len(verts) \
                or (np.diff(offsets) < 0).any():
            raise ValueError("polylines: verts (V,3) and offsets (L+1,) from 0 to V, nondecreasing")
        parts = {"verts": (verts, enc), "offsets": (offsets, "raw")}
        if attrs_v is not None:
            parts["attrs"] = (np.asarray(attrs_v).reshape(len(verts), -1), enc)
        if line_ids is not None:
            parts["line_ids"] = (np.asarray(line_ids, np.int32), "raw")
        if closed is not None:
            parts["closed"] = (np.asarray(closed, np.uint8), "raw")
        return self.append("polylines", name, parts, t=t, step=step, units=units, attr_names=list(attr_names),
                           n_lines=int(len(offsets) - 1), n_verts=int(len(verts)), **kw)

    def mesh(self, name, verts, faces=None, *, t, step, units, attrs_v=None, attr_names=(), enc="raw", **kw):
        """Supply indexed triangles at each new epoch; omit to reuse the last topology of this name."""
        np = _np()
        v = np.asarray(verts)
        if v.ndim != 2 or v.shape[1] != 3 or v.dtype.kind not in "fiu" or not np.isfinite(v).all():
            raise ValueError("mesh: expected finite verts (V,3)")
        parts = {"verts": (v, enc)}
        if faces is not None:
            f = np.asarray(faces)
            if (f.ndim != 2 or f.shape[1] != 3 or f.dtype.kind not in "iu"
                    or (f < 0).any() or (f >= len(v)).any() or (f > 2**31-1).any()
                    or (f == np.roll(f, 1, axis=1)).any()):
                raise ValueError("mesh: expected triangles of distinct in-range int32 vertex indices")
            parts["faces"] = (f.astype(np.int32), "raw")
            epoch = self.seq
        else:
            base = self._meshes.get(name)
            if base is None or base["n_verts"] != len(v):
                raise ValueError("mesh: supply faces to start a new epoch")
            epoch = base["seq"]
        names = list(attr_names)
        if attrs_v is not None:
            a = np.asarray(attrs_v)
            if (a.shape != (len(v), len(names)) or not names or len(set(names)) != len(names)
                    or a.dtype.kind not in "fiu" or not np.isfinite(a).all()):
                raise ValueError("mesh: expected finite attrs (V,k) with k distinct names")
            parts["attrs"] = (a, enc)
        elif names:
            raise ValueError("mesh: missing vertex attributes")
        rec = self.append("mesh", name, parts, t=t, step=step, units=units,
                          epoch=epoch, n_verts=len(v), attr_names=names, **kw)
        if faces is not None:
            self._meshes[name] = rec
        return rec

    def particles(self, name, ids, pos, *, t, step, units, attrs=None, attr_names=(), enc="f32", **kw):
        """Tracers: ids (N,) integers stable over the run (join paths by id), pos (N, 3), attrs (N, k)."""
        np = _np()
        ids = np.asarray(ids)
        ids = ids.astype(np.int32) if ids.size == 0 or (abs(int(ids.max())) < 2**31 and int(ids.min()) > -2**31) else ids.astype(np.int64)
        pos = np.asarray(pos)
        if pos.shape != (len(ids), 3):
            raise ValueError("particles: pos must be (N, 3)")
        parts = {"ids": (ids, "raw"), "pos": (pos, enc)}
        if attrs is not None:
            parts["attrs"] = (np.asarray(attrs).reshape(len(ids), -1), enc)
        return self.append("particles", name, parts, t=t, step=step, units=units, attr_names=list(attr_names),
                           n=int(len(ids)), **kw)

    def scalars(self, values: dict, *, t, step, units: dict | None = None, name="diag", **kw):
        """One row of a scalar time series (inline; no chunk files)."""
        return self.append("scalars", name, None, t=t, step=step, units=units or {},
                           values={k: float(v) for k, v in values.items()}, **kw)

    def hist(self, name, counts, edges, *, t, step, units, **kw):
        np = _np()
        counts, edges = np.asarray(counts), np.asarray(edges, np.float64)
        if edges.shape[-1] != counts.shape[-1] + 1:
            raise ValueError("hist: len(edges) == len(counts) + 1")
        return self.append("hist", name, {"counts": (counts, "raw"), "edges": (edges, "raw")}, t=t, step=step,
                           units=units, **kw)

    def event(self, name, data: dict | None = None, *, t=None, step=None, **kw):
        """A small JSON event: name e.g. "reconnection", "abort", "deviation"; data free-form."""
        return self.append("event", name, None, t=t, step=step, data=data or {}, **kw)

    def close(self, status="ok", **data):
        if self._log.closed:
            return
        self.append("end", "end", None, data={"status": status, "records": self.seq, **data})
        self._log.close()
        reindex(self.root)

    def __del__(self):                    # dropped without close(): like a crash, no end record
        log = getattr(self, "_log", None)
        if log is not None and not log.closed:
            log.close()

    def __enter__(self):
        return self

    def __exit__(self, et, ev, tb):
        self.close("ok" if et is None else f"error: {et.__name__}: {ev}")


# ------------------------------------------------------------------------------------------------- reader

def read_lines(path: Path):
    """(records, problems). A torn final line (a crash mid-append) is dropped silently; a bad line elsewhere is a
    problem."""
    recs, probs = [], []
    try:
        raw = path.read_bytes()
    except FileNotFoundError:
        return [], [f"{path}: missing"]
    lines = raw.split(b"\n")
    for i, ln in enumerate(lines):
        if not ln.strip():
            continue
        try:
            recs.append(json.loads(ln))
        except json.JSONDecodeError:
            if i == len(lines) - 1:      # no newline after it: the line in flight
                continue
            probs.append(f"{path.name}:{i + 1}: unreadable line")
    return recs, probs


class Record:
    def __init__(self, run: "Run", meta: dict):
        self.run, self.meta = run, meta
        self.kind, self.name, self.seq = meta["kind"], meta["name"], meta["seq"]
        self.t, self.step = num(meta["t"]) if meta.get("t") is not None else None, meta.get("step")

    def __repr__(self):
        return f"<{self.kind} {self.name} seq={self.seq} t={self.t} step={self.step} parts={list(self.meta.get('parts', {}))}>"

    def stored(self, part="data", mmap=True):
        """The stored array, lazily: memory-mapped when uncompressed."""
        np = _np()
        p = self.meta["parts"][part]
        f = self.run.dir / p["file"]
        if p.get("gz"):
            return np.load(io.BytesIO(gzip.decompress(f.read_bytes())), allow_pickle=False)
        return np.load(f, mmap_mode="r" if mmap else None, allow_pickle=False)

    def array(self, part="data", stride=1, decode_=True):
        """The decoded array (float32 for f32/f16/q16; raw dtype otherwise). stride > 1 downsamples the grid axes of
        fields and slices (every stride-th point, starting at 0); other kinds ignore it."""
        a = self.stored(part)
        if stride > 1 and self.kind in ("field", "slice") and part == "data":
            k = len(self.meta.get("comp_shape", []))
            a = a[(slice(None),) * k + (slice(None, None, stride),) * (a.ndim - k)]
        q = self.meta["parts"][part].get("quant")
        return decode(a, q) if decode_ else a

    def arrays(self):
        return {p: self.array(p) for p in self.meta.get("parts", {})}

    def mesh(self):
        """Read this mesh sample with its shared triangle indices."""
        base = next((r for r in self.run.records("mesh", self.name) if r.seq == self.meta["epoch"]), None)
        if not base or base.seq > self.seq or base.meta["n_verts"] != self.meta["n_verts"]:
            raise ValueError("mesh: missing or incompatible topology")
        arrays = self.arrays()
        if base.seq != self.seq:
            arrays["faces"] = base.array("faces")
        return arrays

    def grid(self, stride=1):
        g = dict(self.meta.get("grid") or {})
        if g and stride > 1:
            g["shape"] = [-(-n // stride) for n in g["shape"]]
            g["spacing"] = [h * stride for h in g["spacing"]]
        return g

    def lines(self):
        """polylines -> list of (verts (n,3), attrs (n,k) or None)."""
        v, o = self.array("verts"), self.array("offsets")
        at = self.array("attrs") if "attrs" in self.meta["parts"] else None
        return [(v[o[i]:o[i + 1]], None if at is None else at[o[i]:o[i + 1]]) for i in range(len(o) - 1)]


class Run:
    def __init__(self, path):
        self.dir = Path(path)
        self.meta = json.loads((self.dir / "run.json").read_text())
        self.id = self.meta["run"]
        self._recs, self.problems = [], []
        self.refresh()

    def refresh(self):
        """Re-read records.jsonl (a run being written grows)."""
        raw, self.problems = read_lines(self.dir / "records.jsonl")
        # a `resume` event at time T supersedes the records written before it with t > T (the crashed tail)
        drop = set()
        for i, m in enumerate(raw):
            if m.get("kind") == "event" and m.get("name") == "resume" and m.get("t") is not None:
                T = num(m["t"])
                drop |= {j for j in range(i) if raw[j].get("t") is not None and raw[j]["kind"] not in ("event",)
                         and num(raw[j]["t"]) > T}
        self.superseded = sorted(raw[j]["seq"] for j in drop)
        self._recs = [Record(self, m) for j, m in enumerate(raw) if j not in drop]
        return self

    def __repr__(self):
        return f"<Run {self.id} {len(self._recs)} records{' SYNTHETIC' if self.meta.get('synthetic') else ''}>"

    @property
    def end(self):
        return next((r.meta for r in reversed(self._recs) if r.kind == "end"), None)

    def records(self, kind=None, name=None, t0=None, t1=None, step0=None, step1=None):
        """Records in write order, filtered; t0 <= t <= t1 and step0 <= step <= step1 when given."""
        out = []
        for r in self._recs:
            if kind and r.kind != kind or name and r.name != name:
                continue
            if (t0 is not None or t1 is not None) and r.t is None:
                continue
            if t0 is not None and r.t < t0 or t1 is not None and r.t > t1:
                continue
            if step0 is not None and (r.step is None or r.step < step0) or step1 is not None and (r.step is None or r.step > step1):
                continue
            out.append(r)
        return out

    def names(self):
        c = {}
        for r in self._recs:
            c[(r.kind, r.name)] = c.get((r.kind, r.name), 0) + 1
        return c

    def scalars(self, names=None, name="diag", t0=None, t1=None):
        """{"t", "step", <quantity>...} as arrays (NaN where a row lacks a quantity); also units."""
        np = _np()
        rows = self.records("scalars", name, t0, t1)
        keys = names or sorted({k for r in rows for k in r.meta["values"]})
        out = {"t": np.array([r.t if r.t is not None else np.nan for r in rows], np.float64),
               "step": np.array([r.step if r.step is not None else -1 for r in rows], np.int64)}
        for k in keys:
            out[k] = np.array([num(r.meta["values"].get(k, "nan")) for r in rows], np.float64)
        return out

    def events(self):
        return [r.meta for r in self._recs if r.kind == "event"]

    def verify(self, deep=True):
        """Problems (empty = good): unreadable lines, missing/short/altered chunks (sha256), orphan chunk files."""
        probs = list(self.problems)
        seen = set()
        for m in read_lines(self.dir / "records.jsonl")[0]:
            if m["seq"] in set(getattr(self, "superseded", [])):
                seen |= {Path(p["file"]).name for p in m.get("parts", {}).values()}
        for r in self._recs:
            for part, p in r.meta.get("parts", {}).items():
                f = self.dir / p["file"]
                seen.add(f.name)
                if not f.is_file():
                    probs.append(f"seq {r.seq} {r.name}.{part}: missing {p['file']}")
                    continue
                if f.stat().st_size != p["bytes"]:
                    probs.append(f"seq {r.seq} {r.name}.{part}: {p['file']} is {f.stat().st_size} bytes, not {p['bytes']}")
                    continue
                if deep and _sha(f.read_bytes()) != p["sha256"]:
                    probs.append(f"seq {r.seq} {r.name}.{part}: {p['file']} sha256 mismatch")
        chunks = self.dir / "chunks"
        for f in sorted(chunks.iterdir()) if chunks.is_dir() else []:
            if f.name not in seen and not f.name.startswith("."):
                probs.append(f"orphan chunk {f.name} (no record line: written during a crash?)")
        return probs


def open_run(path) -> Run:
    return Run(path)


class Stream:
    """A ROOT holding runs."""

    def __init__(self, root):
        self.root = Path(root)

    def runs(self, series=None, synthetic=None):
        out = []
        for d in sorted(self.root.iterdir()) if self.root.is_dir() else []:
            if (d / "run.json").is_file():
                r = Run(d)
                if series is not None and r.meta.get("series") != series:
                    continue
                if synthetic is not None and bool(r.meta.get("synthetic")) != synthetic:
                    continue
                out.append(r)
        return out

    def run(self, rid: str) -> Run:
        hits = [d for d in self.root.iterdir() if (d / "run.json").is_file() and d.name.startswith(rid)]
        if len(hits) != 1:
            raise KeyError(f"{rid}: {len(hits)} runs match")
        return Run(hits[0])


def reindex(root) -> dict:
    """Rewrite ROOT/runs.json (the run list an HTTP reader starts from)."""
    root = Path(root)
    runs = []
    for d in sorted(root.iterdir()):
        try:
            m = json.loads((d / "run.json").read_text())
        except (OSError, json.JSONDecodeError):
            continue
        runs.append({k: m.get(k) for k in ("run", "label", "series", "synthetic", "created", "host", "solver",
                                           "params_sha256")})
    idx = {"schema": SCHEMA, "updated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "runs": runs}
    _atomic_write(root / "runs.json", (json.dumps(idx, indent=1) + "\n").encode())
    return idx


# ------------------------------------------------------------------------------------------------- catalogue

def catalog_rows(root, host=None):
    """One row per chunk under ROOT, for an index spanning hosts: {host, path (absolute), run, file, bytes, sha256,
    seq, kind, name, t, step, synthetic}. Rows from every host concatenate into one catalogue (JSONL)."""
    host = host or socket.gethostname()
    for run in Stream(root).runs():
        for r in run._recs:
            for part, p in r.meta.get("parts", {}).items():
                yield {"host": host, "path": str((run.dir / p["file"]).resolve()), "run": run.id, "file": p["file"],
                       "part": part, "bytes": p["bytes"], "sha256": p["sha256"], "seq": r.seq, "kind": r.kind,
                       "name": r.name, "t": r.meta.get("t"), "step": r.step, "synthetic": r.meta.get("synthetic")}
        yield {"host": host, "path": str((run.dir / "run.json").resolve()), "run": run.id, "file": "run.json",
               "kind": "run", "synthetic": run.meta.get("synthetic"), "series": run.meta.get("series")}


def load_catalog(*paths):
    rows = []
    for p in paths:
        rows += read_lines(Path(p))[0]
    return rows


# ------------------------------------------------------------------------------------------------- frames

def colormap(x, vmin, vmax, diverging):
    """float array -> uint8 RGB (numpy only): a blue-white-red ramp when diverging, else a dark-to-yellow ramp."""
    np = _np()
    u = np.clip((np.asarray(x, np.float64) - vmin) / ((vmax - vmin) or 1.0), 0, 1)
    if diverging:
        r = np.clip(2 * u, 0, 1)
        b = np.clip(2 - 2 * u, 0, 1)
        g = 1 - np.abs(2 * u - 1)
        rgb = np.stack([r, g, b], -1)
    else:
        rgb = np.stack([np.clip(1.5 * u, 0, 1), np.clip(1.5 * u - 0.5, 0, 1) ** 1.2, np.clip(3 * u - 2, 0, 1) * 0.6 + 0.4 * u], -1)
    return (rgb * 255 + 0.5).astype(np.uint8)


def write_frames(run: Run, name: str, out, comp=None, scale=4, vmin=None, vmax=None):
    """Every slice record `name` -> out/frame_00000.ppm ... (one colour range for the whole run). Returns n."""
    np = _np()
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    recs = run.records("slice", name)
    def pick(r):
        a = r.array().astype(np.float64)
        k = len(r.meta.get("comp_shape", []))
        if k:
            a = a.reshape(-1, *a.shape[k:])
            a = np.sqrt((a ** 2).sum(0)) if comp is None else a[int(comp)]
        return a
    if vmin is None or vmax is None:
        lo = min(float(pick(r).min()) for r in recs)
        hi = max(float(pick(r).max()) for r in recs)
        div = lo < 0 < hi
        m = max(abs(lo), abs(hi))
        vmin, vmax = (-m, m) if div else (lo, hi)
    div = vmin < 0 < vmax
    for i, r in enumerate(recs):
        img = colormap(pick(r).T[::-1], vmin, vmax, div)          # axis 0 across, axis 1 up
        img = img.repeat(scale, 0).repeat(scale, 1)
        h, w = img.shape[:2]
        (out / f"frame_{i:05d}.ppm").write_bytes(f"P6 {w} {h} 255\n".encode() + img.tobytes())
    return len(recs)


# ------------------------------------------------------------------------------------------------- CLI

def _run_arg(s) -> Run:
    p = Path(s)
    if (p / "run.json").is_file():
        return Run(p)
    root, _, rid = s.rpartition("/")
    return Stream(root or ".").run(rid)


def _tspan(run):
    ts = [r.t for r in run._recs if r.t is not None]
    return (min(ts), max(ts)) if ts else (None, None)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="amtstream", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("ls", help="runs under ROOT")
    s.add_argument("root")
    s = sub.add_parser("info", help="one run: provenance, record names, time span")
    s.add_argument("run")
    s = sub.add_parser("verify", help="sizes and sha256 of every chunk; torn lines; orphans (exit 1 on a problem)")
    s.add_argument("paths", nargs="+", help="run folders or ROOTs")
    s.add_argument("--fast", action="store_true", help="sizes only, no hashing")
    s = sub.add_parser("cat", help="scalar time series as TSV")
    s.add_argument("run")
    s.add_argument("names", nargs="*")
    s.add_argument("--series-name", default="diag")
    s = sub.add_parser("events", help="events as JSONL")
    s.add_argument("run")
    s = sub.add_parser("catalog", help="JSONL rows (host, absolute path, size, sha256) for every chunk under ROOTs")
    s.add_argument("roots", nargs="+")
    s.add_argument("--host")
    s = sub.add_parser("locate", help="where a run's chunks are, from catalogues of several hosts")
    s.add_argument("catalogs", nargs="+")
    s.add_argument("--run", required=True)
    s = sub.add_parser("reindex", help="rewrite ROOT/runs.json")
    s.add_argument("root")
    s = sub.add_parser("frames", help="slice records -> PPM frames (then ffmpeg; see README)")
    s.add_argument("run")
    s.add_argument("--name", required=True)
    s.add_argument("--out", required=True)
    s.add_argument("--comp", type=int, help="component index (flattened); default: magnitude over components")
    s.add_argument("--scale", type=int, default=4)
    s.add_argument("--vmin", type=float)
    s.add_argument("--vmax", type=float)
    a = ap.parse_args(argv)

    if a.cmd == "ls":
        for r in Stream(a.root).runs():
            t0, t1 = _tspan(r)
            end = r.end
            print(f"{r.id}\t{'SYNTHETIC' if r.meta.get('synthetic') else 'REAL'}\t{len(r._recs)} records\t"
                  f"t {t0}..{t1} {r.meta.get('t_units')}\t{r.meta.get('host')}\t"
                  f"{('closed ' + end['data']['status']) if end else 'open (or crashed)'}")
        return 0
    if a.cmd == "info":
        r = _run_arg(a.run)
        m = r.meta
        prov = m.get("provenance", {})
        print(f"run       {r.id}  ({'SYNTHETIC' if m.get('synthetic') else 'REAL'})  series={m.get('series')}")
        print(f"label     {m.get('label')}   solver {m.get('solver')}   device {m.get('device')}   seed {m.get('seed')}")
        print(f"host      {m.get('host')}:{m.get('path')}   created {m.get('created')}")
        print(f"git       {prov.get('git_commit')}{' (dirty)' if prov.get('git_dirty') else ''}   upstream "
              f"{prov.get('upstream', {}).get('path')} @ {prov.get('upstream', {}).get('revision')}")
        print(f"params    sha256 {m.get('params_sha256')}  {dumps(m.get('params'))[:200]}")
        t0, t1 = _tspan(r)
        print(f"time      {t0} .. {t1} {m.get('t_units')}   end: {r.end['data'] if r.end else 'none (open or crashed)'}")
        for (k, n), c in sorted(r.names().items()):
            ex = r.records(k, n)[-1].meta
            det = ""
            if ex.get("parts"):
                det = "  " + ", ".join(f"{p}:{v['enc']}{v['shape']}{'.gz' if v.get('gz') else ''}" for p, v in ex["parts"].items())
            if k == "scalars":
                det = "  " + " ".join(sorted(ex["values"]))
            print(f"  {k:10s} {n:20s} x{c:<6d}{det}")
        for p in r.problems:
            print(f"PROBLEM   {p}")
        return 0
    if a.cmd == "verify":
        bad = 0
        for p in a.paths:
            p = Path(p)
            runs = [Run(p)] if (p / "run.json").is_file() else Stream(p).runs()
            for r in runs:
                probs = r.verify(deep=not a.fast)
                n = sum(len(x.meta.get("parts", {})) for x in r._recs)
                print(f"{'OK  ' if not probs else 'FAIL'} {r.id}: {len(r._recs)} records, {n} chunks")
                for q in probs:
                    print(f"     {q}")
                bad += bool(probs)
        return 1 if bad else 0
    if a.cmd == "cat":
        r = _run_arg(a.run)
        rows = r.records("scalars", a.series_name)
        keys = a.names or sorted({k for x in rows for k in x.meta["values"]})
        print("\t".join(["t", "step", *keys]))
        for x in rows:
            print("\t".join([str(x.meta.get("t")), str(x.step), *[str(num(x.meta["values"].get(k, "nan"))) for k in keys]]))
        return 0
    if a.cmd == "events":
        for e in _run_arg(a.run).events():
            print(dumps(e))
        return 0
    if a.cmd == "catalog":
        for root in a.roots:
            for row in catalog_rows(root, a.host):
                print(dumps(row))
        return 0
    if a.cmd == "locate":
        rows = [x for x in load_catalog(*a.catalogs) if x["run"].startswith(a.run)]
        hosts = {}
        for x in rows:
            hosts.setdefault(x["host"], set()).add(str(Path(x["path"]).parent if x["file"] == "run.json" else ""))
        for h, dirs in sorted(hosts.items()):
            d = sorted(x for x in dirs if x)
            n = sum(1 for x in rows if x["host"] == h and x["file"] != "run.json")
            print(f"{h}:{d[0] if d else '?'}\t{n} chunks\trsync -a {h}:{d[0] if d else '?'}/ ./{Path(d[0]).name if d else 'run'}/")
        return 0 if rows else 1
    if a.cmd == "reindex":
        print(f"{len(reindex(a.root)['runs'])} runs")
        return 0
    if a.cmd == "frames":
        n = write_frames(_run_arg(a.run), a.name, a.out, a.comp, a.scale, a.vmin, a.vmax)
        print(f"{n} frames in {a.out}")
        return 0 if n else 1
    return 2


if __name__ == "__main__":
    sys.exit(main())
