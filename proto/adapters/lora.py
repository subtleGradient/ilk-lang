"""Load a MayaZ LoRA adapter (format mayaz-lora-v1) onto the base weight blob, in memory (numpy only).

An adapter directory holds adapter.json (format, base identity, rank, alpha, targets, temperature, task) and
lora.npz (<name>.lora_A [in, r] and <name>.lora_B [r, out] for every target). The merged matrix is
W + A @ B * alpha / r. The base blob is checked against the adapter's recorded sha256 before anything is merged,
and the result lives only in memory (a memfd on Linux): no fine-tuned checkpoint is written per task.

    blob, meta = merged_blob(Path("golden/weights.f32"), Path("adapter-dir"))   # bytes, adapter.json
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
from pathlib import Path

import numpy as np

FORMAT = "mayaz-lora-v1"


class AdapterMismatch(ValueError):
    """The adapter was trained on different base weights, or its files do not match its manifest."""


def layout(toml: Path) -> dict[str, tuple[int, list[int]]]:
    pat = r'^"([^"]+)" = \{ offset = (\d+), shape = \[([\d, ]+)\] \}'
    return {m.group(1): (int(m.group(2)), [int(s) for s in m.group(3).split(",")])
            for m in re.finditer(pat, toml.read_text(), re.M)}


def merged_blob(weights: Path, adapter: Path) -> tuple[bytes, dict]:
    meta = json.loads((adapter / "adapter.json").read_text())
    if meta.get("format") != FORMAT:
        raise AdapterMismatch(f"{adapter}: format {meta.get('format')!r}, expected {FORMAT}")
    raw = weights.read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != meta["base"]["weights.f32_sha256"]:
        raise AdapterMismatch(f"{adapter}: trained on base {meta['base']['weights.f32_sha256'][:12]}…, "
                              f"but {weights} is {got[:12]}…")
    npz = (adapter / "lora.npz").read_bytes()
    if hashlib.sha256(npz).hexdigest() != meta["lora_npz_sha256"]:
        raise AdapterMismatch(f"{adapter}: lora.npz does not match adapter.json")
    st = np.load(adapter / "lora.npz")
    flat = np.frombuffer(raw, dtype="<f4").copy()
    if flat.size != meta["base"]["floats"]:
        raise AdapterMismatch(f"{weights}: {flat.size} floats, adapter expects {meta['base']['floats']}")
    lay = layout(weights.with_suffix(".toml"))
    s = meta["alpha"] / meta["rank"]
    for name in meta["targets"]:
        off, shape = lay[name]
        A, B = st[f"{name}.lora_A"], st[f"{name}.lora_B"]
        if A.shape != (shape[0], meta["rank"]) or B.shape != (meta["rank"], shape[1]):
            raise AdapterMismatch(f"{name}: adapter shapes {A.shape} {B.shape} do not fit {shape}")
        n = shape[0] * shape[1]
        w = flat[off:off + n].reshape(shape)
        w += (A.astype(np.float32) @ B.astype(np.float32)) * np.float32(s)
    return flat.tobytes(), meta


class InMemoryFile:
    """A path the C loader can fopen() for bytes that are never written to disk where possible (memfd on Linux;
    elsewhere a temporary file that is deleted on close)."""

    def __init__(self, data: bytes):
        if hasattr(os, "memfd_create"):
            self.fd = os.memfd_create("mayaz-adapter")
            view = memoryview(data)
            while view:
                view = view[os.write(self.fd, view):]
            self.path, self.tmp = f"/proc/self/fd/{self.fd}", None
        else:
            f = tempfile.NamedTemporaryFile(suffix=".f32", delete=False)
            f.write(data)
            f.close()
            self.fd, self.path, self.tmp = None, f.name, f.name

    def close(self):
        if self.fd is not None:
            os.close(self.fd)
            self.fd = None
        if self.tmp:
            os.unlink(self.tmp)
            self.tmp = None
