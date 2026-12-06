"""Boundary for the interlinear MayaZ-17M primitive: the pre-built libraries in mayaz.ilk/bin/<platform>/
(libmayaz.so; the GPU engines: libmayaz_<device>.so or .dylib, which links it). The platform folder is $MAYAZ_BIN when the runner
(mayaz.ilk/bin/mayaz) started this process, otherwise the runner is asked which folder fits this machine.

    m = Model()                                      # loads libmayaz.so and golden/weights.f32
    m.decide("choice", state, question, [(key, desc), ...])   -> {"choice", "probabilities", "confidence"}
    m.logits(item)                                   # a golden item (rendered ids) -> logits

Text goes through the upstream MayaZ renderer (refs/mayaz-src, tokenizers 0.23) exactly as the reference server
does; the primitive itself takes token ids. Lists above 64 options use the upstream tournament, with this
primitive as its score function. Temperatures come from temperatures.json.
"""
from __future__ import annotations

import ctypes
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL_DIR = Path("/var/lib/shared-models/decision/MayaZ-17M")
SO = ".dylib" if sys.platform == "darwin" else ".so"
I32P = ctypes.POINTER(ctypes.c_int32)
UPSTREAM = HERE / "refs" / "mayaz-src" / "src"


def model_file(name):
    """The model directory's tokenizer.json and temperatures.json, or the vendored, byte-identical copies when the
    model directory isn't on this machine (refs/mayaz-src ships both)."""
    if (MODEL_DIR / name).exists():
        return MODEL_DIR / name
    return {"tokenizer.json": UPSTREAM / "mayaz" / "assets" / "tokenizer.json",
            "temperatures.json": HERE / "refs" / "mayaz-src" / "server" / "artifacts" / "temperatures-mayaz-17m.json"}[name]


def gpu_device(d: Path) -> str:
    """The platform's GPU tier, from the PLATFORM file of its folder (devices=...)."""
    for line in (d / "PLATFORM").read_text().splitlines():
        if line.startswith("devices=") and line[8:].split():
            return line[8:].split()[0]
    raise RuntimeError(f"{d.name} has no GPU tier")


def platform_dir() -> Path:
    """The pre-built platform folder: $MAYAZ_BIN, or the runner's pick for this machine."""
    d = os.environ.get("MAYAZ_BIN")
    if not d:
        runner = HERE / "mayaz.ilk" / "bin" / "mayaz"
        d = subprocess.run([str(runner), "which"], capture_output=True, text=True, check=True).stdout.strip()
    return Path(d)


def _softmax(z, temperature):
    z = z / temperature
    e = np.exp(z - z.max())
    return e / e.sum()


def _temperature_for(temps, qtype, k):
    """the calibrated temperature for this type and number of options (as mayaz.runtime.temperature_for, without
    importing onnxruntime)"""
    if k < 2:
        raise ValueError(f"need at least 2 options, got {k}")
    b = "2" if k == 2 else "3-5" if k <= 5 else "6-20" if k <= 20 else "21+"
    return float(temps["by_key"].get(f"{qtype}|{b}", temps["by_bucket"].get(b, temps["global"])))


def _i32(a, name="array"):
    """int32 view for the C boundary. Refuses non-integers and values outside int32 instead of wrapping or
    truncating them (opposing counsel F19)."""
    a = np.asarray(a)
    if a.dtype.kind not in "iu" or a.ndim != 1:
        raise TypeError(f"{name}: expected a 1-d integer array, got {a.dtype} with shape {a.shape}")
    if a.size and (int(a.min()) < -2**31 or int(a.max()) >= 2**31):
        raise ValueError(f"{name}: values outside int32")
    a = np.ascontiguousarray(a, np.int32)
    return a, a.ctypes.data_as(I32P)


