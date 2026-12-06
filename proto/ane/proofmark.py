#!/usr/bin/env python3
"""ANE proof mark: y = relu(a*b + c) on 64 fp16 lanes, on the M1 Neural Engine.

Pipeline, all from source in this repo:
  fmarelu.mil --mil-hwxc --target H13--> 3 ANEC programs (mul, add, relu)
             --mil-hwxc --format hwx-->  the same 3 programs as HWX (kept for reference)
  omarchy-ane-run (libane, /dev/accel/accel0) runs the dispatch plan; the host only
  moves surfaces between programs, it does no arithmetic.

The reference is exact rational arithmetic (fractions.Fraction) with one fp16 rounding
per MIL op, round-to-nearest ties-away-from-zero (the H13 rule measured by the
mil-hwx-compiler and omarchy-ane receipts). A second reference with IEEE ties-to-even,
which is what CPU/GPU fp16 arithmetic does, is computed through CPython's own fp16
packer. The inputs deliberately contain lanes where the two rules disagree, so a CPU or
GPU fallback would fail bit-exactness on exactly those lanes.

Device evidence collected per run: the driver's job counter and busy time
(/sys/class/accel/accel0/device/ane_stats), the wedged flag, and an LD_PRELOAD trace of
every ioctl the runner issues on the accel fd (strace is not installed on gold).

Stdlib only. Exit 0 when every seed is bit-exact and the job accounting matches.
"""
import argparse
import datetime
import hashlib
import json
import os
import random
import re
import shutil
import socket
import struct
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
BUILD = HERE / "build"
MIL = HERE / "fmarelu.mil"
LANES, PLANE, SURFACE = 64, 64, 16384
STATS = Path("/sys/class/accel/accel0/device")
LOCK = "/var/tmp/ane-run.lock"
PKG_COMPILER = ROOT / "repos/ane/pkg/mil-hwx-compiler/usr"
TIME = re.compile(r"exec ms over (\d+) calls: min ([0-9.]+) .*median ([0-9.]+) .*max ([0-9.]+)")


# ---------- exact fp16 ----------
def f16(bits):
    return Fraction(struct.unpack("<e", struct.pack("<H", bits))[0])


def round_f16(x, mode):
    """Exact Fraction -> fp16 bits; mode 'rna' (ties away) or 'rne' (ties even)."""
    if x == 0:
        return 0x8000 if (x < 0) else 0
    sign, m = (0x8000, -x) if x < 0 else (0, x)
    e = m.numerator.bit_length() - m.denominator.bit_length()
    if Fraction(2) ** e > m:
        e -= 1
    quantum = Fraction(2) ** max(e - 10, -24)
    q = m / quantum
    n = q.numerator // q.denominator
    r = q - n
    if r > Fraction(1, 2) or (r == Fraction(1, 2) and (mode == "rna" or n % 2)):
        n += 1
    v = n * quantum
    if v > 65504:
        raise OverflowError(x)
    return sign | struct.unpack("<H", struct.pack("<e", float(v)))[0]


def rne_native(x):
    """Independent ties-to-even path: CPython's own double -> binary16 packer.
    x is exact in a double here (products of two fp16, sums of two fp16)."""
    d = float(x)
    assert Fraction(d) == x
    return struct.unpack("<H", struct.pack("<e", d))[0]


def model(a, b, c, mode):
    p = round_f16(f16(a) * f16(b), mode)
    s = round_f16(f16(p) + f16(c), mode)
    y = s if f16(s) > 0 else 0  # relu: exact; -x and -0 -> +0
    return p, s, y


def model_rne_native(a, b, c):
    p = rne_native(f16(a) * f16(b))
    s = rne_native(f16(p) + f16(c))
    return s if f16(s) > 0 else 0


# ---------- inputs ----------
def rand_f16(rng, lo=-3, hi=3, sign=None):
    s = rng.getrandbits(1) if sign is None else sign
    return s << 15 | (15 + rng.randint(lo, hi)) << 10 | rng.getrandbits(10)


def is_tie(x):
    return round_f16(x, "rna") != round_f16(x, "rne")


