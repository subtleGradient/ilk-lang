"""Tests for ilk/mc/mclist.py: words <-> listing, exactly. Stdlib only (no native build, no node).

    python3 ilk/mc/test_mclist.py                               # from the repository root
    ILK_MC_RANDOM=1000000 python3 ilk/mc/test_mclist.py         # the 1M-word round trip (tosh; ~1 min)

What each test says:
  - the table loads (disjoint entries, every bit in one field) and agrees with the Lean decoder's encodings
    (leancheck.static; the field check, which needs Lean, is `leancheck.py --lean` on tosh). Its spellings are checked
    against GNU as and objdump by ascheck.py, where those exist;
  - the eight non-AMX aarch64 cells (words and $x/$d marks recorded in proto/notes/ilk-mc-listing/cells.json, and
    on an AArch64 Linux host also the live build) go words -> listing -> words with no change, in under 50 ms each,
    and the committed sample listing is what the lister writes;
  - random words (pure random, inside the table, one bit off the table) round trip, in cells with label targets;
  - the strict reader refuses hand edits with file:line; the lenient one (`ilk fmt`) reads an author's spellings as the same
    word, refuses what is ambiguous, reports every error, and suggests only lines that read;
  - `ilk list`'s rewrite keeps notes and annotations with their words, and `ilk words` reads a listing."""
from __future__ import annotations

