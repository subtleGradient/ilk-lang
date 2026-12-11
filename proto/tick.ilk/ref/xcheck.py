#!/usr/bin/env python3
"""xcheck: the Lean laws against the Python reference and conform's copy, by evaluation. Run from the repo root on a
host with Lean (tosh or cake):

    python3 proto/tick.ilk/ref/xcheck.py [--out proto/tick.ilk/ref/results/xcheck.json]

1. Bytes: Lean's `head`, `notFoundResponse` and `render t c` on sample (t, c) equal tick_ref.py's and conform.py's.
2. Verdicts: Lean's `classify` equals tick_ref.classify and conform.classify on every request conform sends, the `Limit`
   edge cases (16 KiB, which the kernel cannot evaluate but the evaluator can) and 400 random byte strings.
3. The loop law on a real run: it starts tick_ref.py with --trace, drives a scenario (a served client, a 404, an
   unfinished request aged out, a hang-up, a pipelined drop, a request split across a tick), and asks Lean whether the trace keeps
   `kernelOk` and `follows N exact` (the monitor of ../laws/_tick.ilk.lean), and if not, which step breaks it.

The driver is a scratch Lean file with #eval, written to ilk/lean/ and removed after; it is tooling, not a law, so the
subset's ban on # commands does not apply to it. Exit 0 when everything agrees.
"""
from __future__ import annotations

import argparse
import json
import os
import random
import re
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "ilk"))
import conform  # noqa: E402
import tick_ref  # noqa: E402


def lean_bytes(b: bytes) -> str:
    return "[" + ",".join(str(x) for x in b) + "]"


def lean_req(b: bytes) -> str:
    """A Lean expression for these bytes; the 16 KiB cases as replicate, to keep the driver small."""
    for pad in (tick_ref.R - 23, tick_ref.R - 22):
        if b == conform.long_req(pad):
            return f"(Tick.reqLine ++ ascii \"X: \" ++ List.replicate {pad} 97 ++ Tick.crlf ++ Tick.crlf)"
    if b and b == bytes([b[0]]) * len(b) and len(b) > 100:
        return f"(List.replicate {len(b)} {b[0]})"
    return lean_bytes(b)


def corpus():
    rnd = random.Random(1211)
    reqs = [conform.BROWSER_REQ, b"", b"GET / HTTP/1.1\r\n\r\n", b"GET / HTTP/1.1\r\n\r\nX"] + conform.NOT_SERVED
    reqs += [conform.long_req(tick_ref.R - 23), conform.long_req(tick_ref.R - 22), b"a" * tick_ref.R, b"a" * (tick_ref.R - 1)]
    alph = b"\r\n\r\nGET / HTTP/1.1 a\x00\xff"
    for i in range(400):
        pre = conform.REQ_LINE[:rnd.randrange(17)] if i % 2 else b""
        b = pre + bytes(rnd.choice(alph) for _ in range(rnd.randrange(60)))
        if i % 3:
            p = rnd.randrange(len(b) + 1)
            b = b[:p] + b"\r\n\r\n" + b[p:]
        reqs.append(b)
    return reqs


