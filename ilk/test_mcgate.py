"""Tests for the listing gate and listing-only cells (ilk/mcgate.py; design proto/notes/ilk-mc-listing-design.md §8).

    python3 ilk/test_mcgate.py                         # from the repository root; the build tests need an AArch64 host
    python3 ilk/test_mcgate.py --make DIR              # only write the listing-only fixture (see `fixture`) into DIR

The fixture is proto/mayaz.ilk and proto/common.ilk copied into DIR with mayaz's bias.s removed, so bias/aarch64 is
only its listing. Every listing is re-rendered for its new path (the prologue's script path depends on where the file
is; words, kinds, notes and annotations are kept). proto/'s other entries (ref/, golden/, the binding) are symlinked,
because mayaz's hooks find them beside the package. On cake:
    python3 ilk/test_mcgate.py --make proto/build/fx && ilk check proto/build/fx/mayaz.ilk --col bias"""
from __future__ import annotations

import contextlib
import io
import re
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "mc"))
import ilk  # noqa: E402
import mcgate  # noqa: E402
import mclist  # noqa: E402

PROTO = REPO / "proto"
NATIVE = ilk.platform.machine() in ("aarch64", "arm64")


def fixture(dest: Path, ledger: bool = False) -> Path:
    """Write the listing-only fixture into dest; return its mayaz.ilk. ledger: copy proto/ledger.json beside it (so
    the columns bind as in the repository; a build with unbound columns does not link on Mach-O)."""
    dest = Path(dest).resolve()
    shutil.rmtree(dest, ignore_errors=True)
    dest.mkdir(parents=True)
    skip = shutil.ignore_patterns("build", "bin", "web", "__pycache__")
    for p in ("mayaz.ilk", "common.ilk"):
        shutil.copytree(PROTO / p, dest / p, ignore=skip)
    for e in PROTO.iterdir():
        if e.name not in ("mayaz.ilk", "common.ilk", "build", "ledger.json") and not e.name.startswith("."):
            (dest / e.name).symlink_to(e)
    if ledger:
        shutil.copy(PROTO / "ledger.json", dest / "ledger.json")
    (dest / "mayaz.ilk/impl/aarch64/bias.s").unlink()
    for f in dest.rglob("*.ilk.a64.htm"):
        src = PROTO / f.relative_to(dest)
        lst = mclist.read_file(src)
        f.write_text(mclist.render_listing(f, lst.cell, lst.words, lst.kinds, lst.items, gens=lst.gens), encoding="utf-8")
    return dest / "mayaz.ilk"


def scratch() -> Path:
    """proto/build, made if missing: every temporary package lives here, inside the repository, because a64cell names
    files relative to the repository and refuses one outside it. (Falling back to /tmp when proto/build was absent made
    the first run in a fresh worktree fail: task-ilk-mcgate-flaky.)"""
    d = PROTO / "build"
    d.mkdir(exist_ok=True)
    return d


def bias(prog):
    return next(c for c in prog.columns if c.name == "bias")


class Gen(unittest.TestCase):
    def test_ilk_gen_wrappers_are_skipped(self):
        """The hello experiment's <ilk-gen> wrapper lines are skipped; the wrapped lines are the words."""
        f = PROTO / "hello.ilk/impl/aarch64/hello.ilk.a64.htm"
        self.assertIn("<ilk-gen", f.read_text())
        self.assertEqual(len(mclist.read_file(f).words), 9)

    def test_every_listing_reads(self):
        for f in sorted(PROTO.glob("*.ilk/impl/*/*.ilk.a64.htm")):
            mclist.read_file(f)


