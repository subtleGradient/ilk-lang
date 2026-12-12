"""conform: React's own Flight encoder, the reference and (later) any implementation, byte for byte, on the same arenas;
then React's own client decodes the output. Runs on tosh (Node; tools/ilk-remote), never on gold.

    python3 conform.py [--count N] [--seed S] [--jobs J] [--edge] [--impl CMD] [--out results/conform.json]

Values: the hand-made edge cases (`hand()`), then N generated ones (`gen`). Each value becomes an arena (flight_ref.arena),
which must pass `validate`. Per arena:
  * react   == reference                              (encode.mjs: renderToPipeableStream, or server.edge with --edge)
  * stream(arena, P) joined == reference, for P in a few sizes, every piece P bytes but the last
  * len(reference) <= bound(arena)
  * React's client (decode.mjs) gives back clientView(value), with the bytes fed in pieces of a random size
  * --impl CMD: CMD reads base64 arenas on stdin, one per line, and writes base64 outputs; each must equal the reference
React's package is ref/react (npm `19.3.0-canary-b5cdbc46-20261210`, whose Flight sources equal the pin; README).
"""
from __future__ import annotations

import argparse
import base64
import json
import math
import os
import random
import struct
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import flight_ref as F  # noqa: E402

REACT = HERE / "react"
NAN_BITS = [0x7FF8000000000000, 0xFFF8000000000000, 0x7FF0000000000001, 0x7FFFFFFFFFFFFFFF, 0xFFF0000000000001,
            0x7FF4000000000000]


def bits_of(x):
    return F.f64_bits(x)


def from_bits(b):
    return struct.unpack("<d", struct.pack("<Q", b))[0]


# ------------------------------------------------------------------------------------------------------ hand cases
def hand_numbers():
    xs = [0.0, -0.0, 1.0, -1.0, 0.1, 0.2, 0.3, 0.1 + 0.2, 1 / 3, 2 / 3, 123.456, -123.456, 1e21, 1e20, 1e-7, 1e-6,
          1.5e-7, 1.5e-6, 123e-20, 1e300, 1e-300, 5e-324, -5e-324, 2.2250738585072014e-308, 2.225073858507201e-308,
          1.7976931348623157e308, -1.7976931348623157e308, 2.0**53, 2.0**53 + 2, 2.0**53 - 1, 2.0**31, 2.0**32, 2.0**63,
          2.0**64, 9007199254740993.0, 4.35, 0.000001, 0.0000001, 123456789012345680000.0, 1.2345678901234567e21,
          100.0, 1e15, 1e16, 1e17, 1.5, 2.5, 0.5, 9.5367431640625e-7, 4.940656458412465e-324, 1e23, 8.41e21, 5e-310,
          1.7e308, 2.0**-1022, 2.0**-1074, 2.0**1023, 2.0**-1023, 1e22, 1e-5, 0.001, 299792458.0, 6.02214076e23,
          float("inf"), float("-inf"), float("nan")]
    out = [F.Num(bits_of(x)) for x in xs]
    for x in (1e21, 1e-7, 1e-6, 2.0**53, 1e23, 5e-324, 2.0**-1022, 1.7976931348623157e308, 1e16, 0.1):
        for d in (math.inf, -math.inf):
            y = math.nextafter(x, d)
            out.append(F.Num(bits_of(y)))
            out.append(F.Num(bits_of(math.nextafter(y, d))))
    out += [F.Num(b) for b in NAN_BITS]
    return out


