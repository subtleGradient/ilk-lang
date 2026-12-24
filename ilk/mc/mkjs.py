#!/usr/bin/env python3
"""Keep the viewer's copy of the encoding tables (a64.toml, wasm.toml) and of the plain words (say.toml) in step with the TOML.

    python3 ilk/mc/mkjs.py            rewrite the block between the markers in ilk/mc/ilk-mc.js
    python3 ilk/mc/mkjs.py --check    exit 1 if the block differs from what a64.toml generates

`file://` pages cannot fetch the TOML, so the viewer carries a generated copy (design note, section 9). The copy is
JSON with only what the viewer reads, in table order. Stdlib only (Python 3.11+ for tomllib)."""
import json
import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
JS = HERE / "ilk-mc.js"
BEGIN = "/* ilk-mc:table:begin"
END = "/* ilk-mc:table:end */"


def tables():
    """{isa: {ops: [...]}} from every <isa>.toml here that the viewer can interpret: a64.toml and wasm.toml. x64.toml's rows have
    another shape (no `pat`) and the viewer has no code for it, so an x64 listing stays the static page it is. Copying it
    in anyway stopped the viewer for every ISA (2026-12-24)."""
    out = {}
    for p in sorted(HERE.glob("*.toml")):
        d = tomllib.loads(p.read_text(encoding="utf-8"))
        if "ops" in d:          # wasm.toml: one row per opcode, `CODE NAME IMM CLASS`, and the IMM kinds' descriptions
            out[p.stem] = {"wasm": True, "ops": [r.split() for r in d["ops"].strip().splitlines()], "imm": d["imm"]}
            continue
        if not all("pat" in o for o in d.get("op", [{}])):
            continue
        out[p.stem] = {"ops": [{k: o[k] for k in ("name", "pat", "f", "class", "arm", "where", "undef", "asm") if k in o} for o in d["op"]]}
    return out


def words():
    """{isa: ["PATTERN => WORDS", ...]} from say.toml, in its order: the first row that matches a line wins."""
    d = tomllib.loads((HERE / "say.toml").read_text(encoding="utf-8"))
    return {isa: [r for r in rows.splitlines() if r.strip()] for isa, rows in d.items()}


def block():
    js = lambda x: json.dumps(x, separators=(",", ":"), ensure_ascii=False)
    return f"const TABLES = {js(tables())};\nconst SAY = {js(words())};\n"


def current(text):
    m = re.search(re.escape(BEGIN) + r"[^\n]*\*/\n(.*?)" + re.escape(END), text, re.S)
    if not m:
        sys.exit(f"{JS}: table markers not found")
    return m


def main():
    text = JS.read_text(encoding="utf-8")
    m = current(text)
    want = block()
    if "--check" in sys.argv:
        if m.group(1) != want:
            print("ilk/mc/ilk-mc.js: the embedded table differs from the TOML; run python3 ilk/mc/mkjs.py", file=sys.stderr)
            return 1
        print("ilk-mc.js holds the tables and words of the TOML")
        return 0
    JS.write_text(text[:m.start(1)] + want + text[m.end(1):], encoding="utf-8")
    print(f"wrote {len(want)} bytes of table into {JS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
