"""No-model seed screen for the M05 alpha-centre search. Provenance: OURS (screen, accounting); M05 03af72a energy.

  seedscreen.py screen --count N OUT.json            score v2 seeds OFFSET.. at Euler order 10 on the GPU (FP32),
                                                     confirm the best in double (m05core), keep 8 diverse ones
  seedscreen.py search --count N --seed S OUT.jsonl  one frozen v4 start (alpha_shape_gen_v4.run_start, unchanged)
                                                     from v2 seed S, then the frozen pool fine check
  seedscreen.py batch DIR --receipt R --jobs J SPEC...   SPEC = screen:N | pair:N:K (K screened and K plain starts,
                                                     interleaved) | top:N:K (screened only)

A screened start is the ordinary v2 seed of a higher index, so the v4 code runs unmodified.
"""
import time

T0 = time.monotonic()

import argparse  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
from concurrent.futures import ThreadPoolExecutor  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[0] / "theory/machines"))

COUNTS = (4, 5, 6, 7, 8, 9, 10, 13, 14)     # exposed; nothing else is ever generated
OFFSET = 1000                               # earlier work used seeds < 128
SAMPLES = 4096
CONFIRM = 32
KEEP = 8
DIVERSE = 0.15                              # fm rms of sorted pair distances (as diffseed)
ORDERS = (10, 10, 10)


def signature(x):
    import numpy as np
    r = np.linalg.norm(x[:, None] - x[None], axis=-1)
    return np.sort(r[np.triu_indices(len(x), 1)])


def attach(receipt):
    import fastsearch as fs
    from alpha_shape_gen_fast import checked_attach
    fs.setup()
    return checked_attach(receipt)