def hand():
    big = "x" * 1024
    vals = [None, True, False, F.UNDEF, [], {}, "", "$", "$$", "$a", "$undefined", "a$", "@", "\x00", "\x1f\x7f",
            '"\\/\b\f\n\r\t', "  ", "é", "😀", "\ud800", "\udfff", "\udc00\ud800", "😀", "\ud83d",
            "a\ud800b", "�﻿퟿", [None, True, False, F.UNDEF], {"a": F.UNDEF, "b": 1},
            {"__proto__": 1, "x": 2}, {"": "", "$k": "$v"}, {"0": 0, "1": 1, "10": 10, "a": "a", "4294967295": 0},
            [[[[[]]]]], {"a": {"b": {"c": {}}}}, big[:-1], big, "$" + big[1:], "$" + big, "😀" * 512, "😀" * 511 + "a",
            "é" * 1024, "€" * 1023, "€" * 1024, "€" * 1365, "€" * 1366, "\ud800" + big,
            big + "\ud800", [big, big, {"k": big}], {"t": big, "u": "$" + big, "v": "x"}, "\n" * 1024, '"' * 1024]
    vals += hand_numbers()
    vals.append([F.Num(bits_of(x)) for x in (0.1, -0.0, math.inf, math.nan)])
    deep = None
    for _ in range(F.MAX_DEPTH):
        deep = [deep]
    vals.append(deep)
    return vals


# ------------------------------------------------------------------------------------------------------ generator
def gen_number(r: random.Random):
    k = r.randrange(12)
    if k == 0:
        return F.Num(r.getrandbits(64))
    if k == 1:
        return F.Num(r.choice(NAN_BITS + [0, 1 << 63, 0x7FF0000000000000, 0xFFF0000000000000]))
    if k == 2:
        return float(r.randint(-1000, 1000))
    if k == 3:
        return float(r.randint(-(2**53), 2**53))
    if k == 4:   # decimals with few digits, the common case in real data
        d = r.randint(1, 17)
        s = str(r.randrange(10 ** (d - 1), 10**d))
        return float(("-" if r.random() < 0.3 else "") + s + "e" + str(r.randint(-30, 30)))
    if k == 5:   # wide exponent decimals
        d = r.randint(1, 17)
        s = str(r.randrange(10 ** (d - 1), 10**d))
        return float(s + "e" + str(r.randint(-340, 310)))
    if k == 6:   # powers of ten and their neighbours
        x = float("1e%d" % r.randint(-323, 308))
        for _ in range(r.randint(0, 3)):
            x = math.nextafter(x, r.choice((math.inf, -math.inf)))
        return x
    if k == 7:   # powers of two (asymmetric rounding interval) and neighbours
        x = math.ldexp(1.0, r.randint(-1074, 1023))
        for _ in range(r.randint(0, 2)):
            x = math.nextafter(x, r.choice((math.inf, -math.inf)))
        return F.Num(bits_of(x) | (r.getrandbits(1) << 63))
    if k == 8:   # subnormals
        return F.Num(r.getrandbits(52) | (r.getrandbits(1) << 63))
    if k == 9:   # the format boundaries: n = 21/22, n = -5/-6
        x = r.choice((1e21, 1e-7, 1e-6, 1e20, 1e22, 1e-5)) * r.choice((1, 1.5, 9.99, 1.2345, 9.999999999999999))
        for _ in range(r.randint(0, 2)):
            x = math.nextafter(x, r.choice((math.inf, -math.inf)))
        return x
    if k == 10:
        return r.uniform(-1e6, 1e6)
    return F.Num(r.getrandbits(1) << 63 | r.randint(1, 2046) << 52 | r.getrandbits(52))


SPECIAL = [0x00, 0x01, 0x08, 0x09, 0x0A, 0x0C, 0x0D, 0x1F, 0x20, 0x22, 0x24, 0x2F, 0x5C, 0x7F, 0x80, 0xA0, 0x2028,
           0x2029, 0xD7FF, 0xD800, 0xDBFF, 0xDC00, 0xDFFF, 0xE000, 0xFEFF, 0xFFFD, 0xFFFF, 0x10000, 0x1F600, 0x10FFFF]


def gen_char(r: random.Random):
    k = r.randrange(10)
    if k < 5:
        return chr(r.randint(0x20, 0x7E))
    if k == 5:
        return chr(r.choice(SPECIAL))
    if k == 6:
        return chr(r.randint(0, 0x1F))
    if k == 7:
        return chr(r.randint(0x80, 0xFFFF))
    if k == 8:
        return chr(r.randint(0xD800, 0xDFFF))
    return chr(r.randint(0x10000, 0x10FFFF))


