#!/usr/bin/env python3
"""Keep the viewer's copy of the encoding table in step with the TOML.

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
    """{isa: {ops: [...]}} from every <isa>.toml here (a64.toml today)."""
    out = {}
    for p in sorted(HERE.glob("*.toml")):
        d = tomllib.loads(p.read_text(encoding="utf-8"))
        out[p.stem] = {"ops": [{**{k: o[k] for k in ("name", "op", "pat", "f", "class", "asm")}, **{k: o[k] for k in ("alias", "where") if k in o}} for o in d["op"]]}
    return out


def block():
    body = json.dumps(tables(), separators=(",", ":"), ensure_ascii=False)
    return f"const TABLES = {body};\n"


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
            print("ilk/mc/ilk-mc.js: the embedded table differs from a64.toml; run python3 ilk/mc/mkjs.py", file=sys.stderr)
            return 1
        print("ilk-mc.js table matches a64.toml")
        return 0
    JS.write_text(text[:m.start(1)] + want + text[m.end(1):], encoding="utf-8")
    print(f"wrote {len(want)} bytes of table into {JS}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
