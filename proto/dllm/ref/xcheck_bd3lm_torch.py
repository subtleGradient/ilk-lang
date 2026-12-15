"""Independent check of the BD3LM section of proto/dllm/ref/spec.py against transformers + torch running the model
dir's own A2D modeling code (modeling_qwen3.py, trust_remote_code, sdpa) and the model README's BD3LM generate()
(copied verbatim below, batch 1). Same venv and host as xcheck_torch.py (tosh):

    DLLM_MODEL_DIR=<BD3LM copy> DLLM_BD3LM_MODEL_DIR=<BD3LM copy> \\
        python -I proto/dllm/ref/xcheck_bd3lm_torch.py [--gen] [--out FILE]

  1. mask:   the 4-D boolean staircase mask built by the README reaches every decoder layer unchanged (it is 4-D, so
             the A2D forward passes it through; the shipped file's BlockMask = torch.Tensor fallback only matters
             for 2-D padding masks), and it equals spec.staircase_mask. Behaviour: in a staircase pass, changing a
             token of the last block leaves the earlier blocks' logits exactly unchanged and moves its own block's.
  2. steps:  for every item of golden/bd3lm/steps.jsonl: torch prefix pass (staircase, use_cache) then the block
             pass with a deepcopy of the cache (README), logits over the full vocabulary at the masked rows, against
             the oracle (cache "incremental"). Stock fp32, and float64 with RMSNorm/RoPE patched to float64.
  3. --gen:  README generate() in fp32 and float64 against golden/bd3lm/generations.jsonl, token for token. For
             items with stop "block" the <|im_end|> check runs after the block instead of after each step (the
             framework's rule); "readme" items run the README verbatim.
"""
from __future__ import annotations

import copy
import json
import math
import sys
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
import transformers

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import dllm_paths  # noqa: E402
import spec  # noqa: E402
import xcheck_torch as X  # noqa: E402

G = dllm_paths.BD3LM_GOLDEN


# ---------------------------------------------------------------- README BD3LM sampler (verbatim)

def add_gumbel_noise(logits, temperature):
    if temperature == 0:
        return logits
    logits = logits.to(torch.float64)
    noise = torch.rand_like(logits, dtype=torch.float64)
    g = (-torch.log(noise)) ** temperature
    return logits.exp() / g


def get_num_transfer_tokens(mask_index, steps):
    mask_num = mask_index.sum(dim=1, keepdim=True)
    base = mask_num // steps
    rem = mask_num % steps
    out = torch.zeros(mask_num.size(0), steps, device=mask_index.device, dtype=torch.long) + base
    for i in range(mask_num.size(0)):
        out[i, : rem[i]] += 1
    return out