def gen_string(r: random.Random, long_ok=True):
    k = r.randrange(20)
    if k == 0 and long_ok:   # around the text-row threshold: 1024 UTF-16 units
        unit = r.choice(("a", "é", "€", "😀", "\n", '"', "$"))
        per = 2 if unit == "😀" else 1
        n = (1024 + r.randint(-3, 3)) // per
        s = unit * n
        if r.random() < 0.3:
            i = r.randrange(len(s) + 1)
            s = s[:i] + gen_char(r) + s[i:]
        if r.random() < 0.2:
            s = "$" + s
        return s
    if k == 1:
        return "$" + "".join(gen_char(r) for _ in range(r.randint(0, 6)))
    if k == 2:
        return r.choice(("", "$", "$$", "$undefined", "$NaN", "$-0", "$1", "$L1", "$@1", "a"))
    n = r.choice((0, 1, 2, 3, 5, 8, 13, 40))
    return "".join(gen_char(r) for _ in range(n))


def gen_key(r: random.Random):
    k = r.randrange(8)
    if k == 0:
        return str(r.choice((0, 1, 2, 10, 99, 4294967294, 4294967295, 4294967296)))
    if k == 1:
        return r.choice(("01", "-1", "1.5", "__proto__", "", "$", "$ref", "constructor", "toString", "a:b"))
    return gen_string(r, long_ok=False)


def gen_value(r: random.Random, depth=0):
    k = r.randrange(14 if depth < 5 else 10)
    if k == 0:
        return None
    if k == 1:
        return r.random() < 0.5
    if k == 2:
        return F.UNDEF
    if k in (3, 4, 5):
        return gen_number(r)
    if k in (6, 7, 8, 9):
        return gen_string(r)
    if k in (10, 11):
        return [gen_value(r, depth + 1) for _ in range(r.choice((0, 1, 2, 3, 5)))]
    d = {}
    for _ in range(r.choice((0, 1, 2, 3, 5))):
        d[F.merge_pairs(gen_key(r))] = gen_value(r, depth + 1)
    order = F.js_order(list(d))
    return {key: d[key] for key in order}


def gen(seed, count):
    r = random.Random(seed)
    return [gen_value(r) for _ in range(count)]


# ------------------------------------------------------------------------------------------------------ checks
def ref_batch(arenas_b64, seed):
    """Reference side for a batch: (encode, failures of stream/bound/validate)."""
    r = random.Random(seed)
    outs, bad = [], []
    for i, a64 in enumerate(arenas_b64):
        a = base64.b64decode(a64)
        why = F.validate(a)
        if why:
            bad.append((i, "validate: " + why))
        e = F.encode(a)
        outs.append(e)
        for p in (1, r.randint(2, 17), 64, 4096):
            ps = list(F.stream(a, p))
            if b"".join(ps) != e or any(len(x) != p for x in ps[:-1]) or not (0 < len(ps[-1]) <= p):
                bad.append((i, "stream %d" % p))
        if len(e) > F.bound(a):
            bad.append((i, "bound %d > %d" % (len(e), F.bound(a))))
    return outs, bad


