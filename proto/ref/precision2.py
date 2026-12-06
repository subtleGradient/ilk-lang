"""Mixed-precision fidelity: fp16 matmul INPUTS (weights and activations), fp32 accumulation and fp32 everything
else (residual stream, LayerNorm, softmax, GELU). This is AMX's fma16-with-fp32-Z mode.
Variants: linear layers only, or linear layers plus attention (QK^T and PV) too.
Run:  .venv-ref/bin/python -I ref/precision2.py"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import spec  # noqa: E402

h16 = lambda x: x.astype(np.float16).astype(np.float32)


def forward(w, it, attn16):
    D, H, HD = spec.D, spec.H, spec.HD
    mm = lambda a, b: h16(a) @ h16(b)
    pos, seg = np.asarray(it["position_ids"]), np.asarray(it["segment_ids"])
    cos, sin = (t.astype(np.float32) for t in spec.rope_tables(pos))
    gm, lm = spec.masks(pos, seg)
    x = spec.ln(w["encoder.embeddings.tok_embeddings.weight"][it["input_ids"]], w["encoder.embeddings.norm.weight"])

    def layer(x, p, mask, first):
        L = x.shape[0]
        a = x if first else spec.ln(x, w[f"{p}.attn_norm.weight"])
        qkv = mm(a, w[f"{p}.attn.Wqkv.weight"]).reshape(L, 3, H, HD).transpose(1, 2, 0, 3)
        q, k, v = spec.rope(qkv[0], cos, sin), spec.rope(qkv[1], cos, sin), qkv[2]
        f = h16 if attn16 else (lambda t: t)
        s = f(q) @ f(k).transpose(0, 2, 1) / 8.0 + np.where(mask, 0.0, -np.inf).astype(np.float32)
        s = np.exp(s - s.max(-1, keepdims=True))
        o = f(s / s.sum(-1, keepdims=True)) @ f(v)
        x = x + mm(o.transpose(1, 0, 2).reshape(L, D), w[f"{p}.attn.Wo.weight"])
        gu = mm(spec.ln(x, w[f"{p}.mlp_norm.weight"]), w[f"{p}.mlp.Wi.weight"])
        hlf = gu.shape[-1] // 2
        return x + mm(spec.gelu(gu[:, :hlf]).astype(np.float32) * gu[:, hlf:], w[f"{p}.mlp.Wo.weight"])

    for l in range(spec.NL):
        x = layer(x, f"encoder.layers.{l}", gm if l in spec.GLOBAL else lm, l == 0)
    x = spec.ln(x, w["encoder.final_norm.weight"])
    x = layer(x, "head_layer", gm, False)
    h = spec.ln(x, w["head_norm.weight"], w["head_norm.bias"])
    qs, qe = it["q_start"], it["q_end"]
    qv = np.concatenate([h[0], h[qs:qe].sum(0) / max(qe - qs, 1)])
    q = spec.ln(mm(qv, w["proj_q.weight"]) + w["proj_q.bias"], w["norm_q.weight"], w["norm_q.bias"])
    ov = np.concatenate([h[it["opt_start"]], h[it["opt_end"]]], -1)
    v = spec.ln(mm(ov, w["proj_v.weight"]) + w["proj_v.bias"], w["norm_v.weight"])
    return (v @ (w["bilinear.weight"].T @ q)) / 16.0


def main():
    w = {k: v.astype(np.float32) for k, v in spec.load_weights().items()}
    items = [json.loads(l) for l in (spec.PROTO / "golden" / "items.jsonl").read_text().splitlines()]
    for attn16 in (False, True):
        worst, pw, flips = 0.0, 0.0, 0
        for it in items:
            z = forward(w, it, attn16)
            ref = np.asarray(it["logits"])
            p = np.exp((z - z.max()) / it["temperature"]); p /= p.sum()
            worst = max(worst, float(np.abs(z - ref).max())); pw = max(pw, float(np.abs(p - np.asarray(it["probs"])).max()))
            flips += int(np.argmax(z) != np.argmax(ref))
        label = "fp16 inputs: linear + attention" if attn16 else "fp16 inputs: linear layers only"
        print(f"{label:34s} max |dlogit| {worst:.2e}  max |dprob| {pw:.2e}  argmax flips {flips}/{len(items)}")


if __name__ == "__main__":
    main()
