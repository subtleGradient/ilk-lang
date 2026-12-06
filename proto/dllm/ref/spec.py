"""dllm-hub Qwen3-0.6B MDLM (masked diffusion LM), written from config.json and the safetensors tensor names (numpy).
This is the executable spec dllm.ilk must match. Weights are bf16 upcast to fp32 exactly, all compute is float64.
The same code runs the second weight set, Qwen2.5-Coder-0.5B-Instruct MDLM, through parameters (Cfg, CODER below):
width 896, 24 layers, GQA 14/2 of head_dim 64, q/k/v projection biases (added after the projection, before RoPE),
no q/k norm, SwiGLU 4864, <|mask|> = 151665. Pick it with `--model coder` or DLLM_MODEL=coder (see dllm_paths).

Shapes (config.json): D 1024, 28 layers, 16 query heads and 8 KV heads of 128 (GQA: query head h reads KV head h // 2),
SwiGLU 3072, RMSNorm eps 1e-6, RoPE theta 1e6 (rotate-half, positions 0..L-1), vocab 151936, <|mask|> = 151669.

    x = E[ids]                                                        # model.embed_tokens.weight [V, D]
    for l in 0..27:
        a = rms(x) * w_in
        q = rms_head(a Wq^T) * q_norm;  k = rms_head(a Wk^T) * k_norm;  v = a Wv^T     # per-head RMSNorm, then RoPE
        q, k = rope(q), rope(k)
        x += softmax(q k^T / sqrt(128)) v  Wo^T                           # NO causal mask: bidirectional, all rows
        b = rms(x) * w_post;  x += (silu(b Wg^T) * (b Wu^T)) Wd^T
    h = rms(x) * w_final;  logits = h E^T                             # lm_head.weight is byte-identical to E (tied)

The A2D modeling code (modeling_qwen3.py) is stock transformers Qwen3 except that the causal mask is replaced by a
padding-only mask; with no padding (batch 1, which is all this spec does) every row attends to every column.

Sampler (the model README's `generate`, batch 1, cfg 0): x = prompt + [mask] * max_new_tokens; the tail is split in
blocks of block_size, steps are split evenly over blocks. In a block, the count to commit per step is
base = n // s plus one for the first n % s steps (n = masks in the block at block start, s = steps per block). Each
step: one forward pass; x0 = argmax(logits) (temperature 0) or argmax(exp(logits) / (-log u)^T) with u uniform
supplied by the caller (temperature > 0); confidence = softmax(logits)[x0] (low_confidence) at the block's still-masked
positions; commit the k most confident (ties: lower position first, the order of a stable descending sort).
Only the block's still-masked positions need the vocabulary head; this spec computes logits there only.

Run (from the repo root; numpy + tokenizers, e.g. proto/.venv-ref):
    python -I proto/dllm/ref/spec.py                    check against proto/dllm/golden (rows + generations)
    python -I proto/dllm/ref/spec.py --quick            only the short rows and one generation
    python -I proto/dllm/ref/spec.py --time 128 512     time one denoising step at these lengths
    python -I proto/dllm/ref/spec.py --export [OUT]     write the packed fp32 weights.f32 + weights.toml
    python -I proto/dllm/ref/spec.py --packed [--rows]  the same check from the packed weights.f32 (--rows: rows only)
    python -I proto/dllm/ref/spec.py --cache            the check with all weights held in float64 (big host)
    python -I proto/dllm/ref/spec.py --complete "PROMPT" [--chat] [--new 128] [--steps 128] [--block 64]
    ... --model coder                                   any of the above for the Coder weights (golden/coder/)
Memory: weights are streamed layer by layer from the bf16 safetensors (mmap); at most one layer is held in float64
(about 126 MB) unless Weights(cache=True) is asked for (about 4.8 GB, for long generation runs on a big host).
"""
from __future__ import annotations