def build_staircase_attention_mask(x, block_size, pad_id):
    B, T = x.shape
    device = x.device

    valid = x != pad_id
    pos_raw = torch.cumsum(valid.long(), dim=-1)
    position_ids = torch.where(valid, pos_raw - 1, torch.zeros_like(pos_raw)).long()

    col = torch.arange(T, device=device)
    block_ids = (col // block_size).view(1, T).expand(B, T)
    block_ids = torch.where(valid, block_ids, torch.full_like(block_ids, -1))

    q = block_ids.view(B, 1, T, 1)
    k = block_ids.view(B, 1, 1, T)
    attn = (k <= q) & (q >= 0) & (k >= 0)

    return attn, position_ids


def diffusion_step_block(logits, x_block, mask_block, num_transfer, temperature, remasking):
    B, L, _ = logits.shape
    if not mask_block.any():
        return x_block

    noisy = add_gumbel_noise(logits, temperature)
    x0 = noisy.argmax(dim=-1)

    if remasking == "low_confidence":
        p = F.softmax(logits, dim=-1)
        conf = p.gather(-1, x0.unsqueeze(-1)).squeeze(-1)
    elif remasking == "random":
        conf = torch.rand((B, L), device=logits.device)
    else:
        raise ValueError(remasking)

    x0 = torch.where(mask_block, x0, x_block)
    neg_inf = torch.full_like(conf, -float("inf"))
    conf = torch.where(mask_block, conf, neg_inf)

    commit = torch.zeros_like(x_block, dtype=torch.bool)
    for i in range(B):
        k = int(num_transfer[i].item())
        if k > 0:
            valid = (conf[i] > -float("inf")).sum().item()
            k = min(k, valid)
            _, idx = torch.topk(conf[i], k)
            commit[i, idx] = True

    out = x_block.clone()
    out[commit] = x0[commit]
    return out


class Tok:
    """The three tokenizer attributes the README generate() reads."""
    mask_token_id, pad_token_id, eos_token_id = spec.MASK_ID, spec.PAD_ID, spec.EOS_ID


@torch.no_grad()
def generate(model, tokenizer, prompt, steps=128, max_new_tokens=128, block_size=32, temperature=0.0, cfg_scale=0.0,
             remasking="low_confidence", stop_after_block=False):
    # the one change to the README: stop_after_block=True moves the <|im_end|> check from after every step to after
    # the block (the dllm framework BD3LMSampler's rule; spec.bd3lm_generate stop="block")
    device = model.device
    mask_id = tokenizer.mask_token_id
    pad_id = tokenizer.pad_token_id
    if pad_id is None:
        pad_id = tokenizer.eos_token_id if tokenizer.eos_token_id is not None else tokenizer.mask_token_id

    if isinstance(prompt, torch.Tensor):
        x = prompt.to(device).long()
    else:
        if isinstance(prompt[0], (list, tuple)):
            max_len = max(len(p) for p in prompt)
            x = torch.full((len(prompt), max_len), pad_id, device=device, dtype=torch.long)
            for i, p in enumerate(prompt):
                x[i, : len(p)] = torch.tensor(p, device=device)
        else:
            x = torch.tensor(prompt, device=device).long()
    if x.dim() == 1:
        x = x.unsqueeze(0)

    B = x.size(0)
    finished = torch.zeros(B, dtype=torch.bool, device=device)

    num_blocks = math.ceil(max_new_tokens / block_size)
    steps_per_block = math.ceil(steps / num_blocks)
    generated = 0

    while generated < max_new_tokens:
        if finished.all():
            break
        T_prefix = x.size(1)
        offset = T_prefix % block_size
        room = block_size if offset == 0 else block_size - offset
        cur_len = min(room, max_new_tokens - generated)
        if cur_len <= 0:
            break

        attn_pfx, pos_pfx = build_staircase_attention_mask(x, block_size, pad_id)

        out = model(x, attention_mask=attn_pfx, position_ids=pos_pfx, use_cache=True)
        cond_past = out.past_key_values

        if cfg_scale > 0:
            un_x = x.clone()
            un_x[:] = mask_id
            out_un = model(un_x, attention_mask=attn_pfx, position_ids=pos_pfx, use_cache=True)
            uncond_past = out_un.past_key_values
        else:
            uncond_past = None

        block = torch.full((B, cur_len), mask_id, device=device, dtype=torch.long)
        block[finished] = pad_id
        x = torch.cat([x, block], dim=1)
        T_total = x.size(1)

        block_mask = x[:, -cur_len:] == mask_id
        num_transfer = get_num_transfer_tokens(block_mask, steps_per_block)
        eff_steps = num_transfer.size(1)

        full_attn, full_pos = build_staircase_attention_mask(x, block_size, pad_id)
        attn_blk = full_attn[:, :, T_prefix:T_total, :]
        pos_blk = full_pos[:, T_prefix:T_total]

        for t in range(eff_steps):
            x_blk = x[:, T_prefix:T_total]
            m_blk = x_blk == mask_id

            cond_logits = model(
                x_blk, attention_mask=attn_blk, position_ids=pos_blk,
                past_key_values=copy.deepcopy(cond_past), use_cache=False
            ).logits

            logits = cond_logits
            if cfg_scale > 0:
                un_logits = model(
                    x_blk, attention_mask=attn_blk, position_ids=pos_blk,
                    past_key_values=copy.deepcopy(uncond_past), use_cache=False
                ).logits
                logits = un_logits + (cfg_scale + 1.0) * (cond_logits - un_logits)

            x_blk_new = diffusion_step_block(
                logits, x_blk, m_blk, num_transfer[:, t], temperature, remasking
            )
            x[:, T_prefix:T_total] = x_blk_new
            if tokenizer.eos_token_id is not None and not stop_after_block:
                finished |= (x_blk_new == tokenizer.eos_token_id).any(dim=1)
            if finished.all():
                break

        if stop_after_block and tokenizer.eos_token_id is not None:
            finished |= (x[:, T_prefix:T_total] == tokenizer.eos_token_id).any(dim=1)
        generated += cur_len
        if finished.all():
            break

    return x


# ---------------------------------------------------------------- checks

def load(dtype):
    X._allow_dllm_import()
    m = transformers.AutoModelForMaskedLM.from_pretrained(str(dllm_paths.bd3lm_model_dir()), dtype=dtype,
                                                          trust_remote_code=True, attn_implementation="sdpa")
    return m.eval()


def check_mask(model, tok):
    ids = spec.encode_text(tok, "The quick brown fox jumps over the lazy dog, and then it ran far away")[:14]
    bs = 4
    x = torch.tensor([ids])
    attn, pos = build_staircase_attention_mask(x, bs, spec.PAD_ID)
    seen = []
    hooks = [lyr.register_forward_pre_hook(lambda mod, a, kw: seen.append(kw.get("attention_mask")), with_kwargs=True)
             for lyr in model.model.layers]
    with torch.no_grad():
        a = model(x, attention_mask=attn, position_ids=pos).logits[0]
    for h in hooks:
        h.remove()
    ids2 = ids[:-1] + [tok.token_to_id("Hello")]          # change the last token: its block is 12..13
    with torch.no_grad():
        b = model(torch.tensor([ids2]), attention_mask=attn, position_ids=pos).logits[0]
    allowed, opos = spec.staircase_mask(ids, bs)
    m = seen[0]
    return {"mask_type": type(m).__name__, "mask_dtype": str(m.dtype), "mask_shape": list(m.shape),
            "reaches_layers_unchanged": all(s is attn or torch.equal(s, attn) for s in seen) and len(seen) == spec.NL,
            "equals_spec_staircase": bool(np.array_equal(m[0, 0].numpy(), allowed)),
            "positions_equal_spec": bool(np.array_equal(pos[0].numpy(), opos)),
            "earlier_blocks_change_when_last_block_changes": float((a[:12] - b[:12]).abs().max()),
            "last_block_change": float((a[12:] - b[12:]).abs().max())}


def torch_step_logits(model, item):
    x = torch.tensor([item["ids"]])
    T0, T1 = item["T0"], item["T1"]
    full_attn, full_pos = build_staircase_attention_mask(x, item["block_size"], spec.PAD_ID)
    pfx = x[:, :T0]
    attn_pfx, pos_pfx = build_staircase_attention_mask(pfx, item["block_size"], spec.PAD_ID)
    with torch.no_grad():
        past = model(pfx, attention_mask=attn_pfx, position_ids=pos_pfx, use_cache=True).past_key_values
        lg = model(x[:, T0:T1], attention_mask=full_attn[:, :, T0:T1, :], position_ids=full_pos[:, T0:T1],
                   past_key_values=copy.deepcopy(past), use_cache=False).logits[0]
    return lg[[r - T0 for r in item["masked"]]].double().numpy()


def compare_steps(model, w, items):
    worst, res = 0.0, []
    for it in items:
        t = torch_step_logits(model, it)
        x = np.array(it["ids"])
        allowed, pos = spec.staircase_mask(x, it["block_size"])
        bc = spec.BlockCache(it["block_size"])
        bc.extend(w, x, (it["T0"] // it["block_size"]) * it["block_size"], allowed, pos)
        past = bc.extend(w, x, it["T0"], allowed, pos)
        o = spec.bd3lm_block_logits(w, x, it["T0"], it["T1"], it["masked"], allowed, pos, "incremental", past)
        d = float(np.abs(t - o).max())
        same = bool((t.argmax(-1) == o.argmax(-1)).all())
        worst = max(worst, d)
        res.append({"id": it["id"], "T0": it["T0"], "T1": it["T1"], "masked": len(it["masked"]), "max_abs_dlogit": d,
                    "top1_same": same})
        print(f"  step {it['id']:<18} max|dlogit| {d:.3e} top1 {'same' if same else 'DIFF'}", flush=True)
    return worst, res


def compare_gens(model, gens):
    res = []
    for g in gens:
        t = time.time()
        x = generate(model, Tok, g["prompt_ids"], steps=g["steps"], max_new_tokens=g["max_new_tokens"],
                     block_size=g["block_size"], stop_after_block=g["stop"] == "block")
        out = x[0, len(g["prompt_ids"]):].tolist()
        first = next((i for i, (a, b) in enumerate(zip(out, g["gen_ids"])) if a != b), None)
        ok = out == g["gen_ids"]
        res.append({"id": g["id"], "match": ok, "first_diff": first, "len": len(out), "golden_len": len(g["gen_ids"])})
        verdict = "MATCH" if ok else f"differs at {first} (len {len(out)} vs {len(g['gen_ids'])})"
        print(f"  gen {g['id']:<14} {verdict}  {time.time() - t:.0f}s", flush=True)
    return res


def main(argv):
    torch.set_grad_enabled(False)
    out_path = Path(argv[argv.index("--out") + 1]) if "--out" in argv else None
    tok = spec.tokenizer()
    items = [json.loads(l) for l in (G / "steps.jsonl").read_text().splitlines()]
    report = {"torch": torch.__version__, "transformers": transformers.__version__, "numpy": np.__version__,
              "threads": torch.get_num_threads(), "flex_attention_available":
              bool(transformers.utils.is_torch_flex_attn_available()),
              "modeling": "BD3LM model dir modeling_qwen3.py (A2DQwen3LMHeadModel), sdpa; README generate() verbatim"}
    w = spec.Weights(dllm_paths.bd3lm_model_dir(), cache=True)
    gens = [json.loads(l) for l in (G / "generations.jsonl").read_text().splitlines()] if "--gen" in argv else []
    if "--only" in argv:      # --only id,id: just these generations (and no step items)
        only = set(argv[argv.index("--only") + 1].split(","))
        gens = [g for g in gens if g["id"] in only]
        items = []

    print("fp32 stock transformers", flush=True)
    m32 = load(torch.float32)
    report["mask"] = check_mask(m32, tok)
    print(" mask:", report["mask"], flush=True)
    report["fp32_max_abs_dlogit"], report["fp32_steps"] = compare_steps(m32, w, items)
    if gens:
        report["fp32_gens"] = compare_gens(m32, gens)
    del m32

    print("float64 transformers (RMSNorm and RoPE patched to float64)", flush=True)
    X.patch_float64()
    m64 = load(torch.float64)
    report["f64_max_abs_dlogit"], report["f64_steps"] = compare_steps(m64, w, items)
    if gens:
        report["f64_gens"] = compare_gens(m64, gens)
    print(json.dumps({k: v for k, v in report.items() if not k.endswith(("_steps", "_gens"))}, indent=1))
    if out_path:
        out_path.write_text(json.dumps(report, indent=1) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
