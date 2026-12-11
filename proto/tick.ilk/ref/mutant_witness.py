#!/usr/bin/env python3
"""mutant_witness: wire-level witnesses for blind mutants that conform did not catch. Each probe runs against the real
server and against the server with one mutated cell built in (conform_mutants.build), each in its own `unshare -rn`
under RUN (qemu-aarch64-static by default). A witness is a probe whose bytes on the wire differ between the two, with
the real server's bytes being the law's. Test code.

    python3 proto/tick.ilk/ref/mutant_witness.py            (tosh; needs baseline/out/loadgen for the R3 probe)

Probes (each names the law it shows broken):
  M2  R + 1 bytes (Limit's longReq (R - 22)), sent as 1000 bytes, a pause, then the rest, so the server's reads of 4096
      put bytes R and R + 1 in one read. Law: the 404.
  M5  "GET / HTTP/1.1\\r\\n\\r\\r\\n": a bare CR at the start of a line, then CR LF. Law: pending, nothing sent.
  S5  one client served and one connected that sends nothing; the served client's next count. Law: 1.
  R3  10 000 clients (loadgen); the largest count any chunk carried. Law: 10 000.
"""
from __future__ import annotations

import json
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conform_mutants as cm  # noqa: E402

REAL = cm.PKG / "bin" / "linux-aarch64" / "tick"
R = 16384
REQ = b"GET / HTTP/1.1\r\n"


def recv_for(s, secs):
    s.settimeout(0.2)
    out, t = b"", time.time()
    while time.time() - t < secs:
        try:
            b = s.recv(65536)
            if not b:
                break
            out += b
        except socket.timeout:
            pass
    return out


def probe_m2():
    req = REQ + b"X: " + b"a" * (R - 22) + b"\r\n\r\n"
    assert len(req) == R + 1
    s = socket.create_connection(("127.0.0.1", 8080))
    s.sendall(req[:1000]); time.sleep(0.3); s.sendall(req[1000:])
    got = recv_for(s, 2.0)
    return got.split(b"\r\n")[0].decode("latin1")


def probe_m5():
    s = socket.create_connection(("127.0.0.1", 8081))
    s.sendall(REQ + b"\r\r\n")
    got = recv_for(s, 1.5)
    return got.split(b"\r\n")[0].decode("latin1") or "(nothing)"


def probe_s5():
    a = socket.create_connection(("127.0.0.1", 8082))
    a.sendall(REQ + b"Host: x\r\n\r\n")
    recv_for(a, 0.3)
    b = socket.create_connection(("127.0.0.1", 8083))       # connected, says nothing
    got = recv_for(a, 2.2)
    counts = [got[i + 24:i + 29].decode() for i in range(len(got)) if got.startswith(b'<script>t("', i)]
    b.close()
    return "counts " + ",".join(counts)


def probe_r3():
    lg = cm.PKG / "baseline" / "out" / "loadgen"
    if not lg.exists():
        subprocess.run(["cc", "-O2", "-o", str(lg), str(cm.PKG / "baseline" / "loadgen.c")], check=True)
    r = subprocess.run([str(lg), "-p", "8080,8081,8082,8083,8084,8085,8086,8087", "-n", "10000", "-r", "5000", "-d", "3", "-w", "2"],
                       capture_output=True, text=True)
    res = json.loads(next(l for l in r.stdout.splitlines() if l.startswith("RESULT "))[7:])
    return f"streaming {res['streaming']}, largest count carried {res['srv_clients_max']}"


PROBES = {"M2": ("parse", "M2-step-one-past-R", probe_m2), "M5": ("parse", "M5-cr-at-h-ge-2", probe_m5),
          "S5": ("slots", "S5-count-connected", probe_s5), "R3": ("render", "R3-count-one-digit-early", probe_r3)}


def under(exe, key):
    code = (f"import sys; sys.path.insert(0, {str(HERE)!r}); import mutant_witness as w; print(w.PROBES[{key!r}][2]())")
    script = (f"ip link set lo up; ulimit -n $(ulimit -Hn); {sys.argv[1] if len(sys.argv) > 1 else 'qemu-aarch64-static'} "
              f"{exe} >/dev/null 2>&1 & s=$!; sleep 2; {sys.executable} -c {json.dumps(code)}; kill $s; wait $s 2>/dev/null")
    r = subprocess.run(["unshare", "-rn", "bash", "-c", script], capture_output=True, text=True)
    return (r.stdout.strip().splitlines() or [r.stderr.strip()[-200:]])[-1]


def main():
    rows = []
    for key, (cell, name, _) in PROBES.items():
        with tempfile.TemporaryDirectory() as tmp:
            exe = cm.build(cell, name, cm.mutants(cell)[name]["edits"], Path(tmp))
            row = {"mutant": name, "real": under(REAL, key), "mutant_server": under(exe, key)}
        row["witness"] = row["real"] != row["mutant_server"]
        rows.append(row)
        print(json.dumps(row), flush=True)
    (HERE / "results" / "mutants-conform" / "witness.json").write_text(json.dumps(rows, indent=1) + "\n")


if __name__ == "__main__":
    main()
