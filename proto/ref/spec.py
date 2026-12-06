"""MayaZ-17M decision primitive, written from the weights (numpy). This is the executable spec the prototype must match.

    x   = LN(E[ids])                                   # no LN biases anywhere in the encoder
    for l in 0..6, then the head layer:
        a   = x if l == 0 else LN(x)                    # layer 0 has no attn_norm
        q,k,v = split(a @ Wqkv) into 4 heads of 64;  q,k = rope(q,k, pos; theta 160000, rotate-half)
        s   = q k^T / 8 + mask_l                        # global (l in 0,3,6,head) or local (|dpos| <= 64)
        x  += softmax(s) v @ Wo
        g,u = split(LN(x) @ Wi);  x += (gelu_erf(g) * u) @ Wmo
    h   = LN_head(LN_final(x) -> head layer)            # final_norm, head layer, head_norm (head_norm has a bias)
    q   = LN_q(Wq [h[0] ; mean(h[q_start:q_end])] + bq)          (LN with bias)
    v_k = LN_v(Wv [h[opt_start_k] ; h[opt_end_k]] + bv)          (LN without bias)
    logit_k = q B v_k / 16;   p = softmax(logit / T[type, bucket(K)])

Mask (row i attends to column j):  i == j  OR  (seg_i >= 0 AND seg_j >= 0 AND (seg_i == 0 OR seg_j == 0 OR seg_i == seg_j)
                                    AND (global OR |pos_i - pos_j| <= 64))
Note the local window is on position ids, not row indices.

Run:  .venv-ref/bin/python -I ref/spec.py            check against golden/items.jsonl
      .venv-ref/bin/python -I ref/spec.py --export    also write golden/weights.f32 + golden/weights.toml (layout)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np
import onnx
from onnx import numpy_helper

PROTO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROTO))
import mayaz_paths  # noqa: E402  ($MAYAZ_MODEL_DIR, then /var/lib/shared-models/decision/MayaZ-17M)

ONNX = mayaz_paths.model_dir() / "mayaz_fp32.onnx"
D, H, HD, NL, EPS, WIN, THETA = 256, 4, 64, 7, 1e-5, 64, 160000.0
GLOBAL = {0, 3, 6, "head"}


def load_weights(path: Path = ONNX) -> dict[str, np.ndarray]:
    m = onnx.load(str(path))
    init = {t.name: numpy_helper.to_array(t) for t in m.graph.initializer}
    w = {k: v for k, v in init.items() if not k.startswith("onnx::")}
    for n in m.graph.node:  # anonymous weights: name them after the consuming node
        if n.op_type in ("MatMul", "Einsum"):
            for x in n.input:
                if x in init and x.startswith("onnx::"):
                    name = n.output[0].strip("/").rsplit("/", 1)[0].replace("/", ".")
                    w[(name if n.op_type == "MatMul" else "bilinear") + ".weight"] = init[x]
    w["proj_q.weight"] = w["proj_q.weight"].T.copy()  # Gemm transB=1 -> store as (in, out) like the MatMuls
    return w


def ln(x, g, b=None):
    mu = x.mean(-1, keepdims=True)
    var = ((x - mu) ** 2).mean(-1, keepdims=True)
    y = (x - mu) / np.sqrt(var + EPS) * g
    return y + b if b is not None else y


def gelu(x):
    from math import erf
    return 0.5 * x * (1.0 + np.vectorize(erf)(x / np.sqrt(2.0)))


def rope_tables(pos):
    inv = 1.0 / THETA ** (np.arange(0, HD, 2, dtype=np.float64) / HD)
    ang = np.outer(pos, inv)
    ang = np.concatenate([ang, ang], -1)
    return np.cos(ang), np.sin(ang)


def rope(x, cos, sin):  # x: (H, L, 64)
    rot = np.concatenate([-x[..., HD // 2:], x[..., :HD // 2]], -1)
    return x * cos + rot * sin


def masks(pos, seg):
    si, sj = seg[:, None], seg[None, :]
    eye = np.eye(len(seg), dtype=bool)
    ok = (si >= 0) & (sj >= 0) & ((si == 0) | (sj == 0) | (si == sj))
    g = ok | eye
    loc = g & ((np.abs(pos[:, None] - pos[None, :]) <= WIN) | eye)
    return g, loc


def layer(x, w, p, cos, sin, mask, first):
    L = x.shape[0]
    a = x if first else ln(x, w[f"{p}.attn_norm.weight"])
    qkv = (a @ w[f"{p}.attn.Wqkv.weight"]).reshape(L, 3, H, HD).transpose(1, 2, 0, 3)
    q, k, v = rope(qkv[0], cos, sin), rope(qkv[1], cos, sin), qkv[2]
    s = q @ k.transpose(0, 2, 1) / np.sqrt(HD) + np.where(mask, 0.0, -np.inf)
    s = np.exp(s - s.max(-1, keepdims=True))
    o = (s / s.sum(-1, keepdims=True)) @ v
    x = x + o.transpose(1, 0, 2).reshape(L, D) @ w[f"{p}.attn.Wo.weight"]
    gu = ln(x, w[f"{p}.mlp_norm.weight"]) @ w[f"{p}.mlp.Wi.weight"]
    half = gu.shape[-1] // 2
    return x + (gelu(gu[:, :half]) * gu[:, half:]) @ w[f"{p}.mlp.Wo.weight"]


def forward(w, ids, pos, seg, q_start, q_end, starts, ends, dtype=np.float64):
    w = {k: v.astype(dtype) for k, v in w.items()}
    ids, pos, seg = np.asarray(ids), np.asarray(pos), np.asarray(seg)
    cos, sin = (t.astype(dtype) for t in rope_tables(pos))
    gmask, lmask = masks(pos, seg)
    x = ln(w["encoder.embeddings.tok_embeddings.weight"][ids], w["encoder.embeddings.norm.weight"])
    for l in range(NL):
        x = layer(x, w, f"encoder.layers.{l}", cos, sin, gmask if l in GLOBAL else lmask, l == 0)
    x = ln(x, w["encoder.final_norm.weight"])
    x = layer(x, w, "head_layer", cos, sin, gmask, False)
    h = ln(x, w["head_norm.weight"], w["head_norm.bias"])
    qv = np.concatenate([h[0], h[q_start:q_end].sum(0) / max(q_end - q_start, 1)])
    q = ln(qv @ w["proj_q.weight"] + w["proj_q.bias"], w["norm_q.weight"], w["norm_q.bias"])
    ov = np.concatenate([h[starts], h[ends]], -1)
    v = ln(ov @ w["proj_v.weight"] + w["proj_v.bias"], w["norm_v.weight"])  # norm_v has no bias
    return (v @ (w["bilinear.weight"].T @ q)) / 16.0


def export(w):
    """Flat little-endian f32 blob + a TOML layout table (name, offset in floats, shape)."""
    order = ["encoder.embeddings.tok_embeddings.weight", "encoder.embeddings.norm.weight"]
    for p in [f"encoder.layers.{l}" for l in range(NL)] + ["head_layer"]:
        if p != "encoder.layers.0":
            order.append(f"{p}.attn_norm.weight")
        order += [f"{p}.attn.Wqkv.weight", f"{p}.attn.Wo.weight", f"{p}.mlp_norm.weight", f"{p}.mlp.Wi.weight",
                  f"{p}.mlp.Wo.weight"]
        if p == "encoder.layers.6":
            order.append("encoder.final_norm.weight")
    order += ["head_norm.weight", "head_norm.bias", "proj_q.weight", "proj_q.bias", "norm_q.weight", "norm_q.bias",
              "proj_v.weight", "proj_v.bias", "norm_v.weight", "bilinear.weight"]
    missing = set(w) - set(order)
    assert not missing, missing
    out, off, rows = PROTO / "golden" / "weights.f32", 0, []
    with open(out, "wb") as f:
        for k in order:
            a = np.ascontiguousarray(w[k], dtype="<f4")
            f.write(a.tobytes())
            rows.append(f'"{k}" = {{ offset = {off}, shape = {list(a.shape)} }}')
            off += a.size
    (PROTO / "golden" / "weights.toml").write_text(
        "# MayaZ-17M weights as one f32 blob (weights.f32); offsets are in floats. Matrices are (in, out), row-major.\n"
        f"floats = {off}\n\n[tensors]\n" + "\n".join(rows) + "\n")
    print(f"exported {off} floats ({off * 4 / 1e6:.1f} MB) in {len(order)} tensors to {out}")


def main():
    w = load_weights()
    items = [json.loads(l) for l in (PROTO / "golden" / "items.jsonl").read_text().splitlines()]
    worst = (0.0, None)
    flips = 0
    for it in items:
        z = forward(w, it["input_ids"], it["position_ids"], it["segment_ids"], it["q_start"], it["q_end"],
                    it["opt_start"], it["opt_end"])
        ref = np.asarray(it["logits"])
        d = np.abs(z - ref).max()
        flips += int(np.argmax(z) != np.argmax(ref))
        if d > worst[0]:
            worst = (d, it["id"])
    print(f"spec (float64) vs onnxruntime (fp32): max |dlogit| {worst[0]:.2e} on {worst[1]}; argmax flips {flips}/{len(items)}")
    if "--export" in sys.argv:
        export(w)


if __name__ == "__main__":
    main()
