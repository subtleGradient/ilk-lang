#!/usr/bin/env python3
"""The page's GPU and neural-chip programs on real chips, held to dusk's laws. Stdlib, node and cc; Linux on an Apple M1 (gold). `gpu` also
runs on a machine with another chip that CHIPS names (tosh).

    python3 proto/dusk.ilk/ref/m1.py gpu      run dusk.frag (and on an M1 dusk.comp), record ref/results/gpu-<chip>.json
    python3 proto/dusk.ilk/ref/m1.py npu      run look's program files, record ref/results/npu-m1.json
    python3 proto/dusk.ilk/ref/m1.py page     let the page time the processor and the graphics chip, record ref/results/page-m1.json

gpu: ref/page_gpu.c runs each program through OpenGL ES, as a browser does, on a picture that has all 1,024 inputs. dusk.comp is there for the
     chip's own lines, which Mesa's compiler for this GPU prints and the page shows.
npu: web/src/core.js makes each program file (`anec`), the same call as the page's download. The driver's own runner feeds it the
     page's picture, one colour at a time. Every answer is compared with `s * (w @ x)`, worked out exactly from the 16-bit numbers the
     chip was given. The four looks at three strengths, one lopsided painted pattern with negative numbers in it, and patterns painted
     at random at random strengths, as a reader of the page might leave them; of those only the worst error is kept.
     A run counts only if the driver counted exactly the jobs asked for, the padding came back as zeros, and the chip is not wedged.
     `cpu` is the same table on the same M1's processor: impl/c99/look.c with ilk's own flags, for scale.
page: the page's own chapter 6 in headless Chromium. A browser without a graphics chip shows these times instead of its own.
"""
import base64
import datetime
import json
import os
import platform
import random
import re
import statistics
import struct
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

PKG = Path(__file__).resolve().parent.parent
DEV = Path("/sys/class/accel/accel0/device")
DOTS, LANE, SURFACE, REPEAT = 512, 64, 32768, 5
TOL = 0.002                                      # what \cap says
RANDOM, SEED, CELLS = 32, 2127, 49
PAINT = [0, 0, -.5, 0, 0, 0, 0, 0, 0, 0, .2, 0, 0, 0, 0, .5, 0, 0, 0, -.4, 0, 0, 0, 1, .7, 0, 0, .3, 0, 0, 0, 0, .6, 0, 0, .1, 0, 0, 0, 0, 0, .25, 0, 0, 0, 0, .15, 0, 0]
CHIPS = {"Apple M1": "m1", "GTX 1080": "gtx1080"}


def sh(*cmd, **kw):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, check=True, **kw)


def package(name):
    try:
        return sh("pacman", "-Q", name).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return name


def record(name, d):
    f = PKG / "ref/results" / name
    d = {"on": datetime.date.today().isoformat(), "host": f"{platform.system()} {platform.release()}", **d}
    f.write_text("{\n" + ",\n".join(f' {json.dumps(k)}: ' + ("[\n" + ",\n".join("  " + json.dumps(x) for x in v) + "\n ]" if isinstance(v, list) else json.dumps(v))
                                     for k, v in d.items()) + "\n}\n", encoding="utf-8")
    print("wrote", f)


def gpu():
    with tempfile.TemporaryDirectory() as t:
        sh("cc", "-O1", "-o", f"{t}/page_gpu", PKG / "ref/page_gpu.c", "-lEGL", "-lGLESv2", "-lm")
        runs, lines = [], []
        chip = None
        for p in ("dusk.frag", "dusk.comp"):
            if chip not in (None, "m1"):
                break
            env = dict(os.environ, MESA_SHADER_CACHE_DISABLE="true", AGX_MESA_DEBUG="shaders")
            r = sh(f"{t}/page_gpu", PKG / "web/src" / p, env=env)
            runs.append(json.loads(r.stdout.strip().splitlines()[-1]))
            print(runs[-1])
            chip = next((v for k, v in CHIPS.items() if k in runs[-1]["gpu"]), None) or sys.exit("a chip that CHIPS has no name for")
            if p.endswith(".comp"):
                lines = re.findall(r"^ *[0-9a-f]+: ([0-9a-f]+) +(.*)$", r.stdout + r.stderr, re.M)
    record(f"gpu-{chip}.json", {"runs": runs, **({"comp": [[h, re.sub(r"\s+", " ", s)] for h, s in lines]} if lines else {})})


