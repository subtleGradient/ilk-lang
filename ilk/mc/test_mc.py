"""Tests for the listing viewer's table copy and its JS interpreter. Stdlib only; node is needed for the second half.

    python3 ilk/mc/test_mc.py            # from the repository root

1. The table embedded in ilk-mc.js equals what a64.toml generates (mkjs.py --check).
2. The TOML is a valid table: patterns are 32 bits and pairwise disjoint, every non-fixed bit is read by exactly one
   field, op names are unique once the shape suffix is added.
3. (needs node) ilk-mc.js, run on the prototype's lines, gives the same words as the prototype assembler: the 8
   cells' real words and 3 x 5000 random decodable words. Its hover spelling is compared with `objdump` on the cells.
   The prototype lives in proto/notes/ilk-mc-listing/; the roundtrip task's Python reader replaces it there."""
import json
import random
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PROTO = ROOT / "proto/notes/ilk-mc-listing"
sys.path.insert(0, str(PROTO))


class Table(unittest.TestCase):
    def test_js_copy_matches_toml(self):
        r = subprocess.run([sys.executable, str(HERE / "mkjs.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_table_is_valid(self):
        d = tomllib.loads((HERE / "a64.toml").read_text())
        kinds = d["kind"]
        pats, names = [], set()
        for o in d["op"]:
            bits = o["pat"].replace(" ", "")
            self.assertEqual(len(bits), 32, o["name"])
            mask = sum(1 << (31 - k) for k, c in enumerate(bits) if c in "01")
            val = sum(1 << (31 - k) for k, c in enumerate(bits) if c == "1")
            letters = {c for c in bits if c not in "01"}
            used = set()
            for fl in o["f"].split():
                l, k = fl.split(":")
                self.assertIn(k, kinds, o["name"])
                got = set(kinds[k].get("bits", l))
                self.assertFalse(used & got, f"{o['name']}: a bit is read twice")
                used |= got
            self.assertEqual(used, letters, o["name"])
            pats.append((mask, val, o["name"]))
            self.assertNotIn(o["name"], names)
            names.add(o["name"])
        for i, (m1, v1, n1) in enumerate(pats):
            for m2, v2, n2 in pats[i + 1:]:
                m = m1 & m2
                self.assertNotEqual(v1 & m, v2 & m, f"{n1} and {n2} overlap")


@unittest.skipUnless(shutil.which("node"), "node not installed")
class Viewer(unittest.TestCase):
    def test_js_agrees_with_prototype(self):
        import a64_proto as a64
        import mclist_proto as mcl
        cells = json.loads((PROTO / "cells.json").read_text())["cells"]
        cases = []
        for name, c in cells.items():
            kinds = list(c["kinds"])
            body = mcl.render(c["words"], [("d" if k == "d" else "x") for k in kinds])
            cases.append({"name": name, "lines": body, "words": c["words"], "objdump": [l.split("\t", 2)[2] for l in c["objdump"]]})
        rnd = random.Random(7)
        for t in range(3):
            lines, words = [], []
            while len(words) < 5000:
                w = rnd.getrandbits(32)
                d = a64.decode(w)
                if d is None or any(k in ("B26", "B19", "ADR") for k, _ in d[1]):
                    continue                  # branches need their cell; the 8 real cells cover them
                words.append(w)
                lines += mcl.render([w], ["x"])
            cases.append({"name": f"random{t}", "lines": lines, "words": words})
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "cases.json"
            p.write_text(json.dumps(cases))
            r = subprocess.run(["node", str(HERE / "test_mc.js"), str(p)], capture_output=True, text=True)
        print(r.stdout)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


if __name__ == "__main__":
    unittest.main()
