"""fused: the M3e step's real-valued point formulas as one compiled kernel each, behind the same interface. torch.compile (Metal on MPS,
Triton on a Volta-or-newer CUDA card; the GTX 1080 is too old for Triton, so there `install()` does nothing and says so).

    import fused; fused.install()          # before the first step; replaces ve.local_rate and ve.stress with compiled versions
    AMTFLOW_FUSE=1 python elastic/m3e.py ...   # the way m3e.py can ask for it, once its owner adds the two lines

Same arithmetic, fused: results differ from eager by float32 rounding of the reordered operations (about 1e-7 relative), checked by
fuse_m3e.py and m3e_fused_bench.py. The tier that ran is recorded: install() returns "compiled:<device>" or "eager:<why>"."""
from __future__ import annotations

import sys
from pathlib import Path

import torch

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / "elastic")]
import ve  # noqa: E402

_orig = {}


def install(device=None):
    dev = torch.device(device) if device else torch.device("cuda" if torch.cuda.is_available() else "mps" if torch.backends.mps.is_available() else "cpu")
    if dev.type == "cuda":
        major, _ = torch.cuda.get_device_capability(dev)
        if major < 7:
            return f"eager: {torch.cuda.get_device_name(dev)} is compute capability {major}.x, below Triton's 7.0"
    if dev.type == "cpu":
        return "eager: no GPU"
    if not _orig:
        _orig.update(local_rate=ve.local_rate, stress=ve.stress)
        ve.local_rate = torch.compile(_orig["local_rate"], dynamic=False)
        ve.stress = torch.compile(_orig["stress"], dynamic=False)
    return f"compiled:{dev.type}"


def uninstall():
    if _orig:
        ve.local_rate, ve.stress = _orig["local_rate"], _orig["stress"]
        _orig.clear()
