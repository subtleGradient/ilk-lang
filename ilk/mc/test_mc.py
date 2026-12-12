"""Tests for the listing viewer's table copy and its JS interpreter. Stdlib only; node is needed for the second half.

    python3 ilk/mc/test_mc.py            # from the repository root

1. The table embedded in ilk-mc.js equals what a64.toml generates (mkjs.py --check).
2. (needs node) ilk-mc.js reads the lister's text (mclist.py) as the same words and writes the same text back: every
   committed listing, the 8 cells' recorded words, and 20,000 random words in cells with branch targets.
3. (needs node) for WebAssembly listings, ilk-mc.js gives every line the bytes wasm.py does: the hello and 150 random modules."""
import json
import random
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROTO = ROOT / "proto/notes/ilk-mc-listing"      # cells.json: the 8 cells' words, marks and objdump lines
sys.path.insert(0, str(HERE))


class Table(unittest.TestCase):
    def test_js_copy_matches_toml(self):
        r = subprocess.run([sys.executable, str(HERE / "mkjs.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class Viewer(unittest.TestCase):
    def test_js_agrees_with_python_reader(self):
        import mclist
        import test_mclist
        cases = []
        for f in sorted((ROOT / "proto").glob("*.ilk/**/*.ilk.a64.htm")):
            lst = mclist.read_file(f)
            cases.append((f.name, lst.words, lst.kinds))
        for name, c in json.loads((PROTO / "cells.json").read_text())["cells"].items():
            cases.append((name, c["words"], list(c["kinds"])))
        rnd = random.Random(7)
        cases += [(f"random {i}", *test_mclist.make_chunk(rnd, 200)) for i in range(100)]
        cases = [{"name": n, "words": w, "lines": mclist.render_body(w, k)} for n, w, k in cases]
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "cases.json"
            p.write_text(json.dumps(cases))
            r = subprocess.run(["node", str(HERE / "test_mc.js"), str(p)], capture_output=True, text=True)
        print(r.stdout)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


@unittest.skipUnless(shutil.which("node"), "node not installed")
class WasmViewer(unittest.TestCase):
    def test_js_bytes_agree_with_wasm_py(self):
        import mclist
        import test_wasm
        import wasm
        mods = [("hello", (ROOT / "proto/hello.ilk/demo/hello.wasi.ilk.wasm.htm"))]
        rnd = random.Random(11)
        cases = []
        bins = [("hello", mclist.read_file(mods[0][1], "wasm").words)]
        bins += [(f"random {i}", wasm.encode(test_wasm.Gen(rnd, 0.08).module(4, 30))) for i in range(150)]
        for name, b in bins:
            m = wasm.decode(b)
            lines, want = [], []
            for ind, text, u in wasm.render_lines(m):
                lines.append("  " * ind + text)
                if isinstance(u, wasm.Ins):
                    want.append((u.raw or wasm.enc(u)).hex())
                elif isinstance(u, tuple) and u[0] == "end":
                    want.append(u[1].rest.hex())
                elif isinstance(u, tuple) and u[0] == "locals" and u[1].locals_raw is not None:
                    want.append(u[1].locals_raw.hex())
                elif isinstance(u, tuple) and u[0] == "func" and u[1].type_raw is not None:
                    want.append(u[1].type_raw.hex())
                elif isinstance(u, wasm.Field) and u.raw is not None:
                    want.append(u.raw.hex())
                else:
                    want.append(None)
            cases.append({"name": name, "lines": lines, "bytes": want})
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "cases.json"
            p.write_text(json.dumps(cases))
            r = subprocess.run(["node", str(HERE / "test_mc_wasm.js"), str(p)], capture_output=True, text=True)
        print(r.stdout)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
