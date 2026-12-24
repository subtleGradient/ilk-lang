#!/usr/bin/env python3
"""The page's GPU and neural-chip programs on a real M1, held to dusk's laws. Stdlib, node and cc; Linux on an Apple M1 (gold).

    python3 proto/dusk.ilk/ref/m1.py gpu      run dusk.frag and dusk.comp, record ref/results/gpu-m1.json
    python3 proto/dusk.ilk/ref/m1.py npu      run look's program files, record ref/results/npu-m1.json

gpu: ref/page_gpu.c runs each program through OpenGL ES, as a browser does, on a picture that has all 1,024 inputs. The record also
     holds the chip's own lines for dusk.comp, as Mesa's compiler for this GPU printed them.
npu: web/src/core.js makes each program file (`anec`), the same call as the page's download. The driver's own runner feeds it the
     page's picture, one colour at a time. Every answer is compared with `s * (w @ x)`, worked out exactly from the 16-bit numbers the
     chip was given. The four looks at three strengths, and one lopsided painted pattern with a negative number in it.
     A run counts only if the driver counted exactly the jobs asked for, the padding came back as zeros, and the chip is not wedged.
"""
import base64
import datetime
import json
import os
import platform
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
PAINT = [0, 0, 0, .2, 0, 0, 0, 0, .5, 0, 0, 0, -.4, 0, 0, 0, 1, .7, 0, 0, .3, 0, 0, 0, 0, .6, 0, 0, .1, 0, 0, 0, 0, 0, .25]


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
        for p in ("dusk.frag", "dusk.comp"):
            env = dict(os.environ, MESA_SHADER_CACHE_DISABLE="true", AGX_MESA_DEBUG="shaders")
            r = sh(f"{t}/page_gpu", PKG / "web/src" / p, env=env)
            runs.append(json.loads(r.stdout.strip().splitlines()[-1]))
            print(runs[-1])
            if p.endswith(".comp"):
                lines = re.findall(r"^ *[0-9a-f]+: ([0-9a-f]+) +(.*)$", r.stdout + r.stderr, re.M)
    assert all("Apple M1" in r["gpu"] for r in runs), "not an M1"
    record("gpu-m1.json", {"runs": runs, "comp": [[h, re.sub(r"\s+", " ", s)] for h, s in lines]})


def stats():
    return dict(l.split() for l in (DEV / "ane_stats").read_text().splitlines() if l.strip())


def f16(v):
    return struct.unpack("<e", struct.pack("<e", v))[0]


def npu():
    made = """
      const C = require(process.argv[1] + '/web/src/core.js'), { scene } = require(process.argv[1] + '/web/src/scene.js'), fs = require('fs'), out = process.argv[2];
      const form = fs.readFileSync(process.argv[1] + '/impl/ane/look.form.txt', 'utf8'), looks = { ...C.LOOKS, painted: C.painted(JSON.parse(process.argv[3])) };
      fs.writeFileSync(out + '/picture', C.dots(scene(960, 600), 960, 600));
      for (const k in looks) { const w = C.table(looks[k]); fs.writeFileSync(out + '/' + k + '.w', Buffer.from(w.buffer));
        for (const s of [0.5, 1, 1.5]) fs.writeFileSync(out + '/' + k + '-' + s + '.anec', C.anec(form, w, s)); }"""
    runs = []
    with tempfile.TemporaryDirectory() as t:
        sh("node", "-e", made, PKG, t, json.dumps(PAINT))
        t = Path(t)
        pic = (t / "picture").read_bytes()
        xs = [[f16(pic[3 * i + c] / 255) for i in range(DOTS)] for c in range(3)]
        for look, s in [(k, s) for k in ("keep", "mirror", "soften", "smear") for s in (0.5, 1, 1.5)] + [("painted", 1)]:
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
    record("npu-m1.json", {"chip": "Apple M1, neural chip H13", "driver": package("omarchy-ane"), "jobs": len(runs) * 3 * REPEAT, "tol": TOL, "wedged": 0,
                           "paint": json.dumps(PAINT), "picture": base64.b64encode(pic).decode(), "runs": runs})


if __name__ == "__main__":
    {"gpu": gpu, "npu": npu}.get(sys.argv[1] if len(sys.argv) == 2 else "", lambda: sys.exit(__doc__.split("\n\n")[1]))()
