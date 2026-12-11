"""cost: what the new sum costs a whole decision or denoising step: the model's CPU driver with the old softmax and with today's.

    tools/ilk-remote --no-merge cake -- env DLLM_WEIGHTS=... ilk-python proto/notes/softmax-sum/cost.py      (tosh the same; never gold)

Two builds of each package that differ in softmax alone (candidates/old.*), timed in turn on the \\bud items. Prints lowest and median."""
import ctypes
import shutil
import statistics
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROTO = HERE.parents[1]
sys.path.insert(0, str(PROTO.parent / "ilk"))
import ilk  # noqa: E402

tier = "aarch64" if ilk.DARWIN else "x86_64_v3"
tmp = Path(tempfile.mkdtemp(prefix="cost-"))
progs = {}
for cell in ("old", "now"):
    root = tmp / cell / "proto"
    root.mkdir(parents=True)
    for f in PROTO.iterdir():
        if f.name in ("common.ilk", "mayaz.ilk", "dllm.ilk"):
            shutil.copytree(f, root / f.name, ignore=shutil.ignore_patterns("bin", "web"))
        elif f.name != "build":
            (root / f.name).symlink_to(f)
    if cell == "old":
        shutil.copy(HERE / f"candidates/old.{tier}.s", root / f"common.ilk/impl/{tier}/softmax.s")
    for name in ("mayaz", "dllm"):
        prog = ilk.parse(root / f"{name}.ilk")
        bind = {c.name: ilk.candidates(prog, c)[0] for c in prog.columns if ilk.candidates(prog, c)}
        libs = ilk.write_build(prog, bind, tmp / cell / name, devices=[])
        progs[name, cell] = prog, ctypes.CDLL(str(libs["cpu"]))
for name, driver, items in (("mayaz", "ilk_decide", [("synthetic/004", 400), ("synthetic/012", 300), ("synthetic/020", 60)]),
                            ("dllm", "ilk_denoise", [("L128", 12), ("L512", 5)])):
    for item, rounds in items:
        run, got = {}, {"old": [], "now": []}
        for cell in got:
            prog, lib = progs[name, cell]
            label, run[cell], _ = ilk.hooks(prog.path).workload(lib, driver, item, ilk.weights_file(prog))
            run[cell]()
        for i in range(rounds):
            for cell in (("old", "now") if i % 2 else ("now", "old")):
                t = time.perf_counter()
                run[cell]()
                got[cell].append((time.perf_counter() - t) * 1e3)
        lo, md = {c: min(g) for c, g in got.items()}, {c: statistics.median(g) for c, g in got.items()}
        print(f"{name} {item} ({label}): lowest {lo['old']:.3f} -> {lo['now']:.3f} ms ({lo['now'] / lo['old']:.3f}x) · "
              f"median {md['old']:.3f} -> {md['now']:.3f} ms ({md['now'] / md['old']:.3f}x)", flush=True)
shutil.rmtree(tmp)
