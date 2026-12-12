"""fused: the M3e step's real-valued point formulas as one compiled kernel each, behind the same interface. torch.compile (Metal on MPS,
Triton on a Volta-or-newer CUDA card; the GTX 1080 is too old for Triton, so there `install()` does nothing and says so).

    import fused; fused.install()          # compile ve._local_rate and ve.stress, leaving the domain checks eager
    AMTFLOW_NOFUSE=1 python elastic/m3e.py ...   # opt out of automatic Metal fusion

install() returns "compiled:<device>" or "eager:<why>". Historical timings and parity predate strict-2; see STRICT-CROSS.md."""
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
        # Compile only the arithmetic, never the strict domain check in local_rate.
        _orig.update(_local_rate=ve._local_rate, stress=ve.stress)
        ve._local_rate = torch.compile(_orig["_local_rate"], dynamic=False)
        ve.stress = torch.compile(_orig["stress"], dynamic=False)
    return f"compiled:{dev.type}"


def uninstall():
    if _orig:
        ve._local_rate, ve.stress = _orig["_local_rate"], _orig["stress"]
        _orig.clear()
