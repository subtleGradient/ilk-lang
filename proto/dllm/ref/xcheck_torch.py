"""Independent check of proto/dllm/ref/spec.py against transformers + torch running the model's own A2D modeling
code (modeling_qwen3.py, trust_remote_code). Run it in a separate venv that has torch, transformers 4.57 and numpy
(not proto/.venv-ref), on a host with RAM for both models (about 12 GB; tosh):

    DLLM_MODEL_DIR=~/dllm-oracle/model python -I proto/dllm/ref/xcheck_torch.py [--gen] [--out FILE]
    DLLM_MODEL_DIR=~/dllm-oracle/coder-model python -I proto/dllm/ref/xcheck_torch.py --gen --out golden/coder/xcheck.json

The model (qwen3 or coder, dllm_paths.model_key) comes from DLLM_MODEL_DIR's config.json; for the Coder the
modeling file is modeling_qwen2.py (A2DQwen2LMHeadModel) and the stock classes are Qwen2's.

What it does:
  1. mask:   confirms the bidirectional mask directly. The 4-D mask reaching every decoder layer is captured with a
             hook (it must be all zeros: padding-only, no padding), and changing the LAST token must change the
             logits at position 0 (impossible under a causal mask). The same check with stock Qwen3 (causal)
             shows position 0 unchanged.
  2. logits: max |dlogit| over the full vocabulary at the masked positions of rows like the golden rows, for
             (a) stock transformers in fp32 (sdpa), as shipped, and
             (b) transformers in float64 with the two places stock Qwen3 forces float32 even in a float64 model
                 (Qwen3RMSNorm upcasts to fp32 then casts back; Qwen3RotaryEmbedding computes cos/sin in fp32)
                 patched to float64. (b) isolates the model math from precision; (a) is the honest stock number.
  2b. chat:  spec.chat_prompt() tokenizes to the same ids as AutoTokenizer.apply_chat_template (README's messages).
  3. --gen:  the README's generate() (copied verbatim below, batch 1) with the float64 model and with fp32,
             compared token for token with proto/dllm/golden/generations.jsonl.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
import transformers
from transformers import AutoModelForMaskedLM

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dllm_paths  # noqa: E402
import spec  # noqa: E402


# ---------------------------------------------------------------- README sampler (verbatim except batch/tokenizer)

def add_gumbel_noise(logits, temperature):
    if temperature == 0:
        return logits
    logits = logits.to(torch.float64)
    noise = torch.rand_like(logits, dtype=torch.float64)
    gumbel_noise = (- torch.log(noise)) ** temperature
    return logits.exp() / gumbel_noise


def get_num_transfer_tokens(mask_index, steps):
    mask_num = mask_index.sum(dim=1, keepdim=True)
    base = mask_num // steps
    remainder = mask_num % steps
    num_transfer_tokens = torch.zeros(mask_num.size(0), steps, device=mask_index.device, dtype=torch.int64) + base
    for i in range(mask_num.size(0)):
        num_transfer_tokens[i, :remainder[i]] += 1
    return num_transfer_tokens


@torch.no_grad()
def generate(model, prompt, prompt_lens, pad_id, steps=128, max_new_tokens=128, block_size=64, temperature=0.0,
             cfg_scale=0.0, remasking="random", mask_id=spec.MASK_ID):
    batch_size = prompt.size(0)
    total_length = int(prompt_lens.max().item() + max_new_tokens)
    x = torch.full((batch_size, total_length), pad_id, dtype=torch.long, device=model.device)
    for i, length in enumerate(prompt_lens.tolist()):
        x[i, :length] = prompt[i, :length]
        x[i, length: length + max_new_tokens] = mask_id
    positions = torch.arange(total_length, device=x.device)
    assert max_new_tokens % block_size == 0
    num_blocks = max_new_tokens // block_size
    assert steps % num_blocks == 0
    steps_per_block = steps // num_blocks
    for num_block in range(num_blocks):
        block_start = prompt_lens + num_block * block_size
        block_end = block_start + block_size
        init_block_mask = ((positions.unsqueeze(0) >= block_start.unsqueeze(1))
                           & (positions.unsqueeze(0) < block_end.unsqueeze(1)) & (x == mask_id))
        num_transfer_tokens = get_num_transfer_tokens(init_block_mask, steps_per_block)
        for i in range(steps_per_block):
            block_mask = ((positions.unsqueeze(0) >= block_start.unsqueeze(1))
                          & (positions.unsqueeze(0) < block_end.unsqueeze(1)) & (x == mask_id))
            logits = model(x).logits
            logits_with_noise = add_gumbel_noise(logits, temperature=temperature)
            x0 = torch.argmax(logits_with_noise, dim=-1)
            if remasking == "low_confidence":
                p = F.softmax(logits, dim=-1)
                x0_p = torch.gather(p, dim=-1, index=x0.unsqueeze(-1)).squeeze(-1)
            elif remasking == "random":
                x0_p = torch.rand_like(x0, dtype=torch.float)
            else:
                raise NotImplementedError(remasking)
            confidence = torch.full_like(x0_p, -np.inf)
            confidence = torch.where(block_mask, x0_p, confidence)
            x0 = torch.where(block_mask, x0, x)
            transfer_index = torch.zeros_like(x0, dtype=torch.bool, device=x0.device)
            for j in range(confidence.shape[0]):
                k = int(num_transfer_tokens[j, i].item())
                if k == 0:
                    continue
                _, select_index = torch.topk(confidence[j], k=k)
                transfer_index[j, select_index] = True
            x[transfer_index] = x0[transfer_index]
    return x


# ---------------------------------------------------------------- float64 patches

def patch_float64(c=spec.QWEN3):
    """Make the two fp32-forcing spots of stock Qwen3 (Qwen2 for the Coder) compute in the model's dtype (float64)."""
    if c.name == "qwen3":
        from transformers.models.qwen3 import modeling_qwen3 as mq
        Norm, Rope = "Qwen3RMSNorm", "Qwen3RotaryEmbedding"
    else:
        from transformers.models.qwen2 import modeling_qwen2 as mq
        Norm, Rope = "Qwen2RMSNorm", "Qwen2RotaryEmbedding"

    def rms_forward(self, hidden_states):
        v = hidden_states.pow(2).mean(-1, keepdim=True)
        return self.weight * (hidden_states * torch.rsqrt(v + self.variance_epsilon))

    @torch.no_grad()
    def rope_forward(self, x, position_ids):
        inv = 1.0 / (self.config.rope_theta ** (torch.arange(0, c.HD, 2, dtype=torch.float64) / c.HD))
        freqs = position_ids[:, :, None].to(torch.float64) * inv[None, None, :]
        emb = torch.cat((freqs, freqs), dim=-1)
        return emb.cos().to(x.dtype), emb.sin().to(x.dtype)

    getattr(mq, Norm).forward = rms_forward
    getattr(mq, Rope).forward = rope_forward


