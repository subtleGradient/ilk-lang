#!/usr/bin/env python3
"""The A-006 runs on tosh, one after another, beside the campaign's loop (which comes first).

    python elastic/m3e_queue.py gpu|cpu [--data ~/amtflow-data/m3e]

GPU rules: one job at a time under the campaign's GPU lock, at most 14 minutes per hold (run.py checkpoints on SIGTERM and the job is
resumed later), the lock left free after each hold for at least as long as it was held, 2 h of holding in total, nothing started that
could end after 06:00. Every hold is logged in DATA/holds.jsonl. A run that stopped with a result is not run again."""
import fcntl
import json
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
HOLD, TOTAL, END = 14 * 60, 2 * 3600, 6.0
run = lambda ic, N, v="", tier="sweep", pair=None, stage="S1": (f"{ic}.M3e.R1.A2.N{N}.s0{v}", tier, pair and f"{pair}.M3e.R1.A2.N{N}.s0", stage)
GPU = [run("n", 144), run("p", 144), run("p_med", 144), run("p_med", 144, ".box4.005514"), run("n", 144, ".chaos", pair="n"), run("p", 144, ".chaos", pair="p"),
       run("n_bar", 144, pair="n"), run("p_bar", 144, pair="p"), run("n", 192, tier="hero"), run("p", 192, tier="hero")]
CPU = [run("n", 96, stage="S0"), run("p", 96, stage="S0")]


def clock():
    """hours since midnight, negative in the evening before"""
    t = time.localtime()
    h = t.tm_hour + t.tm_min / 60
    return h - 24 if h > 12 else h


def main():
    kind = sys.argv[1]
    data = Path(sys.argv[sys.argv.index("--data") + 1] if "--data" in sys.argv else "~/amtflow-data/m3e").expanduser()
    for d in ("status", "logs", "streams", "ckpt"):
        (data / d).mkdir(parents=True, exist_ok=True)
    book = data / "holds.jsonl"
    say = lambda *a: print(time.strftime("%T"), *a, flush=True)
    env = dict(os.environ, AMTFLOW_COMMIT=(HERE.parents[2] / "COMMIT").read_text().strip(), AMTFLOW_GPULOCK="held", PYTHONUNBUFFERED="1")
    if kind == "cpu":
        env["AMTFLOW_DEVICE"] = "cpu"
    todo, tries = list(GPU if kind == "gpu" else CPU), {}
    while todo:
        rid, tier, pair, stage = todo[0]
        used = sum(json.loads(q)["held_s"] for q in book.read_text().splitlines()) if book.exists() else 0.0
        if kind == "gpu" and (used > TOTAL - 120 or clock() + HOLD / 3600 > END):
            say(f"stop: {used / 60:.0f} GPU-minutes used, {len(todo)} runs left:", *[q[0] for q in todo]); return
        lock = None
        if kind == "gpu":
            lock = open(Path("~/ilk-lanes/amtflow-env/gpu.lock").expanduser(), "a")
            fcntl.flock(lock, fcntl.LOCK_EX)
            if clock() + HOLD / 3600 > END:
                say("stop: the lock came too late"); return
        t = time.time()
        cmd = [sys.executable, str(HERE / "m3e.py"), rid, "--t-end", "10", "--cfl", "0.4", "--keep-going", "--tier", tier, "--stage", stage, "--data", str(data)] + (["--pair-with", pair] if pair else [])
        with open(data / "logs" / f"{rid}.log", "a") as log:
            p = subprocess.Popen(["nice", "-n", "10" if kind == "gpu" else "15", *cmd], stdout=log, stderr=subprocess.STDOUT, env=env, pass_fds=(lock.fileno(),) if lock else ())
            try:
                code = p.wait(min(HOLD, TOTAL - used) if kind == "gpu" else None)
            except subprocess.TimeoutExpired:
                p.terminate()                                # nice execs python, so p is the run itself: it checkpoints and exits 75
                try:
                    code = p.wait(60)
                except subprocess.TimeoutExpired:
                    p.kill(); code = p.wait()
        held = time.time() - t
        if lock:
            fcntl.flock(lock, fcntl.LOCK_UN); lock.close()
            with open(book, "a") as f:
                f.write(json.dumps(dict(run=rid, start=time.strftime("%FT%T", time.localtime(t)), held_s=round(held, 1), exit=code)) + "\n")
        say(rid, f"exit {code}, {held / 60:.1f} min")
        tries[rid] = tries.get(rid, 0) + 1
        if code != 75 or tries[rid] >= 4:
            todo.pop(0)
        if lock:
            time.sleep(held + 5)
    say("all done")


if __name__ == "__main__":
    main()
