"""dllm-hub Qwen3-0.6B MDLM (masked diffusion LM), written from config.json and the safetensors tensor names (numpy).
This is the executable spec dllm.ilk must match. Weights are bf16 upcast to fp32 exactly, all compute is float64.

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
    python -I proto/dllm/ref/spec.py --complete "PROMPT" [--chat] [--new 128] [--steps 128] [--block 64]
Memory: weights are streamed layer by layer from the bf16 safetensors (mmap); at most one layer is held in float64
(about 126 MB) unless Weights(cache=True) is asked for (about 4.8 GB, for long generation runs on a big host).
"""
from __future__ import annotations

import json
import struct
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


# ---------------------------------------------------------------- weights

class Weights:
    """The bf16 safetensors, read through mmap and upcast exactly (bf16 -> fp32 is a 16-bit shift) to float64."""

    def __init__(self, model_dir=None, cache: bool = False):
        self.dir = dllm_paths.model_dir(model_dir)
        self.path = self.dir / "model.safetensors"
        with open(self.path, "rb") as f:
            n = struct.unpack("<Q", f.read(8))[0]
            self.header = json.loads(f.read(n))
        self.base = 8 + n
        self.mm = np.memmap(self.path, dtype=np.uint8, mode="r")
        self.cache = {} if cache else None
        cfg = json.loads((self.dir / "config.json").read_text())
        got = (cfg["hidden_size"], cfg["num_hidden_layers"], cfg["num_attention_heads"], cfg["num_key_value_heads"],
               cfg["head_dim"], cfg["intermediate_size"], cfg["vocab_size"], cfg["rms_norm_eps"], cfg["rope_theta"])
        assert got == (D, NL, NH, NKV, HD, FF, V, EPS, THETA), f"config.json does not match the spec: {got}"
        assert not cfg.get("attention_bias") and cfg.get("tie_word_embeddings"), "spec assumes no q/k/v bias, tied head"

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
                 "self_attn.q_norm.weight", "self_attn.k_norm.weight", "mlp.gate_proj.weight", "mlp.up_proj.weight",
                 "mlp.down_proj.weight"]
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
        for s in range(0, V, HEAD_CHUNK):
            yield s, (self.bf16("model.embed_tokens.weight")[s:s + HEAD_CHUNK].astype(np.uint32) << 16
                      ).view(np.float32).astype(np.float64)


class Packed:
    """The exported weights.f32 + weights.toml read back into the same interface as Weights: proves the export
    layout (`spec.py --check-packed`) by running golden rows from it."""

    def __init__(self, path=None):
        import tomllib
        self.path = dllm_paths.weights_file(path)
        self.index = tomllib.loads(self.path.with_suffix(".toml").read_text())
        self.mm = np.memmap(self.path, dtype=np.float32, mode="r")
        self.cache = None

    def t(self, name):
        e = self.index["tensors"][name]
        n = int(np.prod(e["shape"]))
        return self.mm[e["offset"]:e["offset"] + n].reshape(e["shape"])

    def get(self, name):
        assert name == "model.norm.weight", name
        return self.t("final_norm.weight").astype(np.float64)

    def layer(self, l):
        g = lambda n: self.t(f"layers.{l}." + n).astype(np.float64)  # noqa: E731
        qkv, wi = g("attn.Wqkv.weight"), g("mlp.Wi.weight")
        return {"input_layernorm.weight": g("attn_norm.weight"), "post_attention_layernorm.weight": g("mlp_norm.weight"),
                "self_attn.q_proj.weight": qkv[:, :NH * HD].T, "self_attn.k_proj.weight": qkv[:, NH * HD:(NH + NKV) * HD].T,
                "self_attn.v_proj.weight": qkv[:, (NH + NKV) * HD:].T, "self_attn.o_proj.weight": g("attn.Wo.weight").T,
                "self_attn.q_norm.weight": g("attn.q_norm.weight"), "self_attn.k_norm.weight": g("attn.k_norm.weight"),
                "mlp.gate_proj.weight": wi[:, :FF].T, "mlp.up_proj.weight": wi[:, FF:].T,
                "mlp.down_proj.weight": g("mlp.Wo.weight").T}

    def embed_rows(self, ids):
        return self.t("embed_tokens.weight")[np.asarray(ids)].astype(np.float64)

    def head_chunks(self):
        E = self.t("embed_tokens.weight")
        for s in range(0, V, HEAD_CHUNK):
            yield s, E[s:s + HEAD_CHUNK].astype(np.float64)


