"""Receipts: JSON with where, when and from what a result came. Hosts run a synced lane without .git, so files are
identified by sha256, and the caller may pass the commit in AMTFLOW_COMMIT."""
import hashlib, json, os, platform, time
from pathlib import Path

HERE = Path(__file__).resolve().parent


def stamp(dev):
    import torch
    name = torch.cuda.get_device_name(dev) if dev.type == "cuda" else dev.type
    src = [p for p in sorted([*HERE.rglob("*.py"), *HERE.rglob("*.c")]) if "__pycache__" not in str(p)] + [HERE.parent / "amtflow.ilk" / "spec.ilk"]
    return dict(host=platform.node().split(".")[0], device=name, torch=torch.__version__, time=time.strftime("%FT%T%z"),
                commit=os.environ.get("AMTFLOW_COMMIT"),
                sources={str(p.relative_to(HERE.parent)): hashlib.sha256(p.read_bytes()).hexdigest()[:16] for p in src})


def write(path, data, dev):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(dict(provenance=stamp(dev), **data), indent=1, default=float) + "\n")
    print("wrote", path, flush=True)