class ListingOnly(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(tempfile.mkdtemp(prefix="ilk-mcgate-", dir=scratch()))
        cls.pkg = fixture(cls.tmp / "fx")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.tmp, ignore_errors=True)

    def test_discovered_and_hash_equal(self):
        """A listing with no .s is the cell, and its hash equals the .s cell's (both cover the listing's words)."""
        fx, real = ilk.parse(str(self.pkg)), ilk.parse(str(PROTO / "mayaz.ilk"))
        self.assertEqual(ilk.align(fx), [])
        imp = bias(fx).impl("aarch64")
        self.assertTrue(imp.listing)
        self.assertEqual(ilk.cell_hash(fx, bias(fx), "aarch64"), ilk.cell_hash(real, bias(real), "aarch64"))

    def test_comment_keeps_hash(self):
        """A comment in a listed .s cell changes neither the listing nor the cell hash."""
        real = ilk.parse(str(PROTO / "mayaz.ilk"))
        before = ilk.cell_hash(real, bias(real), "aarch64")
        work = self.tmp / "c"
        shutil.copytree(self.pkg.parent, work, symlinks=True)
        s = work / "mayaz.ilk/impl/aarch64/bias.s"
        s.write_text((PROTO / "mayaz.ilk/impl/aarch64/bias.s").read_text() + "// a comment\n")
        prog = ilk.parse(str(work / "mayaz.ilk"))
        self.assertFalse(bias(prog).impl("aarch64").listing)
        self.assertEqual(ilk.cell_hash(prog, bias(prog), "aarch64"), before)

    def test_what_a_cell_may_not_hold_is_refused_with_file_line(self):
        work = self.tmp / "bad"
        shutil.copytree(self.pkg.parent, work, symlinks=True)
        f = work / "mayaz.ilk/impl/aarch64/bias.ilk.a64.htm"
        lines = f.read_text().split("\n")
        n = next(i for i, l in enumerate(lines) if l.startswith("lsl"))
        lines[n] = "svc #0"
        f.write_text("\n".join(lines))
        errs = ilk.align(ilk.parse(str(work / "mayaz.ilk")))
        self.assertTrue(any(f"bias.ilk.a64.htm:{n + 1}: `svc` is for whole programs" in e for e in errs), errs)
        lines[n] = "nop"
        f.write_text("\n".join(lines))
        errs = ilk.align(ilk.parse(str(work / "mayaz.ilk")))
        self.assertTrue(any(f"bias.ilk.a64.htm:{n + 1}: no instruction `nop`" in e for e in errs), errs)

    @unittest.skipUnless(NATIVE, "builds AArch64 code")
    def test_builds_the_same_words(self):
        fx, real = ilk.parse(str(self.pkg)), ilk.parse(str(PROTO / "mayaz.ilk"))
        got = {}
        for name, prog in (("fx", fx), ("real", real)):
            with tempfile.TemporaryDirectory() as t:
                libs = ilk.write_build(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), Path(t))
                got[name] = mcgate.library_words(libs["cpu"], [("bias", "aarch64")])[("bias", "aarch64")]
                self.assertEqual(mcgate.check(prog, libs["cpu"], ["aarch64"], ["bias"]), [])
        self.assertEqual(got["fx"], got["real"])
        want = mclist.words_of(PROTO / "mayaz.ilk/impl/aarch64/bias.ilk.a64.htm")
        words, kinds = got["fx"]
        if kinds is None:                       # Mach-O: the cell runs to the next symbol; the rest is alignment fill
            self.assertTrue(all(w in mcgate.PAD for w in words[len(want):]))
            words = words[:len(want)]
        self.assertEqual(words, want)

    @unittest.skipUnless(NATIVE and ilk.platform.system() == "Linux", "a64cell reads an AArch64 ELF build")
    def test_lean_words_file(self):
        """a64cell gives the listing-only cell the .s build's Lean words file, apart from its source lines (the
        listing's own lines instead of bias.s's), and the .s cell's file is still the committed one."""
        import a64cell
        name = a64cell.cell_name(self.pkg, "bias", "aarch64")
        fx = a64cell.extract(str(self.pkg), "bias", "aarch64")
        real = a64cell.extract(str(PROTO / "mayaz.ilk"), "bias", "aarch64")
        def same_hash(t):              # the header's cell hash is history (the hash rule changed after generation)
            return re.sub(r"(?m)^--   ilk cell hash at generation: .*$", "", t)
        self.assertEqual(same_hash(a64cell.lean_file(name, real)),
                         same_hash(a64cell.cell_file(self.pkg, "bias", "aarch64").read_text()))
        self.assertEqual(fx["words"], real["words"])
        lst = self.pkg / "impl/aarch64/bias.ilk.a64.htm"
        text = lst.read_text().split("\n")
        self.assertEqual({f for f, _ in fx["lines"]}, {str(lst.resolve().relative_to(REPO))})
        self.assertEqual([ln for _, ln in fx["lines"]], mclist.read_file(lst).lines)
        self.assertFalse(any(text[ln - 1].startswith("<") or text[ln - 1].endswith(":") for _, ln in fx["lines"]))

        def without_lines(t):          # drop the header's source, the `lines` comment, and the `files`/`lines` terms
            t = re.sub(r"(?m)^--   cell .*$", "", t)
            t = re.sub(r"(?ms)^def files .*?^def lines : List \(Nat × Nat\) := \[\n.*?^\]\n", "", t)
            return t
        a, b = a64cell.lean_file(name, fx), a64cell.lean_file(name, real)
        self.assertNotEqual(a, b)
        self.assertEqual(without_lines(a), without_lines(b))
        self.assertEqual(a64cell.objdump_file(fx), a64cell.objdump_file(real))


