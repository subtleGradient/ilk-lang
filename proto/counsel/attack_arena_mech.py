"""Mechanism of the arena finding: read the arena after a small call and look where the next call's padding goes.

mayaz_model layout (prelude): 5 pointers, layer[8] x 6 pointers, 6 head pointers, 2 bias, 2 rope, then ws.
So ws is pointer #63 (byte offset 504). decide's buffers: xT = ws[0 : 256*Lp], ..., cs = ws[(2688 + 3 Lp) Lp : ...].

Run: ../.venv-ref/bin/python -I attack_arena_mech.py
"""
import ctypes
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np

import counsel_common as cc

items = {it["id"]: it for it in cc.items()}
m = cc.model()
ws_ptr = ctypes.c_void_p.from_address(m.m + 63 * 8).value
ws_floats = ctypes.c_size_t.from_address(m.m + 64 * 8).value
print(f"ws at {ws_ptr:#x}, {ws_floats} floats")
ws = np.ctypeslib.as_array(ctypes.cast(ws_ptr, ctypes.POINTER(ctypes.c_float)), shape=(ws_floats,))

a, b = items["synthetic/004"], items["synthetic/020"]
m.logits(a)
Lp1 = cc.ceil32(a["n"])
off_bg = (2688 + Lp1) * Lp1
print(f"after {a['id']} (L={a['n']}, Lp={Lp1}): -inf count in its bg/bl [{off_bg}, {off_bg + 2 * Lp1 * Lp1}): "
      f"{int(np.isneginf(ws[off_bg: off_bg + 2 * Lp1 * Lp1]).sum())}")
L2, Lp2 = b["n"], cc.ceil32(b["n"])
xT_pad = np.array([k * Lp2 + l for k in range(256) for l in range(L2, Lp2)])
vals = ws[xT_pad]
bad = xT_pad[~np.isfinite(vals)]
print(f"next call {b['id']} (L={L2}, Lp={Lp2}): its xT padding columns {L2}..{Lp2 - 1} (never written by embed) "
      f"hold {int((~np.isfinite(vals)).sum())} non-finite stale values, e.g. at arena offsets {bad[:6].tolist()} = "
      f"xT[{bad[0] // Lp2}][{bad[0] % Lp2}] ... ; values {vals[~np.isfinite(vals)][:6].tolist()}")
z = m.logits(b)
print(f"{b['id']} logits after that: {z.tolist()}")
x_after = ws[:256 * Lp2].reshape(256, Lp2)
print(f"non-finite entries now left in the arena: {int((~np.isfinite(ws)).sum())} (sticky for the next calls)")
m.close()
