#!/usr/bin/env python3
"""Ask small local models to write each app in each notation. Runs on tosh (never gold), stdlib only.

    python3 harness.py REV OUTDIR LLAMA_DIR MODELS_DIR [MODEL ...]

For each model: start llama-server (Vulkan, all layers on the GPU), then for every notation x task x sample
send the notation's system prompt (prompts.py) and the task prompt (tasks.py), and append the raw answer to
OUTDIR/<model>.jsonl. Samples: one at temperature 0, then two at 0.8 with seeds 1 and 2. Scoring is separate
(score.py), so raw answers can be re-scored when the checker changes.
"""
import json, os, signal, subprocess, sys, time, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prompts, tasks  # noqa: E402

MODELS = {  # name -> (gguf file, params, notes)
    "gemma3-270m": ("gemma-3-270m-it-Q8_0.gguf", "270M", "Q8_0"),
    "smollm2-360m": ("smollm2-360m-instruct-q8_0.gguf", "360M", "Q8_0"),
    "qwen2.5-0.5b": ("qwen2.5-0.5b-instruct-q4_k_m.gguf", "494M", "Q4_K_M"),
    "qwen3-0.6b": ("Qwen3-0.6B-Q8_0.gguf", "596M", "Q8_0, thinking off"),
    "llama3.2-1b": ("Llama-3.2-1B-Instruct-Q4_K_M.gguf", "1.24B", "Q4_K_M"),
    "qwen2.5-1.5b": ("qwen2.5-1.5b-instruct-q4_k_m.gguf", "1.54B", "Q4_K_M"),
    "smollm2-1.7b": ("smollm2-1.7b-instruct-q4_k_m.gguf", "1.71B", "Q4_K_M"),
}
SAMPLES = [(0.0, 0), (0.8, 1), (0.8, 2)]
PORT = 18431


def post(body):
    req = urllib.request.Request(f"http://127.0.0.1:{PORT}/v1/chat/completions", json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def wait_up(proc):
    for _ in range(240):
        if proc.poll() is not None:
            raise SystemExit(f"llama-server exited {proc.returncode}")
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{PORT}/health", timeout=2) as r:
                if json.load(r).get("status") == "ok":
                    return
        except Exception:  # noqa: BLE001 - still loading
            pass
        time.sleep(1)
    raise SystemExit("llama-server did not come up")


def main(argv):
    rev, outdir, llama, mdir = argv[:4]
    names = argv[4:] or list(MODELS)
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    server = next(Path(llama).rglob("llama-server"))
    env = dict(os.environ, LD_LIBRARY_PATH=str(server.parent))
    for name in names:
        gguf, params, quant = MODELS[name]
        log = open(out / f"{name}.server.log", "w")
        proc = subprocess.Popen(["nice", "-n", "10", str(server), "-m", str(Path(mdir) / gguf), "--port", str(PORT),
                                 "-ngl", "99", "-c", "4096", "--jinja", "-np", "1"],
                                stdout=log, stderr=subprocess.STDOUT, env=env, start_new_session=True)
        try:
            wait_up(proc)
            with open(out / f"{name}.jsonl", "a") as f:
                for notation in prompts.REVS[rev][1]:
                    sysp = prompts.system_prompt(rev, notation)
                    for task, tp in tasks.TASKS.items():
                        for temp, seed in SAMPLES:
                            user = tp + (" /no_think" if name.startswith("qwen3") else "")
                            body = {"messages": [{"role": "system", "content": sysp}, {"role": "user", "content": user}],
                                    "temperature": temp, "seed": seed, "max_tokens": 900,
                                    "chat_template_kwargs": {"enable_thinking": False}}
                            t0 = time.time()
                            try:
                                r = post(body)
                                text = r["choices"][0]["message"]["content"] or ""
                                usage = r.get("usage", {})
                            except Exception as e:  # noqa: BLE001 - record the failure as the answer
                                text, usage = f"<<harness error: {e}>>", {}
                            f.write(json.dumps({"rev": rev, "model": name, "params": params, "quant": quant,
                                                "gguf": gguf, "notation": notation, "task": task, "temp": temp,
                                                "seed": seed, "secs": round(time.time() - t0, 2), "usage": usage,
                                                "answer": text}) + "\n")
                            f.flush()
            print(name, "done", flush=True)
        finally:
            os.killpg(proc.pid, signal.SIGTERM)
            proc.wait()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
