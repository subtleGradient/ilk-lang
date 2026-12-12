#!/usr/bin/env python3
"""Ask a hosted model through `opencode run` (one sample per notation x task, default temperature).

    python3 hosted.py REV OUT.jsonl MODEL [NOTATION ...]

The prompt is the notation's system prompt, then the task with "do not use any tools". Run it from an empty
scratch directory so no project instructions are loaded. The model's own agent harness wraps the prompt, so
these answers are a reference ceiling, not a like-for-like comparison with the local runs.
"""
import json, re, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import prompts, tasks  # noqa: E402


def main(argv):
    rev, out, model = argv[:3]
    notations = argv[3:] or list(prompts.REVS[rev][1])
    with open(out, "a") as f:
        for n in notations:
            for task, tp in tasks.TASKS.items():
                p = prompts.system_prompt(rev, n) + f"\nTask (do not use any tools, just answer): {tp}"
                t0 = time.time()
                r = subprocess.run(["opencode", "run", "--archived", "-m", model, p], capture_output=True, text=True, timeout=300)
                ans = re.sub(r"\x1b\[[0-9;]*m", "", r.stdout)
                f.write(json.dumps({"rev": rev, "model": model.split("/")[-1], "params": "hosted", "quant": "",
                                    "notation": n, "task": task, "temp": -1, "seed": 0, "secs": round(time.time() - t0, 1),
                                    "answer": ans}) + "\n")
                f.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
