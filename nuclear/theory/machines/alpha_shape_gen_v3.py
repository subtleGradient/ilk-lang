"""One start of the frozen v3 or v4 search: v2 seeds and acceptance with the fast-search numerics.

Writes JSONL in alpha_shape_gen.py's search format (method "v3" or "v4") so alpha_shape_gen_pool.py can pool it.
The numerics are nuclear/anytime/fastsearch_run.py's "warm" mode; the energy stays upstream M05 03af72a.
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "anytime"))

import fastsearch as fs  # noqa: E402
import fastsearch_run as fr  # noqa: E402
from alpha_shape_gen_fast import checked_attach  # noqa: E402
from alpha_shape_gen_pool import allowed_counts  # noqa: E402
from m05final_common import env_info, peak_rss_mib  # noqa: E402


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--count", type=int, required=True)
    parser.add_argument("--seed", type=int, required=True)
    parser.add_argument("--method", choices=("v3", "v4"), default="v3")
    parser.add_argument("--engine", choices=("cpu", "gpu", "auto"), default="cpu")
    parser.add_argument("--fast-receipt", type=Path, required=True,
                        help="qualified m05core receipt; accepted energies use exactly this build")
    args = parser.parse_args()
    if args.count not in allowed_counts(args.method):
        parser.error("count is neither exposed nor in a committed forecast panel")
    if not 0 <= args.seed < 4 * args.count:
        parser.error("seed outside the 4*n cap")
    begin = time.monotonic()
    fs.setup()
    # Replace the freshly built kernel with the qualified one (checked by hash) for all energies.
    backend = checked_attach(args.fast_receipt)
    with args.output.open("x", buffering=1) as out:
        def write(**data):
            data.update(wall_s=time.monotonic() - begin, rss_MiB=peak_rss_mib())
            print(json.dumps(data, allow_nan=False), file=out)

        write(environment=env_info(), backend=backend, method=args.method, mode="search", engine=args.engine,
              threads=int(os.getenv("M05CORE_THREADS", "1")), load=os.getloadavg(),
              counts=[args.count], grids=list(fr.LADDER), first_restart=args.seed, restarts=1,
              provenance="OURS optimizer numerics on UPSTREAM-EXACT E_LOCV4")
        started = time.monotonic()
        if args.method == "v4":
            import alpha_shape_gen_v4 as v4

            best = v4.run_start(args.count, args.seed, args.engine, write)
        else:
            best = fr.run_start(args.count, args.seed, "warm", args.engine, write)
        write(count=args.count, restart=args.seed, start_s=time.monotonic() - started, result=best,
              load=os.getloadavg())
        write(complete=True)
    print(args.count, args.seed, round(time.monotonic() - begin, 1), best and best["E_LOCV4"], flush=True)


if __name__ == "__main__":
    main()
