#!/usr/bin/env python3
"""wasmgate: the gate and the identity of a WebAssembly cell (a module listing, <col>.ilk.wasm.htm). Stdlib only.

    ilk wasm LISTING              check, then write the published module and print its size, sha256 and identity
    ilk wasm --check LISTING...   check only; exit 1 on drift, with the listing diff
    ilk wasm --accept LISTING     write the listing from its source (<col>.wat beside it), then check
    ilk wasm --id LISTING         print the identity only

The convention, written once (2026-12-11, for proto/flight.ilk; design: proto/notes/ilk-mc-listing-design.md §15.2):

  cell       PKG/impl/wasm/<col>.ilk.wasm.htm is a WebAssembly cell: the listing IS the module, and `ilk words -o` makes
             its bytes with no assembler. A WebAssembly tier is named `wasm`: one portable tier, because a module is
             the same bytes on every engine.
  source     optional: <col>.wat beside it, in the text format any tool reads (names, folded instructions, comments).
             It plays the part a .s plays beside an Arm listing: `--accept` writes the listing from it (`ilk fmt` of
             its text, so its `;;` comments become the listing's notes), and the gate refuses the two when their bytes
             differ. A listing with no source is the cell by itself.
  published  PKG/bin/wasm32/<col>.wasm: written by `ilk wasm LISTING` from the listing's bytes, and refused by the
             gate when it differs from them. The JavaScript host loads this file.
  gate       `--check` reads the listing (canonical form only), reads the source to bytes if there is one, and requires
             source bytes == listing bytes == published bytes. On a difference it prints the listing diff (the
             committed listing against the one the source makes) and exits 1. `ilk wasm` (build) runs the same gate
             on everything but the file it is about to write.
  engine     the gate also hands the module to a real engine (node's, which is Chrome's) and refuses one that doesn't load, with
             the engine's reason on the listing's line. Our tables read and write any row of instructions, so a line that
             finds too little on the stack passes them all: dusk's first module did, and so did two models that read it
             (2026-12-24). Without node the gate says the module was tried in no engine. `ilk fmt` prints the same as a note.
  identity   the cell hash of a WebAssembly cell is `wasm:` + the first 16 hex digits of sha256("ilk-wasm-cell\\0" +
             module bytes): its words, as hash rule 2 has it for Arm, and no note, annotation, comment or source text.
             A comment edit in the source changes no identity. Evidence about the module (conform, bench) records
             this identity, and `--check` reports each results file under PKG/ref/results/ that names the cell with
             another identity as stale: evidence counts only while the identity is the module's.

Reasons: the listing stays the reviewed artifact (one line per instruction in a diff), the source stays writable by
people and models (WebAssembly's indices make a listing hard to edit by hand), and the bytes shipped are tied to both.
"""
from __future__ import annotations

import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import mclist  # noqa: E402
import wasm  # noqa: E402

SUFFIX = ".ilk.wasm.htm"


class GateError(Exception):
    pass


def parts(listing) -> dict:
    """The files of a cell: listing, source, published, package, col."""
    p = Path(listing).resolve()
    if not p.name.endswith(SUFFIX):
        raise GateError(f"{listing}: a WebAssembly cell is named <col>{SUFFIX}")
    col = p.name[:-len(SUFFIX)]
    pkg = p.parent.parent.parent if p.parent.name == "wasm" and p.parent.parent.name == "impl" else None
    return {"listing": p, "source": p.with_name(col + ".wat"), "col": col, "pkg": pkg,
            "published": pkg / "bin" / "wasm32" / f"{col}.wasm" if pkg else p.with_name(col + ".wasm")}


def identity(module: bytes) -> str:
    return "wasm:" + hashlib.sha256(b"ilk-wasm-cell\0" + module).hexdigest()[:16]


def loads(module: bytes, text: str) -> list:
    """What a real engine has against the module of this listing text: [(file line, its reason)], [] when it loads. None without node."""
    node = shutil.which("node")
    if not node:
        return None
    js = "try{new WebAssembly.Module(require('fs').readFileSync(0))}catch(e){console.log(e.message)}"
    why = subprocess.run([node, "-e", js], input=module, capture_output=True, check=True).stdout.decode().strip()
    if not why:
        return []
    m, spans, line = wasm.decode(module), [], 1
    wasm.encode(m, spans)
    if at := re.search(r"@\+(\d+)$", why):                  # the byte it stopped at -> the unit that holds it -> its line
        unit = next((u for a, n, _, u in spans if a <= int(at[1]) < a + n), None)
        rows = [i for i, s in enumerate(text.split("\n"), 1) if i > 6 and s and not s.lstrip().startswith("<ilk-")]
        line = next((rows[i] for i, (_, _, u) in enumerate(wasm.render_lines(m)) if u is unit and u is not None), 1)
    return [(line, "no engine takes this module: " + re.sub(r"^WebAssembly\.Module\(\): |Compiling function #\d+(:\"\w*\")? failed: | @\+\d+$", "", why))]


