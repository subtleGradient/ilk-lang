"""Boundary for the interlinear MayaZ-17M primitive (build/libmayaz.so).

    m = Model()                                      # loads build/libmayaz.so and golden/weights.f32
    m.decide("choice", state, question, [(key, desc), ...])   -> {"choice", "probabilities", "confidence"}
    m.logits(item)                                   # a golden item (rendered ids) -> logits

Text goes through the upstream MayaZ renderer (refs/mayaz-src, tokenizers 0.23) exactly as the reference server
does; the primitive itself takes token ids. Lists above 64 options use the upstream tournament, with this
primitive as its score function. Temperatures come from temperatures.json.
"""
from __future__ import annotations

import ctypes
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MODEL_DIR = Path("/var/lib/shared-models/decision/MayaZ-17M")
I32P = ctypes.POINTER(ctypes.c_int32)


def _i32(a):
    a = np.ascontiguousarray(a, np.int32)
    return a, a.ctypes.data_as(I32P)


class Model:
    def __init__(self, lib=None, weights=HERE / "golden" / "weights.f32", symbol="ilk_decide"):
        self.lib = lib if isinstance(lib, ctypes.CDLL) else ctypes.CDLL(str(lib or HERE / "build" / "libmayaz.so"))
        self.lib.mayaz_open.restype = ctypes.c_void_p
        self.lib.mayaz_open.argtypes = [ctypes.c_char_p]
        self.lib.mayaz_close.argtypes = [ctypes.c_void_p]
        self.m = self.lib.mayaz_open(str(weights).encode())
        if not self.m:
            raise RuntimeError(f"mayaz_open failed for {weights}")
        self.fn = getattr(self.lib, symbol)
        self.fn.restype = ctypes.c_long
        self.fn.argtypes = [ctypes.c_void_p, I32P, I32P, I32P, I32P, I32P, ctypes.POINTER(ctypes.c_float),
                            ctypes.c_long, ctypes.c_long, ctypes.c_long, ctypes.c_long]
        self.temps = json.loads((MODEL_DIR / "temperatures.json").read_text())
        self._enc = None

    def close(self):
        if self.m:
            self.lib.mayaz_close(self.m)
            self.m = None

    def logits_raw(self, ids, pos, seg, q_start, q_end, opt_start, opt_end):
        keep = [_i32(x) for x in (ids, pos, seg, opt_start, opt_end)]
        k = len(opt_start)
        z = np.zeros(k, np.float32)
        r = self.fn(self.m, keep[0][1], keep[1][1], keep[2][1], keep[3][1], keep[4][1],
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
            sys.path.insert(0, str(HERE / "refs" / "mayaz-src" / "src"))
            from mayaz.model.render import TextEncoder, render_item  # noqa: F401
            from mayaz.text import option_text  # noqa: F401
            self._enc = TextEncoder(MODEL_DIR / "tokenizer.json")
        return self._enc

    def decide(self, qtype, state, question, options):
        from mayaz.model.render import render_item
        from mayaz.model.tournament import tournament
        from mayaz.runtime import softmax, temperature_for
        from mayaz.text import option_text
        tok = self._encoder()
        item = {"type": qtype, "state": state, "question": question,
                "options": [{"key": k, "text": option_text(qtype, k, d)} for k, d in options]}
        by = {o["key"]: o for o in item["options"]}

        def score(sub):
            if len(sub) == 1:
                return np.ones(1)
            r = render_item({**item, "options": [by[k] for k in sub]}, tok)
            z = self.logits_raw(r.input_ids, r.position_ids, r.segment_ids, r.q_start, r.q_end, r.opt_start, r.opt_end)
            return softmax(z.astype(np.float64), temperature_for(self.temps, qtype, len(z)))

        keys = list(by)
        p = tournament(keys, score, direct_max=64)
        i = int(np.argmax(p))
        return {"choice": keys[i], "probabilities": dict(zip(keys, p.tolist())), "confidence": float(p[i])}
