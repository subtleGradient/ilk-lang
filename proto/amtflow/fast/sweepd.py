#!/usr/bin/env python3
"""sweepd: fill the idle cores of a host with 1D radial runs (amtline.ilk), beside whatever else the host is doing.

    python sweepd.py deal QUEUE [--chunk 32] [--T 100] [--every 0.25] [--regex RX]   write rung 0b's jobs (or those matching RX) as chunks QUEUE/todo/*.json
    python sweepd.py run QUEUE [--reserve 2] [--max-procs N] [--once]               take chunks until QUEUE/todo is empty (or forever, waiting)
    python sweepd.py status QUEUE

QUEUE is a directory both hosts can see, or one per host (deal twice with --regex halves). A chunk is claimed by renaming it into QUEUE/claimed/ (atomic
on one filesystem); its results go to QUEUE/done/<chunk>.json with each run's `tier`, `lib` and `evidence`, and a heartbeat to QUEUE/hosts/<host>.json
says how many cores it is using and how fast. Cores: `--reserve` of them (default 2) are never taken, and a host's other work is subtracted (the 1-minute
load average, less what this process itself adds), re-read before every chunk, so the sweeps shrink when a GPU job's driver or an analysis wakes up and grow
when it sleeps. The pool runs at nice 15. Nothing here touches the loop's queue or claims."""
import argparse, json, os, platform, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent.parent / "amtline"), str(HERE.parent / "cavity"), str(HERE.parent.parent / "amtstream")]

HOST = platform.node().split(".")[0]


def deal(a):
    import re
    import rung0b
    q = Path(a.queue)
    (q / "todo").mkdir(parents=True, exist_ok=True)
    J = [j for j in rung0b.jobs() if re.search(a.regex, j["id"])]
    J.sort(key=lambda j: (j["N"], j["law"], j["hold"], j.get("convected", ""), j.get("wall", ""), j.get("face", ""), bool(j.get("R"))))
    for i in range(0, len(J), a.chunk):
        c = J[i:i + a.chunk]
        (q / "todo" / f"{i // a.chunk:05d}.json").write_text(json.dumps(dict(id=f"{i // a.chunk:05d}", T=a.T, every=a.every, jobs=c)))
    print(len(J), "jobs in", -(-len(J) // a.chunk), "chunks")


def procs_now(reserve, max_procs):
    n = os.cpu_count() or 1
    other = max(0.0, os.getloadavg()[0] - getattr(procs_now, "mine", 0))
    return max(1, min(max_procs or n, int(n - reserve - other + 0.5)))


def run(a):
    import lines
    q = Path(a.queue)
    for d in ("todo", "claimed", "done", "hosts"):
        (q / d).mkdir(parents=True, exist_ok=True)
    os.nice(15)
    done = steps = 0
    t_start = time.time()
    while True:
        todo = sorted((q / "todo").glob("*.json"))
        if not todo:
            if a.once:
                break
            time.sleep(10)
            continue
        mine = None
        for p in todo:
            dst = q / "claimed" / f"{HOST}.{p.name}"
            try:
                os.rename(p, dst)
                mine = dst
                break
            except OSError:
                continue
        if not mine:
            continue
        chunk = json.loads(mine.read_text())
        n = procs_now(a.reserve, a.max_procs)
        procs_now.mine = n
        t0 = time.time()
        res = lines.run_parallel(chunk["jobs"], procs=n, chunk=4, T=chunk["T"], every=chunk["every"], regularized=True)
        for r in res:
            for k, v in list(r.items()):
                if hasattr(v, "tolist"):
                    r[k] = v.tolist()
        (q / "done" / f"{chunk['id']}.json").write_text(json.dumps(dict(chunk=chunk["id"], host=HOST, procs=n, wall_s=time.time() - t0, results=res)))
        mine.unlink()
        done += 1
        steps += sum(r["steps"] for r in res)
        (q / "hosts" / f"{HOST}.json").write_text(json.dumps(dict(host=HOST, procs=n, chunks_done=done, run_steps=steps, run_steps_per_s=steps / (time.time() - t_start), t=time.time())))
        print(f"{HOST}: chunk {chunk['id']} on {n} processes in {time.time() - t0:.0f} s; {done} chunks, {steps / (time.time() - t_start):.0f} run-steps/s", flush=True)
        procs_now.mine = 0


def status(a):
    q = Path(a.queue)
    print({d: len(list((q / d).glob("*.json"))) for d in ("todo", "claimed", "done")})
    for h in sorted((q / "hosts").glob("*.json")):
        print(h.read_text())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("deal"); d.add_argument("queue"); d.add_argument("--chunk", type=int, default=32); d.add_argument("--T", type=float, default=100.0)
    d.add_argument("--every", type=float, default=0.25); d.add_argument("--regex", default="")
    r = sub.add_parser("run"); r.add_argument("queue"); r.add_argument("--reserve", type=int, default=2); r.add_argument("--max-procs", type=int, default=0); r.add_argument("--once", action="store_true")
    s = sub.add_parser("status"); s.add_argument("queue")
    for sp in (d, r):
        sp.add_argument("--regularized", action="store_true", help="run lrun's regularized path as a labelled diagnostic")
    a = ap.parse_args()
    if a.cmd in ("deal", "run") and not a.regularized:     # GATE (2026-12-12, Tom's no-fudge rule): lrun is a regularized path
        raise SystemExit("gated: lrun replays cavity/radial.py's regularized Line (proto/amtflow/SHATTER-STRICT.md section 7); --regularized for a diagnostic")
    {"deal": deal, "run": run, "status": status}[a.cmd](a)