def _allow_dllm_import():
    """modeling_qwen3.py imports the dllm framework only under `if __name__ == "__main__"`, but transformers'
    check_imports scans the whole file and refuses to load it without `dllm` installed. Skip only that name."""
    import transformers.dynamic_module_utils as dmu
    orig = dmu.check_imports
    if getattr(orig, "_dllm_ok", False):
        return

    def check_imports(filename):
        try:
            return orig(filename)
        except ImportError as e:
            if "dllm" in str(e) and "following packages" in str(e) and str(e).count(",") == 0:
                return dmu.get_relative_imports(filename)
            raise
    check_imports._dllm_ok = True
    dmu.check_imports = check_imports


def load(dtype):
    _allow_dllm_import()
    m = AutoModelForMaskedLM.from_pretrained(str(dllm_paths.model_dir()), dtype=dtype, trust_remote_code=True,
                                             attn_implementation="sdpa")
    return m.eval()


# ---------------------------------------------------------------- checks

def check_mask(model, tok, c=spec.QWEN3):
    seen = []
    hooks = [lyr.register_forward_pre_hook(lambda mod, a, kw: seen.append(kw.get("attention_mask")), with_kwargs=True)
             for lyr in model.model.layers]
    ids = spec.encode_text(tok, "The quick brown fox jumps over the lazy dog.") + [c.MASK_ID] * 4
    with torch.no_grad():
        a = model(torch.tensor([ids])).logits[0]
        ids2 = ids[:-1] + [tok.token_to_id("Hello")]
        b = model(torch.tensor([ids2])).logits[0]
    for h in hooks:
        h.remove()
    m = seen[0]
    out = {"mask_type": type(m).__name__, "mask_shape": list(m.shape) if m is not None else None,
           "mask_all_zero": bool(m is not None and m.ndim == 4 and torch.count_nonzero(m).item() == 0),
           "same_mask_every_layer": all(s is m or torch.equal(s, m) for s in seen),
           "pos0_change_when_last_changes": float((a[0] - b[0]).abs().max())}
    # the same model with the stock (causal) Qwen3Model forward: position 0 must NOT change
    stock = (transformers.Qwen3Model if c.name == "qwen3" else transformers.Qwen2Model).forward
    with torch.no_grad():
        h1 = stock(model.model, input_ids=torch.tensor([ids])).last_hidden_state[0, 0]
        h2 = stock(model.model, input_ids=torch.tensor([ids2])).last_hidden_state[0, 0]
    out["causal_control_pos0_change"] = float((h1 - h2).abs().max())
    return out