import json
import struct
from dataclasses import dataclass
import sys
import time
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import dllm_paths  # noqa: E402

D, NL, NH, NKV, HD, FF, V = 1024, 28, 16, 8, 128, 3072, 151936
EPS, THETA = 1e-6, 1_000_000.0
MASK_ID, EOS_ID, PAD_ID = 151669, 151645, 151643   # <|mask|>, <|im_end|>, <|endoftext|>
HEAD_CHUNK = 8192                                  # vocab rows upcast at a time in the head
SYSTEM = "You are a helpful AI assistant."


@dataclass(frozen=True)
class Cfg:
    """One weight set's shapes and switches. The module constants above are QWEN3's (kept for existing callers)."""
    name: str
    model_type: str          # config.json model_type, how a model dir is recognised
    D: int
    NL: int
    NH: int
    NKV: int
    HD: int
    FF: int
    V: int
    EPS: float
    THETA: float
    MASK_ID: int
    EOS_ID: int
    PAD_ID: int
    qk_norm: bool            # per-head RMSNorm on q and k before RoPE (Qwen3)
    qkv_bias: bool           # q/k/v projection biases (Qwen2)
    think: bool              # chat template's empty <think> block (Qwen3, enable_thinking=False)
    title: str


QWEN3 = Cfg("qwen3", "a2d-qwen3", D, NL, NH, NKV, HD, FF, V, EPS, THETA, MASK_ID, EOS_ID, PAD_ID,
            qk_norm=True, qkv_bias=False, think=True, title="Qwen3-0.6B MDLM")
CODER = Cfg("coder", "a2d-qwen2", 896, 24, 14, 2, 64, 4864, 151936, 1e-6, 1_000_000.0, 151665, 151645, 151643,
            qk_norm=False, qkv_bias=True, think=False, title="Qwen2.5-Coder-0.5B-Instruct MDLM")
MODELS = {c.name: c for c in (QWEN3, CODER)}


def cfg_for(model_type: str) -> Cfg:
    for c in MODELS.values():
        if c.model_type == model_type:
            return c
    raise ValueError(f"unknown model_type {model_type!r}; known: {[c.model_type for c in MODELS.values()]}")


# ---------------------------------------------------------------- weights

