"""Tests for ilk/mc/mclist.py: words <-> listing, exactly. Stdlib only (no native build, no node).

    python3 ilk/mc/test_mclist.py                               # from the repository root
    ILK_MC_RANDOM=1000000 python3 ilk/mc/test_mclist.py         # the 1M-word round trip (tosh; ~1 min)

What each test says:
  - the table loads (disjoint entries, every bit read once, unique spellings) and agrees with the Lean decoder's
    encodings (leancheck.static; the field check, which needs Lean, is `leancheck.py --lean` on tosh);
  - the eight non-AMX aarch64 cells (words and $x/$d marks recorded in proto/notes/ilk-mc-listing/cells.json, and
    on an AArch64 Linux host also the live build) go words -> listing -> words with no change, in under 50 ms each,
    and the committed sample listing is what the lister writes;
  - random words (pure random, inside the table, one bit off the table) round trip, in cells with label targets;
  - hand edits that break the subset are refused with file:line;
  - `ilk list`'s rewrite keeps notes and annotations with their words, and `ilk words` reads a listing."""
from __future__ import annotations

import json
import os
import platform
import random
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
import leancheck  # noqa: E402
import mclist  # noqa: E402

CELLS = json.loads((ROOT / "proto/notes/ilk-mc-listing/cells.json").read_text())["cells"]
SAMPLE = ROOT / "proto/mayaz.ilk/impl/aarch64/bias.ilk.a64.htm"
TABLE = mclist.isa("a64")


def roundtrip(path, words, kinds, items=None):
    text = mclist.render_listing(path, "ilk_t__aarch64", words, kinds, items)
    got = mclist.read_listing(text, path)
    return got, text


