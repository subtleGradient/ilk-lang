#!/usr/bin/env python3
"""Write test/decode_fuzz.txt: words near the cell's words, and what objdump makes of each.

    python3 ilk/lean/test/a64_decode_fuzz.py        (an AArch64 host with binutils: `as`, `objdump`; light)

Words: every word of the cell (test/MayazBiasAarch64.objdump.txt), each with every single bit flipped, 12 seeded
two-bit flips of each, and 600 seeded random words; then the four words common:colscale/aarch64 adds (MORE) and the words
tick's cells add (TICK), with the same flips, after the rest so that the earlier rows stay as they were. Each row is `word<TAB>text`, the text being
`objdump -d -M no-aliases` with the comment dropped and a branch target written as its distance from the
instruction (64-bit, hex). test/A64Bias.lean then requires that every word the Lean decoder accepts prints as
exactly that text: a mask that is too loose would accept a word objdump reads differently.
"""
import random
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
# colscale's ld1 {v0.4s-v3.4s}, [x6] · ld1 {v4.4s-v7.4s}, [x7], #64 · fmul v0.4s, v0.4s, v4.4s · st1 {v0.4s-v3.4s}, [x6], #64,
# and a four-register load whose register numbers wrap (v30, v31, v0, v1) from SP
MORE = [0x4C4028C0, 0x4CDF28E4, 0x6E24DC00, 0x4C9F28C0, 0x4C402BFE]
# tick's five (A-0013): adr x9, +0x74 · udiv x13, x1, x12 · msub x14, x13, x12, x1 · strb w14, [x0, x10] ·
# ldrb w11, [x2, x10]; then ldrb from SP, adr backwards to x30, udiv and msub through xzr
TICK = [0x100003A9, 0x9ACC082D, 0x9B0C85AE, 0x382A680E, 0x386A684B, 0x386A6BEB, 0x70FFFFFE, 0x9ADF083F, 0x9B1FFC20]


def main() -> int:
    cell = [int(ln.split("\t")[1], 16) for ln in (HERE / "MayazBiasAarch64.objdump.txt").read_text().splitlines()
            if ln and not ln.startswith("#")]
    rng = random.Random(20261209)
    words = list(cell)
    for w in cell:
        words += [w ^ (1 << b) for b in range(32)]
        words += [w ^ (1 << a) ^ (1 << b) for a, b in (rng.sample(range(32), 2) for _ in range(12))]
    words += [rng.getrandbits(32) for _ in range(600)]
    for w in MORE + TICK:
        words += [w] + [w ^ (1 << b) for b in range(32)]
        words += [w ^ (1 << a) ^ (1 << b) for a, b in (rng.sample(range(32), 2) for _ in range(12))]
    words = list(dict.fromkeys(words))
    with tempfile.TemporaryDirectory() as tmp:
        src, obj = Path(tmp) / "w.s", Path(tmp) / "w.o"
        src.write_text("".join(f".inst 0x{w:08x}\n" for w in words))
        subprocess.run(["as", "-o", obj, src], check=True)
        dis = subprocess.run(["objdump", "-d", "-M", "no-aliases", obj], check=True, capture_output=True, text=True).stdout
        version = subprocess.run(["objdump", "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    rows = []
    for ln in dis.splitlines():
        m = re.match(r"^\s*([0-9a-f]+):\t([0-9a-f]{8}) \t(.*)$", ln)
        if not m:
            continue
        at, text = int(m.group(1), 16), m.group(3).split("//")[0]
        text = re.sub(r"\b([0-9a-f]+) <[^>]+>", lambda t: f"{(int(t.group(1), 16) - at) % 2 ** 64:#x}", text)
        mnemonic, _, operands = text.strip().partition("\t")
        rows.append((int(m.group(2), 16), f"{mnemonic} {operands.strip()}".strip()))
    if [w for w, _ in rows] != words:
        print("a64_decode_fuzz: objdump did not return the words in order", file=sys.stderr)
        return 2
    head = f"# objdump -d -M no-aliases ({version}) on {len(words)} words: the cells', bit flips of them, random. word, text.\n"
    (HERE / "decode_fuzz.txt").write_text(head + "".join(f"{w:08x}\t{t}\n" for w, t in rows))
    print(f"wrote test/decode_fuzz.txt: {len(rows)} words")
    return 0


if __name__ == "__main__":
    sys.exit(main())