# ---------------------------------------------------------------- forward

def rms(x, w):
    return x / np.sqrt((x * x).mean(-1, keepdims=True) + EPS) * w


def rope_tables(L: int):
    inv = THETA ** (-np.arange(0, HD, 2, dtype=np.float64) / HD)          # [64]
    ang = np.arange(L, dtype=np.float64)[:, None] * inv[None, :]          # [L, 64]
    ang = np.concatenate([ang, ang], -1)                                  # [L, 128] (rotate-half layout)
    return np.cos(ang), np.sin(ang)


def rope(x, cos, sin):  # x [heads, L, 128]
    h = HD // 2
    rot = np.concatenate([-x[..., h:], x[..., :h]], -1)
    return x * cos + rot * sin


def layer_forward(x, W, cos, sin, taps=None):
    L = x.shape[0]
    a = rms(x, W["input_layernorm.weight"])
    q = (a @ W["self_attn.q_proj.weight"].T).reshape(L, NH, HD).transpose(1, 0, 2)
    k = (a @ W["self_attn.k_proj.weight"].T).reshape(L, NKV, HD).transpose(1, 0, 2)
    v = (a @ W["self_attn.v_proj.weight"].T).reshape(L, NKV, HD).transpose(1, 0, 2)
    q = rope(rms(q, W["self_attn.q_norm.weight"]), cos, sin)
    k = rope(rms(k, W["self_attn.k_norm.weight"]), cos, sin)
    k = np.repeat(k, NH // NKV, axis=0)       # query head h reads KV head h // 2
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
    ids = np.asarray(ids, dtype=np.int64)
    cos, sin = rope_tables(len(ids))
    x = w.embed_rows(ids)
    if taps is not None:
        taps.append(x.copy())
    for l in range(NL):
        x = layer_forward(x, w.layer(l), cos, sin, layer0 if l == 0 else None)
        if taps is not None:
            taps.append(x.copy())
    return rms(x, w.get("model.norm.weight"))


def head(w: Weights, h: np.ndarray) -> np.ndarray:
    """logits [n, V] for hidden rows h [n, D] (tied head: E^T)."""
    out = np.empty((h.shape[0], V), dtype=np.float64)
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


def seeded_noise(seed: int):
    """A reproducible noise provider: uniforms from numpy PCG64(seed), drawn in step order, shape [n, V]."""
    rng = np.random.default_rng(seed)

    def noise(step, n):
        return rng.random((n, V)) if not isinstance(step, tuple) else rng.random(n)
    return noise


# ---------------------------------------------------------------- BD3LM: block diffusion (staircase mask, K/V cache)
#
# Qwen3-0.6B-diffusion-bd3lm-v0.1 has the MDLM shapes and the same A2D modeling code; only the weights and the
# decoding differ. The model README's sampler (batch 1, cfg 0), which this section is:
#
#   staircase_mask (README build_staircase_attention_mask): valid = id != <|endoftext|> (pad); position = number of
#   valid tokens before it; block id = column // block_size (physical) or -1 for pads; row q reads column k iff
#   block(k) <= block(q) and both are valid. Each block sees the blocks before it and itself.
#
#   generate: nb = ceil(max_new_tokens / bs), steps per block spb = ceil(steps / nb). Loop while generated <
#   max_new_tokens: T0 = len(x); the next block fills the current physical block (cur = bs - T0 % bs, or bs), capped
#   by what is left. The prefix x[:T0] is encoded ONCE with the staircase mask and its K/V kept (the cache). Append
#   cur masks; the block's per-step counts are num_transfer_tokens(cur, spb) (zeros when spb > cur: such steps commit
#   nothing and are skipped here, no forward pass, no noise). Each step encodes ONLY the block rows, at their
#   positions, reading the cached prefix K/V plus the block itself (mask rows T0..T1 of the full staircase); then
#   the MDLM step rule: x0 = argmax (or Gumbel), confidence, commit the k most confident still-masked positions
#   (ties: lower position first). Stopping at <|im_end|> (stop=; references disagree, AGENTS.md "When references
#   disagree": the rule here is the dllm framework's, _refs/dllm rev ca17675 dllm/core/samplers/bd3lm.py:431-434;
#   the model card README rev 60f77bb, generate() L220-223, breaks mid-block and is kept only for comparison):
#     "block"  (default) after the block is fully denoised, stop if it holds <|im_end|>: the dllm framework's
#              BD3LMSampler rule ("per-sequence EOS stopping (after finishing denoising the block)");
#     "readme" the README's rule: after EACH step, stop if the block holds <|im_end|> (`finished |= ...; break`),
#              leaving the block's remaining masks in the canvas. This is unusable for answers that end: the model
#              commits <|im_end|> at the block's last slot first (it is the most confident token there), so the
#              generation stops with the block still masked (golden chat-short-readme-stop: 27 masks + <|im_end|>);
#     "never"  run all max_new_tokens.
#   Generations that never commit <|im_end|> (the 8 MDLM golden prompts at 128 tokens) are identical under all three.
#
# The prefix K/V is NOT the same as a staircase pass over the whole canvas when the prompt ends mid-block: then the
# prompt's tail shares a block id with the new block, but its cached K/V were computed before the block existed, so
# the tail never reads the block. cache="none" makes that explicit on the full canvas (rows < T0 lose columns >= T0).
# Kept deliberately (references disagree): training (_refs/dllm rev ca17675, trainers/bd3lm.py) would encode the tail
# inside the noisy block, and the framework sampler (samplers/bd3lm.py:234-246) avoids the case by left-padding the
# prompt to a block boundary. Neither is the README, which is the only reference with a verbatim torch cross-check
# here; the effect is at most bs - 1 prompt tokens that do not read the first new block, and the outputs are good.
# Also unlike the framework: its per-step counts are round(n0 / (spb - j)) from the block's INITIAL mask count
# (samplers/utils.py:28-39, linear alpha), which over-commits late steps and ends blocks early; the README's even
# split (num_transfer_tokens) is used here, the one that makes `steps` the number of denoising steps.
#
# cache modes (all must give the same tokens; logits agree to float64 rounding):
#   "readme"       re-encode the whole prefix at every block start, as the README does (O(T^2) per block);
#   "incremental"  keep the K/V of complete physical blocks across blocks; at a block start only the rows from the
#                  last complete block boundary to T0 are encoded (the finished block, plus a prompt tail that shares
#                  its block), reading the cache. This is what the package's arena cache does;
#   "none"         no cache: every step encodes the full canvas x[:T1] with the cut staircase above.

BD3LM_BLOCK = 32


def staircase_mask(ids, block_size: int, pad_id: int = PAD_ID):
    """-> (allowed [T, T] bool, row q reads column k; position_ids [T]). The README's build_staircase_attention_mask."""
    ids = np.asarray(ids, dtype=np.int64)
    T = len(ids)
    valid = ids != pad_id
    pos = np.where(valid, np.cumsum(valid) - 1, 0).astype(np.int64)
    blk = np.where(valid, np.arange(T) // block_size, -1)
    allowed = (blk[None, :] <= blk[:, None]) & (blk[:, None] >= 0) & (blk[None, :] >= 0)
    return allowed, pos


def rope_at(positions):
    """rope_tables at arbitrary positions (rope_at(range(L)) == rope_tables(L) bit for bit)."""
    inv = THETA ** (-np.arange(0, HD, 2, dtype=np.float64) / HD)
    ang = np.asarray(positions, dtype=np.float64)[:, None] * inv[None, :]
    ang = np.concatenate([ang, ang], -1)
    return np.cos(ang), np.sin(ang)


def layer_forward_kv(x, W, cos, sin, allowed, past=None):
    """One layer over n new rows that read `past` (k, v) [NKV, P, HD] (post-norm, post-RoPE) and themselves.
    allowed [n, P + n]. A row that may read nothing (a pad query) gets attention output 0.
    -> (x, (k, v) of the n new rows [NKV, n, HD]). With past None and allowed all True this is layer_forward."""
    n = x.shape[0]
    a = rms(x, W["input_layernorm.weight"])
    q = (a @ W["self_attn.q_proj.weight"].T).reshape(n, NH, HD).transpose(1, 0, 2)
    k = (a @ W["self_attn.k_proj.weight"].T).reshape(n, NKV, HD).transpose(1, 0, 2)
    v = (a @ W["self_attn.v_proj.weight"].T).reshape(n, NKV, HD).transpose(1, 0, 2)
    q = rope(rms(q, W["self_attn.q_norm.weight"]), cos, sin)
    k = rope(rms(k, W["self_attn.k_norm.weight"]), cos, sin)
    kn, vn = k, v
    if past is not None:
        k = np.concatenate([past[0], k], 1)
        v = np.concatenate([past[1], v], 1)
    k = np.repeat(k, NH // NKV, axis=0)
    v = np.repeat(v, NH // NKV, axis=0)
    s = q @ k.transpose(0, 2, 1) / np.sqrt(HD)          # [NH, n, P + n]
    s = np.where(allowed[None], s, -np.inf)
    m = s.max(-1, keepdims=True)
    s -= np.where(np.isfinite(m), m, 0.0)
    p = np.exp(s)
    den = p.sum(-1, keepdims=True)
    p /= np.where(den > 0, den, 1.0)
    o = (p @ v).transpose(1, 0, 2).reshape(n, NH * HD)
    x = x + o @ W["self_attn.o_proj.weight"].T
    b = rms(x, W["post_attention_layernorm.weight"])
    g = b @ W["mlp.gate_proj.weight"].T
    u = b @ W["mlp.up_proj.weight"].T
    x = x + ((g / (1.0 + np.exp(-g))) * u) @ W["mlp.down_proj.weight"].T
    return x, (kn, vn)


def encode_kv(w, ids, positions, allowed, past=None, taps=None):
    """-> (final-normed h [n, D], per-layer (k, v) of these rows). past: per-layer (k, v) list or None."""
    cos, sin = rope_at(positions)
    x = w.embed_rows(np.asarray(ids, dtype=np.int64))
    if taps is not None:
        taps.append(x.copy())
    kvs = []
    for l in range(NL):
        x, kv = layer_forward_kv(x, w.layer(l), cos, sin, allowed, None if past is None else past[l])
        kvs.append(kv)
        if taps is not None:
            taps.append(x.copy())
    return rms(x, w.get("model.norm.weight")), kvs


def kv_cat(a, b):
    return b if a is None else [(np.concatenate([ka, kb], 1), np.concatenate([va, vb], 1))
                                for (ka, va), (kb, vb) in zip(a, b)]


def kv_head(a, n):
    return None if a is None or n == 0 else [(k[:, :n], v[:, :n]) for k, v in a]


class BlockCache:
    """The finished-block K/V cache of one generation (cache="incremental"): K/V rows [0, len) with `stable` rows
    (a multiple of block_size) final; rows from `stable` on belong to a physical block that was still partial when
    they were encoded, so they are re-encoded at the next block start."""

    def __init__(self, block_size):
        self.bs, self.kv, self.n, self.stable = block_size, None, 0, 0

    def extend(self, w, x, T0, allowed, pos):
        """Make the cache hold the prefix x[:T0]: encode rows [stable, T0) reading the stable rows."""
        s = self.stable
        if T0 > s:
            _, new = encode_kv(w, x[s:T0], pos[s:T0], allowed[s:T0, :T0], kv_head(self.kv, s))
            self.kv = kv_cat(kv_head(self.kv, s), new)
        self.n, self.stable = T0, (T0 // self.bs) * self.bs
        return self.kv


def bd3lm_block_logits(w, x, T0, T1, rows, allowed, pos, cache_mode, past=None):
    """Logits at canvas positions `rows` (all in [T0, T1)) for one step of the block [T0, T1); allowed/pos are the
    staircase of x[:T1]. cache_mode "none" encodes x[:T1] with rows < T0 cut from columns >= T0; otherwise `past`
    holds the prefix K/V."""
    rows = np.asarray(rows, dtype=np.int64)
    if cache_mode == "none":
        A = allowed[:T1, :T1].copy()
        A[:T0, T0:] = False
        h, _ = encode_kv(w, x[:T1], pos[:T1], A)
        return head(w, h[rows])
    h, _ = encode_kv(w, x[T0:T1], pos[T0:T1], allowed[T0:T1, :T1], past)
    return head(w, h[rows - T0])


def bd3lm_generate(w, prompt, max_new_tokens=128, steps=128, block_size=BD3LM_BLOCK, temperature=0.0,
                   remasking="low_confidence", noise=None, trace: list | None = None, cache="incremental",
                   stop="block") -> list:
    """The README's BD3LM sampler for one prompt -> the canvas (prompt + generated; with stop="readme" masks may
    remain after an early <|im_end|> stop). noise and trace as in generate(); trace steps also carry the block bounds and cache size."""
    import math
    assert cache in ("incremental", "readme", "none"), cache
    assert stop in ("block", "readme", "never"), stop
    if temperature > 0 or remasking == "random":
        assert noise is not None, "temperature > 0 or random remasking needs caller-supplied noise"
    x = np.array([int(t) for t in prompt], dtype=np.int64)
    spb = math.ceil(steps / math.ceil(max_new_tokens / block_size))
    bc = BlockCache(block_size)
    generated, step, b, done = 0, 0, 0, False
    while generated < max_new_tokens and not done:
        T0 = len(x)
        cur = min(block_size - T0 % block_size, max_new_tokens - generated)
        x = np.concatenate([x, np.full(cur, MASK_ID, dtype=np.int64)])
        T1 = len(x)
        allowed, pos = staircase_mask(x, block_size)       # rows < T0 equal the staircase of the prefix alone
        if cache == "incremental":
            past = bc.extend(w, x, T0, allowed, pos)
        elif cache == "readme":
            past = encode_kv(w, x[:T0], pos[:T0], allowed[:T0, :T0])[1] if T0 else None
        else:
            past = None
        for i, k in enumerate(num_transfer_tokens(cur, spb)):
            mpos = T0 + np.flatnonzero(x[T0:T1] == MASK_ID)
            k = min(k, len(mpos))
            if k == 0:
                continue
            lg = bd3lm_block_logits(w, x, T0, T1, mpos, allowed, pos, cache, past)
            top, conf, lse = softmax_stats(lg)
            if temperature > 0:
                x0 = np.argmax(np.exp(lg) / (-np.log(noise(step, len(mpos)))) ** temperature, -1)
            else:
                x0 = top
            if remasking == "low_confidence":
                c = np.exp(lg[np.arange(len(mpos)), x0] - lse)
            elif remasking == "random":
                c = np.asarray(noise(("random", step), len(mpos)))
            else:
                raise NotImplementedError(remasking)
            order = np.argsort(-c, kind="stable")
            sel = order[:k]
            x[mpos[sel]] = x0[sel]
            if trace is not None:
                srt = np.sort(lg, -1)[:, -2:]
                trace.append({
                    "step": step, "block": b, "block_lo": int(T0), "block_hi": int(T1), "k": k, "masked": len(mpos),
                    "positions": mpos[sel].tolist(), "tokens": x0[sel].tolist(), "conf": c[sel].tolist(),
                    "conf_margin": float(c[order[k - 1]] - c[order[k]]) if k < len(mpos) else None,
                    "logit_margin": (srt[sel, 1] - srt[sel, 0]).tolist(),
                })
            step += 1
            if stop == "readme" and (x[T0:T1] == EOS_ID).any():
                done = True
                break
        if stop == "block" and (x[T0:T1] == EOS_ID).any():
            done = True
        generated += cur
        b += 1
    return x.tolist()


# ---------------------------------------------------------------- tokenizer and prompts

def tokenizer(model_dir=None):
    from tokenizers import Tokenizer
    return Tokenizer.from_file(str(dllm_paths.model_file("tokenizer.json", model_dir)))


def chat_prompt(user: str, system: str = SYSTEM) -> str:
    """chat_template.jinja with add_generation_prompt=True, enable_thinking=False (the README's recommendation)."""
    return (f"<|im_start|>system\n{system}<|im_end|>\n<|im_start|>user\n{user}<|im_end|>\n"
            f"<|im_start|>assistant\n<think>\n\n</think>\n\n")


def encode_text(tok, text: str) -> list:
    return tok.encode(text, add_special_tokens=False).ids


# ---------------------------------------------------------------- export

def export(out: Path, w: Weights | None = None, block_diffusion: bool = False):
    """Packed fp32 weights in the kernels' layout: matrices (in, out) row-major (feature-major, like Mayaz), q|k|v and
    gate|up fused, every tensor offset aligned to 32 floats (all dims are already multiples of 32: no padding inside)."""
    w = w or Weights()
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
                "[D, 2048 q | 1024 k | 1024 v]")
            put(f"layers.{l}.attn.q_norm.weight", g("self_attn.q_norm.weight"))
            put(f"layers.{l}.attn.k_norm.weight", g("self_attn.k_norm.weight"))
            put(f"layers.{l}.attn.Wo.weight", g("self_attn.o_proj.weight").T, "[2048, D]")
            put(f"layers.{l}.mlp_norm.weight", g("post_attention_layernorm.weight"))
            put(f"layers.{l}.mlp.Wi.weight", np.concatenate(
                [g("mlp.gate_proj.weight").T, g("mlp.up_proj.weight").T], 1), "[D, 3072 gate | 3072 up]")
            put(f"layers.{l}.mlp.Wo.weight", g("mlp.down_proj.weight").T, "[3072, D]")
        put("final_norm.weight", w.f32("model.norm.weight"))
    kind = "BD3LM" if block_diffusion else "MDLM"   # the caller says so (--bd3lm): a copied model dir may be renamed
    lines = [f"# dllm-hub Qwen3-0.6B {kind} weights as one f32 blob ({out.name}); bf16 upcast exactly. Offsets are in",
             "# floats, each aligned to 32. Matrices are (in, out), row-major. Written by proto/dllm/ref/spec.py --export.",
             f"floats = {off}", f"bytes = {off * 4}", f"source = \"{w.path.parent.name}/model.safetensors\"",
             "", "[config]",
             f"d = {D}", f"layers = {NL}", f"heads = {NH}", f"kv_heads = {NKV}", f"head_dim = {HD}", f"ff = {FF}",
             f"vocab = {V}", f"rms_eps = {EPS}", f"rope_theta = {THETA}", f"mask_id = {MASK_ID}",
             f"eos_id = {EOS_ID}", f"pad_id = {PAD_ID}", "tied_head = true"] + \
        (["block_diffusion = true   # BD3LM: generate with the README's block schedule and K/V cache"]
         if kind == "BD3LM" else []) + ["", "[tensors]"]
    for name, o, shape, note in rows:
        lines.append(f"\"{name}\" = {{ offset = {o}, shape = {shape} }}" + (f"   # {note}" if note else ""))
    out.with_suffix(".toml").write_text("\n".join(lines) + "\n")
    return off


# ---------------------------------------------------------------- golden check

def check(quick=False, w=None, gens=True) -> int:
    G = dllm_paths.GOLDEN
    w = w or Weights()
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
        if quick and g["id"] != "prose-short":
            continue
        t = time.time()
        out = generate(w, g["prompt_ids"], g["max_new_tokens"], g["steps"], g["block_size"])
        ok = out[len(g["prompt_ids"]):] == g["gen_ids"]
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} gen {g['id']:<14} {len(g['gen_ids'])} tokens  {time.time() - t:6.1f}s")
    print(f"worst |dlogit| {worst:.2e}; {'all match' if not bad else f'{bad} FAILED'}")
    return 1 if bad else 0


def check_bd3lm(quick=False, w=None, gens=True, cache="incremental") -> int:
    """golden/bd3lm: masks, single steps with a cache (all three cache modes), generations (one cache mode)."""
    G = dllm_paths.BD3LM_GOLDEN
    w = w or Weights(dllm_paths.bd3lm_model_dir())
    bad, worst = 0, 0.0
    for line in (G / "mask.jsonl").read_text().splitlines():
        r = json.loads(line)
        allowed, pos = staircase_mask(r["ids"], r["block_size"])
        cut = allowed.copy()
        cut[:r["T0"], r["T0"]:] = False
        b = lambda m: ["".join("1" if v else "0" for v in row) for row in m]  # noqa: E731
        ok = b(allowed) == r["allowed"] and b(cut) == r["cut"] and pos.tolist() == r["positions"]
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} mask {r['id']}")
    for line in (G / "steps.jsonl").read_text().splitlines():
        r = json.loads(line)
        if quick and r["T1"] > 64:
            continue
        t = time.time()
        x = np.array(r["ids"])
        bs, T0 = r["block_size"], r["T0"]
        allowed, pos = staircase_mask(x, bs)
        ds, oks = [], []
        for mode in ("incremental", "readme", "none"):
            if mode == "incremental":
                bc = BlockCache(bs)
                bc.extend(w, x, (T0 // bs) * bs, allowed, pos)
                past = bc.extend(w, x, T0, allowed, pos)
            elif mode == "readme":
                past = encode_kv(w, x[:T0], pos[:T0], allowed[:T0, :T0])[1]
            else:
                past = None
            lg = bd3lm_block_logits(w, x, T0, r["T1"], r["masked"], allowed, pos, mode, past)
            top = lg.argmax(-1)
            d = max(float(np.abs(lg[np.arange(len(top)), np.array(r["top_ids"])[:, j]] - np.array(r["top_logits"])[:, j]
                                 ).max()) for j in range(len(r["top_ids"][0])))
            ds.append(d)
            oks.append(top.tolist() == r["top1"] and d < 1e-6)
        bad += not all(oks)
        worst = max(worst, *ds)
        print(f"{'ok  ' if all(oks) else 'FAIL'} step {r['id']:<18} T0={T0:<4} T1={r['T1']:<4} max|dlogit| "
              f"incremental {ds[0]:.2e} readme {ds[1]:.2e} none {ds[2]:.2e}  {time.time() - t:6.1f}s")
    for line in (G / "generations.jsonl").read_text().splitlines() if gens else []:
        g = json.loads(line)
        if quick and g["id"] != "chat-math":
            continue
        t = time.time()
        out = bd3lm_generate(w, g["prompt_ids"], g["max_new_tokens"], g["steps"], g["block_size"], cache=cache,
                             stop=g["stop"])
        ok = out[len(g["prompt_ids"]):] == g["gen_ids"]
        bad += not ok
        print(f"{'ok  ' if ok else 'FAIL'} gen {g['id']:<14} {len(g['gen_ids'])} tokens (cache {cache})  "
              f"{time.time() - t:6.1f}s")
    print(f"bd3lm worst |dlogit| {worst:.2e}; {'all match' if not bad else f'{bad} FAILED'}")
    return 1 if bad else 0


def time_step(lengths, w=None):
    """One reference denoising step at length L: a full forward pass plus the head over 64 masked positions."""
    w = w or Weights()
    rng = np.random.default_rng(0)
    for L in lengths:
        ids = rng.integers(0, 151643, L)
        ids[-min(64, L):] = MASK_ID
        t = time.time()
        h = encode(w, ids)
        t1 = time.time()
        softmax_stats(head(w, h[-min(64, L):]))
        t2 = time.time()
        print(f"L={L}: one step {t2 - t:.2f}s (encoder {t1 - t:.2f}s, head over {min(64, L)} masked {t2 - t1:.2f}s)")


def main_bd3lm(argv):
    """--bd3lm: the same entry points for the Qwen3-0.6B BD3LM checkpoint (dllm_paths.bd3lm_*)."""
    if "--export" in argv:
        i = argv.index("--export")
        out = (Path(argv[i + 1]) if len(argv) > i + 1 and not argv[i + 1].startswith("--")
               else dllm_paths.bd3lm_model_dir() / "weights.f32")
        t = time.time()
        n = export(out, Weights(dllm_paths.bd3lm_model_dir()), block_diffusion=True)
        print(f"wrote {out} ({n} floats, {n * 4 / 1e9:.2f} GB) and {out.with_suffix('.toml')} in {time.time() - t:.0f}s")
        return 0
    w = Packed(dllm_paths.bd3lm_weights_file()) if "--packed" in argv else Weights(dllm_paths.bd3lm_model_dir())
    opt = lambda k, d: int(argv[argv.index(k) + 1]) if k in argv else d  # noqa: E731
    cache = argv[argv.index("--cache") + 1] if "--cache" in argv else "incremental"
    if "--complete" in argv:
        text = argv[argv.index("--complete") + 1]
        tok = tokenizer()
        ids = encode_text(tok, chat_prompt(text) if "--chat" in argv else text)
        out = bd3lm_generate(w, ids, opt("--new", 128), opt("--steps", 128), opt("--block", BD3LM_BLOCK), cache=cache)
        print(tok.decode(out[len(ids):], skip_special_tokens=False))
        return 0
    if "--cache-equal" in argv:     # --cache-equal ID[,ID]: each golden generation under all three cache modes
        return cache_equal(w, argv[argv.index("--cache-equal") + 1].split(","))
    return check_bd3lm(quick="--quick" in argv, w=w, gens="--rows" not in argv, cache=cache)


def cache_equal(w, ids) -> int:
    """Run golden BD3LM generations with cache incremental, readme and none: the tokens must equal the golden ones
    and the committed confidences agree to float64 rounding (prints one JSON line per run)."""
    G = dllm_paths.BD3LM_GOLDEN
    gens = {json.loads(l)["id"]: json.loads(l) for l in (G / "generations.jsonl").read_text().splitlines()}
    gtr: dict = {}
    for l in (G / "traces.jsonl").read_text().splitlines():
        r = json.loads(l)
        gtr.setdefault(r["id"], []).append(r)
    bad = 0
    for gid in ids:
        g = gens[gid]
        for mode in ("incremental", "readme", "none"):
            t, tr = time.time(), []
            x = bd3lm_generate(w, g["prompt_ids"], g["max_new_tokens"], g["steps"], g["block_size"], cache=mode,
                               stop=g["stop"], trace=tr)
            ok = x[len(g["prompt_ids"]):] == g["gen_ids"]
            d = max(abs(a - b) for s, u in zip(tr, gtr[gid]) for a, b in zip(s["conf"], u["conf"]))
            bad += not ok
            print(json.dumps({"id": gid, "cache": mode, "tokens_match_golden": ok, "steps": len(tr),
                              "max_abs_dconf_vs_golden": d, "seconds": round(time.time() - t, 1)}), flush=True)
    return 1 if bad else 0


def main(argv):
    if "--bd3lm" in argv:
        return main_bd3lm(argv)
    if "--export" in argv:
        i = argv.index("--export")
        out = Path(argv[i + 1]) if len(argv) > i + 1 and not argv[i + 1].startswith("--") else dllm_paths.GOLDEN / "weights.f32"
        t = time.time()
        n = export(out)
        print(f"wrote {out} ({n} floats, {n * 4 / 1e9:.2f} GB) and {out.with_suffix('.toml')} in {time.time() - t:.0f}s")
        return 0
    if "--time" in argv:
        time_step([int(a) for a in argv[argv.index("--time") + 1:] if a.isdigit()] or [128, 512],
                  Packed() if "--packed" in argv else None)
        return 0
    if "--complete" in argv:
        text = argv[argv.index("--complete") + 1]
        opt = lambda k, d: int(argv[argv.index(k) + 1]) if k in argv else d  # noqa: E731
        tok = tokenizer()
        ids = encode_text(tok, chat_prompt(text) if "--chat" in argv else text)
        out = generate(Weights(), ids, opt("--new", 128), opt("--steps", 128), opt("--block", 64))
        print(tok.decode(out[len(ids):], skip_special_tokens=False))
        return 0
    w = Packed() if "--packed" in argv else Weights()   # --packed: the exported weights.f32 (dllm_paths resolver)
    return check(quick="--quick" in argv, w=w, gens="--rows" not in argv)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