def screen(args):
    import numpy as np
    import fastsearch_gpu as fg
    from alpha_shape_gen import evaluate
    from alpha_shape_gen_v2 import family, start_points
    from fastsearch_records import records
    from m05final_common import env_info, peak_rss_mib

    n, gpe = args.count, fg.gpe
    backend = attach(args.fast_receipt)
    gpu = fg.Gpu("metal" if sys.platform == "darwin" else "cuda")
    rm, logw = gpu.grid(ORDERS)
    con = gpe.constants(gpu.m05, gpu.eng, gpu.ie, n)
    # tosh's card is shared with the v4 validation: stay small
    memory = 4e8 if sys.platform != "darwin" else 1.2e9
    size = max(1, min(256, int(memory // ((2 * n * n + 3 * n + 12) * 4 * len(logw)))))
    setup_s = time.monotonic() - T0
    seeds = np.arange(OFFSET, OFFSET + args.samples)
    energy = np.full(len(seeds), np.inf)
    seconds = dict(seeds=0.0, records=0.0, gpu=0.0)
    batches = []
    for a in range(0, len(seeds), size):
        t = time.monotonic()
        pts = np.array([start_points(n, int(s)) for s in seeds[a:a + size]])
        t1 = time.monotonic()
        recs, logdet = records(gpu.m05, gpu.eng, pts)
        t2 = time.monotonic()
        tail, en, _ = gpu.backend.run(n, recs, rm, logw, con)
        with np.errstate(all="ignore"):
            e = gpe.reduce(logdet, logw, tail, en)[:, 2]
        t3 = time.monotonic()
        energy[a:a + len(e)] = np.where(np.isfinite(e), e, np.inf)
        seconds["seeds"] += t1 - t
        seconds["records"] += t2 - t1
        seconds["gpu"] += t3 - t2
        batches.append((len(e), t3 - t))
    score_s = time.monotonic() - T0 - setup_s

    def double(index):
        try:
            return evaluate(start_points(n, int(seeds[index])), ORDERS[0])["E_LOCV4"]
        except (ArithmeticError, np.linalg.LinAlgError):
            return float("inf")

    t = time.monotonic()
    top = [int(i) for i in np.argsort(energy, kind="stable")[:CONFIRM]]
    exact = {i: double(i) for i in top}
    chosen, sigs = [], []
    for i in sorted(top, key=lambda i: (exact[i], i)):
        sig = signature(start_points(n, int(seeds[i])))
        if all(np.sqrt(np.mean((sig - other) ** 2)) > DIVERSE for other in sigs):
            chosen.append(i)
            sigs.append(sig)
        if len(chosen) == KEEP:
            break
    confirm_s = time.monotonic() - t
    wall_s = time.monotonic() - T0
    # Fidelity sample and the plain arm's seeds: diagnostics, not part of the screen's cost.
    sample = [int(i) for i in np.random.default_rng(n).choice(len(seeds), 32, replace=False)]
    rec = dict(
        count=n, offset=OFFSET, samples=len(seeds), orders=list(ORDERS), rotations=len(logw), batch=size,
        backend=backend, device=gpu.backend.name, environment=env_info(), load=os.getloadavg(),
        threads=int(os.getenv("M05CORE_THREADS", "1")),
        setup_s=setup_s, score_s=score_s, seconds=seconds, confirm_s=confirm_s, confirm_evals=len(top),
        wall_s=wall_s, peak_rss_MiB=peak_rss_mib(),
        E_fp32=[float(e) for e in energy], families=[family(int(s)) for s in seeds],
        top=[dict(seed=int(seeds[i]), fp32=float(energy[i]), double=exact[i]) for i in top],
        chosen=[dict(seed=int(seeds[i]), family=family(int(seeds[i])), E10=exact[i]) for i in chosen],
        sample=[dict(seed=int(seeds[i]), fp32=float(energy[i]), double=double(i)) for i in sample],
        plain_E10=[evaluate(start_points(n, s), ORDERS[0])["E_LOCV4"] for s in range(KEEP)],
    )
    args.out.write_text(json.dumps(rec) + "\n")
    print(n, "screen", round(wall_s, 1), "s", [c["seed"] for c in rec["chosen"]], rec["chosen"][0]["E10"], flush=True)


def search(args):
    import alpha_shape_gen_pool as pool
    import alpha_shape_gen_v4 as v4
    import fastsearch_run as fr
    from alpha_shape_gen import evaluate
    from m05final_common import env_info, peak_rss_mib

    backend = attach(args.fast_receipt)
    rows = []
    with args.out.open("w", buffering=1) as out:
        def write(**data):
            data.update(wall_s=time.monotonic() - T0, rss_MiB=peak_rss_mib())
            rows.append(data)
            print(json.dumps(data, allow_nan=False), file=out)

        write(environment=env_info(), backend=backend, method="v4", mode="search", engine="auto",
              threads=int(os.getenv("M05CORE_THREADS", "1")), load=os.getloadavg(), counts=[args.count],
              grids=list(fr.LADDER), first_restart=args.seed, restarts=1)
        result = v4.run_start(args.count, args.seed, "auto", write)
        write(count=args.count, restart=args.seed, result=result, load=os.getloadavg())
        search_s = time.monotonic() - T0
        endpoint = dict(status="local_failure")
        for i, row in enumerate(rows):
            if "accepted" in row and row["double_max_gradient"] <= pool.CERTIFICATE:
                fit = rows[i - 1]
                endpoint = dict(status="needs_grid_check", points=fit["points"], fit_grid=fit["grid"],
                                fit=fit["evaluation"],
                                checks=[dict(grid=row["checked_grid"], **row["accepted"])])
        pool.check_endpoint(endpoint, args.count, evaluate)
        write(complete=True)
    endpoint.update(count=args.count, seed=args.seed, search_s=search_s, wall_s=time.monotonic() - T0,
                    peak_rss_MiB=peak_rss_mib(),
                    nfev=sum(r["fit"]["evaluations"] for r in rows if "fit" in r))
    args.out.with_suffix(".fine.json").write_text(json.dumps(endpoint) + "\n")
    print(args.count, args.seed, endpoint["status"], endpoint.get("E_LOCV4"), round(endpoint["wall_s"], 1), flush=True)


def batch(args):
    args.directory.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, M05CORE_THREADS=str(args.threads), OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1",
               VECLIB_MAXIMUM_THREADS="1", PYTHONDONTWRITEBYTECODE="1")
    me = [sys.executable, "-u", str(Path(__file__).resolve())]
    receipt = ["--fast-receipt", str(args.fast_receipt)]

    def run(cmd, done, log):
        if done.exists():
            return
        began = time.monotonic()
        with log.open("w") as fp:
            code = subprocess.run(cmd, env=env, stdout=fp, stderr=subprocess.STDOUT).returncode
        process_s = time.monotonic() - began
        print(log.stem, "rc", code, round(process_s, 1), "s load", round(os.getloadavg()[0], 1), flush=True)
        if code:
            print(log.read_text()[-3000:], flush=True)
        else:
            record = json.loads(done.read_text())
            record["process_s"] = process_s
            done.write_text(json.dumps(record) + "\n")

    def start(n, arm, seed):
        stem = args.directory / f"{arm}-{n:02d}-{seed:05d}"
        run(me + ["search", "--count", str(n), "--seed", str(seed), *receipt, str(stem) + ".jsonl"],
            Path(str(stem) + ".fine.json"), Path(str(stem) + ".log"))

    for spec in args.spec:
        kind, n, *k = spec.split(":")
        n = int(n)
        if n not in COUNTS:
            raise SystemExit("exposed counts only")
        screened = args.directory / f"screen-{n:02d}.json"
        run(me + ["screen", "--count", str(n), "--samples", str(args.samples), *receipt, str(screened)],
            screened, screened.with_suffix(".log"))
        if kind == "screen":
            continue
        first, _, last = k[0].partition("-")
        ranks = range(int(first), int(last) + 1) if last else range(int(first))
        chosen = json.loads(screened.read_text())["chosen"]
        jobs = []
        for r in ranks:
            jobs.append((n, "screened", chosen[r]["seed"]))
            if kind == "pair":
                jobs.append((n, "plain", r))
        with ThreadPoolExecutor(args.jobs) as threads:
            list(threads.map(lambda j: start(*j), jobs))
        print("done", spec, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("screen", "search", "batch"):
        p = sub.add_parser(name)
        p.add_argument("--fast-receipt", type=Path, required=True)
        if name == "batch":
            p.add_argument("directory", type=Path)
            p.add_argument("spec", nargs="+")
            p.add_argument("--jobs", type=int, default=2)
            p.add_argument("--threads", type=int, default=1)
            p.add_argument("--samples", type=int, default=SAMPLES)
        else:
            p.add_argument("--count", type=int, required=True, choices=COUNTS)
            p.add_argument("out", type=Path)
            if name == "screen":
                p.add_argument("--samples", type=int, default=SAMPLES)
            else:
                p.add_argument("--seed", type=int, required=True)
    args = parser.parse_args()
    dict(screen=screen, search=search, batch=batch)[args.cmd](args)


if __name__ == "__main__":
    main()
