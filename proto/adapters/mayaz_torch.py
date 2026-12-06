"""Trainable MayaZ-17M (PyTorch), written from ref/spec.py, with optional LoRA on the weight matrices.

The base weights are the ones ref/spec.py reads from mayaz_fp32.onnx (or golden/weights.f32 + weights.toml);
they stay frozen. A LoRA adapter adds (A @ B) * alpha / r to selected (in, out) matrices. Batched with padding:
pad tokens have segment -1 (they attend only to themselves, as in the spec) and padded options are masked out.

    w = load_f32(golden/weights.f32)          # name -> np.ndarray, same names as ref/spec.py
    m = MayazTorch(w, lora=LoraCfg(rank=8, alpha=16, targets=DEFAULT_TARGETS))
    z = m(batch)                              # batch from collate(); logits [B, K], -1e4 in padded slots
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

D, H, HD, NL, EPS, WIN, THETA = 256, 4, 64, 7, 1e-5, 64, 160000.0
GLOBAL = {0, 3, 6}
LAYERS = [f"encoder.layers.{l}" for l in range(NL)] + ["head_layer"]
DEFAULT_TARGETS = r"(attn\.Wqkv|attn\.Wo|mlp\.Wi|mlp\.Wo)\.weight$|^proj_[qv]\.weight$"


def load_f32(blob: Path, toml: Path | None = None) -> dict[str, np.ndarray]:
    """golden/weights.f32 + weights.toml -> {name: array}. Parses the one table format weights.toml uses."""
    toml = toml or blob.with_suffix(".toml")
    flat = np.fromfile(blob, dtype="<f4")
    out = {}
    for m in re.finditer(r'^"([^"]+)" = \{ offset = (\d+), shape = \[([\d, ]+)\] \}', toml.read_text(), re.M):
        shape = [int(s) for s in m.group(3).split(",")]
        off, n = int(m.group(2)), int(np.prod(shape))
        out[m.group(1)] = flat[off:off + n].reshape(shape)
    return out


@dataclass
class LoraCfg:
    rank: int = 8
    alpha: float = 16.0
    targets: str = DEFAULT_TARGETS
    names: list[str] = field(default_factory=list)  # filled in by MayazTorch


def ln(x, g, b=None):
    return F.layer_norm(x, (x.shape[-1],), g, b, EPS)


class MayazTorch(nn.Module):
    def __init__(self, w: dict[str, np.ndarray], lora: LoraCfg | None = None):
        super().__init__()
        self.base = {k.replace(".", "__"): torch.tensor(np.asarray(v, np.float32)) for k, v in w.items()}
        for k, v in self.base.items():
            self.register_buffer(k, v, persistent=False)
        self.lora = lora
        self.A, self.B = nn.ParameterDict(), nn.ParameterDict()
        if lora:
            lora.names = sorted(k for k in w if re.search(lora.targets, k) and np.asarray(w[k]).ndim == 2)
            g = torch.Generator().manual_seed(0)
            for k in lora.names:
                i, o = w[k].shape
                self.A[k.replace(".", "__")] = nn.Parameter(torch.randn(i, lora.rank, generator=g) / np.sqrt(i))
                self.B[k.replace(".", "__")] = nn.Parameter(torch.zeros(lora.rank, o))
        inv = 1.0 / THETA ** (torch.arange(0, HD, 2, dtype=torch.float64) / HD)
        self.register_buffer("inv", inv.float(), persistent=False)

    def W(self, name):
        k = name.replace(".", "__")
        w = getattr(self, k)
        if k in self.A:
            w = w + (self.A[k] @ self.B[k]) * (self.lora.alpha / self.lora.rank)
        return w

    def b(self, name):
        return getattr(self, name.replace(".", "__"))

    def layer(self, x, p, cos, sin, mask, first):
        Bn, L, _ = x.shape
        a = x if first else ln(x, self.b(f"{p}.attn_norm.weight"))
        qkv = (a @ self.W(f"{p}.attn.Wqkv.weight")).view(Bn, L, 3, H, HD).permute(2, 0, 3, 1, 4)
        q, k, v = qkv[0], qkv[1], qkv[2]

        def rope(t):
            return t * cos + torch.cat([-t[..., HD // 2:], t[..., :HD // 2]], -1) * sin
        o = F.scaled_dot_product_attention(rope(q), rope(k), v, attn_mask=mask)
        x = x + o.transpose(1, 2).reshape(Bn, L, D) @ self.W(f"{p}.attn.Wo.weight")
        gu = ln(x, self.b(f"{p}.mlp_norm.weight")) @ self.W(f"{p}.mlp.Wi.weight")
        g, u = gu.chunk(2, -1)
        return x + (F.gelu(g) * u) @ self.W(f"{p}.mlp.Wo.weight")

    def forward(self, batch: dict) -> torch.Tensor:
        dev = self.inv.device
        ids, pos, seg = (torch.as_tensor(batch[k], device=dev) for k in ("input_ids", "position_ids", "segment_ids"))
        qm = torch.as_tensor(batch["q_mask"], device=dev)
        st, en, om = (torch.as_tensor(batch[k], device=dev) for k in ("opt_start", "opt_end", "opt_mask"))
        ang = pos.float()[..., None] * self.inv
        ang = torch.cat([ang, ang], -1)[:, None]                     # [B, 1, L, 64]
        cos, sin = ang.cos(), ang.sin()
        si, sj = seg[:, :, None], seg[:, None, :]
        eye = torch.eye(seg.shape[1], dtype=torch.bool, device=dev)[None]
        ok = ((si >= 0) & (sj >= 0) & ((si == 0) | (sj == 0) | (si == sj))) | eye
        loc = ok & (((pos[:, :, None] - pos[:, None, :]).abs() <= WIN) | eye)
        gmask, lmask = ok[:, None], loc[:, None]
        x = ln(F.embedding(ids, self.b("encoder.embeddings.tok_embeddings.weight")), self.b("encoder.embeddings.norm.weight"))
        for l, p in enumerate(LAYERS):
            if p == "head_layer":
                x = ln(x, self.b("encoder.final_norm.weight"))
            x = self.layer(x, p, cos, sin, gmask if (l in GLOBAL or p == "head_layer") else lmask, l == 0)
        h = ln(x, self.b("head_norm.weight"), self.b("head_norm.bias"))
        qmf = qm.float()
        qmean = (h * qmf[..., None]).sum(1) / qmf.sum(1, keepdim=True).clamp(min=1)
        qv = torch.cat([h[:, 0], qmean], -1)
        q = ln(qv @ self.W("proj_q.weight") + self.b("proj_q.bias"), self.b("norm_q.weight"), self.b("norm_q.bias"))
        gat = lambda idx: torch.gather(h, 1, idx[..., None].expand(-1, -1, D))  # noqa: E731
        ov = torch.cat([gat(st), gat(en)], -1)
        v = ln(ov @ self.W("proj_v.weight") + self.b("proj_v.bias"), self.b("norm_v.weight"))
        z = torch.einsum("bkd,ed,be->bk", v, self.b("bilinear.weight"), q) / 16.0
        return z.masked_fill(~om, -1e4)

    # ---- adapter I/O
    def lora_state(self) -> dict[str, np.ndarray]:
        out = {}
        for k in self.A:
            n = k.replace("__", ".")
            out[f"{n}.lora_A"] = self.A[k].detach().cpu().numpy().astype("<f4")
            out[f"{n}.lora_B"] = self.B[k].detach().cpu().numpy().astype("<f4")
        return out

    def load_lora_state(self, st: dict[str, np.ndarray]):
        for k in self.A:
            n = k.replace("__", ".")
            self.A[k].data.copy_(torch.tensor(st[f"{n}.lora_A"]))
            self.B[k].data.copy_(torch.tensor(st[f"{n}.lora_B"]))