@unittest.skipUnless(NATIVE, "builds AArch64 code")
class Gate(unittest.TestCase):
    """The gate on the real package, with bias.s edited in a copy."""

    def drift(self, edit):
        with tempfile.TemporaryDirectory(dir=scratch()) as t:
            pkg = fixture(Path(t) / "fx")
            shutil.copy(PROTO / "mayaz.ilk/impl/aarch64/bias.s", pkg / "impl/aarch64/bias.s")
            s = pkg / "impl/aarch64/bias.s"
            s.write_text(edit(s.read_text()))
            prog = ilk.parse(str(pkg))
            libs = ilk.write_build(prog, ilk.effective(prog, ilk.binding(prog, ilk.load_ledger(prog))), Path(t) / "b")
            return mcgate.check(prog, libs["cpu"], ["aarch64"], ["bias"])

    def test_one_instruction_is_one_line(self):
        bad = self.drift(lambda s: s.replace("lsl     x6, x5, #3", "lsl     x6, x5, #4", 1))
        self.assertEqual(len(bad), 1)
        changed = [l.strip() for l in bad[0].splitlines() if l.strip()[:1] in "+-" and l.strip()[:3] not in ("---", "+++")]
        self.assertEqual(changed, ["-lsl x6, x5, #3", "+lsl x6, x5, #4"])

    def test_comment_and_label_rename_change_nothing(self):
        def edit(s):
            import re
            s = s.replace("// row bytes", "// bytes per row")
            s = re.sub(r"(?m)^5:", "9:", s)          # rename local label 5 to 9, and its one reference
            self.assertIn("b.lt    5b", s)
            return s.replace("b.lt    5b", "b.lt    9b")
        self.assertEqual(self.drift(edit), [])

    def test_build_refuses(self):
        with tempfile.TemporaryDirectory(dir=scratch()) as t:
            pkg = fixture(Path(t) / "fx")
            shutil.copy(PROTO / "mayaz.ilk/impl/aarch64/bias.s", pkg / "impl/aarch64/bias.s")
            s = pkg / "impl/aarch64/bias.s"
            s.write_text(s.read_text().replace("lsl     x6, x5, #3", "lsl     x6, x5, #4", 1))
            prog = ilk.parse(str(pkg))
            err = io.StringIO()
            from unittest import mock
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()), \
                    mock.patch.object(ilk, "device_tiers", lambda prog: []), \
                    mock.patch.object(ilk, "binding", lambda prog, led: ilk.effective(prog, {})), \
                    self.assertRaises(SystemExit) as cm:
                ilk.cmd_build(prog)                  # CPU only, every column bound as if checked; it also refuses for the missing
                                                     # end-to-end evidence, but
            self.assertEqual(cm.exception.code, 1)   # the drift must be among the reasons
            self.assertIn("+lsl x6, x5, #4", err.getvalue())
            self.assertIn("not the committed listing's", err.getvalue())
            self.assertFalse((pkg / "bin").exists())

    def test_prove_refuses(self):
        """prove's gate (prove.listing_gate) refuses the same drift before Lean runs."""
        import prove
        with tempfile.TemporaryDirectory(dir=scratch()) as t:
            pkg = fixture(Path(t) / "fx")
            s = pkg / "impl/aarch64/bias.s"
            s.write_text((PROTO / "mayaz.ilk/impl/aarch64/bias.s").read_text().replace("lsl     x6, x5, #3", "lsl     x6, x5, #4", 1))
            err = io.StringIO()
            with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
                rc = prove.listing_gate(pkg, [("bias", "aarch64", pkg / "impl/aarch64/bias.ilk.lean")])
            self.assertEqual(rc, 1)
            self.assertIn("+lsl x6, x5, #4", err.getvalue())
            s.write_text((PROTO / "mayaz.ilk/impl/aarch64/bias.s").read_text())
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(prove.listing_gate(pkg, [("bias", "aarch64", pkg / "impl/aarch64/bias.ilk.lean")]), 0)


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--make":
        print(fixture(Path(sys.argv[2])))
        sys.exit(0)
    unittest.main()