def make_inputs(seed):
    """64 lanes in four kinds of 16: a*b is a tie that the two rounding rules
    break differently; p+c is such a tie; the result is negative (relu -> 0);
    generic. Every input value is distinct within its tensor; no lane cancels to 0."""
    rng = random.Random(seed)
    seen = [set(), set(), set()]
    lanes = []

    def take(kind):
        for _ in range(200000):
            a, b = rand_f16(rng), rand_f16(rng)
            if kind == "mul-tie" and not is_tie(f16(a) * f16(b)):
                continue
            p = f16(round_f16(f16(a) * f16(b), "rna"))
            if kind == "add-tie":
                # p + c ties when c sits one exponent step from p with the low bit set
                c = rand_f16(rng)
                if not is_tie(p + f16(c)):
                    continue
            elif kind == "negative":
                c = rand_f16(rng, 0, 5, sign=1)
            else:
                c = rand_f16(rng)
            s = p + f16(c)
            if s == 0 or (kind == "negative") != (s < 0) or abs(s) > 60000:
                continue
            if kind == "mul-tie" and s <= 0:
                continue
            if a in seen[0] or b in seen[1] or c in seen[2]:
                continue
            for t, v in zip(seen, (a, b, c)):
                t.add(v)
            return kind, a, b, c
        raise RuntimeError(f"no {kind} lane found")

    for kind in ("mul-tie", "add-tie", "negative", "generic"):
        lanes += [take(kind) for _ in range(LANES // 4)]
    rng.shuffle(lanes)
    return lanes


def surface(bits):
    buf = bytearray(SURFACE)
    for j, v in enumerate(bits):
        struct.pack_into("<H", buf, j * PLANE, v)
    return bytes(buf)


def lanes_of(raw):
    vals = [struct.unpack_from("<H", raw, j * PLANE)[0] for j in range(LANES)]
    pad = bytearray(raw)
    for j in range(LANES):
        pad[j * PLANE:j * PLANE + 2] = b"\0\0"
    return vals, sum(1 for x in pad if x)


# ---------- toolchain ----------
def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def compiler():
    env = dict(os.environ)
    for cand in (os.environ.get("MILHWXC"), shutil.which("mil-hwxc")):
        if cand and Path(cand).is_file():
            return [cand], env, cand
    pkg = PKG_COMPILER / "bin/mil-hwxc"
    if pkg.is_file():
        # the package's RUNPATH is /usr/lib/mil-hwx-compiler/lib; point it at the extract
        env["LD_LIBRARY_PATH"] = str(PKG_COMPILER / "lib/mil-hwx-compiler/lib")
        return [str(pkg)], env, str(pkg)
    sys.exit("mil-hwxc not found: install mil-hwx-compiler, set MILHWXC, or run proto/ane/fetch.sh")


def compile_mil(out, fmt):
    cmd, env, path = compiler()
    if out.exists():
        shutil.rmtree(out)
    args = cmd + ["--target", "H13", "--mil", str(MIL), "--model-root", str(HERE), "--output", str(out)]
    if fmt == "hwx":
        args += ["--format", "hwx"]
    subprocess.run(args, env=env, check=True, capture_output=True, text=True)
    return path


def build_shim():
    so = BUILD / "ioctl_trace.so"
    src = HERE / "ioctl_trace.c"
    if not so.exists() or so.stat().st_mtime < src.stat().st_mtime:
        subprocess.run(["cc", "-O2", "-Wall", "-shared", "-fPIC", "-o", str(so), str(src), "-ldl"], check=True)
    return so


def stats():
    kv = dict(line.split() for line in (STATS / "ane_stats").read_text().split("\n") if line.strip())
    return {k: int(v) for k, v in kv.items()}


def runner():
    r = os.environ.get("ANE_RUN") or shutil.which("omarchy-ane-run")
    if not r:
        sys.exit("omarchy-ane-run not found (package omarchy-ane)")
    return r


# ---------- run ----------
def run_seed(seed, pkg, manifest, repeat, shim, work):
    lanes = make_inputs(seed)
    tensors = {}
    for name, idx in (("a", 1), ("b", 2), ("c", 3)):
        path = work / f"{name}.f16"
        path.write_bytes(surface([lane[idx] for lane in lanes]))
        tensors[name] = path
    trace = work / "ioctl.log"
    trace.unlink(missing_ok=True)
    env = dict(os.environ, LD_PRELOAD=str(shim), ANE_TRACE_FILE=str(trace))
    progs, timings = {p["file"]: p for p in manifest["programs"]}, []
    before = stats()
    for pid in manifest["dispatchPlan"]:
        prog = manifest["programs"][pid]
        cmd = ["flock", "-w", "120", LOCK, "timeout", "60", runner(), "--anec", str(pkg / prog["file"])]
        for k, spec in enumerate(prog["inputs"]):
            cmd += ["--in", f"{k}={tensors[spec['name']]}"]
        out = prog["outputs"][0]
        dst = work / f"{out['name']}.f16"
        dst.write_bytes(b"\xff" * SURFACE)  # poison: NaN lanes, nonzero padding
        cmd += ["--out", f"0={dst}", "--repeat", str(repeat), "--time",
                "--expect-bind", ",".join(str(i["index"]) for i in prog["inputs"]) + f":{out['index']}"]
        p = subprocess.run(cmd, env=env, capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f"{prog['file']} ({prog['operation']}) rc={p.returncode}: {p.stderr.strip()[-400:]}")
        m = TIME.search(p.stdout + p.stderr)
        timings.append({"program": prog["file"], "op": prog["operation"],
                        "calls": int(m.group(1)), "min_ms": float(m.group(2)),
                        "median_ms": float(m.group(3)), "max_ms": float(m.group(4))} if m else
                       {"program": prog["file"], "op": prog["operation"], "raw": p.stdout.strip()})
        tensors[out["name"]] = dst
    after = stats()
    wedged = (STATS / "wedged").read_text().strip()

    got, padbad = lanes_of(tensors["y"].read_bytes())
    p_got, _ = lanes_of(tensors["p"].read_bytes())
    s_got, _ = lanes_of(tensors["s"].read_bytes())
    rows, mism, mism_rne, rne_cross, inter_mism = [], 0, 0, 0, 0
    for j, (kind, a, b, c) in enumerate(lanes):
        p, s, y = model(a, b, c, "rna")
        _, _, y_rne = model(a, b, c, "rne")
        y_native = model_rne_native(a, b, c)
        rne_cross += y_native != y_rne
        mism += got[j] != y
        mism_rne += got[j] != y_rne
        inter_mism += (p_got[j] != p) + (s_got[j] != s)
        rows.append({"lane": j, "kind": kind, "a": f"{a:04x}", "b": f"{b:04x}", "c": f"{c:04x}",
                     "y_ane": f"{got[j]:04x}", "y_ref_rna": f"{y:04x}", "y_ref_rne": f"{y_rne:04x}",
                     "y_float": float(f16(got[j]))})
    submits = []
    opens = []
    if trace.exists():
        for line in trace.read_text().splitlines():
            if line.startswith("open "):
                opens.append(line.split()[1])
            elif "nr=0x43" in line:
                submits.append(dict(kv.split("=") for kv in line.split()[1:]))
    expect_jobs = len(manifest["dispatchPlan"]) * repeat
    return {
        "seed": seed,
        "bit_exact_lanes": LANES - mism,
        "intermediate_mismatches": inter_mism,
        "padding_nonzero_bytes": padbad,
        "lanes_where_rne_differs": sum(1 for r in rows if r["y_ref_rna"] != r["y_ref_rne"]),
        "ane_vs_rne_mismatches": mism_rne,
        "rne_reference_crosscheck_mismatches": rne_cross,
        "relu_zero_lanes": sum(1 for r in rows if r["y_ref_rna"] == "0000"),
        "distinct_nonzero_outputs": len({r["y_ane"] for r in rows if r["y_ane"] != "0000"}),
        "ane_stats_before": before, "ane_stats_after": after,
        "jobs_delta": after["jobs"] - before["jobs"], "jobs_expected": expect_jobs,
        "busy_ns_delta": after["busy_ns"] - before["busy_ns"],
        "wedged": wedged,
        "trace_opens": sorted(set(opens)),
        "trace_submits": len(submits),
        "trace_submit_rc_nonzero": sum(1 for s in submits if s["rc"] != "0"),
        "trace_submit_td_counts": sorted({int(s["td_count"]) for s in submits}),
        "trace_submit_median_us": (sorted(int(s["ns"]) for s in submits)[len(submits) // 2] / 1000) if submits else None,
        "timings": timings,
        "lanes": rows,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seeds", type=int, nargs="+", default=[20261206, 7])
    ap.add_argument("--repeat", type=int, default=5)
    ap.add_argument("--dry-run", action="store_true", help="compile and print the reference; no device")
    args = ap.parse_args()

    BUILD.mkdir(exist_ok=True)
    pkg, hwx = BUILD / "anec", BUILD / "hwx"
    cpath = compile_mil(pkg, "anec")
    compile_mil(hwx, "hwx")
    manifest = json.loads((pkg / "manifest.json").read_text())
    shim = build_shim()
    report = {
        "what": "relu(a*b + c), [1,64,1,1] fp16, M1 ANE (H13)",
        "utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "host": socket.gethostname(), "kernel": os.uname().release,
        "soc": next((c for c in Path("/sys/firmware/devicetree/base/compatible").read_bytes().decode().split("\0")
                     if re.fullmatch(r"apple,t\d+", c)), None),
        "driver": os.path.basename(os.readlink(STATS / "driver")) if (STATS / "driver").exists() else None,
        "compiler": cpath, "compiler_sha256": sha(cpath),
        "runner": runner(), "runner_sha256": sha(runner()),
        "mil_sha256": sha(MIL),
        "programs": [{"file": p["file"], "op": p["operation"], "encoder": p["encoder"], "bytes": p["bytes"],
                      "sha256": sha(pkg / p["file"]),
                      "hwx_sha256": sha(hwx / p["file"].replace(".anec", ".hwx"))} for p in manifest["programs"]],
        "dispatch_plan": manifest["dispatchPlan"],
    }
    if args.dry_run:
        report["reference"] = [[k, f"{a:04x}", f"{b:04x}", f"{c:04x}", f"{model(a, b, c, 'rna')[2]:04x}"]
                               for k, a, b, c in make_inputs(args.seeds[0])]
        print(json.dumps(report, indent=1))
        return 0
    report["runs"] = []
    ok = True
    for seed in args.seeds:
        work = BUILD / f"seed-{seed}"
        work.mkdir(exist_ok=True)
        r = run_seed(seed, pkg, manifest, args.repeat, shim, work)
        report["runs"].append(r)
        good = (r["bit_exact_lanes"] == LANES and r["padding_nonzero_bytes"] == 0 and r["intermediate_mismatches"] == 0
                and r["ane_vs_rne_mismatches"] > 0 and r["rne_reference_crosscheck_mismatches"] == 0
                and r["jobs_delta"] == r["jobs_expected"] and r["trace_submits"] == r["jobs_expected"]
                and r["trace_submit_rc_nonzero"] == 0 and r["wedged"] == "0")
        ok &= good
        t = "; ".join(f"{x['op']} median {x.get('median_ms')} ms" for x in r["timings"])
        print(f"seed {seed}: {r['bit_exact_lanes']}/{LANES} lanes bit-exact (ties-away ref), "
              f"intermediates mismatched {r['intermediate_mismatches']}, padding nonzero {r['padding_nonzero_bytes']}; "
              f"IEEE ties-even ref would differ on {r['lanes_where_rne_differs']} lanes "
              f"(ANE vs ties-even: {r['ane_vs_rne_mismatches']} mismatches); "
              f"relu-zero lanes {r['relu_zero_lanes']}, distinct nonzero outputs {r['distinct_nonzero_outputs']}")
        print(f"  device: ane_stats jobs +{r['jobs_delta']} (expected {r['jobs_expected']}), busy_ns +{r['busy_ns_delta']}, "
              f"wedged {r['wedged']}; traced {r['trace_submits']} DRM_ANE_SUBMIT on {','.join(r['trace_opens'])} "
              f"(rc!=0: {r['trace_submit_rc_nonzero']}, td_count {r['trace_submit_td_counts']}, "
              f"median ioctl {r['trace_submit_median_us']} us); {t}  -> {'PASS' if good else 'FAIL'}")
    out = BUILD / f"proofmark-{report['utc'].replace(':', '')}.json"
    out.write_text(json.dumps(report, indent=1) + "\n")
    print(f"report: {out.relative_to(ROOT)}")
    print("PROOF MARK:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