def scenario_trace(path: Path) -> dict:
    port = 40000 + random.randrange(20000)
    srv = subprocess.Popen([sys.executable, "-I", str(HERE / "tick_ref.py"), "--port", str(port), "--host", "127.0.0.1",
                            "--nports", "2", "--trace", str(path)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(0.8)
        req = conform.BROWSER_REQ
        conns = [conform.Conn([(0, req)]),                                         # served, stays
                 conform.Conn([(0.2, b"GET /x HTTP/1.1\r\n\r\n")]),                 # the 404
                 conform.Conn([(0.3, b"GET / HTTP/1.1\r\nHost")]),                  # unfinished: aged out
                 conform.Conn([(0.4, req), (2.6, "close")]),                        # served, then hangs up
                 conform.Conn([(0.5, req + b"GET / HTTP/1.1\r\n\r\n")]),            # pipelined: dropped
                 conform.Conn([(0.6, req[:10]), (1.7, req[10:])], start=0.1)]       # split across a tick
        conform.run([("127.0.0.1", port), ("127.0.0.1", port + 1)], conns, 7.2)     # both listeners
        conform.close_all(conns)
        time.sleep(1.2)
    finally:
        srv.terminate()
        srv.wait()
    return {"received": [len(c.data) for c in conns]}


def lean_trace(path: Path):
    lines = path.read_text().splitlines()
    setup = json.loads(lines[0])["setup"]
    steps = []
    for ln in lines[1:]:
        try:
            s = json.loads(ln)
        except json.JSONDecodeError:
            break                                   # the last line, cut when the server was stopped
        c, r = s["call"], s["ret"]
        call = {"epollWait": lambda: f".epollWait {c[1]} {c[2]}", "epollAdd": lambda: f".epollAdd {c[1]} {c[2]}",
                "accept4": lambda: f".accept4 {c[1]}", "read": lambda: f".read {c[1]} {c[2]}",
                "sendto": lambda: f".sendto {c[1]} {lean_bytes(bytes(c[2]))}", "close": lambda: f".close {c[1]}",
                "clockGettime": lambda: ".clockGettime"}[c[0]]()
        ret = {"ok": lambda: f".ok {r[1]}", "err": lambda: f".err {r[1]}", "bytes": lambda: f".bytes {lean_bytes(bytes(r[1]))}",
               "events": lambda: f".events [{','.join(map(str, r[1]))}]", "time": lambda: f".time {r[1]}"}[r[0]]()
        steps.append(f"⟨{call}, {ret}⟩")
    return setup, steps


def mutants(steps):
    """Traces the loop law must reject, each one step changed: a chunk carrying count + 1, the first page sent with
    one byte changed, and a close of the listener."""
    out = []
    for i, st in enumerate(steps):
        m = re.match(r"⟨\.sendto (\d+) \[(.*)\], (.*)⟩", st)
        if m and len(m.group(2).split(",")) == 47:
            b = bytes(int(x) for x in m.group(2).split(","))
            u = conform.UPDATE.match(b[4:-2])
            nb = tick_ref.render(int(u.group(1)), int(u.group(2)) + 1)
            out.append(("count + 1", steps[:i] + [f"⟨.sendto {m.group(1)} {lean_bytes(nb)}, {m.group(3)}⟩"]))
            break
    for i, st in enumerate(steps):
        m = re.match(r"⟨\.sendto (\d+) \[(.*)\], (.*)⟩", st)
        if m and len(m.group(2).split(",")) > 400:
            b = bytearray(int(x) for x in m.group(2).split(","))
            b[200] ^= 1
            out.append(("page byte changed", steps[:i] + [f"⟨.sendto {m.group(1)} {lean_bytes(bytes(b))}, {m.group(3)}⟩"]))
            break
    out.append(("listener closed", steps[:3] + ["⟨.close 3, .ok 0⟩"]))   # fd 3: the first listener
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(HERE / "results" / "xcheck.json"))
    a = ap.parse_args(argv)
    import prove
    pkg = ROOT / "proto" / "tick.ilk"
    text, _segs, _laws = prove.generate(pkg, "loop", "aarch64", pkg / "impl" / "aarch64" / "loop.ilk.lean")
    reqs = corpus()
    samples = [(0, 0), (1765480000, 3), (12345678901, 65536), (9999999999, 99999), (1765480123, 42)]
    with tempfile.TemporaryDirectory() as tmp:
        tpath = Path(tmp) / "trace.jsonl"
        scen = scenario_trace(tpath)
        setup, steps = lean_trace(tpath)
    muts = mutants(steps)
    drv = [text, "open IlkLean.Linux", "namespace XCheck",
           "def firstBad (cap : Nat) (shown : Nat → Nat → Bool) (l : List Nat) (e t : Nat) : Trace → Trace → Nat → Option Nat",
           "  | _, [], _ => none",
           "  | h, s :: tr, i => if Tick.allowed cap shown l e t h s then firstBad cap shown l e t (h ++ [s]) tr (i + 1) else some i",
           "def trace : Trace := [" + ",\n  ".join(steps) + "]", "end XCheck",
           '#eval IO.println s!"HEAD {Tick.head}"', '#eval IO.println s!"NF {Tick.notFoundResponse}"']
    for t, c in samples:
        drv.append(f'#eval IO.println s!"R {t} {c} {{Tick.render {t} {c}}}"')
    for i, r in enumerate(reqs):
        drv.append(f'#eval IO.println s!"C {i} {{Tick.classify {lean_req(r)}}}"')
    lst, ep, tmr = "[" + ", ".join(map(str, setup["lsts"])) + "]", setup["ep"], setup["tmr"]
    drv.append(f'#eval IO.println s!"K {{kernelOk ({lst} ++ [{ep}, {tmr}]) XCheck.trace}}"')
    drv.append(f'#eval IO.println s!"F {{Tick.follows Tick.N Tick.exact {lst} {ep} {tmr} [] XCheck.trace}}"')
    drv.append(f'#eval IO.println s!"B {{XCheck.firstBad Tick.N Tick.exact {lst} {ep} {tmr} [] XCheck.trace 0}}"')
    for name, mt in muts:
        drv.append(f'#eval IO.println s!"M {{Tick.follows Tick.N Tick.exact {lst} {ep} {tmr} [] [' + ", ".join(mt) + ']}"')
    lean_dir = ROOT / "ilk" / "lean"
    f = lean_dir / f"xcheck_{os.getpid()}.lean"
    f.write_text("\n".join(drv) + "\n")
    lake = prove.find_tool("lake")
    t0 = time.monotonic()
    try:
        out = subprocess.run([lake, "env", "lean", str(f)], cwd=lean_dir, capture_output=True, text=True)
    finally:
        f.unlink()
    secs = time.monotonic() - t0
    got = {}
    for ln in out.stdout.splitlines():
        m = re.match(r"(HEAD|NF|R|C|K|F|B|M) (.*)", ln)
        if m:
            got.setdefault(m.group(1), []).append(m.group(2))
    errs = [ln for ln in (out.stdout + out.stderr).splitlines() if "error" in ln][:5]

    def as_bytes(s):
        return bytes(int(x) for x in s.strip("[]").split(",") if x.strip())
    bad = []
    if not got.get("HEAD") or as_bytes(got["HEAD"][0]) != tick_ref.HEAD or tick_ref.HEAD != conform.HEAD:
        bad.append("head differs")
    if not got.get("NF") or as_bytes(got["NF"][0]) != tick_ref.NOT_FOUND or tick_ref.NOT_FOUND != conform.NOT_FOUND:
        bad.append("notFoundResponse differs")
    for ln in got.get("R", []):
        t, c, b = ln.split(" ", 2)
        if as_bytes(b) != tick_ref.render(int(t), int(c)):
            bad.append(f"render {t} {c} differs")
    if len(got.get("R", [])) != len(samples):
        bad.append("render samples missing")
    verdicts = {}
    for ln in got.get("C", []):
        i, v = map(int, ln.split())
        r = reqs[i]
        verdicts[v] = verdicts.get(v, 0) + 1
        if not (v == tick_ref.classify(r) == conform.classify(r)):
            bad.append(f"classify {r[:30]!r}: Lean {v}, ref {tick_ref.classify(r)}, conform {conform.classify(r)}")
    if len(got.get("C", [])) != len(reqs):
        bad.append(f"only {len(got.get('C', []))} of {len(reqs)} verdicts came back")
    kern, fol, first = (got.get(k, ["?"])[0] for k in ("K", "F", "B"))
    if kern != "true":
        bad.append(f"the reference's trace breaks kernelOk: {kern}")
    if fol != "true":
        bad.append(f"the reference's trace breaks follows: first bad step {first}")
    if got.get("M", []) != ["false"] * len(muts):
        bad.append(f"mutated traces not all rejected: {list(zip([n for n, _ in muts], got.get('M', [])))}")
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S"), "host": socket.gethostname(), "lean_seconds": round(secs, 1),
           "bytes_checked": ["head", "notFoundResponse"] + [f"render {t} {c}" for t, c in samples],
           "verdicts_checked": len(reqs), "verdicts": {["pending", "serve", "404", "drop"][k]: n for k, n in verdicts.items()},
           "trace_steps": len(steps), "scenario_bytes_received": scen["received"], "kernelOk": kern, "follows": fol,
           "first_bad_step": first,
           "mutants_rejected": [n for (n, _), v in zip(muts, got.get("M", [])) if v == "false"], "ok": not bad and not errs, "problems": bad + errs}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res, indent=1))
    print("xcheck: PASS" if res["ok"] else "xcheck: FAIL")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