import json
import os
import platform
import random
import re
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
        self.assertEqual(len(TABLE.encs), 119)                      # the cells' 66 and svc, the authors' set, and 8 for pixels
        self.assertEqual([e.name for e in TABLE.encs if not e.forms], [])

    def test_no_line_means_two_words(self):
        """Every spelling of every entry on edge and random words: one reading, the word itself."""
        rnd, c = random.Random(3), mclist.Ctx()
        for m, v, e in TABLE.pats:
            for w in [v, v | (0xFFFFFFFF & ~m)] + [rnd.getrandbits(32) & ~m & 0xFFFFFFFF | v for _ in range(40)]:
                f = e.unpack(w)
                for form in e.forms:
                    if form.conds.holds(f) and not e.undefined(f) and (s := form.render(f, c)):
                        self.assertEqual(list(TABLE._tries(s, c)[0]), [w], s)

    def test_the_card_reads(self):
        """Every example line of AUTHORING.md, and the instructions it names beside them."""
        c = mclist.Ctx(by_name={"name": 8})
        rows = [l.strip() for l in (HERE / "AUTHORING.md").read_text(encoding="utf-8").splitlines() if l.startswith("    ")]
        self.assertGreater(len(rows), 25)
        for row in rows:
            line = re.split(r"  +", row)[0]
            if line == "name:" or line.startswith("."):
                continue
            w = TABLE.read(line, c)
            self.assertFalse(TABLE.spell(w, c).startswith(".inst"), line)
            for other in re.findall(r"\b([a-z]{2,6})\b", row[len(line):]):       # `also: sub, and, ...`: the same line with that name
                if other in TABLE.by_op and other not in ("b", "bit", "add"):
                    tries = [line.replace(line.split(" ")[0], other, 1), f"{other} x0, x1", f"{other} x0, x1, x2", f"{other} x0, x1, #7", f"{other} w0, [x1]"]
                    self.assertTrue(any(len(TABLE._tries(x, c)[0]) == 1 for x in tries), (line, other))

    def test_missing_hints_read(self):
        """What [missing] tells an author to write instead does read."""
        c = mclist.Ctx(by_name={"L1": 8})
        for op, hint in TABLE.missing.items():
            for line in re.findall(r"`([^`]*)`", hint):
                if not line.endswith(":"):
                    self.assertIsInstance(TABLE.read(line, c), int, (op, line))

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
        code = ("import sys,time,json;t=time.process_time();sys.path.insert(0,%r);import mclist;"
                "c=json.load(open(%r))['cells']['softmax'];k=list(c['kinds']);"
                "x=mclist.render_listing('/tmp/y/z.htm','c',c['words'],k);l=mclist.read_listing(x,'/tmp/y/z.htm');"
                "assert l.words==c['words'];print(1e3*(time.process_time()-t))") % (str(HERE), str(ROOT / "proto/notes/ilk-mc-listing/cells.json"))
        # CPU time, best of three: the host may be busy with other lanes' work
        ms = min(float(subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout) for _ in range(3))
        print(f"cold import + table load + list + re-assemble of softmax (165 words): {ms:.1f} ms of CPU")
        if os.getloadavg()[0] > os.cpu_count():          # even CPU time doubles when threads share cores
            self.skipTest(f"{ms:.0f} ms, but the host is overloaded")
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
    branchy = [p for p in pats if p[2].name in ("b", "bl", "b.c", "cbz", "cbnz", "tbz", "tbnz", "adr")]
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
            kind = next(k for _, k in e.fields if k in mclist.TARGETK)
            if kind == "ADR":
                u = off & ((1 << 21) - 1)
                bits = [(u >> 2, e.pos["i"]), (u & 3, e.pos["l"])]
            else:
                width = mclist.TARGETK[kind]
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
            raw += text.count("\n.inst ")
        print(f"{done} random words round-trip in {time.perf_counter() - t:.1f} s ({labels} label lines, {raw} .inst words)")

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
    """Each hand edit of the sample breaks the canonical form; the error names the file and the line of the edit."""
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

    def test_lines(self):
        """One line changed: refused there, for this reason. The canonical form has one spelling, so `movz x9, #0` is out too."""
        for old, new, why in (
                ("mov x7, sp", "frobnicate x0, x1", "no instruction `frobnicate`"),
                ("mov x7, sp", "add x7, sp, #0", "should be `mov x7, sp`"),
                ("mov x7, sp", "mov  x7, sp", "not the canonical form"),
                ("mov x7, sp", " mov x7, sp", "not the canonical form"),
                ("mov x7, sp", "mov x7, sp ", "not the canonical form"),
                ("mov x9, #0", "mov x9, #0 // y", "not the canonical form"),
                ("mov x7, sp", "mov x7, h", "`h` is not a register"),
                ("mov x9, #0", "movz x9, #0", "should be `mov x9, #0`"),
                ("mov x9, #0", "mov x9, 0", "not the canonical form"),
                ("mov x9, #0", "mov x9, #0x0", "not the canonical form"),
                ("mov x9, #0", "mov x9, #70000", "more than one 16-bit piece"),
                ("b L3", "b L9", "no line `L9:`"),
                ("mov x7, sp", "<b>bold</b>", "not an allowed element"),
                ("mov x7, sp", "<ilk-note>a &quot; b</ilk-note>", "not an allowed element"),
                ("mov x9, #0", "<ilk-note>a < b</ilk-note>", "not the canonical form")):
            n = BIAS.index(old) + 1
            with self.subTest(new):
                self.refused(self.edit(n, new), n, why)

    def test_a_label_twice(self):
        n = BIAS.index("L2:") + 1
        with self.assertRaises(mclist.ListingError) as cm:
            mclist.read_listing(self.edit(n, "L1:"), self.P)
        self.assertEqual([k for k, _ in cm.exception.errors], [BIAS.index("b.ge L2") + 1, n])      # L2 is gone, L1 is there twice
        self.assertIn("defined twice", cm.exception.errors[1][1])

    def test_inserted_lines(self):
        n = BIAS.index("b L3") + 1
        for new, why in (("L7:", "not the canonical form"), ("", "not the canonical form"), (".word 1", "should be `.word 0x00000001`"),
                         (".float 1.50", "should be `.float 1.5`"), (".word 0x3fc00000", "should be `.float 1.5`"),
                         (".inst 0x91003CC6", "should be `add x6, x6, #15`"), (".inst 0x91003cc6", "should be `add x6, x6, #15`")):
            with self.subTest(new):
                self.refused(self.edit(n, new, insert=True), n, why)

    def test_element_attributes(self):
        n = next(i for i, l in enumerate(BIAS, 1) if l.startswith("<ilk-inv name=\"copy\""))
        self.refused(self.edit(n, BIAS[n - 1].replace('name="copy"', 'name="copy" id="x"')), n, "attributes")
        n = next(i for i, l in enumerate(BIAS, 1) if l.startswith("<ilk-region"))
        self.refused(self.edit(n, BIAS[n - 1].replace('access="rw"', 'access="x"')), n, "access")

    def test_annotation_before_its_label_is_not_canonical(self):
        n = BIAS.index("L1:") + 1
        ls = list(BIAS)
        ls[n - 1], ls[n] = ls[n], ls[n - 1]
        self.refused("\n".join(ls), n, "not the canonical form")

    def test_prologue_is_fixed(self):
        self.refused(self.edit(3, "<title>other</title>"), 3, "prologue")
        self.refused(self.edit(6, '<ilk-mc isa="a64" cell="bad cell">'), 6, "expected")

    def test_ends(self):
        text = "\n".join(BIAS)
        for bad in (text[:-len("</ilk-mc>\n")], text[:-1], text + "\n", text.replace("\n", "\r\n"), text + "x\n"):
            with self.assertRaises(mclist.ListingError):
                mclist.read_listing(bad, self.P)


