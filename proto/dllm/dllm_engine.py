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

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "ref"))
import dllm_paths  # noqa: E402

# the weight set this process runs (dllm_paths.model_key: --model / $DLLM_MODEL, default qwen3); only <|mask|> differs
MODEL = dllm_paths.model_key()
MASK_ID = {"qwen3": 151669, "coder": 151665}[MODEL]      # <|mask|>
EOS_ID, PAD_ID = 151645, 151643                          # <|im_end|>, <|endoftext|> (both models)
STOP_IDS = (EOS_ID, PAD_ID)                              # an answer ends at <|im_end|>; a raw text at <|endoftext|>


class Oracle:
    """ref/spec.py: float64 over the packed fp32 weights. About 2 s per step at L = 128 on gold; for checking."""

    def __init__(self, weights=None):
        import spec
        self.spec = spec
        self.w = spec.Packed(weights)
        if self.w.cfg.MASK_ID != MASK_ID:
            raise ValueError(f"{self.w.path} holds {self.w.cfg.name} weights, but the model is {MODEL} (--model)")
        self.label = f"oracle (float64 NumPy, {self.w.path.name})"
        self.tier = "oracle"
        self.engine = "oracle"

    def denoise(self, canvas, positions):
        lg = self.spec.logits_at(self.w, canvas, positions)
        top, conf, _ = self.spec.softmax_stats(lg)
        return [int(t) for t in top], [float(c) for c in conf]

    def generate(self, prompt, max_new, steps, block, temperature=0.0, seed=0, on_step=None, stop=False):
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


# ---------------------------------------------------------------- the C engines, through the platform folder

# ---- ROUTING RESOLVER: the only code in this file that reads a platform folder's manifest or names an engine's
# library or driver. platform.toml is TOML, written by `ilk build`. dllm routes two driver families (ilk.drivers):
# denoise as cpu, <engine> and generate as generate, generate_<engine>; the demo's engine E takes both.
def _manifest(folder: Path) -> dict:
    import tomllib
    p = folder / "platform.toml"
    if not p.is_file():
        raise RuntimeError(f"{folder}: no platform.toml (not a published platform folder)")
    return tomllib.loads(p.read_text())


def routes(folder: Path, engine: str) -> dict:
    """-> {"denoise": (tier, lib path, driver, handle), "generate": (...) or None} for the demo's engine name."""
    eng = _manifest(folder).get("engine", {})
    if engine not in eng:
        raise ValueError(f"{folder.name}: no engine {engine!r} (it routes: {', '.join(eng) or 'none'})")
    gen = "generate" if engine == "cpu" else f"generate_{engine}"
    pick = lambda r: (r["tier"], folder / r["lib"], r["driver"], r.get("handle", ""))  # noqa: E731
    return {"denoise": pick(eng[engine]), "generate": pick(eng[gen]) if gen in eng else None}
# ---- END ROUTING RESOLVER


def platform_dir() -> Path:
    """The pre-built platform folder: $DLLM_BIN, or the runner's pick for this machine."""
    import os
    import subprocess
    d = os.environ.get("DLLM_BIN")
    if not d:
        runner = HERE.parent / "dllm.ilk" / "bin" / "dllm"
        d = subprocess.run([str(runner), "which"], capture_output=True, text=True, check=True).stdout.strip()
    return Path(d)


class Native:
    """A C engine from the platform folder (libdllm and its drivers, through dllm_ctypes). generate runs the
    column's own sampler a block at a time (s0 .. s1), so it can stop after the answer's block; with on_step it
    runs one step per call and reports the canvas after each."""

    def __init__(self, engine="cpu", weights=None):
        import os
        import dllm_ctypes
        import dllm_paths
        usable = os.environ.get("DLLM_ENGINES")
        if usable is not None and engine not in usable.split():
            raise ValueError(f"engine {engine!r} did not pass its self-test here (usable: {usable or 'none'})")
        self.folder = platform_dir()
        r = routes(self.folder, engine)
        den, gen = r["denoise"], r["generate"]
        if den[3] or (gen and gen[3]):
            raise NotImplementedError(f"engine {engine} takes a device handle; the demo opens CPU engines only so far")
        if gen and gen[1] != den[1]:
            raise NotImplementedError(f"engine {engine}: denoise and generate in different libraries")
        self.weights = dllm_paths.weights_file(weights)
        self.m = dllm_ctypes.Model(den[1], self.weights, denoise=den[2], generate=gen[2] if gen else "ilk_generate")
        if self.m.mask_id != MASK_ID:
            self.m.close()
            raise ValueError(f"{self.weights} has mask id {self.m.mask_id}, but the model is {MODEL} ({MASK_ID}): "
                             f"pass --model, or the matching weights")
        self.has_generate = gen is not None
        self.engine, self.tier = engine, den[0]
        self.label = f"{engine} on {den[0]} ({self.folder.name})"

    def denoise(self, canvas, positions):
        import numpy as np
        lo, hi = min(positions), max(positions) + 1
        top, conf, _, _ = self.m.denoise(np.asarray(canvas, np.int32), lo, hi)
        return [int(top[p - lo]) for p in positions], [float(conf[p - lo]) for p in positions]

    def generate(self, prompt, max_new, steps, block, temperature=0.0, seed=0, on_step=None, stop=False):
        """-> the generated ids (all max_new unless stop cut it after the answer's block), or None (the caller's
        loop over denoise) when this engine has no generate driver."""
        import numpy as np
        if not self.has_generate:
            return None
        if temperature > 0:
            raise ValueError("temperature > 0: the C sampler is temperature 0 only (the Gumbel sampler is not a "
                             "column yet); use --engine oracle for a seeded sample")
        P = len(prompt)
        x = np.array(list(prompt) + [MASK_ID] * max_new, np.int32)
        nb = max_new // block
        spb = steps // nb
        self.steps_run = 0
        for b in range(nb):
            for s0, s1 in ([(s, s + 1) for s in range(b * spb, (b + 1) * spb)] if on_step else
                           [(b * spb, (b + 1) * spb)]):
                before = x.copy() if on_step else None
                self.m.generate_canvas(x, P, steps, block, s0, s1)
                self.steps_run = s1
                if on_step:
                    on_step(s0, b, x[P:].tolist(), [int(p) for p in np.flatnonzero(x != before)])
            if stop and any(int(t) in STOP_IDS for t in x[P:P + (b + 1) * block]):
                return x[P:P + (b + 1) * block].tolist()
        return x[P:].tolist()

    def close(self):
        if self.m:
            self.m.close()
            self.m = None


def open_engine(name: str, weights=None):
    if name == "oracle":
        return Oracle(weights)
    return Native(name, weights)
