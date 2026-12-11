#!/usr/bin/env python3
"""Does conform catch a server that breaks a law? Each mutant is tick_ref.py with one change; conform runs the checks
that should notice, and must FAIL. Run on a host where conform runs (tosh):

    python3 proto/tick.ilk/ref/mutants.py [--out proto/tick.ilk/ref/results/mutants.json]
"""
from __future__ import annotations

import argparse
import json
import random
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent

# (name, law broken, text in tick_ref.py, replacement, conform checks that should fail, extra conform args)
MUTANTS = [
    ("echo", "no echo (Wire)", "            send(fd, NOT_FOUND)\n", "            send(fd, NOT_FOUND + got)\n", "404,binary", []),
    ("count+1", "tickCount (exact)", "b = render(t, len(served))", "b = render(t, len(served) + 1)", "page", []),
    ("http1.0", "ex_http10", 'REQ_LINE = b"GET / HTTP/1.1\\r\\n"',
     'REQ_LINE = b"GET / HTTP/1.1\\r\\n"\nREQ_LINE10 = b"GET / HTTP/1.0\\r\\n"', "404", []),
    ("no-age-out", "mustClose (age A)", "                if c.age >= A:", "                if c.age >= 10 ** 9:", "undecided", []),
    ("first-read-only", "split_any_way", "c.st = feed(c.st, got)", "c.st = feed(START, got)", "split", []),
    ("leak-on-eof", "mustClose (hung up)", "        if not got:\n            close(fd)", "        if not got:\n            ep.unregister(fd)",
     "many", ["--many", "200"]),
    ("keep-slow", "mustClose (not taken whole)", "            if not send(fd, b):\n                close(fd)",
     "            send(fd, b)", "slow", ["--slow-limit", "200"]),
    ("blocking-send", "never waits for a client", "n = clients[fd].sock.send(b, socket.MSG_DONTWAIT | socket.MSG_NOSIGNAL)",
     "clients[fd].sock.setblocking(True); n = clients[fd].sock.send(b, socket.MSG_NOSIGNAL)", "slow", ["--slow-limit", "200"]),
    ("no-cap", "AtMostN", "            if len(clients) > cap:", "            if False:", "cap", ["--cap", "100"]),
]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(HERE / "results" / "mutants.json"))
    ap.add_argument("--only")
    a = ap.parse_args(argv)
    src = (HERE / "tick_ref.py").read_text()
    rows = []
    for name, law, old, new, checks, extra in MUTANTS:
        if a.only and name not in a.only.split(","):
            continue
        assert src.count(old) == 1, (name, old)
        mutated = src.replace(old, new)
        if name == "http1.0":       # serve HTTP/1.0 as well: accept either request line in step()
            mutated = mutated.replace("REQ_LINE[k] == b", "(REQ_LINE[k] == b or REQ_LINE10[k] == b)")
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "tick_ref.py").write_text(mutated)
            port = 40000 + random.randrange(20000)
            cap = ["--cap", "100"] if name == "no-cap" else []
            srv = subprocess.Popen([sys.executable, "-I", str(Path(tmp) / "tick_ref.py"), "--port", str(port),
                                    "--host", "127.0.0.1"] + cap, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            time.sleep(0.8)
            t0 = time.monotonic()
            r = subprocess.run([sys.executable, "-I", str(HERE / "conform.py"), f"127.0.0.1:{port}", "--nports", "8",
                                "--only", checks] + extra,
                               capture_output=True, text=True)
            srv.terminate()
            srv.wait()
        fails = [ln for ln in r.stdout.splitlines() if ln.startswith("FAIL")]
        caught = r.returncode != 0
        rows.append({"mutant": name, "law": law, "checks": checks, "caught": caught, "seconds": round(time.monotonic() - t0),
                     "fail_lines": fails[:3]})
        print(f"{'caught' if caught else 'MISSED'}  {name:16s} [{law}] by {checks}: {fails[0] if fails else r.stdout.strip()[-120:]}",
              flush=True)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps({"date": time.strftime("%Y-%m-%d %H:%M:%S"), "mutants": rows}, indent=1) + "\n")
    missed = [r["mutant"] for r in rows if not r["caught"]]
    print(f"mutants: {len(rows) - len(missed)}/{len(rows)} caught" + (f"; missed {missed}" if missed else ""))
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