class Author(unittest.TestCase):
    """`ilk fmt`: what a person or a weak model types."""
    P = "/x/proto/p.ilk/impl/aarch64/f.ilk.a64.htm"

    def body(self, text, path=None):
        out, _, _ = mclist.fmt_text(text, path or self.P)
        self.assertEqual(mclist.fmt_text(out, path or self.P)[0], out)                 # formatting is idempotent
        mclist.read_listing(out, path or self.P)                                       # and what it writes is canonical
        return out.split("\n")[6:-2]

    def errors(self, text, path=None):
        with self.assertRaises(mclist.ListingError) as cm:
            mclist.fmt_text(text, path or self.P)
        return cm.exception.errors

    def test_starts_from_ilk_mc_alone(self):
        want = ["<ilk-note>adds one</ilk-note>", "add x0, x0, #1", "ret"]
        for head in ("<ilk-mc>\n", '<ilk-mc isa="a64" cell="ilk_f__aarch64">\n', "", "\n\n<ilk-mc>\n", "<!doctype html>\n<title>old</title>\n<ilk-mc>\n"):
            for tail in ("", "</ilk-mc>\n", "</ilk-mc>", "\n\n"):
                self.assertEqual(self.body(head + "// adds one\nadd x0, x0, #1\nret\n" + tail), want)
        out = mclist.fmt_text("ret\n", self.P)[0]
        self.assertIn('<ilk-mc isa="a64" cell="ilk_f__aarch64">', out)                 # the path names the cell
        self.assertEqual(self.errors("ret\n", "/x/y.htm")[0][0], 1)                    # ... and without one the author must

    def test_labels_in_any_order_and_by_any_name(self):
        got = self.body("cmp x0, #0\nb.eq done\nloop: subs x0, x0, x1\n  b.hs loop\nunused:\ndone:\nret")
        self.assertEqual(got, ["cmp x0, #0", "b.eq L2", "L1:", "subs x0, x0, x1", "b.cs L1", "L2:", "ret"])
        self.assertEqual([m for _, m in mclist.fmt_text("ret\nfoo:\n", self.P)[2]], ["nothing branches to `foo`: label removed"])

    def test_spellings_of_one_word(self):
        for typed, canon in (
                ("ADD X0,X1,7", "add x0, x1, #7"), ("add x0 , x1,#0x7", "add x0, x1, #7"), ("add x0, x1, #4096", "add x0, x1, #1, lsl #12"),
                ("movz x0, #5", "mov x0, #5"), ("orr x0, xzr, x1", "mov x0, x1"), ("add x0, sp, #0", "mov x0, sp"),
                ("subs xzr, x1, x2", "cmp x1, x2"), ("madd x0, x1, x2, xzr", "mul x0, x1, x2"), ("ubfm x0, x1, #62, #61", "lsl x0, x1, #2"),
                ("mov w0, #4286578688", "mov w0, #0xff800000"), ("mov w0, -8388608", "mov w0, #0xff800000"), ("mov w0, #0xffffffff", "mov w0, #-1"),
                ("and x0, x1, #-4", "and x0, x1, #0xfffffffffffffffc"), ("ret x30", "ret"), ("ret lr", "ret"), ("b.lo .+8", "b.cc .+8"),
                ("csinv w0, wzr, wzr, lt", "csetm w0, ge"), ("ldr w0, [ x1, x2, LSL 2 ]", "ldr w0, [x1, x2, lsl #2]"),
                ("orr v0.16b, v1.16b, v1.16b", "mov v0.16b, v1.16b"), ("ins v0.s[1], w2", "mov v0.s[1], w2"),
                ("ld1 {v0.4s, v1.4s}, [x0], #32", "ld1 {v0.4s-v1.4s}, [x0], #32"), ("fmov v0.4s, #1", "fmov v0.4s, #1.0"),
                (".word 1", ".word 0x00000001"), (".long -1", ".word 0xffffffff"), (".word 0x3fc00000", ".float 1.5"),
                (".float 1e0", ".float 1"), (".inst 0x91003cc6", "add x6, x6, #15")):
            with self.subTest(typed):
                self.assertEqual(self.body(typed), [canon])

    def test_same_text_other_word(self):
        """Aliases that share a mnemonic keep their own word."""
        ws = [mclist.parse(l, self.P, cell="c")[0].words[0] for l in ("mov x0, x1", "mov x0, sp", "mov x0, #5", "mov w0, #5", "mov w0, #-6", "mov v0.16b, v1.16b", "mov v0.s[1], w1")]
        self.assertEqual([TABLE.decode(w)[0].name for w in ws], ["orr.r", "add.i", "movz", "movz.w", "movn.w", "orr.v", "ins.g"])

    def test_ambiguous_is_an_error(self):
        for line, why in (("add x0, x0, #1; ret", "each instruction has its own line"), ("b #8", "assemblers disagree"), ("b 1f", "numbered labels"),
                          ("add x0, x1, #010", "octal"), (".word 1, 2", "one word per line"), (".ascii \"Hi\"", "`.word 0x00006948`"),
                          ("ld1 {v0.4s, v2.4s}, [x0]", "must follow each other"), ("add x0, x1, x31", "no `x31`"), ("//@ inv a: x", "ilk-inv"),
                          ("add x0, x1, w2, uxtw #5", "is a shift, 0..4"), ("ldr x0, [x0], #8", "use another register"), ("ldp x1, x1, [x0]", "undefined"), ("bl .+8", "whole programs"), ("svc #0", "whole programs"), (".float 16777217", "halfway"),
                          ("add x0, x1, x2, ror #3", "undefined"), ("b.eq .+6", "whole number of instructions")):
            with self.subTest(line):
                es = self.errors(f"mov x0, x1\n{line}\nret")
                self.assertEqual([n for n, _ in es], [2], es)
                self.assertIn(why, es[0][1])

    # What weak models typed in the lab's first round with `ilk fmt` (proto/notes/ilk-mc-golf/README.md, "The real tool"), and the
    # line the error has to lead to. The old message for each is in that README.
    SLIPS = (("add x0, x0, x1, #9", "then `add x0, x0, #9`"), ("add x0, x0, x1, uxtx #9", "is a shift, 0..4"), ("addi x0, x0, #1", "write `add x0, x0, #1`"),
             ("movi x2, #0", "write `mov x2, #0`"), ("bne L1", "write `b.ne L1`"), ("b L1        loop again", "`b L1  // loop again`"), ("b, L1", "`b L1`"),
             ("mov x0, x3    return length", "`mov x0, x3  // return length`"), ("sxtw w0, w0", "`sxtw x0, w0`"), ("uxtb x0, x0", "`uxtb w0, w0`"),
             ("uxtw w0, w0", "`mov w0, w1`"), ("add x0, x0, w2", "`add x0, x0, x2`"), ("sub x4, w0, #256", "`sub x4, x0, #256`"),
             ("ldrb w5, [x0, w3]", "`ldrb w5, [x0, w3, uxtw]`"), ("strb x5, [x0, #3]", "`strb w5, [x0, #3]`"), ("cmp x2, wzr", "`cmp x2, xzr`"),
             ("ldrb w31, [x1]", "`ldrb w9, [x1]`"), ("b.eq Lone", "add it where the jump should land"), ("sub x4, x1, -4", "write `add x4, x1, #4`"),
             ("ldp d8, d9, [sp], #12", "in steps of 8"),
             # the second round's
             ("ldrb w0, [x0], #1", "use another register for the data"), ("b .hi L1", "`b.hi L1`"), ("cmp x1, #1 ,", "no comma at the end: `cmp x1, #1`"))

    def test_slips_of_weak_models(self):
        for typed, lead in self.SLIPS:
            with self.subTest(typed):
                (n, m), = self.errors(f"L1:\n{typed}\ncbz x0, L1\nret")
                self.assertEqual(n, 2)
                self.assertIn(lead, m)

    def test_hash_comments(self):
        self.assertEqual(self.body("# sets up\ncmp x0, x1      # compare x0 and x1 (signed)\nadd x0, x1, # 5\nret   # 5 is done\n".replace("ret   # 5 is done", "ret")),
                         ["<ilk-note>sets up</ilk-note>", "<ilk-note>compare x0 and x1 (signed)</ilk-note>", "cmp x0, x1", "add x0, x1, #5", "ret"])

    def test_remarks(self):
        def said(text):
            return [m for _, m in mclist.lint(mclist.parse(mclist.fmt_text(text, self.P)[0], self.P)[0])]
        self.assertIn("runs on past this line", said("mov x0, x3")[0])
        self.assertIn("destroys the address in x0", said("L1: ldrb w0, [x0]\ncbz w0, L2\nadd x0, x0, #1\nb L1\nL2: ret")[0])
        self.assertEqual(said("ldr w0, [x0]\nret") + said("L1: ldr x0, [x0]\ncbnz x0, L1\nret") + said("b L2\nL2: ret\n.word 1"), [])

    def test_every_error_is_reported_and_the_file_kept(self):
        text = "<ilk-mc>\nadd x0, x1, #5000\nfrob w2, [x1]\nret\nb nowhere\n"
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "impl/aarch64/f.ilk.a64.htm"
            p.parent.mkdir(parents=True)
            p.write_text(text)
            r = subprocess.run([sys.executable, str(HERE / "mclist.py"), "fmt", str(p)], capture_output=True, text=True)
            self.assertEqual((r.returncode, p.read_text()), (1, text))
            self.assertEqual([l.split(" ")[0] for l in r.stderr.splitlines()], [f"{p}:2:", f"{p}:3:", f"{p}:5:", f"{p}:"])
            self.assertIn("Nearest: `add x0, x1, #4095`", r.stderr)
            p.write_text("add x0,x1,#5\nret")
            run = lambda *a: subprocess.run([sys.executable, str(ROOT / "ilk/ilk.py"), "fmt", *a], capture_output=True, text=True)   # noqa: E731
            self.assertEqual((run("--check", td).returncode, p.read_text()), (1, "add x0,x1,#5\nret"))
            self.assertEqual((run(td).returncode, run("--check", td).returncode), (0, 0))
            self.assertEqual(mclist.words_of(p), [0x91001420, 0xD65F03C0])

    def test_suggestions_read(self):
        """Break canonical lines at random; whatever the error suggests must itself read. Never a traceback."""
        rnd, c = random.Random(11), mclist.Ctx(by_name={"L1": 64}, by_offset={64: "L1"})
        seen = 0
        for _ in range(4000):
            m, v, e = rnd.choice(TABLE.pats)
            s = TABLE.spell(rnd.getrandbits(32) & ~m & 0xFFFFFFFF | v, c)
            k = rnd.randrange(len(s))
            bad = rnd.choice((s[:k] + s[k + 1:], s[:k] + rnd.choice("xwv0987,[]#- .z{") + s[k:], s.replace("x", "w", 1), s.replace(", ", " ", 1), s + ", x1", s.rsplit(",", 1)[0]))
            try:
                TABLE.read(bad, c)
            except mclist.Bad as ex:
                for line in re.findall(r"`([^`]*)`", str(ex).partition("Nearest: ")[2]):
                    if " " in line or line == "ret":
                        self.assertIsInstance(TABLE.read(line, c), int, f"{bad!r}: {ex}")
                        seen += 1
        self.assertGreater(seen, 1000)

    def test_generator_wrappers_stay(self):
        f = ROOT / "proto/hello.ilk/demo/hello.linux.ilk.a64.htm"
        text = f.read_text(encoding="utf-8")
        self.assertEqual(mclist.fmt_text(text, f)[0], text)
        self.assertEqual(len(mclist.read_file(f).gens), 2)
        self.assertIn("no `</ilk-gen>`", self.errors('<ilk-gen use="ascii" text="x">\nret\n')[0][1])

    def test_every_committed_listing_is_canonical(self):
        for f in sorted((ROOT / "proto").glob("*.ilk/**/*.ilk.a64.htm")):
            self.assertEqual(mclist.fmt_text(mclist.read_text(f), f)[0], mclist.read_text(f), f)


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
            p.write_text(p.read_text(encoding="utf-8").replace("b L3\n", "b L9\n"), encoding="utf-8")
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
            text = mclist.render_listing(p, lst.cell, lst.words, lst.kinds).replace("mov x7, sp\n", "add x7, sp, #0\n", 1)
            p.write_text(text, encoding="utf-8")
            r = subprocess.run([sys.executable, str(ROOT / "ilk/ilk.py"), "words", str(p)], capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            n = text.split("\n").index("add x7, sp, #0") + 1
            self.assertIn(f"{p}:{n}: not the canonical form", r.stderr)

    def test_mclist_check(self):
        r = subprocess.run([sys.executable, str(HERE / "mclist.py"), "check", str(SAMPLE)], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
