#!/usr/bin/env python3
"""Assemble the eight non-AMX aarch64 cells (and two one-instruction mutants for the diff test) the way ilk does,
and write their words, code/data marks and `objdump -d` lines to cells.json. Light: run it on an aarch64 host with
binutils (gold is fine). Stdlib only.

Flags: ilk's unity build passes gcc -O2 and -Wa,-I<tier dirs> (ilk/ilk.py write_build); a lone cell assembles to the
same .text bytes, checked against the published libmayaz.so/libdllm.so on 2026-12-09. Cells have no relocations."""
import json, re, struct, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
INC = [ROOT / "proto/mayaz.ilk/impl/aarch64", ROOT / "proto/common.ilk/impl/aarch64"]
CELLS = {n: ROOT / "proto/mayaz.ilk/impl/aarch64" / f"{n}.s" for n in ("bias", "geglu", "ln", "rope")}
CELLS |= {n: ROOT / "proto/common.ilk/impl/aarch64" / f"{n}.s" for n in ("colscale", "expneg", "gelu", "softmax")}
MUTANTS = {   # one inserted instruction: inside bias's outer loop; before expneg's adr setup
    "bias": ("        mul     x12, x9, x11\n", "        add     x12, x12, #0\n"),
    "expneg": ("        cbz     x2, 2f                        // n = 0: nothing to do (counsel F3)\n", "        add     x9, x9, #0\n"),
}


def run(*cmd):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, check=True).stdout


def text_bytes(obj):
    for l in run("readelf", "-SW", obj).splitlines():
        m = re.search(r"\]\s+\.text\s+\S+\s+([0-9a-f]+)\s+([0-9a-f]+)\s+([0-9a-f]+)", l)
        if m:
            _, off, sz = (int(x, 16) for x in m.groups())
            return Path(obj).read_bytes()[off:off + sz]


def one(src, tmp, name):
    obj = Path(tmp) / f"{name}.o"
    run("gcc", "-c", "-O2", *[f"-Wa,-I{d}" for d in INC], "-o", obj, src)
    data = text_bytes(obj)
    words = list(struct.unpack(f"<{len(data) // 4}I", data))
    marks = sorted((int(p[1], 16), p[7][1]) for p in (l.split() for l in run("readelf", "-sW", obj).splitlines())
                   if len(p) == 8 and p[7] in ("$x", "$d") and p[6] == "1")
    kinds = [next((m for a, m in reversed(marks) if a <= 4 * i), "x") for i in range(len(words))]
    lines = [l for l in run("objdump", "-d", obj).splitlines() if re.match(r"^\s*[0-9a-f]+:\t", l)]
    assert len(lines) == len(words)
    return {"words": words, "kinds": "".join(kinds), "objdump": lines}


def main():
    out = {"cells": {}, "mutants": {}}
    with tempfile.TemporaryDirectory() as tmp:
        for n, src in CELLS.items():
            out["cells"][n] = one(src, tmp, n)
        for n, (after, ins) in MUTANTS.items():
            text = CELLS[n].read_text()
            assert text.count(after) == 1
            m = Path(tmp) / f"{n}_mut.s"
            m.write_text(text.replace(after, after + ins))
            out["mutants"][n] = one(m, tmp, f"{n}_mut")
    Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("cells.json")).write_text(json.dumps(out, indent=0) + "\n")


if __name__ == "__main__":
    main()
