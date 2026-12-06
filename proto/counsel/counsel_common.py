"""Shared helpers for the opposing-counsel attacks (read-only use of the frozen build and the reference material).

Run every attack with:  ../.venv-ref/bin/python -I -B attack_<name>.py   (from proto/counsel/)
"""
from __future__ import annotations

import ctypes
import json
import mmap
import sys
from pathlib import Path

sys.dont_write_bytecode = True   # never leave __pycache__ in frozen/ or in the reference trees

import numpy as np

COUNSEL = Path(__file__).resolve().parent
PROTO = COUNSEL.parent
FROZEN = COUNSEL / "frozen"
LIB_PATH = FROZEN / "libmayaz.so"
sys.path.insert(0, str(PROTO))
import mayaz_paths  # noqa: E402

WEIGHTS = mayaz_paths.weights_file()     # $MAYAZ_WEIGHTS, $MAYAZ_DATA, golden/ (mayaz_paths.py)
ITEMS = PROTO / "golden" / "items.jsonl"
ONNX = mayaz_paths.model_dir() / "mayaz_fp32.onnx"
TOKENIZER = mayaz_paths.model_dir() / "tokenizer.json"
MAYAZ_SRC = PROTO / "refs" / "mayaz-src" / "src"

for p in (str(PROTO.parent / "ilk"), str(PROTO / "ref"), str(MAYAZ_SRC)):
    if p not in sys.path:
        sys.path.insert(0, p)

_lib = None


def lib():
    global _lib
    if _lib is None:
        _lib = ctypes.CDLL(str(LIB_PATH))
    return _lib


def boundary():
    """The frozen mayaz_ctypes.py, imported from frozen/ but bound to the frozen .so and the golden weights."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("mayaz_ctypes_frozen", FROZEN / "mayaz_ctypes.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.HERE = PROTO  # so the text-level path finds refs/mayaz-src (read-only)
    return mod


def model(symbol="ilk_decide"):
    mz = boundary()
    return mz.Model(LIB_PATH, WEIGHTS, symbol=symbol)


def items():
    return [json.loads(l) for l in ITEMS.read_text().splitlines()]


def law_ns():
    import ilk  # read-only: the checker's law namespace
    return ilk.law_namespace()


def ceil32(x):
    return (int(x) + 31) // 32 * 32


class Arr:
    """128-byte aligned buffer with canary guards on both sides (the same idea as ilk.Arr)."""
    GUARD = 64

    def __init__(self, shape, dtype=np.float32, fill=None):
        n = int(np.prod(shape)) if shape else 1
        item = np.dtype(dtype).itemsize
        raw = np.empty(n * item + 2 * self.GUARD * item + 256, np.uint8)
        off = (-raw.ctypes.data - self.GUARD * item) % 128
        self.raw = raw
        self.full = raw[off: off + (n + 2 * self.GUARD) * item].view(dtype)
        self.full[:] = self.canary()
        self.a = self.full[self.GUARD: self.GUARD + n].reshape(shape)
        if fill is not None:
            self.a[...] = fill

    def canary(self):
        return -7.25e33 if self.full.dtype.kind == "f" else -0x5A5A5A5

    def ptr(self):
        return ctypes.c_void_p(self.a.ctypes.data)

    def guards(self):
        g = self.GUARD
        lo = int((self.full[:g] != self.canary()).sum())
        hi = int((self.full[-g:] != self.canary()).sum())
        return lo, hi

    def guards_ok(self):
        return self.guards() == (0, 0)


class PageEnd:
    """A buffer whose last byte sits just before a PROT_NONE page: any read or write past the end faults."""

    def __init__(self, n, dtype=np.float32):
        item = np.dtype(dtype).itemsize
        nbytes = n * item
        pg = mmap.PAGESIZE
        pages = (nbytes + pg - 1) // pg + 1
        self.m = mmap.mmap(-1, pages * pg, prot=mmap.PROT_READ | mmap.PROT_WRITE)
        base = ctypes.addressof(ctypes.c_char.from_buffer(self.m))
        libc = ctypes.CDLL(None)
        libc.mprotect.argtypes = [ctypes.c_void_p, ctypes.c_size_t, ctypes.c_int]
        rc = libc.mprotect(ctypes.c_void_p(base + (pages - 1) * pg), pg, 0)
        assert rc == 0
        start = (pages - 1) * pg - nbytes
        self.a = np.frombuffer(self.m, dtype=dtype, count=n, offset=start)
        self.addr = base + start

    def ptr(self):
        return ctypes.c_void_p(self.addr)


def onnx_session():
    import onnxruntime as ort
    o = ort.SessionOptions()
    o.intra_op_num_threads = 1
    o.inter_op_num_threads = 1
    o.log_severity_level = 3
    return ort.InferenceSession(str(ONNX), o, providers=["CPUExecutionProvider"])


def onnx_logits(sess, ids, pos, seg, qs, qe, os_, oe):
    L, K = len(ids), len(os_)
    qm = np.zeros((1, L), bool)
    qm[0, qs:qe] = True
    feed = {"input_ids": np.asarray(ids, np.int64)[None], "position_ids": np.asarray(pos, np.int64)[None],
            "segment_ids": np.asarray(seg, np.int64)[None], "q_mask": qm,
            "opt_start": np.asarray(os_, np.int64)[None], "opt_end": np.asarray(oe, np.int64)[None],
            "opt_mask": np.ones((1, K), bool)}
    return sess.run(["logits"], feed)[0][0]


_W = None


def spec_logits(ids, pos, seg, qs, qe, os_, oe):
    """The executable spec (float64)."""
    global _W
    import spec
    if _W is None:
        _W = spec.load_weights()
    return spec.forward(_W, ids, pos, seg, qs, qe, os_, oe)


def encoder():
    from mayaz.model.render import TextEncoder
    return TextEncoder(TOKENIZER)


def render(item, tok):
    from mayaz.model.render import render_item
    from mayaz.text import option_text
    it = {"type": item["type"], "state": item["state"], "question": item["question"],
          "options": [{"key": k, "text": option_text(item["type"], k, d)} for k, d in item["options"]]}
    return render_item(it, tok)
