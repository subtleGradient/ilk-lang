"""Where the dllm files are: the one search order every dllm Python entry point uses (the oracle ref/spec.py, the
independent check, the golden tools, later the dllm.ilk hooks). It mirrors proto/mayaz_paths.py but never resolves
anything of Mayaz's: dllm's reference, golden data and packed weights live under proto/dllm/, Mayaz's under proto/.
No numpy: ilk may import it for evidence identity.

Two weight sets, by key: "qwen3" (Qwen3-0.6B MDLM, the default) and "coder" (Qwen2.5-Coder-0.5B-Instruct MDLM).
The key is: the caller's explicit model, else $DLLM_MODEL, else the model_type in $DLLM_MODEL_DIR's config.json,
else "qwen3". An explicit model ignores a $DLLM_MODEL_DIR, $DLLM_WEIGHTS or $DLLM_DATA that holds the other set. Each key has its own default model dir and golden dir (golden_dir: proto/dllm/golden for qwen3,
proto/dllm/golden/coder for coder); every rule below applies to the selected key.

Packed weights (weights.f32 + weights.toml, written by `ref/spec.py --export`; about 2.4 GB, never committed):
  1. the caller's explicit path          weights_file(explicit)
  2. $DLLM_WEIGHTS                        the file itself
  3. $DLLM_DATA/weights.f32               a data folder
  4. <golden dir>/weights.f32             the checkout's copy (gitignored)
  5. <model dir>/weights.f32              beside the source model (below); one copy shared by every checkout
A path named in 1-3 must exist: it is an error, not a fall-through, when it doesn't.
weights.toml (the index) always sits beside weights.f32.

Model directory (config.json, model.safetensors, tokenizer.json, chat_template.jinja):
  1. the caller's explicit path
  2. $DLLM_MODEL_DIR
  3. /var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1 (qwen3) or
     /var/lib/shared-models/diffusion/dllm-hub/Qwen2.5-Coder-0.5B-Instruct-diffusion-mdlm-v0.1 (coder)

Evidence names the weights by their content (weights_id: sha256 of the bytes), never by their path.

    python3 proto/dllm/dllm_paths.py [--model coder] [--no-hash]   print the effective paths and where each came from
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent          # proto/dllm
GOLDEN = HERE / "golden"
REF = HERE / "ref"
SHARED_MODEL_DIR = Path("/var/lib/shared-models/diffusion/dllm-hub/Qwen3-0.6B-diffusion-mdlm-v0.1")
SHARED_MODEL_DIRS = {
    "qwen3": SHARED_MODEL_DIR,
    "coder": Path("/var/lib/shared-models/diffusion/dllm-hub/Qwen2.5-Coder-0.5B-Instruct-diffusion-mdlm-v0.1"),
}
MODEL_TYPES = {"a2d-qwen3": "qwen3", "a2d-qwen2": "coder"}


class WeightsNotFound(FileNotFoundError):
    pass


def _named(path, how: str, fix: str) -> Path:
    p = Path(path).expanduser()
    if p.is_dir():
        raise WeightsNotFound(f"{how} {p} is a directory, not the packed weights file; {fix}")
    if not p.is_file():
        raise WeightsNotFound(f"{how} {p} does not exist; {fix}")
    return p.resolve()


def model_key(model=None) -> str:
    """-> "qwen3" or "coder": explicit, $DLLM_MODEL, the model_type of $DLLM_MODEL_DIR's config.json, "qwen3"."""
    key = model or os.environ.get("DLLM_MODEL")
    if not key and os.environ.get("DLLM_MODEL_DIR"):
        key = _dir_key(os.environ["DLLM_MODEL_DIR"])
    key = key or "qwen3"
    if key not in SHARED_MODEL_DIRS:
        raise ValueError(f"unknown dllm model {key!r}; known: {', '.join(SHARED_MODEL_DIRS)}")
    return key


def _dir_key(d):
    cfg = Path(d).expanduser() / "config.json"
    return MODEL_TYPES.get(json.loads(cfg.read_text()).get("model_type")) if cfg.is_file() else None


def _weights_key(f):
    """the model a packed weights file holds, from weights.toml's [config] model (absent: the first, qwen3)"""
    t = Path(f).expanduser().with_suffix(".toml")
    if not t.is_file():
        return None
    for line in t.read_text().splitlines():
        if line.startswith("model = "):
            return line.split("=", 1)[1].strip().strip('"')
        if line.startswith("[tensors]"):
            break
    return "qwen3"


