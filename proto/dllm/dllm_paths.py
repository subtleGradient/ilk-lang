"""Where the dllm files are: the one search order every dllm Python entry point uses (the oracle ref/spec.py, the
independent check, the golden tools, later the dllm.ilk hooks). It mirrors proto/mayaz_paths.py but never resolves
anything of Mayaz's: dllm's reference, golden data and packed weights live under proto/dllm/, Mayaz's under proto/.
No numpy: ilk may import it for evidence identity.

Packed weights (weights.f32 + weights.toml, written by `ref/spec.py --export`; about 2.4 GB, never committed):
  1. the caller's explicit path          weights_file(explicit)
  2. $DLLM_WEIGHTS                        the file itself
  3. $DLLM_DATA/weights.f32               a data folder
  4. proto/dllm/golden/weights.f32        the checkout's copy (gitignored)
  5. <model dir>/weights.f32              beside the source model (below); one copy shared by every checkout
A path named in 1-3 must exist: it is an error, not a fall-through, when it doesn't.
weights.toml (the index) always sits beside weights.f32.

Model directory (config.json, model.safetensors, tokenizer.json, chat_template.jinja):
  1. the caller's explicit path
  2. $DLLM_MODEL_DIR
  3. /var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1

Evidence names the weights by their content (weights_id: sha256 of the bytes), never by their path.

    python3 proto/dllm/dllm_paths.py        print the effective paths and where each came from
"""
from __future__ import annotations

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # proto/dllm
GOLDEN = HERE / "golden"
REF = HERE / "ref"
SHARED_MODEL_DIR = Path("/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1")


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
    """-> (model directory, where it came from). An explicit or $DLLM_MODEL_DIR directory must exist."""
    for val, how in ((explicit, "explicit model dir"), (os.environ.get("DLLM_MODEL_DIR"), "DLLM_MODEL_DIR")):
        if val:
            p = Path(val).expanduser()
            if not p.is_dir():
                raise WeightsNotFound(f"{how} {p} is not a directory; point it at the folder holding "
                                      f"model.safetensors and tokenizer.json, or unset it")
            return p.resolve(), how
    return SHARED_MODEL_DIR, "default"


def model_dir(explicit=None) -> Path:
    return model_dir_source(explicit)[0]


def model_file(name: str, explicit_dir=None) -> Path:
    p = model_dir(explicit_dir) / name
    if not p.is_file():
        raise WeightsNotFound(f"no {name} in {p.parent}; set DLLM_MODEL_DIR to the Qwen3-0.6B-diffusion-mdlm folder")
    return p


def weights_source(explicit=None) -> tuple:
    """-> (the packed weights file, where it came from), by the search order above."""
    if explicit:
        return _named(explicit, "the weights path", "pass the packed weights.f32 file"), "explicit"
    if os.environ.get("DLLM_WEIGHTS"):
        return _named(os.environ["DLLM_WEIGHTS"], "DLLM_WEIGHTS",
                      "point it at the packed weights.f32 file, or unset it"), "DLLM_WEIGHTS"
    if os.environ.get("DLLM_DATA"):
        return _named(Path(os.environ["DLLM_DATA"]) / "weights.f32", "DLLM_DATA's",
                      "set DLLM_WEIGHTS to the file, or DLLM_DATA to the folder holding it"), "DLLM_DATA"
    cands = [(GOLDEN / "weights.f32", "golden")]
    try:
        cands.append((model_dir() / "weights.f32", "model dir"))
    except WeightsNotFound:
        pass
    for p, how in cands:
        if p.is_file():
            return p.resolve(), how
    raise WeightsNotFound("no packed weights found (looked in " + ", ".join(str(p) for p, _ in cands) +
                          "); set DLLM_WEIGHTS, or write them with `python -I proto/dllm/ref/spec.py --export [OUT]`")


def weights_file(explicit=None) -> Path:
    return weights_source(explicit)[0]


def weights_index(explicit=None) -> Path:
    return weights_file(explicit).with_suffix(".toml")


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


# ---------------------------------------------------------------- BD3LM (Qwen3-0.6B block diffusion)
# Same shapes and tokenizer as the MDLM checkpoint, different weights. Its own search order, so an MDLM copy in
# proto/dllm/golden/weights.f32 can never shadow it:
#   model dir: explicit, $DLLM_BD3LM_MODEL_DIR, BD3LM_MODEL_DIR
#   weights:   explicit, $DLLM_BD3LM_WEIGHTS, <bd3lm model dir>/weights.f32
BD3LM_MODEL_DIR = Path("/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-bd3lm-v0.1")
BD3LM_GOLDEN = GOLDEN / "bd3lm"


def bd3lm_model_dir(explicit=None) -> Path:
    for val, how in ((explicit, "explicit model dir"), (os.environ.get("DLLM_BD3LM_MODEL_DIR"), "DLLM_BD3LM_MODEL_DIR")):
        if val:
            p = Path(val).expanduser()
            if not p.is_dir():
                raise WeightsNotFound(f"{how} {p} is not a directory; point it at the BD3LM model folder, or unset it")
            return p.resolve()
    return BD3LM_MODEL_DIR


def bd3lm_weights_source(explicit=None) -> tuple:
    if explicit:
        return _named(explicit, "the weights path", "pass the packed BD3LM weights.f32 file"), "explicit"
    if os.environ.get("DLLM_BD3LM_WEIGHTS"):
        return _named(os.environ["DLLM_BD3LM_WEIGHTS"], "DLLM_BD3LM_WEIGHTS",
                      "point it at the packed BD3LM weights.f32 file, or unset it"), "DLLM_BD3LM_WEIGHTS"
    p = bd3lm_model_dir() / "weights.f32"
    if p.is_file():
        return p.resolve(), "bd3lm model dir"
    raise WeightsNotFound(f"no packed BD3LM weights at {p}; set DLLM_BD3LM_WEIGHTS, or write them with "
                          f"`python -I proto/dllm/ref/spec.py --bd3lm --export [OUT]`")


def bd3lm_weights_file(explicit=None) -> Path:
    return bd3lm_weights_source(explicit)[0]


def describe(hash_weights: bool = True) -> str:
    out = []
    try:
        w, how = weights_source()
        sha = f"; sha256 {weights_id(w)[:16]}" if hash_weights else ""
        out.append(f"weights:   {w}   ({how}{sha})")
    except WeightsNotFound as e:
        out.append(f"weights:   ERROR: {e}")
    try:
        d, how = model_dir_source()
        out.append(f"model dir: {d}   ({how}{'' if d.is_dir() else '; MISSING'})")
    except WeightsNotFound as e:
        out.append(f"model dir: ERROR: {e}")
    out.append(f"golden:    {GOLDEN}")
    try:
        w, how = bd3lm_weights_source()
        sha = f"; sha256 {weights_id(w)[:16]}" if hash_weights else ""
        out.append(f"bd3lm:     {w}   ({how}{sha})")
    except WeightsNotFound as e:
        out.append(f"bd3lm:     not exported ({e})")
    return "\n".join(out)


if __name__ == "__main__":
    s = describe("--no-hash" not in sys.argv)
    print(s)
    sys.exit(0 if "ERROR" not in s else 2)
