"""practice: does softmax's float32 sum go wrong on real inputs, and does it reach the logits?

    tools/ilk-remote --fetch proto/notes/softmax-sum/ cake -- env DLLM_WEIGHTS=... ilk-python proto/notes/softmax-sum/practice.py old|now [mayaz] [rows] [gen]
    (tosh the same; never gold.) old: the cell before 2026-12-11 (candidates/); now: the package's. Writes practice-<platform>.json beside this file.

Builds the package in a scratch folder with softmax bound to probe_softmax.c, which calls the host's own cell and looks at
every column. Each golden item runs twice: with the cell's r, and with r from the same weights added in double. Reported:
  used       r's worst error as a share of the tolerance of 2026-12-11 (abs 1e-7 + rel 3e-6); over: columns past it
  rel        r's worst and mean relative error against the law
  drift      the sum's own worst relative error, against the same float32 weights added in double
  coherence  drift / ((M - 1) 2^-24), over columns of 54 keys or more: 1 is the bad pattern (every addition rounds one way by half an ulp)
  near       the largest share of a column's keys whose weight is within a factor 2 of half an ulp of its sum (bad pattern: 1)
  logits     the largest difference the sum makes to a final output, beside both runs' error against the golden reference"""
import ctypes
import json
import shutil
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PROTO = HERE.parents[1]
sys.path.insert(0, str(PROTO.parent / "ilk"))
import ilk  # noqa: E402

KEYS = ["columns", "long", "over", "used", "used_M", "rel", "rel_M", "drift", "drift_M", "coherence", "coherence_M", "near", "near_M",
        "max_M", "rel_sum"]
cell, want = sys.argv[1], sys.argv[2:] or ["mayaz", "rows", "gen"]
assert cell in ("old", "now"), __doc__
tmp = Path(tempfile.mkdtemp(prefix="practice-"))
root = tmp / "proto"
root.mkdir()
for f in PROTO.iterdir():                        # the packages are copied, everything else is linked
    if f.name in ("common.ilk", "mayaz.ilk", "dllm.ilk"):
        shutil.copytree(f, root / f.name, ignore=shutil.ignore_patterns("bin", "web"))
    elif f.name != "build":
        (root / f.name).symlink_to(f)
tier = "aarch64" if ilk.DARWIN else "x86_64_v3"
if cell == "old":
    shutil.copy(HERE / f"candidates/old.{tier}.s", root / f"common.ilk/impl/{tier}/softmax.s")
src = (HERE / "probe_softmax.c").read_text()
(root / "common.ilk/impl/c99/softmax.c").write_text(f"#define PROBE_REAL ilk_softmax__{tier}\n" + src)


def library(name):
    prog = ilk.parse(root / f"{name}.ilk")
    bind = {c.name: next(t for t in ilk.candidates(prog, c)) for c in prog.columns if ilk.candidates(prog, c)}
    bind["softmax"] = "c99"
    libs = ilk.write_build(prog, bind, tmp / name, devices=[])
    return prog, ctypes.CDLL(str(libs["cpu"]))


def read(lib):
    b = (ctypes.c_double * len(KEYS))()
    lib.probe_read(b)
    d = dict(zip(KEYS, b))
    d["rel_mean"] = d.pop("rel_sum") / max(1, d["columns"])
    return d


def show(name, r):
    s = r["stats"]
    print(f"{name}: {s['columns']:.0f} columns (longest {s['max_M']:.0f}) · used {s['used']:.3f} at M={s['used_M']:.0f}, over {s['over']:.0f} · "
          f"rel {s['rel']:.2e} at M={s['rel_M']:.0f}, mean {s['rel_mean']:.1e} · drift {s['drift']:.2e} at M={s['drift_M']:.0f} · "
          f"coherence {s['coherence']:.3f} at M={s['coherence_M']:.0f} · near {s['near']:.3f} at M={s['near_M']:.0f}\n"
          f"    " + " · ".join(f"{k} {v}" for k, v in r.items() if k != "stats"), flush=True)


f = HERE / f"practice-{ilk.os_arch()}.json"
every = json.loads(f.read_text()) if f.exists() else {}
out = every.setdefault(cell, {})
if "mayaz" in want:
    prog, lib = library("mayaz")
    hk = ilk.hooks(prog.path)
    m = hk._ctypes().Model(lib, str(ilk.weights_file(prog)), symbol="ilk_decide")
    z, ref = {0: [], 1: []}, []
    for mode in (0, 1):
        lib.probe_mode(mode)
        for it in hk._items():
            z[mode].append(m.logits(it).astype(np.float64))
            ref += [np.asarray(it["logits"])] if mode else []
        if not mode:
            stats = read(lib)
    diff = [np.abs(a - b).max() for a, b in zip(z[0], z[1])]
    out["mayaz"] = {"stats": stats, "items": len(ref), "logit_change": float(max(diff)),
                    "error_cell": float(max(np.abs(a - b).max() for a, b in zip(z[0], ref))),
                    "error_exact_sum": float(max(np.abs(a - b).max() for a, b in zip(z[1], ref))),
                    "choices_changed": sum(int(a.argmax() != b.argmax()) for a, b in zip(z[0], z[1]))}
    show("mayaz, 22 golden items", out["mayaz"])
    m.close()
if "rows" in want or "gen" in want:
    prog, lib = library("dllm")
    hk = ilk.hooks(prog.path)
    _, m = hk._model(lib, "ilk_denoise", ilk.weights_file(prog))
if "rows" in want:
    got, err, rows = {0: [], 1: []}, {0: 0.0, 1: 0.0}, hk._jsonl(hk.ROWS)
    for mode in (0, 1):
        lib.probe_mode(mode)
        for r in rows:
            top, conf, zl, lse = (np.array(v) for v in m.denoise(r["ids"]))
            p = np.asarray(r["masked"])
            got[mode].append((top[p], zl[p].astype(np.float64), lse[p].astype(np.float64), conf[p].astype(np.float64)))
            same = top[p] == np.asarray(r["top1"])
            err[mode] = max(err[mode], float(np.abs(zl[p] - np.asarray([q[0] for q in r["top_logits"]]))[same].max()))
        if not mode:
            stats = read(lib)
    pairs = list(zip(got[0], got[1]))
    out["dllm rows"] = {"stats": stats, "items": len(rows), "logit_change": float(max(np.abs(a[1] - b[1]).max() for a, b in pairs)),
                        "lse_change": float(max(np.abs(a[2] - b[2]).max() for a, b in pairs)),
                        "conf_change": float(max(np.abs(a[3] - b[3]).max() for a, b in pairs)),
                        "error_cell": err[0], "error_exact_sum": err[1], "tokens_changed": sum(int((a[0] != b[0]).sum()) for a, b in pairs)}
    show("dllm, 8 golden rows", out["dllm rows"])
if "gen" in want:
    read(lib)
    toks, gens = {0: [], 1: []}, hk._jsonl(hk.GENS)
    for mode in (0, 1):
        lib.probe_mode(mode)
        for g in gens:
            toks[mode].append(np.asarray(m.generate(g["prompt_ids"], g["max_new_tokens"], g["steps"], g["block_size"])).tolist())
        if not mode:
            stats = read(lib)
    out["dllm generations"] = {"stats": stats, "items": len(gens), "generations_changed": sum(a != b for a, b in zip(toks[0], toks[1]))}
    show("dllm, 8 golden generations", out["dllm generations"])
f.write_text(json.dumps(every, indent=1) + "\n")
shutil.rmtree(tmp)
