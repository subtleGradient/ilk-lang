"""Run one α count under the frozen v3 or v4 rule to its stop: blocks of concurrent starts, then a pooled checkpoint.

Each start is its own process and receipt (seeds-NNN.jsonl), so a preemption loses only the running block.
--budget-s is a preregistered search wall-clock budget: when exceeded at a checkpoint that would otherwise
continue, the count stops as unresolved ("cost stop").
"""

import argparse
import json
import os
import subprocess
import sys
import time
from pathlib import Path

from alpha_shape_gen_pool import allowed_counts, collect, matches_rule


HERE = Path(__file__).resolve().parent


def run_block(seeds, out, args, log):
    env = dict(os.environ, M05CORE_THREADS=str(args.threads), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    pending, running = list(seeds), []
    while pending or running:
        while pending and len(running) < args.jobs:
            seed = pending.pop(0)
            partial = out / f"partial-{seed:03d}.jsonl"
            if partial.exists():
                raise ValueError(f"unfinished search retained for inspection: {partial}")
            cmd = [args.python or sys.executable, HERE / "alpha_shape_gen_v3.py", partial, "--count", str(args.count),
                   "--seed", str(seed), "--method", args.method, "--engine", args.engine, "--fast-receipt", str(args.fast_receipt)]
            running.append((seed, partial, subprocess.Popen(cmd, env=env, stdout=log, stderr=log)))
        time.sleep(2)
        for item in list(running):
            seed, partial, proc = item
            if proc.poll() is None:
                continue
            running.remove(item)
            if proc.returncode:
                raise RuntimeError(f"start {seed} exited {proc.returncode}; partial kept")
            partial.rename(out / f"seeds-{seed:03d}.jsonl")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int)
    parser.add_argument("directory", type=Path, help="dedicated receipt directory for this count")
    parser.add_argument("--fast-receipt", type=Path, required=True)
    parser.add_argument("--method", choices=("v3", "v4"), default="v3")
    parser.add_argument("--engine", choices=("cpu", "gpu", "auto"), default="cpu")
    parser.add_argument("--jobs", type=int, default=4, help="starts at once")
    parser.add_argument("--threads", type=int, default=1, help="kernel threads per start")
    parser.add_argument("--python", help="interpreter for starts (e.g. the NVRTC venv on tosh)")
    parser.add_argument("--budget-s", type=float, help="preregistered search wall-clock budget")
    args = parser.parse_args()
    n = args.count
    if n not in allowed_counts(args.method):
        parser.error("count is neither exposed nor in a committed forecast panel")
    out = args.directory
    out.mkdir(exist_ok=True, parents=True)
    log = (out / "starts.log").open("a")
    clock = out / "search-clock.json"
    spent = json.loads(clock.read_text())["search_wall_s"] if clock.exists() else 0.0
    while True:
        runs = sorted(out.glob("seeds-*.jsonl"))
        done = len(collect(runs, [n], args.method)[0][n]) if runs else 0
        if done >= 8 and done % 4 == 0:
            checkpoint = out / f"checkpoint-{done:02d}.json"
            over = args.budget_s is not None and spent > args.budget_s
            if not checkpoint.exists():
                subprocess.run([sys.executable, HERE / "alpha_shape_gen_pool.py", checkpoint, *runs,
                                "--counts", str(n), "--method", args.method, "--verify",
                                "--fast-receipt", str(args.fast_receipt), *(["--stop-for-cost"] if over else [])],
                               check=True)
            result = json.loads(checkpoint.read_text())
            if (result["sources"] != collect(runs, [n], args.method)[1]
                    or not matches_rule(result["rule_commit"], args.method) or result.get("method") != args.method):
                raise ValueError(f"stale or different inputs for {checkpoint}")
            core, = result["cores"]
            print(f"{n} alphas, {done} starts: {core['status']} (search wall {spent:.1f} s)", flush=True)
            if core["status"] in ("restart-confirmed", "unresolved"):
                return
            if core["status"] != "needs_more_starts":
                raise RuntimeError(f"incomplete checkpoint: {core['status']}")
        next_stop = max(8, (done // 4 + 1) * 4)
        if next_stop > 4 * n:
            raise ValueError("start ceiling exceeded")
        began = time.monotonic()
        run_block(range(done, next_stop), out, args, log)
        spent += time.monotonic() - began
        clock.write_text(json.dumps(dict(search_wall_s=spent, jobs=args.jobs, threads=args.threads,
                                         engine=args.engine, method=args.method)) + "\n")


if __name__ == "__main__":
    main()