def page():
    """The page is opened as a reader would, with this machine's graphics chip; it does the timing, and this reads the bars. Three times, and the
    quickest of each: a time only ever comes out too long. Use a quiet machine: with five other jobs on this one, every bar grew two to four times."""
    look = """
      const { open } = require(process.argv[1] + '/tools/browser.js'), wait = (ms) => new Promise((r) => setTimeout(r, ms));
      (async () => { const b = await open({ size: [1360, 900], gpu: 'gl-egl' }); await b.go('file://' + process.argv[1] + '/proto/dusk.ilk/web/index.html#6&stop=out');
        for (let i = 0; i < 160 && /timing it/.test(await b.ev("document.querySelector('.bars').innerText")); i++) await wait(250);
        console.log(JSON.stringify([await b.ev("document.querySelector('#cap').textContent"), await b.ev("[...document.querySelectorAll('.tbar')].map((e) => [e.firstChild.textContent, parseFloat(e.lastChild.lastChild.textContent)])"), b.errors])); await b.close(); })();"""
    at = {}
    for _ in range(3):
        cap, bars, errors = json.loads(sh("node", "-e", look, PKG.parent.parent).stdout)
        assert "your graphics chip: Apple M1" in cap and not errors, (cap, errors)
        for name, ms in bars:
            what, who = name.rsplit(", ", 1)
            at.setdefault(what, {})[who] = min(ms, at.get(what, {}).get(who, ms))
    record("page-m1.json", {"chip": "Apple M1", "rows": [[k, v["processor"], v["graphics chip"]] for k, v in at.items()]})
    print(at)


def on_the_processor(w, x):
    """The same table on this machine's processor: impl/c99/look.c with ilk's own flags. The middle of 2,001 runs, in milliseconds."""
    main = """#include <stdio.h>
#include <stdlib.h>
#include <time.h>
void ilk_look__c99(float *, const float *, const float *, const float *, long);
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e3 + t.tv_nsec / 1e6; }
static int by(const void *a, const void *b) { double x = *(double *)a, y = *(double *)b; return x < y ? -1 : x > y; }
int main(int n, char **f) { enum { N = 512, K = 2001 }; static float w[N * N], x[N], y[N]; static double t[K]; float s = 1; FILE *q = fopen(f[1], "rb");
  if (n < 2 || !q || fread(w, 4, N * N, q) != N * N || fread(x, 4, N, q) != N) return 1;
  for (int k = 0; k < K; k++) { double a = now(); ilk_look__c99(y, x, w, &s, N); t[k] = now() - a; __asm__ volatile("" : : "r"(y) : "memory"); }
  qsort(t, K, sizeof *t, by); printf("%.4f", t[K / 2]); return 0; }"""
    sys.path.insert(0, str(PKG.parent.parent / "ilk"))
    import ilk
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        (t / "ilk.h").write_text("/* look.c needs nothing from it */\n")
        (t / "main.c").write_text(main)
        (t / "in").write_bytes(struct.pack(f"<{len(w)}f", *w) + struct.pack(f"<{len(x)}f", *x))
        sh("cc", *ilk.CFLAGS, f"-I{t}", "-o", t / "time", t / "main.c", PKG / "impl/c99/look.c")
        return {"ms": round(float(sh(t / "time", t / "in").stdout), 4), "program": "impl/c99/look.c", "flags": " ".join(ilk.CFLAGS)}


def stats():
    return dict(l.split() for l in (DEV / "ane_stats").read_text().splitlines() if l.strip())


def f16(v):
    return struct.unpack("<e", struct.pack("<e", v))[0]


def painted():
    """Patterns as the page's brushes make them (1, a half, 0 and minus a half), from one cell to all of them, each with a strength in hundredths."""
    rnd = random.Random(SEED)
    for k in range(RANDOM):
        full = rnd.choice((.03, .1, .3, 1))
        yield f"random{k}", [rnd.choice((1, .5, -.5)) if rnd.random() < full else 0 for _ in range(CELLS)], round(rnd.uniform(.01, 2), 2)


