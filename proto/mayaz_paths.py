"""Where the MayaZ-17M files are: the one search order every Python entry point uses (the Python loader
mayaz_ctypes, ilk's checks, bud, the reference and export tools, counsel). No numpy: ilk imports it for evidence
identity. The runner (mayaz.ilk/bin/mayaz) and the bench program (mayaz.ilk/demo/bench.c) follow the same order in
sh and C; the runner exports the effective MAYAZ_WEIGHTS to everything it starts.

Packed weights (weights.f32, the one file the native engines read):
  1. the caller's explicit path          Model(weights=...), weights_file(explicit)
  2. $MAYAZ_WEIGHTS                       the file itself
  3. $MAYAZ_DATA/weights.f32              the data folder (it also holds items.bin)
  4. proto/golden/weights.f32             the checkout's copy (ref/spec.py --export writes it)
  5. <model dir>/weights.f32              beside the source model (below)
A path named in 1-3 must exist: it is an error, not a fall-through, when it doesn't.

Model directory (mayaz_fp32.onnx, tokenizer.json, temperatures.json; read by the reference and export tools):
  1. the caller's explicit path
  2. $MAYAZ_MODEL_DIR
  3. /var/lib/shared-models/decision/MayaZ-17M
tokenizer.json and temperatures.json fall back to the byte-identical copies vendored in refs/mayaz-src.

Evidence names the weights by their content (weights_id: sha256 of the bytes), never by their path: moving
identical bytes keeps the identity; changing them stales whatever was checked with the old ones.

    python3 proto/mayaz_paths.py        print the effective paths and where each came from
"""
from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
GOLDEN = HERE / "golden"
SHARED_MODEL_DIR = Path("/var/lib/shared-models/decision/MayaZ-17M")
VENDORED = {"tokenizer.json": HERE / "refs" / "mayaz-src" / "src" / "mayaz" / "assets" / "tokenizer.json",
            "temperatures.json": HERE / "refs" / "mayaz-src" / "server" / "artifacts" / "temperatures-mayaz-17m.json"}


class WeightsNotFound(FileNotFoundError):
    pass


def _named(path, how: str, fix: str) -> Path:
    p = Path(path).expanduser()
    if p.is_dir():
        raise WeightsNotFound(f"{how} {p} is a directory, not the packed weights file; {fix}")
    if not p.is_file():
        raise WeightsNotFound(f"{how} {p} does not exist; {fix}")
    return p.resolve()


def model_dir_source(explicit=None) -> tuple:
    """-> (model directory, where it came from). An explicit or $MAYAZ_MODEL_DIR directory must exist."""
    for val, how in ((explicit, "explicit model dir"), (os.environ.get("MAYAZ_MODEL_DIR"), "MAYAZ_MODEL_DIR")):
        if val:
            p = Path(val).expanduser()
            if not p.is_dir():
                raise WeightsNotFound(f"{how} {p} is not a directory; point it at the folder holding mayaz_fp32.onnx "
                                      f"and tokenizer.json (MayaZ-17M), or unset it")
            return p.resolve(), how
    return SHARED_MODEL_DIR, "default"


def model_dir(explicit=None) -> Path:
    return model_dir_source(explicit)[0]


def model_file(name: str, explicit_dir=None) -> Path:
    """A file of the model directory; tokenizer.json and temperatures.json fall back to the vendored copies."""
    p = model_dir(explicit_dir) / name
    if p.exists() or name not in VENDORED:
        return p
    return VENDORED[name]


def onnx_file(explicit_dir=None) -> Path:
    p = model_dir(explicit_dir) / "mayaz_fp32.onnx"
    if not p.is_file():
        raise WeightsNotFound(f"no mayaz_fp32.onnx in {p.parent}; set MAYAZ_MODEL_DIR to the MayaZ-17M folder")
    return p


def weights_source(explicit=None) -> tuple:
    """-> (the packed weights file, where it came from), by the search order above."""
    if explicit:
        return _named(explicit, "the weights path", "pass the packed weights.f32 file"), "explicit"
    if os.environ.get("MAYAZ_WEIGHTS"):
        return _named(os.environ["MAYAZ_WEIGHTS"], "MAYAZ_WEIGHTS",
                      "point it at the packed weights.f32 file, or unset it"), "MAYAZ_WEIGHTS"
    if os.environ.get("MAYAZ_DATA"):
        return _named(Path(os.environ["MAYAZ_DATA"]) / "weights.f32", "MAYAZ_DATA's",
                      "set MAYAZ_WEIGHTS to the file, or MAYAZ_DATA to the folder holding it"), "MAYAZ_DATA"
    cands = [(GOLDEN / "weights.f32", "golden")]
    try:
        cands.append((model_dir() / "weights.f32", "model dir"))
    except WeightsNotFound:
        pass
    for p, how in cands:
        if p.is_file():
            return p.resolve(), how
    raise WeightsNotFound("no packed weights found (looked in " + ", ".join(str(p) for p, _ in cands) +
                          "); set MAYAZ_WEIGHTS to weights.f32, or write it with `.venv-ref/bin/python -I ref/spec.py --export`")


def weights_file(explicit=None) -> Path:
    return weights_source(explicit)[0]


_IDS: dict = {}


def weights_id(path=None) -> str:
    """sha256 of the weights' bytes (cached per path, size and mtime): the identity evidence pins."""
    p = Path(path) if path else weights_file()
    st = p.stat()
    key = (str(p.resolve()), st.st_size, st.st_mtime_ns)
    if key not in _IDS:
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 22), b""):
                h.update(b)
        _IDS[key] = h.hexdigest()
    return _IDS[key]


def describe() -> str:
    out = []
    try:
        w, how = weights_source()
        out.append(f"weights:   {w}   ({how}; sha256 {weights_id(w)[:16]})")
    except WeightsNotFound as e:
        out.append(f"weights:   ERROR: {e}")
    try:
        d, how = model_dir_source()
        out.append(f"model dir: {d}   ({how}{'' if d.is_dir() else '; missing: vendored tokenizer/temperatures only'})")
    except WeightsNotFound as e:
        out.append(f"model dir: ERROR: {e}")
    return "\n".join(out)


if __name__ == "__main__":
    print(describe())
    sys.exit(0 if "ERROR" not in describe() else 2)
