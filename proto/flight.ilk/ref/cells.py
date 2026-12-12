"""cells: talk to the machine-code program (bin/linux-aarch64/flight, built by `ilk elf` from
demo/flight.linux.ilk.a64.htm) and check its cells against the reference. Stdlib only.

    python3 cells.py [--run "qemu-aarch64-static"] [--bin PATH] [--count N] [--out results/cells.json]

The program reads records (u32 op, u32 length, payload) and answers each with (u32 length, bytes):
    op 1  numbers   payload binary64s           answer: per number, u8 length + text      (cell number)
    op 2  quote     u8 dollar, string bytes     answer: the quoted text                     (cell quote)
    op 3  textrow   string bytes                answer: one byte, 1 if a text row          (cell textrow)
    op 4  encode    arena                       answer: u32 status (0 ok) + the output      (cell encode)
    op 5  bench     u32 reps, arena             answer: u64 ns for reps encodes, u32 status, the output
"""
from __future__ import annotations

import argparse
import json
import random
import shlex
import struct
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(HERE))
import flight_ref as F  # noqa: E402


class Prog:
    def __init__(self, run="", binary=None):
        cmd = shlex.split(run) + [str(binary or PKG / "bin" / "linux-aarch64" / "flight")]
        self.p = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def call(self, op, payload: bytes) -> bytes:
        self.p.stdin.write(struct.pack("<II", op, len(payload)) + payload)
        self.p.stdin.flush()
        hdr = self.p.stdout.read(4)
        if len(hdr) < 4:
            raise RuntimeError(f"program ended (op {op}, rc {self.p.poll()})")
        n = struct.unpack("<I", hdr)[0]
        return self.p.stdout.read(n)

    def numbers(self, bits_list):
        out = self.call(1, b"".join(struct.pack("<Q", b) for b in bits_list))
        res, i = [], 0
        while i < len(out):
            n = out[i]
            res.append(out[i + 1:i + 1 + n])
            i += 1 + n
        return res

    def quote(self, b: bytes, dollar=False):
        return self.call(2, bytes([1 if dollar else 0]) + b)

    def textrow(self, b: bytes):
        return self.call(3, b)[0] == 1

    def encode(self, arena: bytes):
        out = self.call(4, arena)
        return struct.unpack("<I", out[:4])[0], out[4:]

    def bench(self, arena: bytes, reps: int):
        out = self.call(5, struct.pack("<I", reps) + arena)
        ns, st = struct.unpack("<QI", out[:12])
        return ns, st, out[12:]

    def close(self):
        self.p.stdin.close()
        return self.p.wait()


def number_cases(r: random.Random, n: int):
    import conform as C
    cases = [x.bits if isinstance(x, F.Num) else F.f64_bits(x) for x in C.hand_numbers()]
    cases += list(range(1, 4096))
    for e in range(0, 2047):
        cases += [e << 52, (e << 52) | ((1 << 52) - 1), (e << 52) + 1, (1 << 63) | (e << 52) | r.getrandbits(52)]
    for _ in range(n):
        v = C.gen_number(r)
        cases.append(v.bits if isinstance(v, F.Num) else F.f64_bits(v))
    return cases


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", default="")
    ap.add_argument("--bin")
    ap.add_argument("--count", type=int, default=20000)
    ap.add_argument("--only", default="number,quote,textrow,encode")
    ap.add_argument("--out")
    a = ap.parse_args()
    r = random.Random(1211)
    p = Prog(a.run, a.bin)
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "run": a.run}
    t0 = time.time()
    if "number" in a.only:
        cases = number_cases(r, a.count)
        got = []
        for i in range(0, len(cases), 4096):
            got += p.numbers(cases[i:i + 4096])
        bad = [(hex(b), g.decode(errors="replace"), F.number_text(b).decode()) for b, g in zip(cases, got)
               if g != F.number_text(b)]
        res["number"] = {"n": len(cases), "differ": len(bad), "first": bad[:10]}
        print("number", res["number"]["n"], "differ", len(bad), bad[:5], flush=True)
    res["seconds"] = round(time.time() - t0, 1)
    p.close()
    s = json.dumps(res, indent=1)
    if a.out:
        Path(a.out).write_text(s + "\n")
    ok = all(v.get("differ", 0) == 0 for v in res.values() if isinstance(v, dict))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
