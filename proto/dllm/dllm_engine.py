"""dllm_engine: one interface over the ways the demos can run a denoising step, so `complete`, `serve` and the
resident worker don't care which one they hold.

    e = open_engine("cpu")          # a C engine through the platform folder's manifest (dllm_ctypes), or
    e = open_engine("oracle")       # the float64 NumPy oracle (ref/spec.py over the packed weights; slow, exact)
    top, conf = e.denoise(canvas, positions)      # one bidirectional pass: top-1 id and confidence per position
    ids = e.generate(prompt, max_new, steps, block, temperature, seed)   # the whole sampler in one call, when
                                                                         # the engine has one (else None)
    e.label, e.tier, e.close()

Engines named cpu, gpu, auto, ... are the demo's names for the platform folder's routes; dllm_ctypes maps them to
the manifest's engines (the denoise family: cpu, gpu, ...; the generate family: generate, generate_gpu, ...).
"""
from __future__ import annotations

import sys
from pathlib import Path

MASK_ID, EOS_ID, PAD_ID = 151669, 151645, 151643        # <|mask|>, <|im_end|>, <|endoftext|>
STOP_IDS = (EOS_ID, PAD_ID)                              # an answer ends at <|im_end|>; a raw text at <|endoftext|>

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "ref"))


class Oracle:
    """ref/spec.py: float64 over the packed fp32 weights. About 2 s per step at L = 128 on gold; for checking."""

    def __init__(self, weights=None):
        import spec
        self.spec = spec
        self.w = spec.Packed(weights)
        self.label = f"oracle (float64 NumPy, {self.w.path.name})"
        self.tier = "oracle"
        self.engine = "oracle"

    def denoise(self, canvas, positions):
        lg = self.spec.logits_at(self.w, canvas, positions)
        top, conf, _ = self.spec.softmax_stats(lg)
        return [int(t) for t in top], [float(c) for c in conf]

    def generate(self, prompt, max_new, steps, block, temperature=0.0, seed=0):
        if temperature <= 0:
            return None                 # the shared loop does temperature 0 (and can watch it)
        out = self.spec.generate(self.w, prompt, max_new, steps, block, temperature=temperature,
                                 noise=self.spec.seeded_noise(seed))
        return out[len(prompt):]

    def close(self):
        self.w = None


# ---------------------------------------------------------------- the sampler as a loop over denoise
#_diffuse: the README's MDLM sampler as a loop over one primitive, so a demo can watch it and stop early.
# 
#     diffuse(denoise, prompt_ids, max_new, steps, block, on_step=None, stop=True) -> (gen_ids, steps_run)
# 
# denoise(canvas, positions) -> (top1 ids, confidences) at those masked positions: one bidirectional pass over the
# whole canvas (the C `denoise` column, or the oracle). The loop is spec.generate's at temperature 0 with
# low_confidence remasking: per block, the README's transfer counts; per step, the k most confident masked positions
# (ties to the lower position, as numpy's stable argsort) take their top-1 token. Blocks run left to right and a
# finished block never changes, so stopping after the block that holds the first <|im_end|> / <|endoftext|> leaves
# every token up to it exactly as the full run (`stop=False` runs every block, as the golden data did).


def check_shape(max_new: int, steps: int, block: int):
    """the README's constraints, as an error message (None when they hold)"""
    if max_new <= 0 or block <= 0 or steps <= 0:
        return "--max-new, --block and --steps must be positive"
    if max_new % block:
        return f"--max-new {max_new} must be a multiple of --block {block}"
    nb = max_new // block
    if steps % nb:
        return f"--steps {steps} must be a multiple of the number of blocks ({nb} = {max_new} / {block})"
    if steps // nb > block:
        return f"--steps {steps} is more than one per position ({nb} blocks of {block})"
    return None


def transfer_counts(n: int, steps: int) -> list:
    base, rem = divmod(n, steps)
    return [base + (1 if i < rem else 0) for i in range(steps)]


def diffuse(denoise, prompt_ids, max_new=128, steps=128, block=64, on_step=None, stop=True):
    err = check_shape(max_new, steps, block)
    if err:
        raise ValueError(err)
    P = len(prompt_ids)
    x = [int(t) for t in prompt_ids] + [MASK_ID] * max_new
    nb, spb = max_new // block, steps // (max_new // block)
    step = 0
    for b in range(nb):
        lo, hi = P + b * block, P + (b + 1) * block
        counts = transfer_counts(sum(1 for t in x[lo:hi] if t == MASK_ID), spb)
        for i in range(spb):
            pos = [p for p in range(lo, hi) if x[p] == MASK_ID]
            if not pos:
                break
            top, conf = denoise(x, pos)
            order = sorted(range(len(pos)), key=lambda j: (-float(conf[j]), j))[:counts[i]]
            for j in order:
                x[pos[j]] = int(top[j])
            if on_step:
                on_step(step, b, x[P:], [pos[j] for j in order])
            step += 1
        if stop and any(t in STOP_IDS for t in x[P:hi]):
            return x[P:hi], step
    return x[P:], step


def open_engine(name: str, weights=None):
    if name == "oracle":
        return Oracle(weights)
    import dllm_ctypes
    return dllm_ctypes.Engine(name, weights)