class Model:
    def __init__(self, lib=None, weights=HERE / "golden" / "weights.f32", symbol=None, engine="cpu"):
        """engine: "cpu", "gpu" (the platform's GPU tier), or "auto" (by length, at the GPU tier's crossover)"""
        symbol = symbol or {"cpu": "ilk_decide", "gpu": "ilk_decide_gpu", "auto": "ilk_decide_auto"}[engine]
        gpu = "gpu" in symbol or "auto" in symbol      # these drivers take the GPU state as a second handle
        if not isinstance(lib, ctypes.CDLL) and lib is None:          # the GPU library links the CPU one
            d = platform_dir()
            lib = d / (f"libmayaz_{gpu_device(d)}{SO}" if gpu else f"libmayaz{SO}")
        self.lib = lib if isinstance(lib, ctypes.CDLL) else ctypes.CDLL(str(lib))
        self.lib.mayaz_open.restype = ctypes.c_void_p
        self.lib.mayaz_open.argtypes = [ctypes.c_char_p]
        self.lib.mayaz_close.argtypes = [ctypes.c_void_p]
        self.m = self.lib.mayaz_open(str(weights).encode())
        if not self.m:
            raise RuntimeError(f"mayaz_open failed for {weights}")
        self.fn = getattr(self.lib, symbol)
        self.fn.restype = ctypes.c_long
        self.gpu = gpu
        self.ag = None
        if self.gpu:
            self.lib.mayaz_gpu_open.restype = ctypes.c_void_p
            self.lib.mayaz_gpu_open.argtypes = [ctypes.c_void_p]
            self.lib.mayaz_gpu_close.argtypes = [ctypes.c_void_p]
            self.lib.mayaz_gpu_poison.argtypes = [ctypes.c_void_p]
            self.ag = self.lib.mayaz_gpu_open(self.m)
            if not self.ag:
                raise RuntimeError("mayaz_gpu_open failed")
        self.fn.argtypes = [ctypes.c_void_p] + ([ctypes.c_void_p] if self.gpu else []) + \
            [I32P, I32P, I32P, I32P, I32P, ctypes.POINTER(ctypes.c_float), ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]
        self.temps = json.loads(model_file("temperatures.json").read_text())
        self._enc = None

    def poison(self):
        """evidence hook: NaN in every arena this decision may use"""
        if not self.m:
            raise ValueError("this Model is closed")
        self.lib.mayaz_poison.argtypes = [ctypes.c_void_p]
        self.lib.mayaz_poison(self.m)
        if self.ag:
            self.lib.mayaz_gpu_poison(self.ag)

    def close(self):
        if self.ag:
            self.lib.mayaz_gpu_close(self.ag)
            self.ag = None
        if self.m:
            self.lib.mayaz_close(self.m)
            self.m = None

    def logits_raw(self, ids, pos, seg, q_start, q_end, opt_start, opt_end):
        """One decision on a rendered row. One call at a time per Model: the arena belongs to the handle."""
        if not self.m:
            raise ValueError("this Model is closed")
        names = ("ids", "positions", "segments", "opt_start", "opt_end")
        keep = [_i32(x, n) for x, n in zip((ids, pos, seg, opt_start, opt_end), names)]
        if not (len(keep[0][0]) == len(keep[1][0]) == len(keep[2][0])):     # opposing counsel F18
            raise ValueError("ids, positions and segments must have the same length")
        if len(keep[3][0]) != len(keep[4][0]):
            raise ValueError("opt_start and opt_end must have the same length")
        k = len(opt_start)
        z = np.zeros(k, np.float32)
        head = (self.m, self.ag) if self.gpu else (self.m,)
        r = self.fn(*head, keep[0][1], keep[1][1], keep[2][1], keep[3][1], keep[4][1],
                    z.ctypes.data_as(ctypes.POINTER(ctypes.c_float)), len(ids), q_start, q_end, k)
        if r:
            raise ValueError(f"decide refused the row (code {r})")
        return z

    def logits(self, it):
        return self.logits_raw(it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                               it["opt_start"], it["opt_end"])

    # ---- text level
    def _encoder(self):
        if self._enc is None:
            if str(UPSTREAM) not in sys.path:
                sys.path.insert(0, str(UPSTREAM))
            from mayaz.model.render import TextEncoder, render_item  # noqa: F401
            from mayaz.text import option_text  # noqa: F401
            self._enc = TextEncoder(model_file("tokenizer.json"))
        return self._enc

    def decide(self, qtype, state, question, options):
        tok = self._encoder()                      # first: it puts the upstream renderer on the path (review D1)
        from mayaz.model.render import render_item
        from mayaz.model.tournament import tournament
        from mayaz.text import option_text
        item = {"type": qtype, "state": state, "question": question,
                "options": [{"key": k, "text": option_text(qtype, k, d)} for k, d in options]}
        by = {o["key"]: o for o in item["options"]}

        def score(sub):
            if len(sub) == 1:
                return np.ones(1)
            r = render_item({**item, "options": [by[k] for k in sub]}, tok)
            z = self.logits_raw(r.input_ids, r.position_ids, r.segment_ids, r.q_start, r.q_end, r.opt_start, r.opt_end)
            return _softmax(z.astype(np.float64), _temperature_for(self.temps, qtype, len(z)))

        keys = list(by)
        p = tournament(keys, score, direct_max=64)
        i = int(np.argmax(p))
        return {"choice": keys[i], "probabilities": dict(zip(keys, p.tolist())), "confidence": float(p[i])}
