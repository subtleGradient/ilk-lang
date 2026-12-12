#!/usr/bin/env python3
"""decode_parity: the model's decoder (IlkLean/Wasm/Decode.lean, through `wasmdiff --decode`) against ilk/mc/wasm.py,
which the listings use and which agrees with wasm-tools and WABT on every row (ilk/mc/wasmcheck.py).

    python3 decode_parity.py [-n BODIES] [--seed S] [--wasmdiff PATH] [--json OUT]

The bodies: every function of the Flight encoder (proto/flight.ilk/bin/wasm32/encode.wasm), then N random bodies from
test_wasm.Gen (every row of wasm.toml, random immediates, nested blocks, 5% of them with padded LEB128s; the model must
read a padded LEB128 as its value, since the binary format allows it), a share of them broken at a random byte. For each,
what the model may say is fixed by wasm.py: if wasm.py reads the whole body, its blocks nest and every instruction is
admitted (Decode.lean `admitted`), the model must give the same instructions with the same immediates and the same matched
else/end indices; otherwise it must say `none`. Exit 0 only if every body agrees.
"""
import argparse
import json
import random
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "ilk/mc"))
import wasm  # noqa: E402
import test_wasm  # noqa: E402

def admitted():
    """The model's own list (Decode.lean `admitted`), which ilk/test_ilk.py holds equal to subset.toml [wasm]."""
    import re
    src = (ROOT / "ilk/lean/IlkLean/Wasm/Decode.lean").read_text()
    return set(re.findall(r'"([a-z0-9_.]+)"', src[src.index("def admitted"):src.index("]", src.index("def admitted"))]))


ADMITTED = admitted()
M = {32: (1 << 32) - 1, 64: (1 << 64) - 1}


def name(op):
    """The admitted-list name of an op: the typed select (0x1c) shares its text name with select (0x1b) but is not admitted."""
    return "select (typed)" if op.imm == "sel" else op.name


def bt(imm):
    t = imm[0]
    return "e" if t == "" else f"v:{t}" if isinstance(t, str) else f"x:{t}"


def expect(body: bytes):
    r = wasm.R(body)
    ins = []
    try:
        while r.p < len(body):
            ins.append(wasm.read_ins(r))
    except wasm.Bad:
        return "none"
    if any(name(i.op) not in ADMITTED for i in ins):
        return "none"
    stack, ends, elses = [], {}, {}
    for k, i in enumerate(ins):
        n = i.op.name
        if n in ("block", "loop", "if"):
            stack.append(k)
        elif n == "else":
            if not stack or ins[stack[-1]].op.name != "if" or stack[-1] in elses:
                return "none"
            elses[stack[-1]] = k
        elif n == "end":
            if not stack:
                if k != len(ins) - 1:
                    return "none"
                continue
            o = stack.pop()
            ends[o] = k
    if stack or not ins or ins[-1].op.name != "end" or any(ins[o].op.name != "end" for o in []):
        return "none"
    if any(k == len(ins) - 1 for k in ends.values()):
        return "none"
    out = []
    for k, i in enumerate(ins):
        n, imm, kd = i.op.name, i.imm, i.op.imm
        if n == "block":
            out.append(f"block {bt(imm)} {ends[k]}")
        elif n == "loop":
            out.append(f"loop {bt(imm)}")
        elif n == "if":
            e = ends[k]
            out.append(f"if {bt(imm)} {elses.get(k, e)} {e}")
        elif n == "else":
            o = next(o for o, x in elses.items() if x == k)
            out.append(f"else {ends[o]}")
        elif n == "br_table":
            out.append(f"br_table [{', '.join(map(str, imm[0]))}] {imm[1]}")
        elif kd in wasm.NATURAL:
            out.append(f"{n} {imm[1]}")
        elif n in ("i32.const", "i64.const"):
            out.append(f"{n} {imm[0] & M[32 if n[1] == '3' else 64]}")
        elif n == "f64.const":
            out.append(f"{n} {imm[0]}")
        elif n == "v128.const":
            out.append(f"{n} {int.from_bytes(imm[0], 'little')}")
        elif kd in ("l", "f", "loc", "glo"):
            out.append(f"{n} {imm[0]}")
        else:
            out.append(n)
    return "; ".join(out)


def bodies(n, seed):
    enc = (ROOT / "proto/flight.ilk/bin/wasm32/encode.wasm").read_bytes()
    m = wasm.decode(enc)
    out = [b"".join(i.raw or wasm.enc(i) for i in f.body) + b"\x0b" for f in m.funcs()]
    r = random.Random(seed)
    g = test_wasm.Gen(r, 0.05)
    adm_ops = [o for o in g.body_ops if o.name in ADMITTED]
    while len(out) < n + len(m.funcs()):
        if r.random() < 0.8:
            g.body_ops = adm_ops                       # mostly admitted instructions, so most bodies decode
        else:
            g.body_ops = [o for o in wasm.table()[0].values() if o.name not in ("else", "end")]
        ins = g.body(r.randrange(1, 30), 6)
        b = b"".join(i.raw or wasm.enc(i) for i in ins) + b"\x0b"
        if r.random() < 0.05:
            k = r.randrange(len(b))
            b = b[:k] + bytes([r.getrandbits(8)]) + b[k + 1:] if r.random() < 0.5 else b[:k]
        out.append(b)
    return out, len(m.funcs())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("-n", type=int, default=1000000)
    ap.add_argument("--seed", default="wasm-decode-1")
    ap.add_argument("--wasmdiff", default=str(HERE.parent / ".lake/build/bin/wasmdiff"))
    ap.add_argument("--json")
    a = ap.parse_args()
    bs, nenc = bodies(a.n, a.seed)
    with tempfile.TemporaryDirectory() as td:
        inp, outp = Path(td) / "in", Path(td) / "out"
        inp.write_text("\n".join(b.hex() for b in bs) + "\n")
        subprocess.run([a.wasmdiff, "--decode", str(inp), str(outp)], check=True)
        got = outp.read_text().splitlines()
    bad, decoded = [], 0
    for b, g in zip(bs, got):
        e = expect(b)
        decoded += e != "none"
        if e != g and len(bad) < 20:
            bad.append({"body": b.hex()[:200], "want": e[:300], "model": g[:300]})
        elif e != g:
            bad.append(None)
    rep = {"bodies": len(bs), "encoder_functions": nenc, "decoded": decoded, "refused": len(bs) - decoded,
           "differ": len(bad), "first": [x for x in bad if x][:20],
           "verdict": "DECODE PARITY PASS" if not bad and len(got) == len(bs) else "DECODE PARITY FAIL"}
    print(json.dumps(rep, indent=1)[:4000])
    if a.json:
        Path(a.json).parent.mkdir(parents=True, exist_ok=True)
        Path(a.json).write_text(json.dumps(rep, indent=1) + "\n")
    return 0 if not bad and len(got) == len(bs) else 1


if __name__ == "__main__":
    sys.exit(main())
