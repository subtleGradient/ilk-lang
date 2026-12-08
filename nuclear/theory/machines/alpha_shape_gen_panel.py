"""Run one alpha count to its next frozen checkpoint, or through its full start budget."""

import argparse
import json
import subprocess
import sys
from pathlib import Path

from alpha_shape_gen import EXPOSED
from alpha_shape_gen_pool import collect, matches_rule


HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("count", type=int)
    parser.add_argument("directory", type=Path, help="dedicated receipt directory for this count")
    parser.add_argument("existing", type=Path, nargs="*", help="earlier completed raw searches for this count")
    parser.add_argument("--fast-receipt", type=Path)
    parser.add_argument("--method", choices=("v1", "v2"), default="v1")
    parser.add_argument("--one-checkpoint", action="store_true")
    args = parser.parse_args()
    n = args.count
    if n not in EXPOSED:
        parser.error("replay only; forecast access is closed")
    out = args.directory
    out.mkdir(exist_ok=True, parents=True)
    runs = list(args.existing) + sorted(out.glob("seeds-*.jsonl"))
    done = len(collect(runs, [n], args.method)[0][n]) if runs else 0
    backend = ["--fast-receipt", str(args.fast_receipt)] if args.fast_receipt else []
    while True:
        if done >= 8 and done % 4 == 0:
            checkpoint = out / f"checkpoint-{done:02d}.json"
            if not checkpoint.exists():
                subprocess.run([sys.executable, HERE / "alpha_shape_gen_pool.py", checkpoint,
                                *runs, "--counts", str(n), "--method", args.method, "--verify", *backend], check=True)
            result = json.loads(checkpoint.read_text())
            # A saved checkpoint is usable only for the same immutable inputs.
            if (result["sources"] != collect(runs, [n], args.method)[1] or not matches_rule(result["rule_commit"], args.method)
                    or result.get("method", "v1") != args.method):
                raise ValueError(f"stale or different inputs for {checkpoint}")
            core, = result["cores"]
            print(f"{n} alphas, {done} starts: {core['status']}", flush=True)
            if core["status"] in ("restart-confirmed", "unresolved") or args.one_checkpoint:
                return
            if core["status"] != "needs_more_starts":
                raise RuntimeError(f"incomplete checkpoint: {core['status']}")
        next_stop = max(8, (done // 4 + 1) * 4)
        if next_stop > 4*n:
            raise ValueError("start ceiling exceeded")
        # Close each seed separately so a preemption loses at most one start.
        for seed in range(done, next_stop):
            run = out / f"seeds-{seed:03d}.jsonl"
            partial = out / f"partial-{seed:03d}.jsonl"
            if partial.exists():
                raise ValueError(f"unfinished search retained for inspection: {partial}")
            subprocess.run([sys.executable, HERE / "alpha_shape_gen.py", "search", partial,
                            "--counts", str(n), "--method", args.method, "--first-restart", str(seed), "--restarts", "1",
                            *backend], check=True)
            partial.rename(run)
            runs.append(run)
        done = next_stop


if __name__ == "__main__":
    main()