def check_chat(c):
    """spec.chat_prompt (what golden.py tokenizes) against the model's own chat_template.jinja via transformers."""
    from transformers import AutoTokenizer
    at = AutoTokenizer.from_pretrained(str(dllm_paths.model_dir()))
    tok = spec.tokenizer()
    out = []
    for user in ("Implement a BFS traversal in Python with clear inline comments.", "hi"):
        msgs = [{"role": "system", "content": spec.SYSTEM}, {"role": "user", "content": user}]
        kw = {"enable_thinking": False} if c.think else {}
        ref = at.apply_chat_template(msgs, add_generation_prompt=True, tokenize=True, **kw)
        out.append(list(ref) == spec.encode_text(tok, spec.chat_prompt(user, c=c)))
    return {"chat_prompt_matches_template": all(out), "mask_token_id": at.mask_token_id,
            "mask_id_matches": at.mask_token_id == c.MASK_ID}


def rows_for_check():
    G = dllm_paths.golden_dir() / "rows.jsonl"
    if G.is_file():
        return [json.loads(l) for l in G.read_text().splitlines()]
    raise SystemExit("run ref/golden.py first (rows.jsonl)")


def compare_logits(model, w, rows, max_L=None):
    worst = 0.0
    res = []
    for r in rows:
        if max_L and r["L"] > max_L:
            continue
        with torch.no_grad():
            t = model(torch.tensor([r["ids"]])).logits[0, r["masked"]].double().numpy()
        o = spec.logits_at(w, r["ids"], r["masked"])
        d = float(np.abs(t - o).max())
        top_same = bool((t.argmax(-1) == o.argmax(-1)).all())
        worst = max(worst, d)
        res.append({"id": r["id"], "L": r["L"], "masked": len(r["masked"]), "max_abs_dlogit": d, "top1_same": top_same})
        print(f"  {r['id']:<14} L={r['L']:<5} max|dlogit| {d:.3e} top1 {'same' if top_same else 'DIFF'}", flush=True)
    return worst, res


def compare_gens(model, gens, c=spec.QWEN3):
    res = []
    for g in gens:
        t = time.time()
        p = torch.tensor([g["prompt_ids"]])
        x = generate(model, p, torch.tensor([len(g["prompt_ids"])]), c.PAD_ID, steps=g["steps"],
                     max_new_tokens=g["max_new_tokens"], block_size=g["block_size"], remasking="low_confidence",
                     mask_id=c.MASK_ID)
        out = x[0, len(g["prompt_ids"]):].tolist()
        first = next((i for i, (a, b) in enumerate(zip(out, g["gen_ids"])) if a != b), None)
        res.append({"id": g["id"], "match": out == g["gen_ids"], "first_diff": first})
        print(f"  gen {g['id']:<14} {'MATCH' if out == g['gen_ids'] else f'differs at {first}'}  {time.time()-t:.0f}s",
              flush=True)
    return res


def main(argv):
    torch.set_grad_enabled(False)
    out_path = Path(argv[argv.index("--out") + 1]) if "--out" in argv else None
    tok = spec.tokenizer()
    w = spec.Weights(cache=True)
    c = w.cfg
    rows = rows_for_check()
    max_L = 512 if "--short" in argv else None
    report = {"torch": torch.__version__, "transformers": transformers.__version__, "numpy": np.__version__,
              "threads": torch.get_num_threads(), "model": c.name,
              "modeling": ("model dir modeling_qwen3.py (A2DQwen3LMHeadModel)" if c.name == "qwen3"
                           else "model dir modeling_qwen2.py (A2DQwen2LMHeadModel)")}
    report["chat"] = check_chat(c)
    print(" chat:", report["chat"], flush=True)

    print("fp32 stock transformers", flush=True)
    m32 = load(torch.float32)
    report["mask"] = check_mask(m32, tok, c)
    print(" mask:", report["mask"], flush=True)
    report["fp32_max_abs_dlogit"], report["fp32_rows"] = compare_logits(m32, w, rows, max_L)
    if "--gen" in argv:
        gens = [json.loads(l) for l in (dllm_paths.golden_dir() / "generations.jsonl").read_text().splitlines()]
        report["fp32_gens"] = compare_gens(m32, gens, c)
    del m32

    print("float64 transformers (RMSNorm and RoPE patched to float64)", flush=True)
    patch_float64(c)
    m64 = load(torch.float64)
    report["f64_max_abs_dlogit"], report["f64_rows"] = compare_logits(m64, w, rows, max_L)
    if "--gen" in argv:
        report["f64_gens"] = compare_gens(m64, gens, c)
    print(json.dumps({k: v for k, v in report.items() if not k.endswith(("_rows", "_gens"))}, indent=1))
    if out_path:
        out_path.write_text(json.dumps(report, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
