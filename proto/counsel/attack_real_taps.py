"""Cells on the model's own activations: the gu (geglu input) and LN inputs the spec computes for golden items, fed
to the t8103 and c99 cells, judged against the cell's \\law with the cell's own \\ev tolerance.
(The \\ev domains are synthetic: geglu's is gu ~ N(0, 3), but layer 0 of this model drives the gate to |47|.)

Run: ../.venv-ref/bin/python -I attack_real_taps.py
"""
import ctypes
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc
from counsel_common import Arr
import spec

NS = cc.law_ns()
lib = cc.lib()
its = {i["id"]: i for i in cc.items()}
W = spec.load_weights()

taps = []
orig_layer = spec.layer


def layer(x, w, p, cos, sin, mask, first):
    # recompute this layer's gu exactly as spec.layer does, then run the real layer
    L = x.shape[0]
    a = x if first else spec.ln(x, w[f"{p}.attn_norm.weight"])
    qkv = (a @ w[f"{p}.attn.Wqkv.weight"]).reshape(L, 3, spec.H, spec.HD).transpose(1, 2, 0, 3)
    q, k, v = spec.rope(qkv[0], cos, sin), spec.rope(qkv[1], cos, sin), qkv[2]
    s = q @ k.transpose(0, 2, 1) / np.sqrt(spec.HD) + np.where(mask, 0.0, -np.inf)
    s = np.exp(s - s.max(-1, keepdims=True))
    o = (s / s.sum(-1, keepdims=True)) @ v
    x2 = x + o.transpose(1, 0, 2).reshape(L, spec.D) @ w[f"{p}.attn.Wo.weight"]
    gu = spec.ln(x2, w[f"{p}.mlp_norm.weight"]) @ w[f"{p}.mlp.Wi.weight"]
    taps.append((p, gu))
    return orig_layer(x, w, p, cos, sin, mask, first)


spec.layer = layer
for ident in ("synthetic/020", "synthetic/018"):
    it = its[ident]
    taps.clear()
    spec.forward(W, it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                 it["opt_start"], it["opt_end"])
    for p, gu in taps:
        L = gu.shape[0]
        ld = cc.ceil32(L)
        guT = np.zeros((768, ld), np.float32)
        guT[:, :L] = gu.T.astype(np.float32)
        x = guT[:, :L].astype(np.float64)
        want = NS["gelu"](x[:384]) * x[384:]
        line = []
        for tier in ("t8103", "c99"):
            g, ga = Arr((384, ld), fill=np.nan), Arr((768, ld), fill=guT)
            f = getattr(lib, f"ilk_geglu__{tier}")
            f.restype = None
            f(g.ptr(), ga.ptr(), ctypes.c_long(L), ctypes.c_long(ld))
            err = np.abs(g.a[:, :L] - want)
            exc = err - (3e-6 + 3e-6 * np.abs(want))
            line.append(f"{tier}: max err {err.max():.2e}, {int((exc > 0).sum())} of {exc.size} beyond the \\ev tol")
        print(f"{ident} {p:18s} max|gate| {np.abs(x[:384]).max():5.1f} max|up| {np.abs(x[384:]).max():5.1f} · " + " · ".join(line))
