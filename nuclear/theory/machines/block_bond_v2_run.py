#!/usr/bin/env python3
"""Block-bond v2 chart driver: optimise every nuclide in a key list for one variant, cached.

  python3 block_bond_v2_run.py keys  --out KEYS.json            # build key sets (local, stdlib + v1 loaders)
  python3 block_bond_v2_run.py run   --variant BB2-0 --keys KEYS.json --set all --cache DIR [--jobs 8]
                                     [--shard i/m] [--check]    # --check: 4x moves, 4 restarts (sigma_opt)

Cache: DIR/<variant>[-check].jsonl, one JSON object per nuclide (appended; reruns skip done keys).
Prereg: nuclear/theory/results/block-bond-v2-prereg.md (commit 7d4878f).
"""
import argparse
import json
import os
import platform
import socket
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)


def build_keys(out):
    import csv
    import block_bond as bb
    meas, est, rad = bb.load_truth()
    models, _ = bb.load_models()
    beyond = set()
    for src in ("model:WS4", "model:FRDM2012"):
        for k in models.get(src, {}):
            if k not in meas and k not in est and k[0] >= 1:
                beyond.add(k)
    root = bb.ROOT
    post = set()
    with open(os.path.join(root, "nuclear/cards/data/post2020/post2020_masses.csv")) as fh:
        for r in csv.DictReader(fh):
            if r["scoring_pick"] == "1":
                post.add((int(r["Z"]), int(r["N"])))
    with open(os.path.join(root, "nuclear/cards/data/post2020/post2020_other.csv")) as fh:
        for r in csv.DictReader(fh):
            _, z, n = r["card_id"].split("-")[:3]
            post.add((int(z), int(n)))
    drip = set()
    with open(os.path.join(root, "nuclear/cards/samples/post-2020-discoveries.csv")) as fh:
        for r in csv.DictReader(fh):
            _, z, n = r["card_id"].split("-")[:3]
            z, n = int(z), int(n)
            drip.add((z, n))
            for k in range(1, 5):
                drip.add((z, n - k))
                drip.add((z - k, n))
    drip = {(z, n) for z, n in drip if z >= 1 and n >= 0 and z + n >= 2}
    post = {(z, n) for z, n in post if z >= 1 and z + n >= 2}
    allk = set(meas) | set(est) | beyond | post | drip
    doc = {"measured": sorted(meas), "estimated": sorted(est), "beyond": sorted(beyond),
           "post2020": sorted(post), "drip": sorted(drip), "all": sorted(allk),
           "variants_set": sorted(set(meas) | post | drip)}
    with open(out, "w") as fh:
        json.dump(doc, fh)
    print({k: len(v) for k, v in doc.items()})


def _work(args):
    z, n, variant, check = args
    import block_bond_v2 as m
    if m._CORE[0] is None:
        m.init_greedy()
    p = _P.get(variant)
    if p is None:
        p = _P[variant] = m.Params("BB2-0" if variant == "BB2-greedy" else variant)
    t = time.time()
    if variant == "BB2-greedy":
        r = m.solve(z, n, p, anneal_on=False, relax_on=False)
    elif check:
        nb = sum(1 for _ in m.bb.partition(z, n)[1]) + m.bb.partition(z, n)[0]
        r = m.solve(z, n, p, nmoves=4 * max(3000, 200 * nb), restarts=4)
    else:
        r = m.solve(z, n, p)
    r["variant"] = variant
    r["seconds"] = round(time.time() - t, 3)
    r["host"] = socket.gethostname()
    return r


_P = {}


def run(a):
    from multiprocessing import Pool
    keys = json.load(open(a.keys))[a.set]
    keys = [tuple(k) for k in keys]
    if a.shard:
        i, mm = map(int, a.shard.split("/"))
        keys = keys[i::mm]
    os.makedirs(a.cache, exist_ok=True)
    fn = os.path.join(a.cache, f"{a.variant}{'-check' if a.check else ''}.jsonl")
    done = set()
    if os.path.exists(fn):
        for line in open(fn):
            try:
                d = json.loads(line)
                done.add((d["Z"], d["N"]))
            except Exception:
                pass
    todo = [k for k in keys if k not in done]
    # heavy first for load balance
    todo.sort(key=lambda k: -(k[0] + k[1]))
    if a.reverse:
        todo.reverse()
    print(f"{a.variant}: {len(todo)} to do ({len(done)} cached) on {socket.gethostname()} "
          f"py {platform.python_version()}", file=sys.stderr, flush=True)
    t0 = time.time()
    with Pool(a.jobs) as pool, open(fn, "a") as fh:
        for i, r in enumerate(pool.imap_unordered(_work, [(z, n, a.variant, a.check) for z, n in todo], chunksize=1)):
            if a.stopfile and os.path.exists(a.stopfile):
                pool.terminate()
                break
            fh.write(json.dumps(r, separators=(",", ":")) + "\n")
            fh.flush()
            if i % 200 == 0:
                print(f"  {i}/{len(todo)} {time.time() - t0:.0f}s", file=sys.stderr, flush=True)
    print(f"done {a.variant} in {time.time() - t0:.0f}s", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    k = sub.add_parser("keys")
    k.add_argument("--out", required=True)
    r = sub.add_parser("run")
    r.add_argument("--variant", default="BB2-0")
    r.add_argument("--keys", required=True)
    r.add_argument("--set", default="all")
    r.add_argument("--cache", required=True)
    r.add_argument("--jobs", type=int, default=os.cpu_count())
    r.add_argument("--shard", default="")
    r.add_argument("--check", action="store_true")
    r.add_argument("--reverse", action="store_true", help="light nuclides first")
    r.add_argument("--stopfile", default="", help="stop submitting when this file exists")
    a = ap.parse_args()
    if a.cmd == "keys":
        build_keys(a.out)
    else:
        run(a)


if __name__ == "__main__":
    main()