class Weights:
    """The bf16 safetensors, read through mmap and upcast exactly (bf16 -> fp32 is a 16-bit shift) to float64."""

    def __init__(self, model_dir=None, cache: bool = False, model: str | None = None):
        self.dir = dllm_paths.model_dir(model_dir, model)
        self.path = self.dir / "model.safetensors"
        with open(self.path, "rb") as f:
            n = struct.unpack("<Q", f.read(8))[0]
            self.header = json.loads(f.read(n))
        self.base = 8 + n
        self.mm = np.memmap(self.path, dtype=np.uint8, mode="r")
        self.cache = {} if cache else None
        cfg = json.loads((self.dir / "config.json").read_text())
        c = self.cfg = cfg_for(cfg["model_type"])
        if model and model != c.name:
            raise ValueError(f"{self.dir} holds {c.name} ({c.model_type}), not {model}")
        got = (cfg["hidden_size"], cfg["num_hidden_layers"], cfg["num_attention_heads"], cfg["num_key_value_heads"],
               cfg.get("head_dim", cfg["hidden_size"] // cfg["num_attention_heads"]), cfg["intermediate_size"],
               cfg["vocab_size"], cfg["rms_norm_eps"], cfg["rope_theta"])
        assert got == (c.D, c.NL, c.NH, c.NKV, c.HD, c.FF, c.V, c.EPS, c.THETA), f"config.json does not match {c.name}: {got}"
        assert cfg.get("tie_word_embeddings"), "spec assumes a tied head"
        if c.name == "qwen3":   # Qwen3Config.attention_bias; Qwen2 always has q/k/v biases (and no o bias)
            assert not cfg.get("attention_bias"), "spec assumes no q/k/v bias for qwen3"
        has_bias = {f"model.layers.0.self_attn.{n}_proj.bias" for n in "qkv"} <= set(self.header)
        assert has_bias == c.qkv_bias and ("model.layers.0.self_attn.q_norm.weight" in self.header) == c.qk_norm

    def bf16(self, name: str) -> np.ndarray:
        t = self.header[name]
        assert t["dtype"] == "BF16", (name, t["dtype"])
        a, b = t["data_offsets"]
        return self.mm[self.base + a:self.base + b].view(np.uint16).reshape(t["shape"])

    def f32(self, name: str) -> np.ndarray:
        return (self.bf16(name).astype(np.uint32) << 16).view(np.float32)

    def get(self, name: str) -> np.ndarray:
        if self.cache is not None and name in self.cache:
            return self.cache[name]
        w = self.f32(name).astype(np.float64)
        if self.cache is not None:
            self.cache[name] = w
        return w

    def layer(self, l: int) -> dict:
        p = f"model.layers.{l}."
        names = ["input_layernorm.weight", "post_attention_layernorm.weight", "self_attn.q_proj.weight",
                 "self_attn.k_proj.weight", "self_attn.v_proj.weight", "self_attn.o_proj.weight",
                 "mlp.gate_proj.weight", "mlp.up_proj.weight", "mlp.down_proj.weight"]
        names += ["self_attn.q_norm.weight", "self_attn.k_norm.weight"] if self.cfg.qk_norm else []
        names += [f"self_attn.{n}_proj.bias" for n in "qkv"] if self.cfg.qkv_bias else []
        return {n: self.get(p + n) for n in names}

    def embed_rows(self, ids) -> np.ndarray:
        E = self.bf16("model.embed_tokens.weight")
        return (E[np.asarray(ids)].astype(np.uint32) << 16).view(np.float32).astype(np.float64)

    def head_chunks(self):
        """Yield (start, E[start:stop] in float64) over the vocabulary (the tied lm_head)."""
        if self.cache is not None:
            E = self.get("model.embed_tokens.weight")
            yield 0, E
            return
        for s in range(0, self.cfg.V, HEAD_CHUNK):
            yield s, (self.bf16("model.embed_tokens.weight")[s:s + HEAD_CHUNK].astype(np.uint32) << 16
                      ).view(np.float32).astype(np.float64)


class Packed:
    """The exported weights.f32 + weights.toml read back into the same interface as Weights: proves the export
    layout (`spec.py --check-packed`) by running golden rows from it."""

    def __init__(self, path=None, model: str | None = None):
        import tomllib
        self.path = dllm_paths.weights_file(path, model)
        self.index = tomllib.loads(self.path.with_suffix(".toml").read_text())
        self.mm = np.memmap(self.path, dtype=np.float32, mode="r")
        self.cache = None
        ic = self.index["config"]
        c = self.cfg = MODELS[ic.get("model", "qwen3")]   # the first (Qwen3) export predates the model key
        if model and model != c.name:
            raise ValueError(f"{self.path} holds {c.name} weights, not {model}")
        assert (ic["d"], ic["layers"], ic["heads"], ic["kv_heads"], ic["head_dim"], ic["ff"], ic["vocab"],
                ic["mask_id"]) == (c.D, c.NL, c.NH, c.NKV, c.HD, c.FF, c.V, c.MASK_ID), f"{self.path}: index != {c.name}"

    def t(self, name):
        e = self.index["tensors"][name]
        n = int(np.prod(e["shape"]))
        return self.mm[e["offset"]:e["offset"] + n].reshape(e["shape"])

    def get(self, name):
        assert name == "model.norm.weight", name
        return self.t("final_norm.weight").astype(np.float64)

    def layer(self, l):
        c = self.cfg
        g = lambda n: self.t(f"layers.{l}." + n).astype(np.float64)  # noqa: E731
        qkv, wi = g("attn.Wqkv.weight"), g("mlp.Wi.weight")
        q, k = c.NH * c.HD, (c.NH + c.NKV) * c.HD
        W = {"input_layernorm.weight": g("attn_norm.weight"), "post_attention_layernorm.weight": g("mlp_norm.weight"),
             "self_attn.q_proj.weight": qkv[:, :q].T, "self_attn.k_proj.weight": qkv[:, q:k].T,
             "self_attn.v_proj.weight": qkv[:, k:].T, "self_attn.o_proj.weight": g("attn.Wo.weight").T,
             "mlp.gate_proj.weight": wi[:, :c.FF].T, "mlp.up_proj.weight": wi[:, c.FF:].T,
             "mlp.down_proj.weight": g("mlp.Wo.weight").T}
        if c.qk_norm:
            W.update({"self_attn.q_norm.weight": g("attn.q_norm.weight"), "self_attn.k_norm.weight": g("attn.k_norm.weight")})
        if c.qkv_bias:
            b = g("attn.bqkv.bias")
            W.update({"self_attn.q_proj.bias": b[:q], "self_attn.k_proj.bias": b[q:k], "self_attn.v_proj.bias": b[k:]})
        return W

    def embed_rows(self, ids):
        return self.t("embed_tokens.weight")[np.asarray(ids)].astype(np.float64)

    def head_chunks(self):
        E = self.t("embed_tokens.weight")
        for s in range(0, self.cfg.V, HEAD_CHUNK):
            yield s, E[s:s + HEAD_CHUNK].astype(np.float64)


# ---------------------------------------------------------------- forward

def rms(x, w):
    return x / np.sqrt((x * x).mean(-1, keepdims=True) + EPS) * w


def rope_tables(L: int, c: Cfg = QWEN3):
    HD, THETA = c.HD, c.THETA
    inv = THETA ** (-np.arange(0, HD, 2, dtype=np.float64) / HD)          # [64]
    ang = np.arange(L, dtype=np.float64)[:, None] * inv[None, :]          # [L, 64]
    ang = np.concatenate([ang, ang], -1)                                  # [L, 128] (rotate-half layout)
    return np.cos(ang), np.sin(ang)


def rope(x, cos, sin):  # x [heads, L, head_dim]
    h = x.shape[-1] // 2
    rot = np.concatenate([-x[..., h:], x[..., :h]], -1)
    return x * cos + rot * sin


def _proj(a, W, n):
    y = a @ W[f"self_attn.{n}_proj.weight"].T
    return y + W[f"self_attn.{n}_proj.bias"] if f"self_attn.{n}_proj.bias" in W else y   # Coder: q/k/v biases


def layer_forward(x, W, cos, sin, taps=None, c: Cfg = QWEN3):
    L = x.shape[0]
    NH, NKV, HD = c.NH, c.NKV, c.HD
    a = rms(x, W["input_layernorm.weight"])
    q = _proj(a, W, "q").reshape(L, NH, HD).transpose(1, 0, 2)
    k = _proj(a, W, "k").reshape(L, NKV, HD).transpose(1, 0, 2)
    v = _proj(a, W, "v").reshape(L, NKV, HD).transpose(1, 0, 2)
    if c.qk_norm:
        q, k = rms(q, W["self_attn.q_norm.weight"]), rms(k, W["self_attn.k_norm.weight"])
    q = rope(q, cos, sin)
    k = rope(k, cos, sin)
    k = np.repeat(k, NH // NKV, axis=0)       # query head h reads KV head h // (NH // NKV)
    v = np.repeat(v, NH // NKV, axis=0)
    s = q @ k.transpose(0, 2, 1) / np.sqrt(HD)          # [NH, L, L]; bidirectional: no mask
    s -= s.max(-1, keepdims=True)
    p = np.exp(s)
    p /= p.sum(-1, keepdims=True)
    o = (p @ v).transpose(1, 0, 2).reshape(L, NH * HD)
    attn = o @ W["self_attn.o_proj.weight"].T
    x = x + attn
    b = rms(x, W["post_attention_layernorm.weight"])
    g = b @ W["mlp.gate_proj.weight"].T
    u = b @ W["mlp.up_proj.weight"].T
    x = x + ((g / (1.0 + np.exp(-g))) * u) @ W["mlp.down_proj.weight"].T
    if taps is not None:
        taps.update(q=q, k=k[::NH // NKV], v=v[::NH // NKV], attn_out=o, attn=attn)
    return x


def encode(w: Weights, ids, taps: list | None = None, layer0: dict | None = None) -> np.ndarray:
    """-> final-normed hidden states [L, D] (float64). taps gets x after the embedding and after each layer."""
    c = w.cfg
    ids = np.asarray(ids, dtype=np.int64)
    cos, sin = rope_tables(len(ids), c)
    x = w.embed_rows(ids)
    if taps is not None:
        taps.append(x.copy())
    for l in range(c.NL):
        x = layer_forward(x, w.layer(l), cos, sin, layer0 if l == 0 else None, c)
        if taps is not None:
            taps.append(x.copy())
    return rms(x, w.get("model.norm.weight"))


def head(w: Weights, h: np.ndarray) -> np.ndarray:
    """logits [n, V] for hidden rows h [n, D] (tied head: E^T)."""
    out = np.empty((h.shape[0], w.cfg.V), dtype=np.float64)
    for s, E in w.head_chunks():
        out[:, s:s + E.shape[0]] = h @ E.T
    return out


def logits_at(w: Weights, ids, positions, taps=None, layer0=None) -> np.ndarray:
    h = encode(w, ids, taps, layer0)
    return head(w, h[np.asarray(positions, dtype=np.int64)])


def softmax_stats(lg: np.ndarray):
    """-> (top1 ids, top1 confidence = softmax max, logsumexp) per row."""
    m = lg.max(-1, keepdims=True)
    lse = (m + np.log(np.exp(lg - m).sum(-1, keepdims=True)))[:, 0]
    top = lg.argmax(-1)
    conf = np.exp(lg[np.arange(len(lg)), top] - lse)
    return top, conf, lse


# ---------------------------------------------------------------- sampler

def num_transfer_tokens(n: int, steps: int) -> list:
    base, rem = divmod(n, steps)
    return [base + (1 if i < rem else 0) for i in range(steps)]


def generate(w: Weights, prompt, max_new_tokens=128, steps=128, block_size=64, temperature=0.0,
             remasking="low_confidence", noise=None, trace: list | None = None) -> list:
    """The README's MDLM sampler for one prompt. Returns the full canvas (prompt + generated) as token ids.

    noise(step, n) -> u: float64 uniforms in (0, 1) of shape [n, V] for the n still-masked block positions of this
    step (temperature > 0); noise(("random", step), n) -> [n] scores for remasking == "random". The calls come in
    a fixed order (Gumbel first, then random scores), so a seeded generator makes the output reproducible:
    see seeded_noise(). trace (optional) gets one dict per step with the positions, tokens, confidences and the
    margins a lower-precision implementation needs to reproduce the same choices.
    """
    MASK_ID = w.cfg.MASK_ID
    prompt = [int(t) for t in prompt]
    P = len(prompt)
    x = np.array(prompt + [MASK_ID] * max_new_tokens, dtype=np.int64)
    assert max_new_tokens % block_size == 0, "max_new_tokens must be a multiple of block_size (README)"
    nb = max_new_tokens // block_size
    assert steps % nb == 0, "steps must be a multiple of the number of blocks (README)"
    spb = steps // nb
    if temperature > 0 or remasking == "random":
        assert noise is not None, "temperature > 0 or random remasking needs caller-supplied noise"
    step = 0
    for b in range(nb):
        lo, hi = P + b * block_size, P + (b + 1) * block_size
        counts = num_transfer_tokens(int((x[lo:hi] == MASK_ID).sum()), spb)
        for i in range(spb):
            pos = lo + np.flatnonzero(x[lo:hi] == MASK_ID)
            k = counts[i]
            if len(pos) == 0:   # cannot happen with the README's counts; kept for clarity
                break
            lg = logits_at(w, x, pos)
            top, conf, lse = softmax_stats(lg)
            if temperature > 0:
                u = noise(step, len(pos))
                x0 = np.argmax(np.exp(lg) / (-np.log(u)) ** temperature, -1)
            else:
                x0 = top
            if remasking == "low_confidence":
                c = np.exp(lg[np.arange(len(pos)), x0] - lse)
            elif remasking == "random":
                c = np.asarray(noise(("random", step), len(pos)))
            else:
                raise NotImplementedError(remasking)
            order = np.argsort(-c, kind="stable")
            sel = order[:k]
            x[pos[sel]] = x0[sel]
            if trace is not None:
                srt = np.sort(lg, -1)[:, -2:]
                trace.append({
                    "step": step, "block": b, "k": k, "masked": len(pos), "positions": pos[sel].tolist(),
                    "tokens": x0[sel].tolist(), "conf": c[sel].tolist(),
                    # how far the k-th chosen confidence is above the best one left masked (0 when none is left)
                    "conf_margin": float(c[order[k - 1]] - c[order[k]]) if k < len(pos) else None,
                    # top-1 minus top-2 logit of each committed token (temperature 0)
                    "logit_margin": (srt[sel, 1] - srt[sel, 0]).tolist(),
                })
            step += 1
    return x.tolist()


def seeded_noise(seed: int, V: int = V):
    """A reproducible noise provider: uniforms from numpy PCG64(seed), drawn in step order, shape [n, V]."""
    rng = np.random.default_rng(seed)

    def noise(step, n):
        return rng.random((n, V)) if not isinstance(step, tuple) else rng.random(n)
    return noise


# ---------------------------------------------------------------- tokenizer and prompts

def tokenizer(model_dir=None, model: str | None = None):
    from tokenizers import Tokenizer
    return Tokenizer.from_file(str(dllm_paths.model_file("tokenizer.json", model_dir, model)))


def chat_prompt(user: str, system: str = SYSTEM, c: Cfg = QWEN3) -> str:
    """chat_template.jinja with add_generation_prompt=True; Qwen3: enable_thinking=False (the README's
    recommendation) adds an empty <think> block; Coder (Qwen2.5 template): no think block. Both READMEs pass the
    system message "You are a helpful AI assistant." (the Coder template's own default is "You are Qwen, ...")."""
    return (f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n"
            f"<|im_start|>assistant\n" + ("<think>\n\n</think>\n\n" if c.think else ""))


def encode_text(tok, text: str) -> list:
    return tok.encode(text, add_special_tokens=False).ids


# ---------------------------------------------------------------- export

def export(out: Path, w: Weights | None = None):
    """Packed fp32 weights in the kernels' layout: matrices (in, out) row-major (feature-major, like Mayaz), q|k|v and
    gate|up fused, every tensor offset aligned to 32 floats (all dims are already multiples of 32: no padding inside).
    Coder: no q/k norm tensors; the q|k|v biases are one fused vector attn.bqkv.bias [q | k | v] after attn.Wqkv."""
    w = w or Weights()
    c = w.cfg
    D, NL, NH, NKV, HD, FF, V = c.D, c.NL, c.NH, c.NKV, c.HD, c.FF, c.V
    assert np.array_equal(w.bf16("lm_head.weight"), w.bf16("model.embed_tokens.weight")), "lm_head is not tied"
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    rows, off = [], 0
    with open(out, "wb") as f:
        def put(name, arr, note=""):
            nonlocal off
            arr = np.ascontiguousarray(arr, dtype=np.float32)
            pad = (-off) % 32
            if pad:
                f.write(np.zeros(pad, np.float32).tobytes())
                off += pad
            f.write(arr.tobytes())
            rows.append((name, off, list(arr.shape), note))
            off += arr.size
        put("embed_tokens.weight", w.f32("model.embed_tokens.weight"),
            "[V, D] token rows; also the tied head: logits = h @ E^T (lm_head.weight is byte-identical)")
        for l in range(NL):
            p = f"model.layers.{l}."
            g = lambda n: w.f32(p + n)  # noqa: E731
            put(f"layers.{l}.attn_norm.weight", g("input_layernorm.weight"))
            put(f"layers.{l}.attn.Wqkv.weight", np.concatenate(
                [g("self_attn.q_proj.weight").T, g("self_attn.k_proj.weight").T, g("self_attn.v_proj.weight").T], 1),
                f"[D, {NH * HD} q | {NKV * HD} k | {NKV * HD} v]")
            if c.qkv_bias:
                put(f"layers.{l}.attn.bqkv.bias", np.concatenate(
                    [g("self_attn.q_proj.bias"), g("self_attn.k_proj.bias"), g("self_attn.v_proj.bias")]),
                    f"[{NH * HD} q | {NKV * HD} k | {NKV * HD} v] added after the projection")
            if c.qk_norm:
                put(f"layers.{l}.attn.q_norm.weight", g("self_attn.q_norm.weight"))
                put(f"layers.{l}.attn.k_norm.weight", g("self_attn.k_norm.weight"))
            put(f"layers.{l}.attn.Wo.weight", g("self_attn.o_proj.weight").T, f"[{NH * HD}, D]")
            put(f"layers.{l}.mlp_norm.weight", g("post_attention_layernorm.weight"))
            put(f"layers.{l}.mlp.Wi.weight", np.concatenate(
                [g("mlp.gate_proj.weight").T, g("mlp.up_proj.weight").T], 1), f"[D, {FF} gate | {FF} up]")
            put(f"layers.{l}.mlp.Wo.weight", g("mlp.down_proj.weight").T, f"[{FF}, D]")
        put("final_norm.weight", w.f32("model.norm.weight"))
    lines = [f"# dllm-hub {c.title} weights as one f32 blob ({out.name}); bf16 upcast exactly. Offsets are in",
             "# floats, each aligned to 32. Matrices are (in, out), row-major. Written by proto/dllm/ref/spec.py --export.",
             f"floats = {off}", f"bytes = {off * 4}", f"source = \"{w.path.parent.name}/model.safetensors\"",
             "", "[config]", f"model = \"{c.name}\"",
             f"d = {D}", f"layers = {NL}", f"heads = {NH}", f"kv_heads = {NKV}", f"head_dim = {HD}", f"ff = {FF}",
             f"vocab = {V}", f"rms_eps = {c.EPS}", f"rope_theta = {c.THETA}", f"mask_id = {c.MASK_ID}",
             f"eos_id = {c.EOS_ID}", f"pad_id = {c.PAD_ID}", "tied_head = true",
             f"qk_norm = {str(c.qk_norm).lower()}", f"qkv_bias = {str(c.qkv_bias).lower()}", "", "[tensors]"]
    for name, o, shape, note in rows:
        lines.append(f"\"{name}\" = {{ offset = {o}, shape = {shape} }}" + (f"   # {note}" if note else ""))
    out.with_suffix(".toml").write_text("\n".join(lines) + "\n")
    return off


# ---------------------------------------------------------------- golden check

def check(quick=False, w=None, gens=True) -> int:
    w = w or Weights()
    G = dllm_paths.golden_dir(w.cfg.name)
    first_gen = json.loads((G / "generations.jsonl").read_text().splitlines()[0])["id"] if gens else None
    worst, bad = 0.0, 0
    for line in (G / "rows.jsonl").read_text().splitlines():
        r = json.loads(line)
        if quick and r["L"] > 128:
            continue
        t = time.time()
        lg = logits_at(w, r["ids"], r["masked"])
        top, conf, lse = softmax_stats(lg)
        d = max(float(np.abs(lg[np.arange(len(top)), np.array(r["top_ids"])[:, j]] - np.array(r["top_logits"])[:, j]
                              ).max()) for j in range(len(r["top_ids"][0])))
        ok = top.tolist() == r["top1"] and d < 1e-6
        worst = max(worst, d)
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} row {r['id']:<14} L={r['L']:<5} masked={len(r['masked']):<3} "
              f"max|dlogit| {d:.2e}  {time.time() - t:6.1f}s")
    for line in (G / "generations.jsonl").read_text().splitlines() if gens else []:
        g = json.loads(line)
        if quick and g["id"] != first_gen:
            continue
        t = time.time()
        out = generate(w, g["prompt_ids"], g["max_new_tokens"], g["steps"], g["block_size"])
        ok = out[len(g["prompt_ids"]):] == g["gen_ids"]
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} gen {g['id']:<14} {len(g['gen_ids'])} tokens  {time.time() - t:6.1f}s")
    print(f"worst |dlogit| {worst:.2e}; {'all match' if not bad else f'{bad} FAILED'}")
    return 1 if bad else 0


def time_step(lengths, w=None):
    """One reference denoising step at length L: a full forward pass plus the head over 64 masked positions."""
    w = w or Weights()
    rng = np.random.default_rng(0)
    for L in lengths:
        ids = rng.integers(0, 151643, L)
        ids[-min(64, L):] = w.cfg.MASK_ID
        t = time.time()
        h = encode(w, ids)
        t1 = time.time()
        softmax_stats(head(w, h[-min(64, L):]))
        t2 = time.time()
        print(f"L={L}: one step {t2 - t:.2f}s (encoder {t1 - t:.2f}s, head over {min(64, L)} masked {t2 - t1:.2f}s)")


def main(argv):
    model = argv[argv.index("--model") + 1] if "--model" in argv else None   # else $DLLM_MODEL, else qwen3
    if model:
        argv = argv[:argv.index("--model")] + argv[argv.index("--model") + 2:]
    if "--export" in argv:
        i = argv.index("--export")
        out = (Path(argv[i + 1]) if len(argv) > i + 1 and not argv[i + 1].startswith("--")
               else dllm_paths.golden_dir(dllm_paths.model_key(model)) / "weights.f32")
        t = time.time()
        n = export(out, Weights(model=model))
        print(f"wrote {out} ({n} floats, {n * 4 / 1e9:.2f} GB) and {out.with_suffix('.toml')} in {time.time() - t:.0f}s")
        return 0
    if "--time" in argv:
        time_step([int(a) for a in argv[argv.index("--time") + 1:] if a.isdigit()] or [128, 512],
                  Packed(model=model) if "--packed" in argv else Weights(model=model))
        return 0
    if "--complete" in argv:
        text = argv[argv.index("--complete") + 1]
        opt = lambda k, d: int(argv[argv.index(k) + 1]) if k in argv else d  # noqa: E731
        w = Weights(model=model)
        tok = tokenizer(model=model)
        ids = encode_text(tok, chat_prompt(text, c=w.cfg) if "--chat" in argv else text)
        out = generate(w, ids, opt("--new", 128), opt("--steps", 128), opt("--block", 64))
        print(tok.decode(out[len(ids):], skip_special_tokens=False))
        return 0
    w = Packed(model=model) if "--packed" in argv else Weights(model=model, cache="--cache" in argv)   # --packed: the exported weights.f32 (dllm_paths resolver)
    return check(quick="--quick" in argv, w=w, gens="--rows" not in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
