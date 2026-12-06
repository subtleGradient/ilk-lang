"""ctypes binding for libdllm (dllm.ilk's C library): the model handle and the two drivers. NumPy only.

    m = Model("path/to/libdllm.so", weights_f32)            # dllm_open_threads(weights, default_threads()): auto
    m = Model(lib, weights_f32, threads=1)                   # no worker threads (bit-identical results)
    top, conf, zl, lse = m.denoise(ids, lo, hi)              # ilk_denoise (or the symbol given)
    x, at = m.generate(prompt_ids, max_new=128, steps=128, block=64)   # ilk_generate, whole or s0..s1
    m.close()

The checker (dllm.ilk/hooks.py) passes the cell symbols it checks (ilk_denoise__c99, ilk_generate__c99); other
callers use the bound names. The public C API (impl/c99/_dllm.h: dllm_denoise, dllm_generate) is what native
consumers use; this binding reaches the column symbols so evidence names the cell it ran.
"""
from __future__ import annotations

import ctypes
import os

import numpy as np

_i32p = ctypes.POINTER(ctypes.c_int32)
_f32p = ctypes.POINTER(ctypes.c_float)
_L = ctypes.c_long


def default_threads() -> int:
    """The thread count a caller passes when it has no opinion: $DLLM_THREADS (a host-level override), else 0, which
    the library resolves to its fastest count (the physical cores of the fastest class). The library itself reads no
    environment: dllm_open_threads takes the count explicitly."""
    e = os.environ.get("DLLM_THREADS", "").strip()
    return max(0, int(e)) if e else 0


def _p(a, t):
    return None if a is None else a.ctypes.data_as(t)


class Model:
    def __init__(self, lib, weights, denoise="ilk_denoise", generate="ilk_generate", handle=None, threads=None):
        """handle: a device driver's handle calls ({"open", "close", "poison"}: the symbols the checker names),
        opened from the model; the drivers then take it after the model, and default to that kind's.
        threads: the CPU worker count dllm_open_threads gets (None: default_threads(), i.e. $DLLM_THREADS or auto)."""
        self.lib = lib if isinstance(lib, ctypes.CDLL) else ctypes.CDLL(str(lib))
        L = self.lib
        L.dllm_open.restype = ctypes.c_void_p
        L.dllm_open.argtypes = [ctypes.c_char_p]
        L.dllm_close.argtypes = [ctypes.c_void_p]
        L.dllm_poison.argtypes = [ctypes.c_void_p]
        L.dllm_info.restype = _L
        L.dllm_info.argtypes = [ctypes.c_void_p, ctypes.c_char_p]
        self.threads = default_threads() if threads is None else int(threads)
        if hasattr(L, "dllm_open_threads"):
            L.dllm_open_threads.restype = ctypes.c_void_p
            L.dllm_open_threads.argtypes = [ctypes.c_char_p, ctypes.c_int]
            self.h = L.dllm_open_threads(str(weights).encode(), self.threads)
            if self.h:
                self.threads = self.info("threads")      # what auto (0) resolved to
        else:                                   # a library published before dllm_open_threads: one thread
            self.threads = 1
            self.h = L.dllm_open(str(weights).encode())
        if not self.h:
            raise RuntimeError(f"dllm_open failed for {weights} (needs weights.toml beside it)")
        self.hc, self.ag, hp = handle, None, []
        if handle:
            for k in ("open", "close", "poison"):
                f = getattr(L, handle[k])
                f.argtypes = [ctypes.c_void_p]
                f.restype = ctypes.c_void_p if k == "open" else None
            self.ag = getattr(L, handle["open"])(self.h)
            if not self.ag:
                self.close()
                raise RuntimeError(f"{handle['open']} failed (no device here, or out of device memory)")
            hp = [ctypes.c_void_p]
        if handle:                          # a GPU model's other driver defaults to its own kind's
            kind = handle["open"].split("_")[1]
            denoise = f"ilk_denoise_{kind}" if denoise == "ilk_denoise" else denoise
            generate = f"ilk_generate_{kind}" if generate == "ilk_generate" else generate
        self._den = getattr(L, denoise, None)   # resolved here, checked at the call (a library may bind one only)
        self._gen = getattr(L, generate, None)
        if self._den is None and self._gen is None:
            self.close()
            raise AttributeError(f"{lib}: neither {denoise} nor {generate}")
        if self._den is not None:
            self._den.restype = _L
            self._den.argtypes = [ctypes.c_void_p, *hp, _i32p, _i32p, _f32p, _f32p, _f32p, _L, _L, _L, _L]
        if self._gen is not None:
            self._gen.restype = _L
            self._gen.argtypes = [ctypes.c_void_p, *hp, _i32p, _i32p, _L, _L, _L, _L, _L, _L]
        self._hh = (self.h, self.ag) if handle else (self.h,)
        self.mask_id = self.info("mask_id")

    def info(self, key: str) -> int:
        return int(self.lib.dllm_info(self.h, key.encode()))

    def poison(self):
        self.lib.dllm_poison(self.h)
        if self.ag:
            getattr(self.lib, self.hc["poison"])(self.ag)

    def close(self):
        if getattr(self, "ag", None):
            getattr(self.lib, self.hc["close"])(self.ag)
            self.ag = None
        if self.h:
            self.lib.dllm_close(self.h)
            self.h = None

    def denoise(self, ids, lo=0, hi=None, bs=0):
        """-> (top, conf, zl, lse) over [lo, hi): -1 / -1 / 0 / 0 at positions that are not masked."""
        ids = np.ascontiguousarray(ids, np.int32)
        L = len(ids)
        hi = L if hi is None else hi
        n = hi - lo
        top = np.full(n, -7, np.int32)
        conf, zl, lse = (np.full(n, np.nan, np.float32) for _ in range(3))
        r = self._den(*self._hh, _p(ids, _i32p), _p(top, _i32p), _p(conf, _f32p), _p(zl, _f32p), _p(lse, _f32p),
                      L, lo, hi, bs)
        if r < 0:
            raise ValueError(f"denoise returned {r}")
        return top, conf, zl, lse

    def generate_canvas(self, x, P, steps, block, s0=0, s1=None, at=None):
        """Run steps s0 .. s1 - 1 on the canvas x (int32, modified in place). at: int32 [len(x)] or None."""
        s1 = steps if s1 is None else s1
        r = self._gen(*self._hh, _p(x, _i32p), _p(at, _i32p), len(x), P, steps, block, s0, s1)
        if r < 0:
            raise ValueError(f"generate returned {r}")
        return x

    def generate(self, prompt, max_new=128, steps=128, block=64):
        """-> (canvas, at): prompt + max_new generated ids, and the step that committed each position."""
        P = len(prompt)
        x = np.array(list(prompt) + [self.mask_id] * max_new, np.int32)
        at = np.full(len(x), -1, np.int32)
        self.generate_canvas(x, P, steps, block, at=at)
        return x, at