def run_node(args, inp: bytes, react_server: bool):
    env = dict(os.environ, NODE_ENV="production")
    cmd = ["node"] + (["--conditions=react-server"] if react_server else []) + args
    p = subprocess.run(cmd, input=inp, cwd=REACT, env=env, capture_output=True, check=False)
    if p.returncode:
        sys.stderr.write(p.stderr.decode(errors="replace"))
        raise SystemExit("node failed: %s" % " ".join(cmd))
    return p.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--count", type=int, default=2000)
    ap.add_argument("--seed", default="flight-1")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--batch", type=int, default=50000)
    ap.add_argument("--edge", action="store_true")
    ap.add_argument("--no-hand", action="store_true")
    ap.add_argument("--impl")
    ap.add_argument("--out")
    a = ap.parse_args()
    t0 = time.time()
    res = {"date": time.strftime("%Y-%m-%d %H:%M:%S %z"), "seed": a.seed, "count": a.count, "hand": 0,
           "server": "edge" if a.edge else "node", "react": "19.3.0-canary-b5cdbc46-20261210",
           "node": subprocess.run(["node", "--version"], capture_output=True, text=True).stdout.strip(),
           "values": 0, "react_equal": 0, "react_diff": [], "ref_fail": [], "decoded": 0, "decoded_equal": 0,
           "decode_mismatch": [], "impl_equal": None}
    batches = []
    if not a.no_hand:
        hv = hand()
        res["hand"] = len(hv)
        batches.append(("hand", hv))
    done = 0
    bi = 0
    while done < a.count:
        n = min(a.batch, a.count - done)
        batches.append(("gen", (f"{a.seed}:{bi}", n)))
        done += n
        bi += 1
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for kind, spec in batches:
            vals = spec if kind == "hand" else gen(*spec)
            arenas = [base64.b64encode(F.arena(v)).decode() for v in vals]
            chunk = max(1, len(arenas) // (a.jobs * 4))
            futs = [pool.submit(ref_batch, arenas[i:i + chunk], i) for i in range(0, len(arenas), chunk)]
            react_out = run_node(["encode.mjs", "edge" if a.edge else "node"], ("\n".join(arenas) + "\n").encode(),
                                 True).decode().split()
            assert len(react_out) == len(arenas), (len(react_out), len(arenas))
            refs = []
            for i, f in zip(range(0, len(arenas), chunk), futs):
                outs, bad = f.result()
                refs += outs
                res["ref_fail"] += [(kind, i + j, w) for j, w in bad][:20 - len(res["ref_fail"])] if bad else []
            r = random.Random(str(spec)[:64])
            pairs = []
            for i, (a64, ro, rf) in enumerate(zip(arenas, react_out, refs)):
                res["values"] += 1
                rb = base64.b64decode(ro)
                if rb == rf:
                    res["react_equal"] += 1
                elif len(res["react_diff"]) < 20:
                    res["react_diff"].append({"kind": kind, "i": i, "arena": a64[:400], "react": rb[:300].decode(
                        "utf-8", "replace"), "ref": rf[:300].decode("utf-8", "replace")})
                pairs.append(f"{a64} {ro} {r.choice((0, 0, 1, 2, 3, 7, 64, 1000))}")
            rep = json.loads(run_node(["decode.mjs"], ("\n".join(pairs) + "\n").encode(), False))
            res["decoded"] += rep["decoded"]
            res["decoded_equal"] += rep["equal"]
            res["decode_mismatch"] += rep["mismatches"][:20 - len(res["decode_mismatch"])]
            if a.impl:
                p = subprocess.run(a.impl, shell=True, input=("\n".join(arenas) + "\n").encode(), capture_output=True)
                io = p.stdout.decode().split("\n")[:len(refs)]
                eq = 0
                for i, (x, y, ro) in enumerate(zip(io, refs, react_out)):
                    if base64.b64decode(x) == y == base64.b64decode(ro):
                        eq += 1
                    elif len(res.setdefault("impl_diff", [])) < 20:
                        res["impl_diff"].append({"kind": kind, "i": i, "arena": arenas[i][:400],
                                                 "impl": base64.b64decode(x)[:300].decode("utf-8", "replace")})
                res["impl_equal"] = (res["impl_equal"] or 0) + eq
            print(f"{kind}: {res['values']} values, react==ref {res['react_equal']}, impl {res['impl_equal']}, decoded {res['decoded_equal']}"
                  f"/{res['decoded']}, ref failures {len(res['ref_fail'])}, {time.time() - t0:.0f}s", flush=True)
    res["seconds"] = round(time.time() - t0, 1)
    ok = (res["react_equal"] == res["values"] and res["decoded_equal"] == res["decoded"] and not res["ref_fail"]
          and (not a.impl or res["impl_equal"] == res["values"]))
    res["verdict"] = ("tested: React == reference on %d/%d values, React's client decodes %d/%d" %
                      (res["react_equal"], res["values"], res["decoded_equal"], res["decoded"]))
    if a.impl:
        res["verdict"] += "; implementation == React on %d/%d (%s)" % (res["impl_equal"], res["values"], a.impl)
    s = json.dumps(res, indent=1, ensure_ascii=False)
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(s + "\n")
    print(s if not ok else res["verdict"])
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
