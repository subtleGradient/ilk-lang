"""clebsch_ctypes: the Python boundary of clebsch.ilk for the R&D loop.

It loads the libraries `ilk check` built and verified in this checkout (proto/build/clebsch/scratch/), not a published
bin/ folder: the loop runs right after a check, and the check is what makes those libraries evidence (loop.py runs
`ilk check --col relax` first unless told not to). tier: "vulkan" (the GPU) or "c99" (every CPU core).
"""
from __future__ import annotations

import ctypes
import sys
from pathlib import Path

import numpy as np

# ---- ROUTING RESOLVER: the only code in this file that names a library or a cell. It routes to the scratch build
# that `ilk check` just verified in this checkout (not a published platform folder): the R&D loop checks, then runs.
SCRATCH = Path(__file__).resolve().parent.parent / "build" / "clebsch" / "scratch"
_libs: dict = {}


def _lib(tier: str):
    if tier not in _libs:
        ext = ".dylib" if sys.platform == "darwin" else ".so"
        path = SCRATCH / (f"libclebsch{ext}" if tier == "c99" else f"libclebsch_{tier}{ext}")
        if not path.exists():
            raise RuntimeError(f"no {path}: run ilk check first")
        if tier != "c99":
            _lib("c99")                       # the device library links the CPU one
        _libs[tier] = ctypes.CDLL(str(path), mode=ctypes.RTLD_GLOBAL)
    return _libs[tier]


def _relax(tier: str):
    fn = getattr(_lib(tier), f"ilk_relax__{tier}")
    fn.restype = ctypes.c_long
    return fn
# ---- END ROUTING RESOLVER


def _f32(a):
    assert a.dtype == np.float32 and a.flags.c_contiguous
    return a.ctypes.data_as(ctypes.POINTER(ctypes.c_float))


class Batch:
    """B configurations on one N^3 lattice (h = hq/1024): the fields and the flow state, float32, as the columns lay
    them out. prm rows are (zeta, gamma, damp, 0)."""

    def __init__(self, fields: np.ndarray, prm: np.ndarray, hq: int, dt0: float = 0.005):
        B, three, N = fields.shape[0], fields.shape[1], fields.shape[2]
        assert three == 3 and fields.shape[2:] == (N, N, N)
        self.B, self.N, self.hq = B, N, hq
        self.n = np.ascontiguousarray(fields, np.float32).reshape(B * 3 * N ** 3).copy()
        self.v = np.zeros_like(self.n)
        self.na = self.n.copy()
        self.ga = np.zeros_like(self.n)
        self.st = np.tile(np.array([np.inf, dt0, 0.0, 0.0], np.float32), B)
        self.prm = np.ascontiguousarray(prm, np.float32).reshape(B * 4).copy()
        self.E = np.zeros(B, np.float32)

    def run(self, steps: int, tier: str = "vulkan") -> None:
        rc = _relax(tier)(_f32(self.n), _f32(self.v), _f32(self.na), _f32(self.ga), _f32(self.st), _f32(self.prm), _f32(self.E),
                ctypes.c_long(self.B), ctypes.c_long(self.N), ctypes.c_long(self.hq), ctypes.c_long(steps))
        if rc:
            raise RuntimeError(f"ilk_relax__{tier} returned {rc}")

    def fields(self, accepted: bool = True) -> np.ndarray:
        """the last accepted fields (relax) or the current ones, as float64 [B, 3, N, N, N]."""
        a = self.na if accepted else self.n
        return a.reshape(self.B, 3, self.N, self.N, self.N).astype(np.float64)