class Table(unittest.TestCase):
    def test_loads_and_is_one_to_one(self):
        self.assertEqual(len(TABLE.encs), 64)
        self.assertGreater(len(TABLE.spell), 64)

    def test_every_entry_names_an_arm_id(self):
        self.assertEqual([e.name for e in TABLE.encs if not e.arm], [])

    def test_agrees_with_lean_decoder_encodings(self):
        lines, bad = leancheck.static()
        self.assertEqual(bad, 0, "\n".join(l for l in lines if l.startswith("FAIL")))
        self.assertIn("38 Lean encodings, 36 table entries", lines[-1])

    def test_js_copy_matches(self):
        r = subprocess.run([sys.executable, str(HERE / "mkjs.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


class Cells(unittest.TestCase):
    def test_every_cell_round_trips_and_is_fast(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "x.ilk.a64.htm"
            for name, c in CELLS.items():
                kinds = list(c["kinds"])
                t = time.perf_counter()
                got, text = roundtrip(path, c["words"], kinds)
                ms = 1e3 * (time.perf_counter() - t)
                self.assertEqual((got.words, got.kinds), (c["words"], kinds), name)
                self.assertLess(ms, 50, f"{name}: list and re-assemble took {ms:.1f} ms")

    def test_cold_process_under_50_ms(self):
        code = ("import sys,time,json;t=time.perf_counter();sys.path.insert(0,%r);import mclist;"
                "c=json.load(open(%r))['cells']['softmax'];k=list(c['kinds']);"
                "x=mclist.render_listing('/tmp/y/z.htm','c',c['words'],k);l=mclist.read_listing(x,'/tmp/y/z.htm');"
                "assert l.words==c['words'];print(1e3*(time.perf_counter()-t))") % (str(HERE), str(ROOT / "proto/notes/ilk-mc-listing/cells.json"))
        ms = float(subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout)
        print(f"cold import + table load + list + re-assemble of softmax (165 words): {ms:.1f} ms")
        self.assertLess(ms, 50)

    def test_sample_is_what_the_lister_writes(self):
        lst = mclist.read_file(SAMPLE)
        text = mclist.render_listing(SAMPLE, lst.cell, lst.words, lst.kinds, lst.items)
        self.assertEqual(text, SAMPLE.read_text(encoding="utf-8"))
        self.assertEqual(lst.words, CELLS["bias"]["words"])
        self.assertEqual(mclist.words_of(SAMPLE), CELLS["bias"]["words"])
        self.assertEqual({it[0] for v in lst.items.values() for it in v}, {"ilk-note", "ilk-inv", "ilk-region"})

    @unittest.skipUnless(sys.platform == "linux" and platform.machine() in ("aarch64", "arm64"), "needs an AArch64 Linux host (ELF)")
    def test_live_build_matches_fixture_and_round_trips(self):
        sys.path.insert(0, str(ROOT / "ilk"))
        import a64cell
        import ilk
        for pkg in ("proto/mayaz.ilk",):
            prog = ilk.parse(str(ROOT / pkg))
            cells = [(c.name, "aarch64") for c in prog.columns if c.impl("aarch64") and c.impl("aarch64").kind == "asm"]
            os.nice(10)
            got = a64cell.built_words(prog, cells)
        self.assertEqual(sorted(n for n, _ in got), sorted(CELLS))
        with tempfile.TemporaryDirectory() as td:
            for (col, tier), (words, kinds) in got.items():
                self.assertEqual((words, kinds), (CELLS[col]["words"], CELLS[col]["kinds"]), col)
                back, _ = roundtrip(Path(td) / "x.htm", words, list(kinds))
                self.assertEqual((back.words, "".join(back.kinds)), (words, kinds))


def make_chunk(rnd, n):
    """n words and kinds: random, inside the table, one bit off the table, and branch/adr words aimed into the chunk."""
    pats = [(m, v, e) for m, v, e in TABLE.pats]
    branchy = [p for p in pats if p[2].name in ("b", "b.c", "cbz", "adr")]
    ws = []
    for i in range(n):
        r = rnd.random()
        if r < 0.3:
            w = rnd.getrandbits(32)
        elif r < 0.75:
            m, v, e = rnd.choice(pats)
            w = (rnd.getrandbits(32) & ~m) | v
        elif r < 0.85:
            m, v, e = rnd.choice(pats)
            w = ((rnd.getrandbits(32) & ~m) | v) ^ (1 << rnd.randrange(32))
        else:
            m, v, e = rnd.choice(branchy)
            w = (rnd.getrandbits(32) & ~m) | v
            tgt = rnd.randrange(-1, n + 1) * 4 + (rnd.choice((0, 0, 0, 1, 2)) if e.name == "adr" else 0)
            off = tgt - 4 * i
            kind = e.args[-1][1] if e.name != "adr" else "ADR"
            if kind == "ADR":
                u = off & ((1 << 21) - 1)
                bits = [(u >> 2, e.pos["i"]), (u & 3, e.pos["l"])]
            else:
                width = 26 if kind == "B26" else 19
                bits = [((off // 4) & ((1 << width) - 1), e.pos["i"])]
            for val, pos in bits:
                for j, b in enumerate(pos):
                    w = (w & ~(1 << b)) | (((val >> (len(pos) - 1 - j)) & 1) << b)
        ws.append(w)
    return ws, ["d" if rnd.random() < 0.1 else "x" for _ in ws]


class Random(unittest.TestCase):
    def test_random_words_round_trip(self):
        total = int(os.environ.get("ILK_MC_RANDOM", "30000"))
        rnd = random.Random(20261209)
        path = Path(tempfile.gettempdir()) / "ilk-mc-random" / "x.ilk.a64.htm"
        t = time.perf_counter()
        done = labels = raw = 0
        while done < total:
            n = min(rnd.choice((1, 7, 64, 256)), total - done)
            ws, ks = make_chunk(rnd, n)
            text = mclist.render_listing(path, "ilk_r__aarch64", ws, ks)
            got = mclist.read_listing(text, path)
            if (got.words, got.kinds) != (ws, ks):
                bad = next(i for i, (a, b) in enumerate(zip(got.words, ws)) if a != b)
                self.fail(f"word {bad} of a {n}-word chunk: {ws[bad]:08x} came back {got.words[bad]:08x}")
            done += n
            labels += text.count("\nL")
            raw += text.count("\n.i ")
        print(f"{done} random words round-trip in {time.perf_counter() - t:.1f} s ({labels} label lines, {raw} raw .i words)")

    def test_every_32_bit_pattern_class_renders_one_way(self):
        """Edge words per table entry (all free bits zero, all one, each alone): one spelling, same word back."""
        path = Path(tempfile.gettempdir()) / "ilk-mc-random" / "x.ilk.a64.htm"
        ws = []
        for m, v, e in TABLE.pats:
            ws += [v, v | (0xFFFFFFFF & ~m)] + [v | (1 << b) for b in range(32) if not m >> b & 1]
        for i in range(0, len(ws), 100):
            chunk = ws[i:i + 100]
            got = mclist.read_listing(mclist.render_listing(path, "ilk_e__aarch64", chunk, ["x"] * len(chunk)), path)
            self.assertEqual(got.words, chunk)


BIAS = [l for l in SAMPLE.read_text(encoding="utf-8").split("\n")]


class Refusals(unittest.TestCase):
    """Each hand edit of the sample breaks the subset; the error names the file and the line of the edit."""
    P = str(SAMPLE)

    def edit(self, n, new, insert=False):
        """The sample with line n (1-based) replaced by `new` (or `new` inserted before it)."""
        ls = list(BIAS)
        if insert:
            ls.insert(n - 1, new)
        else:
            ls[n - 1] = new
        return "\n".join(ls)

    def refused(self, text, line, needle=""):
        with self.assertRaises(mclist.ListingError) as cm:
            mclist.read_listing(text, self.P)
        self.assertEqual((cm.exception.path, cm.exception.line), (self.P, line), str(cm.exception))
        self.assertIn(needle, str(cm.exception))
        self.assertTrue(str(cm.exception).startswith(f"{self.P}:{line}: "))

    def test_baseline_is_accepted(self):
        mclist.read_listing("\n".join(BIAS), self.P)

    def test_unknown_op(self):
        self.refused(self.edit(8, "frobnicate a b"), 8, "no admitted encoding")

    def test_non_canonical_trailing_zero(self):
        n = BIAS.index("add.i h F") + 1
        self.refused(self.edit(n, "add.i h F 0"), n, "not the canonical form")

    def test_register_spelling(self):
        n = BIAS.index("add.i h F") + 1
        self.refused(self.edit(n, "add.i h x6"), n, "not a register letter")

    def test_field_out_of_range(self):
        n = BIAS.index("movz j") + 1
        self.refused(self.edit(n, "movz j 70000"), n, "does not fit")

    def test_missing_register_field(self):
        n = BIAS.index("add.i h F") + 1
        self.refused(self.edit(n, "add.i h"), n, "missing field")

    def test_undefined_label(self):
        n = BIAS.index("b L3") + 1
        self.refused(self.edit(n, "b L9"), n, "label")

    def test_unreferenced_label(self):
        n = BIAS.index("b L3") + 1
        self.refused(self.edit(n, "L7:", insert=True), n, "not the canonical form")

    def test_duplicate_label(self):
        n = BIAS.index("L2:") + 1
        self.refused(self.edit(n, "L1:"), n, "defined twice")

    def test_blank_line(self):
        n = BIAS.index("b L3") + 1
        self.refused(self.edit(n, "", insert=True), n)

    def test_trailing_space(self):
        n = BIAS.index("b L3") + 1
        self.refused(self.edit(n, "b L3 "), n)

    def test_indentation(self):
        n = BIAS.index("b L3") + 1
        self.refused(self.edit(n, " b L3"), n)

    def test_other_element(self):
        self.refused(self.edit(8, "<b>bold</b>"), 8, "not an allowed element")

    def test_element_attribute(self):
        n = next(i for i, l in enumerate(BIAS, 1) if l.startswith("<ilk-inv name=\"copy\""))
        self.refused(self.edit(n, BIAS[n - 1].replace('name="copy"', 'name="copy" id="x"')), n, "attributes")

    def test_unescaped_ampersand_and_angle(self):
        self.refused(self.edit(8, "<ilk-note>a & b</ilk-note>"), 8, "not an allowed element")
        self.refused(self.edit(8, "<ilk-note>a < b</ilk-note>"), 8, "not an allowed element")

    def test_entity_other_than_the_three(self):
        self.refused(self.edit(8, "<ilk-note>a &quot; b</ilk-note>"), 8, "not an allowed element")

    def test_region_access(self):
        n = next(i for i, l in enumerate(BIAS, 1) if l.startswith("<ilk-region"))
        self.refused(self.edit(n, BIAS[n - 1].replace('access="rw"', 'access="x"')), n, "access")

    def test_note_after_label_is_not_canonical(self):
        n = BIAS.index("L1:") + 1
        ls = list(BIAS)
        ls[n - 1], ls[n] = ls[n], ls[n - 1]       # <ilk-inv> now before its label
        self.refused("\n".join(ls), n, "not the canonical form")

    def test_prologue_is_fixed(self):
        self.refused(self.edit(3, "<title>other</title>"), 3, "prologue")
        self.refused(self.edit(6, '<ilk-mc isa="a64" cell="bad cell">'), 6, "expected")

    def test_data_lines(self):
        n = BIAS.index("L1:") + 1
        self.refused(self.edit(n, ".w 1", insert=True), n, "8 lowercase hex")
        self.refused(self.edit(n, ".f 1e5", insert=True), n, "plain decimal")
        self.refused(self.edit(n, ".f 1.50", insert=True), n, "not the canonical form")
        self.refused(self.edit(n, ".i 91003CC6", insert=True), n, "lowercase")

    def test_word_the_table_admits_spelled_raw(self):
        n = BIAS.index("L1:") + 1
        self.refused(self.edit(n, ".i 91003cc6", insert=True), n, "not the canonical form")

    def test_ld1_opcode_outside_the_encodings(self):
        n = BIAS.index("L1:") + 1
        self.refused(self.edit(n, "ld1.4s 0 a b", insert=True), n, "not the canonical form")

    def test_missing_end_and_crlf(self):
        text = "\n".join(BIAS)
        with self.assertRaises(mclist.ListingError):
            mclist.read_listing(text[:-len("</ilk-mc>\n")], self.P)
        with self.assertRaises(mclist.ListingError) as cm:
            mclist.read_listing(text.replace("\n", "\r\n"), self.P)
        self.assertIn("LF-only", str(cm.exception))

    def test_trailing_blank_line(self):
        with self.assertRaises(mclist.ListingError):
            mclist.read_listing("\n".join(BIAS) + "\n", self.P)


class Carry(unittest.TestCase):
    def bound(self, lst):
        """[(text, the word the item binds to)] of a listing."""
        return sorted((it[2], lst.words[i] if i < len(lst.words) else None) for i, v in lst.items.items() for it in v)

    def test_insert_a_word_keeps_every_item_on_its_word(self):
        old = mclist.read_file(SAMPLE)
        words, kinds = list(old.words), list(old.kinds)
        words.insert(30, 0x91000000)
        kinds.insert(30, "x")
        items, msgs = mclist.carry(old, words, kinds)
        self.assertEqual(msgs, [])
        new = mclist.Listing(old.cell, "a64", words, kinds, items)
        self.assertEqual(self.bound(new), self.bound(old))

    def test_change_a_word_moves_its_items_to_the_next_survivor(self):
        old = mclist.read_file(SAMPLE)
        at = next(i for i, v in old.items.items() if any(it[0] == "ilk-inv" and it[1][0][1] == "copy" for it in v))
        words, kinds = list(old.words), list(old.kinds)
        words[at] ^= 0x1000                          # the word the `copy` invariant sits before now differs
        items, msgs = mclist.carry(old, words, kinds)
        self.assertEqual(len(msgs), len([it for it in old.items[at]]))
        self.assertTrue(all("moved from word" in m for m in msgs))
        self.assertIn(at + 1, items)
        self.assertTrue(any(it[1][0][1] == "copy" for it in items[at + 1] if it[0] == "ilk-inv"))

    def test_write_cell_rewrites_only_what_changed(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bias.ilk.a64.htm"
            p.write_bytes(SAMPLE.read_bytes())
            # the prologue names the script relative to this file; rewrite it for the new place
            old = mclist.read_file(SAMPLE)
            p.write_text(mclist.render_listing(p, old.cell, old.words, old.kinds, old.items), encoding="utf-8")
            self.assertEqual(mclist.write_cell(p, old.cell, old.words, list(old.kinds)), (False, []))
            words = list(old.words)
            words.insert(10, 0x91000000)
            changed, msgs = mclist.write_cell(p, old.cell, words, ["x"] * len(words))
            self.assertTrue(changed)
            again = mclist.read_file(p)
            self.assertEqual(again.words, words)
            self.assertEqual(self.bound(again), self.bound(old))
            p.write_text(p.read_text(encoding="utf-8").replace("b L3", "b L9"), encoding="utf-8")
            with self.assertRaises(mclist.ListingError):    # a hand edit the subset refuses is not overwritten
                mclist.write_cell(p, old.cell, words, ["x"] * len(words))


class Cli(unittest.TestCase):
    def test_ilk_words(self):
        r = subprocess.run([sys.executable, str(ROOT / "ilk/ilk.py"), "words", str(SAMPLE)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertEqual([int(x, 16) for x in r.stdout.split()], CELLS["bias"]["words"])

    def test_ilk_words_refuses_with_file_line(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.ilk.a64.htm"
            lst = mclist.read_file(SAMPLE)
            text = mclist.render_listing(p, lst.cell, lst.words, lst.kinds).replace("add.i h F\n", "add.i h F 0\n", 1)
            p.write_text(text, encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "ilk/ilk.py"), "words", str(p)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            n = text.split("\n").index("add.i h F 0") + 1
            self.assertIn(f"{p}:{n}: not the canonical form", r.stderr)

    def test_mclist_check(self):
        r = subprocess.run([sys.executable, str(HERE / "mclist.py"), "check", str(SAMPLE)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
