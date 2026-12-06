#!/usr/bin/env python3
# demo: text by masked diffusion. ARGS: "PROMPT" [--raw] [--max-new N] [--steps N] [--block B] [--watch] [--engine E]
"""complete: Qwen3-0.6B MDLM answers a prompt; the answer's masks resolve a few at a time, most confident first.

    bin/dllm complete "PROMPT"            the chat template on (the model is a chat fine-tune), stop at <|im_end|>
    bin/dllm complete --raw "TEXT"        plain completion: TEXT as it is, no template (see the README: it degenerates)
    bin/dllm complete - < prompt.txt      the prompt from stdin
    bin/dllm complete --golden [ID ...]   run the oracle's golden prompts and compare token for token

--model coder runs the Qwen2.5-Coder-0.5B-Instruct MDLM weights (its tokenizer, chat template and golden data).
Flags: --max-new N (default 128) new positions, in blocks of --block B (64) filled left to right; --steps N (128)
denoising steps in all (the README's: steps a multiple of the blocks, one token per step by default);
--temperature T --seed S (T > 0 needs an engine with its own sampler); --engine cpu|gpu|auto|oracle (default: the
first usable of auto, cpu; oracle is the float64 NumPy reference, minutes per answer); --watch redraws the block as
its masks resolve; --system TEXT (the chat system message; "" leaves it out); --ids prints the token ids as JSON;
--no-stop fills every block even after the answer ended; --no-worker never uses a `bin/dllm serve` worker.
--chat is accepted and is the default.

It reports the new tokens per second and the time per step. A running `bin/dllm serve` worker for the same engine,
platform folder and weights does the work with its weights already loaded ("via worker").
"""
import os
import sys

for _i, _a in enumerate(sys.argv):                 # --model NAME: the weight set, for every module below (DLLM_MODEL)
    if _a == "--model" or _a.startswith("--model="):
        os.environ["DLLM_MODEL"] = _a.split("=", 1)[1] if "=" in _a else sys.argv[_i + 1]
        del sys.argv[_i:_i + (1 if "=" in _a else 2)]
        break

if "DLLM_BIN" not in os.environ and "--engine=oracle" not in sys.argv and not (
        "--engine" in sys.argv and sys.argv[sys.argv.index("--engine") + 1:][:1] == ["oracle"]):
    runner = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bin", "dllm")
    os.execv(runner, [runner, "complete", *sys.argv[1:]])

import argparse  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import time  # noqa: E402
import unicodedata  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent.parent / "dllm"))
import _text  # noqa: E402
import dllm_paths  # noqa: E402
import dllm_resident as resident  # noqa: E402

usable = os.environ.get("DLLM_ENGINES", "").split()
# the demo's engines are the denoise family's (cpu, gpu, auto, ...); generate_* rides along with each
choices = [e for e in usable if not e.startswith("generate")] + ["oracle"]
ap = argparse.ArgumentParser(prog="complete", description=__doc__.split("\n")[0],
                             formatter_class=argparse.RawDescriptionHelpFormatter, epilog=__doc__.split("\n", 1)[1])
ap.add_argument("prompt", nargs="?", help="the prompt; - reads stdin")
ap.add_argument("--raw", action="store_true", help="no chat template: complete the text as it is")
ap.add_argument("--chat", action="store_true", help="the chat template (the default; kept for the task's spelling)")
ap.add_argument("--system", default=_text.SYSTEM)
ap.add_argument("--max-new", type=int, default=128)
ap.add_argument("--steps", type=int)
ap.add_argument("--block", type=int, default=64)
ap.add_argument("--temperature", type=float, default=0.0)
ap.add_argument("--seed", type=int, default=0)
ap.add_argument("--engine", choices=choices)
ap.add_argument("--watch", action="store_true")
ap.add_argument("--ids", action="store_true")
ap.add_argument("--no-stop", action="store_true")
ap.add_argument("--no-worker", action="store_true")
ap.add_argument("--golden", nargs="*", metavar="ID")
a = ap.parse_args()
if a.raw and a.chat:
    ap.error("--raw and --chat contradict each other")
engine = a.engine or next((e for e in ("auto", "cpu") if e in usable), None)
if engine is None:
    ap.error(f"no usable engine here (DLLM_ENGINES={' '.join(usable) or 'none'}); --engine oracle runs the reference")
steps = a.steps if a.steps is not None else a.max_new      # the README's default: one token per step
tok = _text.Tokenizer()


# ---------------------------------------------------------------- one model for all of this process's completions

class Local:
    def __init__(self):
        self.r = None

    def complete(self, req, on_step=None):
        if self.r is None:
            t = time.perf_counter()
            self.r = resident.Resident(engine, idle=None)
            self.r.preload()
            print(f"[loaded {engine} in {time.perf_counter() - t:.1f} s]", file=sys.stderr)
        return self.r.complete(req, on_step)


worker = None if a.no_worker else resident.connect(engine)
model = worker or Local()
via = " via worker" if worker else ""


# ---------------------------------------------------------------- watching the masks resolve

def piece(t: int) -> str:
    return "░" if t == _text.MASK_ID else tok.decode([t])