def npu():
    made = """
      const C = require(process.argv[1] + '/web/src/core.js'), { scene } = require(process.argv[1] + '/web/src/scene.js'), fs = require('fs'), out = process.argv[2];
      const form = fs.readFileSync(process.argv[1] + '/impl/ane/look.form.txt', 'utf8'), own = JSON.parse(process.argv[3]);
      fs.writeFileSync(out + '/picture', C.dots(scene(960, 600), 960, 600));
      for (const [k, look, ...all] of [...Object.entries(C.LOOKS).map(([k, f]) => [k, f, 0.5, 1, 1.5]), ...own.map(([k, cells, s]) => [k, C.painted(cells), s])]) {
        const w = C.table(look); fs.writeFileSync(out + '/' + k + '.w', Buffer.from(w.buffer)); for (const s of all) fs.writeFileSync(out + '/' + k + '-' + s + '.anec', C.anec(form, w, s)); }"""
    runs, own = [], [("painted", PAINT, 1), *painted()]
    with tempfile.TemporaryDirectory() as t:
        sh("node", "-e", made, PKG, t, json.dumps(own))
        t = Path(t)
        pic = (t / "picture").read_bytes()
        xs = [[f16(pic[3 * i + c] / 255) for i in range(DOTS)] for c in range(3)]
        for look, s in [(k, s) for k in ("keep", "mirror", "blur", "smear") for s in (0.5, 1, 1.5)] + [(k, s) for k, _, s in own]:
            w = struct.unpack(f"<{DOTS * DOTS}d", (t / f"{look}.w").read_bytes())
            rows = [[(j, Fraction(w[i * DOTS + j])) for j in range(DOTS) if w[i * DOTS + j]] for i in range(DOTS)]
            out, worst, ms = bytearray(3 * DOTS), 0.0, []
            for c, x in enumerate(xs):
                b = bytearray(SURFACE)
                for j, v in enumerate(x):
                    struct.pack_into("<e", b, j * LANE, v)
                (t / "x").write_bytes(b)
                (t / "y").write_bytes(b"\xff" * SURFACE)
                before = stats()
                r = sh("flock", "-w", "60", "/var/tmp/ane-run.lock", "timeout", "20", "omarchy-ane-run", "--anec", t / f"{look}-{s}.anec", "--in", f"0={t}/x",
                       "--out", f"0={t}/y", "--repeat", REPEAT, "--time", "--expect-bind", "5:4")
                y = (t / "y").read_bytes()
                assert int(stats()["jobs"]) - int(before["jobs"]) == REPEAT, "the driver counted other jobs"
                assert not any(any(y[i + 2:i + LANE]) for i in range(0, DOTS * LANE, LANE)), "padding was written"
                assert (DEV / "wedged").read_text().strip() == "0", "the chip is wedged"
                ms.append(float((r.stdout + r.stderr).split("median ")[1].split()[0]))
                for i in range(DOTS):
                    v = struct.unpack_from("<e", y, i * LANE)[0]
                    worst = max(worst, abs(v - float(sum(q * Fraction(x[j]) for j, q in rows[i]) * Fraction(s))))
                    out[3 * i + c] = round(min(max(v, 0), 1) * 255)
            assert worst <= TOL, (look, s, worst)
            runs.append({"look": look, "strength": s, "worst": round(worst, 6), "ms": round(statistics.median(ms), 4), "out": base64.b64encode(out).decode()})
            print(look, s, "worst error", runs[-1]["worst"], "median ms", runs[-1]["ms"])
        cpu = on_the_processor(struct.unpack(f"<{DOTS * DOTS}d", (t / "blur.w").read_bytes()), xs[0])
    many = [r for r in runs if r["look"].startswith("random")]
    record("npu-m1.json", {"chip": "Apple M1, neural chip H13", "driver": package("omarchy-ane"), "jobs": len(runs) * 3 * REPEAT, "tol": TOL, "wedged": 0, "cpu": cpu,
                           "random": {"tables": len(many), "seed": SEED, "worst": max(r["worst"] for r in many)},
                           "paint": json.dumps(PAINT), "picture": base64.b64encode(pic).decode(), "runs": [r for r in runs if r not in many]})


if __name__ == "__main__":
    {"gpu": gpu, "npu": npu, "page": page}.get(sys.argv[1] if len(sys.argv) == 2 else "", lambda: sys.exit(__doc__.split("\n\n")[1]))()