def golden_dir(model=None) -> Path:
    key = model_key(model)
    return GOLDEN if key == "qwen3" else GOLDEN / key


def model_dir_source(explicit=None, model=None) -> tuple:
    """-> (model directory, where it came from). An explicit or $DLLM_MODEL_DIR directory must exist."""
    env = os.environ.get("DLLM_MODEL_DIR")
    if env and model and _dir_key(env) not in (None, model_key(model)):
        env = None          # $DLLM_MODEL_DIR holds the other weight set: an explicit model asks for its own default
    for val, how in ((explicit, "explicit model dir"), (env, "DLLM_MODEL_DIR")):
        if val:
            p = Path(val).expanduser()
            if not p.is_dir():
                raise WeightsNotFound(f"{how} {p} is not a directory; point it at the folder holding "
                                      f"model.safetensors and tokenizer.json, or unset it")
            return p.resolve(), how
    return SHARED_MODEL_DIRS[model_key(model)], "default"


def model_dir(explicit=None, model=None) -> Path:
    return model_dir_source(explicit, model)[0]


def model_file(name: str, explicit_dir=None, model=None) -> Path:
    p = model_dir(explicit_dir, model) / name
    if not p.is_file():
        raise WeightsNotFound(f"no {name} in {p.parent}; set DLLM_MODEL_DIR to the dllm-hub model folder")
    return p


def weights_source(explicit=None, model=None) -> tuple:
    """-> (the packed weights file, where it came from), by the search order above."""
    if explicit:
        return _named(explicit, "the weights path", "pass the packed weights.f32 file"), "explicit"
    env = os.environ.get("DLLM_WEIGHTS") or (os.environ.get("DLLM_DATA") and str(Path(os.environ["DLLM_DATA"]) / "weights.f32"))
    if env and model and _weights_key(env) not in (None, model_key(model)):
        pass                # $DLLM_WEIGHTS / $DLLM_DATA hold the other set: an explicit model looks for its own
    elif os.environ.get("DLLM_WEIGHTS"):
        return _named(os.environ["DLLM_WEIGHTS"], "DLLM_WEIGHTS",
                      "point it at the packed weights.f32 file, or unset it"), "DLLM_WEIGHTS"
    elif os.environ.get("DLLM_DATA"):
        return _named(Path(os.environ["DLLM_DATA"]) / "weights.f32", "DLLM_DATA's",
                      "set DLLM_WEIGHTS to the file, or DLLM_DATA to the folder holding it"), "DLLM_DATA"
    cands = [(golden_dir(model) / "weights.f32", "golden")]
    try:
        cands.append((model_dir(None, model) / "weights.f32", "model dir"))
    except WeightsNotFound:
        pass
    for p, how in cands:
        if p.is_file():
            return p.resolve(), how
    raise WeightsNotFound("no packed weights found (looked in " + ", ".join(str(p) for p, _ in cands) +
                          "); set DLLM_WEIGHTS, or write them with `python -I proto/dllm/ref/spec.py [--model coder] --export [OUT]`")


def weights_file(explicit=None, model=None) -> Path:
    return weights_source(explicit, model)[0]


def weights_index(explicit=None, model=None) -> Path:
    return weights_file(explicit, model).with_suffix(".toml")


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


def describe(hash_weights: bool = True, model=None) -> str:
    out = [f"model:     {model_key(model)}"]
    try:
        w, how = weights_source(None, model)
        sha = f"; sha256 {weights_id(w)[:16]}" if hash_weights else ""
        out.append(f"weights:   {w}   ({how}{sha})")
    except WeightsNotFound as e:
        out.append(f"weights:   ERROR: {e}")
    try:
        d, how = model_dir_source(None, model)
        out.append(f"model dir: {d}   ({how}{'' if d.is_dir() else '; MISSING'})")
    except WeightsNotFound as e:
        out.append(f"model dir: ERROR: {e}")
    out.append(f"golden:    {golden_dir(model)}")
    return "\n".join(out)


if __name__ == "__main__":
    s = describe("--no-hash" not in sys.argv, sys.argv[sys.argv.index("--model") + 1] if "--model" in sys.argv else None)
    print(s)
    sys.exit(0 if "ERROR" not in s else 2)