def from_source(f) -> tuple:
    """(canonical listing text, module bytes) that the source makes."""
    text = Path(f["source"]).read_text(encoding="utf-8")
    try:
        new, lst, _ = mclist.fmt_text("<ilk-mc>\n" + text, f["listing"], "wasm")
    except mclist.ListingError as ex:
        raise GateError(str(ex).replace(str(f["listing"]), str(f["source"]))) from None
    return new, bytes(lst.words)


def check(listing, publish=True) -> bytes:
    """The gate. Returns the module bytes; raises GateError with the drift."""
    f = parts(listing)
    try:
        lst = mclist.read_file(f["listing"], "wasm")
    except mclist.ListingError as ex:
        raise GateError(str(ex)) from None
    b = bytes(lst.words)
    for n, why in loads(b, mclist.read_text(f["listing"])) or ():
        raise GateError(f"{f['listing']}:{n}: {why}")
    if f["source"].is_file():
        new, sb = from_source(f)
        if sb != b:
            old = f["listing"].read_text(encoding="utf-8").splitlines()
            diff = "\n".join(difflib.unified_diff(old, new.splitlines(), f"{f['listing'].name} (committed)",
                                                  f"{f['listing'].name} (from {f['source'].name})", lineterm="", n=2))
            raise GateError(f"{f['listing']}: drift: the source {f['source'].name} makes other bytes "
                            f"({len(sb)} vs {len(b)}). `ilk wasm --accept {f['listing']}` takes them in.\n{diff}")
    if publish and f["published"].is_file() and f["published"].read_bytes() != b:
        raise GateError(f"{f['published']}: not the listing's bytes; `ilk wasm {f['listing']}` writes it")
    if publish and not f["published"].is_file():
        raise GateError(f"{f['published']}: missing; `ilk wasm {f['listing']}` writes it")
    return b


def stale(f, ident) -> list:
    """Results files that name this cell with another identity."""
    out = []
    res = f["pkg"] / "ref" / "results" if f["pkg"] else None
    if not res or not res.is_dir():
        return out
    for r in sorted(res.glob("*.json")):
        try:
            d = json.loads(r.read_text())
        except (ValueError, OSError):
            continue
        cells = d.get("cells") if isinstance(d, dict) else None
        if isinstance(cells, dict) and f["col"] + "/wasm" in cells and cells[f["col"] + "/wasm"] != ident:
            out.append(f"{r}: about {cells[f['col'] + '/wasm']}, not {ident}: stale")
    return out


def main(argv) -> int:
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if not args:
        print(__doc__)
        return 2
    rc = 0
    for listing in args:
        try:
            f = parts(listing)
            if "--accept" in flags:
                if not f["source"].is_file():
                    raise GateError(f"{f['source']}: no source to accept from")
                new, _ = from_source(f)
                f["listing"].write_text(new, encoding="utf-8", newline="\n")
                print(f"{f['listing']}: written from {f['source'].name}")
            if "--id" in flags:
                print(identity(bytes(mclist.read_file(f["listing"], "wasm").words)))
                continue
            build = not ({"--check", "--accept"} & flags)
            b = check(listing, publish="--check" in flags)
            if build:
                f["published"].parent.mkdir(parents=True, exist_ok=True)
                f["published"].write_bytes(b)
            ident = identity(b)
            for s in stale(f, ident):
                print(s)
            print(f"{f['published'] if build else f['listing']}: ok, {len(b)} bytes, sha256 {hashlib.sha256(b).hexdigest()}, "
                  f"identity {ident}" + (", written" if build else "") + ("" if shutil.which("node") else "; tried in no engine (no node here)"))
        except GateError as ex:
            print(ex, file=sys.stderr)
            rc = 1
        except OSError as ex:
            print(f"{listing}: {ex.strerror}", file=sys.stderr)
            rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