class Watch:
    """Redraws the answer in place (a terminal), or prints one line per step (a pipe)."""

    def __init__(self):
        self.tty = sys.stdout.isatty()
        self.lines = 0
        self.t0 = time.perf_counter()

    def _rows(self, s: str) -> int:
        cols = max(shutil.get_terminal_size().columns, 20)
        n = 0
        for line in s.split("\n"):
            w = sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in line)
            n += max(1, -(-w // cols))
        return n

    def __call__(self, step, block, canvas, committed):
        if not self.tty:
            print(f"step {step:4d} block {block}: " + " ".join(f"{p}={piece(canvas[p - P])!r}" for p in committed),
                  flush=True)
            return
        upto = (block + 1) * a.block
        text = "".join(piece(t) for t in canvas[:upto])
        dt = time.perf_counter() - self.t0
        frame = f"{text}\n\x1b[2m[step {step + 1}, block {block + 1}, {dt:.1f} s]\x1b[0m"
        out = (f"\x1b[{self.lines - 1}F" if self.lines > 1 else "\r") + "\x1b[J" + frame
        sys.stdout.write(out)
        sys.stdout.flush()
        self.lines = self._rows(frame)

    def done(self):
        if self.tty and self.lines:
            sys.stdout.write((f"\x1b[{self.lines - 1}F" if self.lines > 1 else "\r") + "\x1b[J")
            sys.stdout.flush()


def complete(prompt_ids, watch=False):
    req = {"prompt_ids": prompt_ids, "max_new": a.max_new, "steps": steps, "block": a.block,
           "temperature": a.temperature, "seed": a.seed, "stop": not a.no_stop, "watch": watch}
    w = Watch() if watch else None
    try:
        res = model.complete(req, w)
    finally:
        if w:
            w.done()
    return res


def report(res, n_new):
    s = res["seconds"]
    print(f"[{n_new} tokens in {s:.2f} s: {n_new / s:.2f} tokens/s, {s / max(res['steps'], 1) * 1e3:.0f} ms/step "
          f"over {res['steps']} steps; {res['label']}, {res['path']}{via}]", file=sys.stderr)


# ---------------------------------------------------------------- golden: the oracle's prompts, token for token

if a.golden is not None:
    rows = [json.loads(l) for l in (dllm_paths.golden_dir() / "generations.jsonl").read_text().splitlines()]
    if a.golden:
        unknown = set(a.golden) - {r["id"] for r in rows}
        if unknown:
            ap.error(f"no golden generation {sorted(unknown)}; there are {[r['id'] for r in rows]}")
        rows = [r for r in rows if r["id"] in a.golden]
    bad = 0
    for r in rows:
        prompt_ids = tok.encode(_text.chat(r["prompt"]) if r["chat_template"] else r["prompt"])
        if prompt_ids != r["prompt_ids"]:
            print(f"{r['id']}: FAIL the prompt tokenizes differently from the oracle's"); bad += 1
            continue
        a.max_new, steps, a.block, a.temperature = r["max_new_tokens"], r["steps"], r["block_size"], 0.0
        res = complete(prompt_ids)
        got, want = res["gen_ids"], r["gen_ids"]
        if not a.no_stop:                       # compare through the answer's end (all of it with --no-stop)
            want = _text.answer(want)
            got = _text.answer(got)
        first = next((i for i, (x, y) in enumerate(zip(got, want)) if x != y), None)
        ok = got == want
        bad += not ok
        how = "match" if ok else (f"FAIL first difference at new token {first}" if first is not None
                                  else f"FAIL lengths {len(got)} vs {len(want)}")
        print(f"{r['id']:14s} {'ok  ' if ok else ''}{how}: {len(want)} tokens, {res['seconds']:.1f} s "
              f"({res['seconds'] / max(res['steps'], 1) * 1e3:.0f} ms/step, {res['steps']} steps), min conf margin "
              f"{r['min_conf_margin']:.1e}  {tok.decode(got)[:60]!r}", flush=True)
    print(f"{len(rows) - bad}/{len(rows)} golden generations reproduced on {engine}{via}")
    sys.exit(1 if bad else 0)


# ---------------------------------------------------------------- one prompt

if a.prompt is None:
    ap.error("a prompt (or - for stdin, or --golden)")
text = sys.stdin.read() if a.prompt == "-" else a.prompt
prompt_ids = tok.encode(text if a.raw else _text.chat(text, a.system))
P = len(prompt_ids)
if a.watch and a.temperature > 0:
    ap.error("--watch shows the temperature-0 loop; drop --temperature")
try:
    res = complete(prompt_ids, watch=a.watch)
except ValueError as e:
    sys.exit(f"complete: {e}")
gen = _text.answer(res["gen_ids"]) if not a.no_stop else res["gen_ids"]
body = gen[:-1] if gen and gen[-1] in _text.STOP_IDS and not a.no_stop else gen
if a.ids:
    print(json.dumps({"prompt_ids": prompt_ids, "gen_ids": gen}))
else:
    print(tok.decode(body), flush=True)
report(res, len(gen))
