"""Regression tests for ilk.py's evidence identity (and, imported, `merge`: test_ledgermerge.py). Stdlib only (no NumPy, no native build):

    python3 ilk/test_ilk.py            # from the repository root
    python3 -m unittest discover -s ilk -p 'test_*.py'

Each test builds a small package in a temporary folder; nothing outside it is read or written but ilk.py itself."""
from __future__ import annotations

import contextlib
import io
import json
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ilk  # noqa: E402
from test_labels import Earning, Ladder, Nonreturning, PlaceholderProof, Status  # noqa: E402,F401  (honest labels)
from test_ratify import FullRun, LiveProcedure, TableAndMachinery, WithoutLean  # noqa: E402,F401  (ilk ratify's tests)
from test_abicall import EmptySizes, SentinelCall  # noqa: E402,F401  (how check calls a cell)
from test_checks import Commands, Migration, Trace, Versions  # noqa: E402,F401  (what an edit to the tool voids)
from test_ledgermerge import Command, Driver, Rules  # noqa: E402,F401  (ilk merge: per record; the git driver)

SPEC = """\
@generator   test

== s
-- col drive : out y[n] · in x[n] · int n
\\in     an end-to-end driver
\\law    y[:n] = x[:n]
\\ev     golden 1: items · tol abs 0, rel 0
\\cap    leaf

-- col leaf : out y[n] · in x[n] · int n
\\in     a cell
\\law    y[:n] = x[:n]
\\ev     rand 1: n ∈ {1} · tol abs 0, rel 0
\\cap    leaf
"""

FILES = {
    "c99/drive.c": '#include "_util.h"\nvoid ilk_drive__c99(void) {}\n',
    "c99/leaf.c": '#include "_util.h"\nvoid ilk_leaf__c99(void) {}\n',
    "c99/_util.h": "#define UTIL 1\n",
    "c99/_model.c": "int model;\n",                       # shared runtime
    "c99/README.md": "# c99\nnotes\n",
    "c99/notes.txt": "more notes\n",
    "zz9/leaf.s": "// a CPU tier this host never uses\n",
    "zz9/README.md": "# zz9\n",
    "ane/_graph.py": "# graph builder\n",                  # a coreml device tier (not buildable here)
    "ane/README.md": "# ane\n",
}


class Pkg:
    def __init__(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.path = self.root / "t.ilk"
        (self.path / "impl").mkdir(parents=True)
        (self.path / "spec.ilk").write_text(SPEC)
        for name, text in FILES.items():
            self.write(name, text)

    def write(self, name, text):
        f = self.path / "impl" / name
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text)

    def prog(self):
        p = ilk.parse(self.path)
        self.errors = ilk.align(p)
        return p


class Identity(unittest.TestCase):
    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        self.bind = ilk.effective(prog, {})
        self.unit0 = ilk.unit_hash(prog, self.bind)
        self.cells0 = {c.name: ilk.cell_hash(prog, c, "c99") for c in prog.columns}

    def identities(self):
        prog = self.pkg.prog()
        return ilk.unit_hash(prog, self.bind), {c.name: ilk.cell_hash(prog, c, "c99") for c in prog.columns}

    def assertSame(self, why):
        unit, cells = self.identities()
        self.assertEqual(unit, self.unit0, why)
        self.assertEqual(cells, self.cells0, why)

    def test_wasm_module_beside_native_cell(self):
        self.pkg.write("wasm/leaf.wat", "(module)")
        self.pkg.write("wasm/leaf.ilk.wasm.htm", "<ilk-mc></ilk-mc>")
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        self.assertNotIn("wasm", prog.tiers)
        self.assertEqual(ilk.cell_hash(prog, prog.col("leaf"), "c99"), self.cells0["leaf"])

    def assertUnitChanged(self, why):
        unit, _ = self.identities()
        self.assertNotEqual(unit, self.unit0, why)

    def test_fixture_has_an_end_to_end_driver(self):
        prog = self.pkg.prog()
        self.assertTrue(ilk.end_to_end(prog.col("drive")))
        self.assertFalse(ilk.end_to_end(prog.col("leaf")))

    def test_several_driver_families(self):
        """A second base driver (dllm: denoise, then generate) is its own family; the first is the primary (cpu)."""
        extra = "".join(f"""
-- col {n} : ptr m{' · ptr ag' if g else ''} · out y[n] · in x[n] · int n
\\in     a driver
\\law    y[:n] = x[:n]
\\ev     golden 1: items · tol abs 0, rel 0
\\cap    leaf
""" for n, g in (("step", 0), ("run", 0), ("step_gpu", 1), ("run_gpu", 1)))
        (self.pkg.path / "spec.ilk").write_text(SPEC.replace("-- col drive : out", "-- col drive : ptr m · out") + extra)
        for n in ("step", "run", "step_gpu", "run_gpu"):
            self.pkg.write(f"c99/{n}.c", f"void ilk_{n}__c99(void) {{}}\n")
        prog = ilk.parse(self.pkg.path)
        self.assertEqual([(c.name, e) for c, e in ilk.drivers(prog)],
                         [("drive", "cpu"), ("step", "step"), ("run", "run"), ("step_gpu", "step_gpu"),
                          ("run_gpu", "run_gpu")])
        self.assertEqual(ilk.handle_kinds(prog)["run_gpu"], "step_gpu")

    def test_tier_docs_leave_identity_unchanged(self):
        for doc in ("c99/README.md", "c99/notes.txt", "zz9/README.md", "ane/README.md"):
            self.pkg.write(doc, "rewritten\n")
            self.assertSame(f"editing {doc}")
        self.pkg.write("ane/HOWTO.md", "a new doc\n")
        self.assertSame("adding a doc")
        (self.pkg.path / "impl" / "ane" / "README.md").unlink()
        self.assertSame("removing a doc")

    def test_consumed_inputs_change_unit(self):
        for name in ("c99/drive.c", "c99/leaf.c", "c99/_util.h", "c99/_model.c", "zz9/leaf.s", "ane/_graph.py"):
            with self.subTest(name=name):
                old = (self.pkg.path / "impl" / name).read_text()
                self.pkg.write(name, old + "/* changed */\n")
                self.assertUnitChanged(f"editing {name}")
                self.pkg.write(name, old)
                self.assertSame(f"restoring {name}")

    def test_source_change_changes_cell_hash(self):
        self.pkg.write("c99/_util.h", "#define UTIL 2\n")
        _, cells = self.identities()
        self.assertNotEqual(cells["drive"], self.cells0["drive"])
        self.assertNotEqual(cells["leaf"], self.cells0["leaf"])

    def test_included_doc_is_an_input(self):
        self.pkg.write("c99/leaf.c", '#include "_util.h"\n#include "notes.txt"\nvoid ilk_leaf__c99(void) {}\n')
        prog = self.pkg.prog()
        unit1, leaf1 = ilk.unit_hash(prog, self.bind), ilk.cell_hash(prog, prog.col("leaf"), "c99")
        self.pkg.write("c99/notes.txt", "consumed now\n")
        prog = self.pkg.prog()
        self.assertNotEqual(ilk.unit_hash(prog, self.bind), unit1)
        self.assertNotEqual(ilk.cell_hash(prog, prog.col("leaf"), "c99"), leaf1)
        self.pkg.write("c99/README.md", "still not consumed\n")
        prog2 = self.pkg.prog()
        self.assertEqual(ilk.unit_hash(prog2, self.bind), ilk.unit_hash(prog, self.bind))

    def test_docs_in_subfolders_stay_hashed(self):
        self.pkg.write("ane/data/table.md", "read by something, maybe\n")
        self.assertUnitChanged("a doc in a subfolder")

    def test_build_refuses_stale_evidence(self):
        prog = self.pkg.prog()
        plat = ilk.platform_name(prog)
        led = {"cells": {ilk.lkey(prog.col("drive"), "c99"): {"status": "pass", "units": {plat: self.unit0}}}, "history": []}
        self.assertEqual(ilk.stale_drivers(prog, led, self.bind, self.unit0), [])
        self.pkg.write("c99/README.md", "docs only\n")
        prog = self.pkg.prog()
        self.assertEqual(ilk.stale_drivers(prog, led, self.bind, ilk.unit_hash(prog, self.bind)), [],
                         "a docs-only edit must not stale the evidence")
        self.pkg.write("c99/_model.c", "int model = 1;\n")
        prog = self.pkg.prog()
        self.assertEqual(ilk.stale_drivers(prog, led, self.bind, ilk.unit_hash(prog, self.bind)), ["drive"])


class DeviceIdentity(unittest.TestCase):
    """A GPU driver update must stale a device tier's evidence, and only a device tier's."""

    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        self.pkg.write("vk/leaf.comp", "#version 450\nvoid main() {}\n")      # a vulkan tier with one kernel
        self.pkg.write("vk/leaf.c", "void ilk_grid_leaf(void) {}\n")
        self.drv = self.pkg.root / "libvulkan_fake.so"
        self.drv.write_bytes(b"driver 1.0")
        icd = self.pkg.root / "fake_icd.json"
        icd.write_text(json.dumps({"file_format_version": "1.0.1",
                                   "ICD": {"library_path": str(self.drv), "api_version": "1.3.0"}}))
        for p in (mock.patch.dict("os.environ", {"VK_DRIVER_FILES": str(icd)}),
                  mock.patch.object(ilk, "_find_lib", side_effect=lambda n: Path(n) if Path(n).is_file() else None),
                  mock.patch.object(ilk, "device_tiers", return_value=["vk"])):
            p.start()
            self.addCleanup(p.stop)
        self.forget()

    def forget(self):                         # a new process: identities are read once per run
        for k in [k for k in ilk._ONCE if isinstance(k, tuple) and k[0] in ("device", "lib")]:
            del ilk._ONCE[k]

    def ids(self):
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        self.assertEqual(prog.tiers["vk"].backend, "vulkan")
        bind = ilk.effective(prog, {})
        return (ilk.cell_hash(prog, prog.col("leaf"), "vk"), ilk.cell_hash(prog, prog.col("leaf"), "c99"),
                ilk.unit_hash(prog, bind), ilk.device_identity(prog, "vk"))

    def test_driver_update_stales_device_cells_only(self):
        vk0, cpu0, unit0, ident0 = self.ids()
        self.assertIn("libvulkan_fake.so (api 1.3.0)", ident0)
        self.forget()
        self.assertEqual(self.ids(), (vk0, cpu0, unit0, ident0), "same driver, same identity")
        self.drv.write_bytes(b"driver 1.1")   # the driver library changes: same manifest, same sources
        self.forget()
        vk1, cpu1, unit1, ident1 = self.ids()
        self.assertNotEqual(vk1, vk0, "a device cell's evidence must not survive a driver update")
        self.assertNotEqual(unit1, unit0, "nor a unit that ran through that driver")
        self.assertEqual(cpu1, cpu0, "a CPU cell does not run through the GPU driver")
        self.assertNotEqual(ident1, ident0)


class Hooks(unittest.TestCase):
    """NAME.ilk/hooks.py is the package's own Python: its law helpers and the files that define its laws are part of
    every cell's identity, and two packages' hooks never shadow each other."""

    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        self.ref = self.pkg.root / "ref.txt"
        self.ref.write_text("law source v1\n")
        (self.pkg.path / "hooks.py").write_text(
            "from pathlib import Path\n"
            f"def law_sources(): return [Path({str(self.ref)!r})]\n"
            "def law_helpers(np): return {'twice': lambda x: 2 * x}\n")
        self.addCleanup(self.forget)

    def forget(self):
        for k in [k for k in ilk._ONCE if isinstance(k, tuple) and k[0] in ("hooks", "law")]:
            del ilk._ONCE[k]

    def leaf_hash(self):
        self.forget()
        prog = self.pkg.prog()
        return ilk.cell_hash(prog, prog.col("leaf"), "c99")

    def test_law_sources_and_hooks_are_identity(self):
        h0 = self.leaf_hash()
        self.ref.write_text("law source v2\n")
        h1 = self.leaf_hash()
        self.assertNotEqual(h0, h1, "an edit to a law source")
        with open(self.pkg.path / "hooks.py", "a") as f:
            f.write("# edited\n")
        self.assertNotEqual(self.leaf_hash(), h1, "an edit to hooks.py")

    def test_two_packages_keep_their_own_hooks(self):
        other = self.pkg.root / "u.ilk"
        other.mkdir()
        (other / "hooks.py").write_text("def law_helpers(np): return {'twice': lambda x: 3 * x}\n")
        self.forget()
        mine, theirs = ilk.hook(self.pkg.path, "law_helpers"), ilk.hook(other, "law_helpers")
        self.assertEqual(mine(None)["twice"](1), 2)
        self.assertEqual(theirs(None)["twice"](1), 3)
        self.assertIsNone(ilk.hook(self.pkg.root / "none.ilk", "law_helpers"))

    def test_ledger_keys_name_the_package(self):
        prog = self.pkg.prog()
        self.assertTrue(ilk.lkey(prog.col("leaf"), "c99").startswith("t:leaf/c99@"))
        led = ilk.ledger_v2({"store": {"package": "old.ilk"}, "cells": {"leaf/c99@x": {}}, "history": [{}],
                             "bud": {"leaf w @x": {}}}, "t")
        self.assertEqual(list(led["cells"]), ["old:leaf/c99@x"])
        self.assertEqual(list(led["bud"]), ["old:leaf w @x"])
        self.assertEqual(led["packages"], {"old": {"package": "old.ilk"}})
        self.assertNotIn("store", led)
        self.assertEqual(ilk.ledger_v2(led, "t")["cells"], led["cells"], "a qualified ledger is read as it is")


class FeatureTiers(unittest.TestCase):
    """A CPU tier holding _probe.c is used where its probe (built alone, run in a child) exits 0, ahead of the tiers
    matched by name; a probe that fails, crashes or doesn't build leaves its tier out, and --target overrides."""

    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        for tier, probe in {"has1": "int main(void) { return 0; }\n",
                            "lacks1": "int main(void) { return 3; }\n",
                            "crash1": "int main(void) { __builtin_trap(); }\n",
                            "broken1": "int main(void) { this is not C }\n"}.items():
            self.pkg.write(f"{tier}/leaf.c", f"void ilk_leaf__{tier}(void) {{}}\n")
            self.pkg.write(f"{tier}/_probe.c", probe)
        self.addCleanup(setattr, ilk, "TARGET", None)
        self.addCleanup(lambda: [ilk._ONCE.pop(k) for k in list(ilk._ONCE) if k[0] == "cpu-probe"])

    def test_only_a_passing_probe_joins_the_chain_first(self):
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        with mock.patch.object(ilk, "host_tokens", return_value=["zz9", "x"]):
            self.assertEqual(ilk.cpu_chain(prog), ["has1", "zz9", "c99"])
        self.assertIn("exit 3", ilk.cpu_probe(prog, "lacks1")[1])
        self.assertIn("signal", ilk.cpu_probe(prog, "crash1")[1])
        self.assertIn("does not build", ilk.cpu_probe(prog, "broken1")[1])

    def test_probe_files_are_not_cells_and_target_skips_probes(self):
        prog = self.pkg.prog()
        self.assertEqual(sorted(prog.col("leaf").impls), ["broken1", "c99", "crash1", "has1", "lacks1", "zz9"])
        ilk.TARGET = ["crash1"]
        self.assertEqual(ilk.cpu_chain(prog), ["crash1", "c99"])


COMMON = Path(__file__).resolve().parent.parent / "proto" / "common.ilk"   # the shared package the fixture uses

# The throwaway consumer (task-ilk-share-extract): one column, a scaled matrix product composed from common.ilk's
# gemm, with nothing from Mayaz. Its c99 cell calls ilk_gemm, which binds to the best tier of the shared gemm here.
SCALED_SPEC = """\
@generator   test fixture (throwaway consumer of common.ilk)
@uses        common.ilk gemm

== s
-- col scaled_gemm : out C[J, ldc] · in P[K, ldp] · in Q[K, ldq] · in a[1] · int I · int J · int K · int ldc · int ldp · int ldq
\\in     a scaled matrix product of row-major P and Q, through the shared gemm
\\law    C[:J, :I] = a[0] * (Q[:K, :J].T @ P[:K, :I])
\\ev     rand 12: I ∈ {16, 32, 48, 96}; J ∈ {16, 32, 64}; K ∈ {1, 7, 64}; ldc = ceil32(I) + 32; ldp = ceil32(I) + 32; ldq = ceil32(J) + 32 · tol abs 2e-4, rel 2e-5
\\cap    calls the bound gemm only · no syscalls, no allocation

-- col gemm
\\ev     rand 4: I ∈ {16, 32}; J ∈ {16, 32}; K ∈ {3}; ldc = 64; ldz = 64; ldp = 64; ldq = 64; pb = 32; qb = 32; np = (ceil32(I) // 32 - 1) * pb + (K - 1) * ldp + 32; nq = (ceil32(J) // 32 - 1) * qb + (K - 1) * ldq + 32; Z0 ∈ {null, rand} · tol abs 2e-4, rel 2e-5
"""
SCALED_C99 = """\
#include "ilk.h"
void ilk_scaled_gemm__c99(float *C, const float *P, const float *Q, const float *a, long I, long J, long K, long ldc,
                          long ldp, long ldq)
{
  ilk_gemm(C, 0, P, Q, I, J, K, ldc, ldc, ldp, ldq, 32, 32);
  for (long j = 0; j < J; j++) for (long i = 0; i < I; i++) C[j * ldc + i] *= a[0];
}
"""


class Consumer:
    """scaled.ilk beside a link to the real proto/common.ilk, in a temporary root."""

    def __init__(self, spec=SCALED_SPEC):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        (self.root / "common.ilk").symlink_to(COMMON)
        self.path = self.root / "scaled.ilk"
        (self.path / "impl" / "c99").mkdir(parents=True)
        (self.path / "spec.ilk").write_text(spec)
        (self.path / "impl" / "c99" / "scaled_gemm.c").write_text(SCALED_C99)

    def prog(self):
        p = ilk.parse(self.path)
        self.errors = ilk.align(p)
        return p


@unittest.skipUnless(COMMON.is_dir(), "needs proto/common.ilk")
class Sharing(unittest.TestCase):
    """@uses: imported columns, their cells and tiers, tightening, and the errors (UNRATIFIED design,
    proto/notes/ilk-sharing-design.md)."""

    def setUp(self):
        self.pkg = Consumer()
        self.addCleanup(self.pkg.tmp.cleanup)

    def test_imported_column_brings_contract_cells_and_tiers(self):
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        gemm = prog.col("gemm")
        self.assertEqual([c.name for c in prog.columns], ["gemm", "scaled_gemm"])
        self.assertEqual(gemm.home, COMMON.resolve(), "its law is common.ilk's")
        self.assertEqual(gemm.pkg, "scaled", "its evidence is the consumer's")
        self.assertTrue(ilk.lkey(gemm, "c99").startswith("scaled:gemm/c99@"))
        self.assertEqual(gemm.impl("c99").files[0], COMMON.resolve() / "impl" / "c99" / "gemm.c")
        self.assertIn("aarch64_amx", prog.tiers, "a tier only the shared package has")
        self.assertEqual(prog.tiers["aarch64_amx"].kind, "cpu")
        self.assertIsNone(prog.col("scaled_gemm").impl("aarch64_amx"), "falls back along the chain to c99")
        self.assertEqual(ilk.rel(prog, gemm.impl("c99").files[0]), "../common.ilk/impl/c99/gemm.c")
        self.assertEqual(len(ilk.parse_ev(gemm.cell("ev"))), 3, "two shared lines and the consumer's added one")

    def test_override_and_identity(self):
        before = ilk.cell_hash(self.pkg.prog(), self.pkg.prog().col("gemm"), "c99")
        (self.pkg.path / "impl" / "zz8").mkdir()
        (self.pkg.path / "impl" / "zz8" / "gemm.c").write_text("/* an override in a tier of its own */\n")
        prog = self.pkg.prog()
        self.assertEqual(self.pkg.errors, [])
        self.assertEqual(prog.col("gemm").impl("zz8").files[0].parent, self.pkg.path / "impl" / "zz8")
        self.assertEqual(ilk.cell_hash(prog, prog.col("gemm"), "c99"), before, "the override is another tier's")
        units = {f.name for f in ilk.unit_sources(prog)}
        self.assertTrue({"spec.ilk", "gemm.c", "_common.h"} <= units, "the shared spec and files are in the unit")

    def errors_for(self, spec):
        (self.pkg.path / "spec.ilk").write_text(spec)
        self.pkg.prog()
        return " | ".join(self.pkg.errors)

    def test_tightening_cannot_loosen(self):
        self.assertIn("may only add", self.errors_for(SCALED_SPEC + "\\law    C = 0\n"))
        self.assertIn("is not imported", self.errors_for(SCALED_SPEC.replace("@uses        common.ilk gemm\n", "")))
        self.assertIn("has no column nope", self.errors_for(SCALED_SPEC.replace("ilk gemm", "ilk gemm nope")))
        self.assertIn("both imported", self.errors_for(SCALED_SPEC.replace("-- col gemm\n", "-- col gemm : int n\n\\in     x\n")))
        self.assertIn("no package", self.errors_for(SCALED_SPEC.replace("common.ilk gemm", "absent.ilk gemm")))


def _numpy():
    try:
        import numpy  # noqa: F401
        return True
    except ImportError:
        return False


@unittest.skipUnless(COMMON.is_dir() and shutil.which("gcc") and _numpy(), "needs proto/common.ilk, gcc and NumPy")
class ConsumerCheck(unittest.TestCase):
    """The throwaway consumer passes `ilk check` here: its own c99 cell, and common.ilk's gemm on every tier this host
    uses (CPU chain and device tiers), checked in the consumer's build and recorded under the consumer's name."""

    def test_check_passes_and_binds_across_tiers(self):
        pkg = Consumer()
        self.addCleanup(pkg.tmp.cleanup)
        prog = pkg.prog()
        self.assertEqual(pkg.errors, [])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = ilk.cmd_check(prog)
        self.assertEqual(rc, 0, out.getvalue())
        led = ilk.load_ledger(prog)
        tiers = ilk.checked_tiers(prog)
        for c, t in [("scaled_gemm", "c99")] + [("gemm", t) for t in tiers if prog.col("gemm").impl(t)]:
            self.assertEqual(led["cells"][ilk.lkey(prog.col(c), t)]["status"], "pass", (c, t))
        bind = ilk.binding(prog, led)
        self.assertEqual(bind["scaled_gemm"], "c99", "no faster tier has it: c99")
        self.assertEqual(bind["gemm"], next(t for t in ilk.cpu_chain(prog) if prog.col("gemm").impl(t)))
        self.assertEqual(set(led["packages"]), {"scaled"})
        # a cell measured slower than c99 is held out of builds: by this platform's verdict, or without one another's
        c, t = prog.col("gemm"), bind["gemm"]
        if t != "c99":
            slow, rec = {"words": ilk.cell_words(c.impl(t)), "verdict": "slower"}, led["cells"][ilk.lkey(c, t)]
            rec["speed"] = slow
            self.assertNotEqual(ilk.binding(prog, led)["gemm"], t)
            rec["speed"] = dict(slow, verdict="not slower")
            led["cells"][ilk.lkey(c, t).rsplit("@", 1)[0] + "@elsewhere"] = {"speed": slow}
            self.assertEqual(ilk.binding(prog, led)["gemm"], t, "this platform's own measurement decides")
            del rec["speed"]
            self.assertNotEqual(ilk.binding(prog, led)["gemm"], t)
            slow["words"] = "an older cell"
            self.assertEqual(ilk.binding(prog, led)["gemm"], t, "a verdict for other contents holds nothing")


@unittest.skipUnless(shutil.which("gcc") and not ilk.DARWIN, "needs gcc (ELF)")
class TwoPackagesOneProcess(unittest.TestCase):
    """Two packages both export ilk_f; each library's own call to ilk_f must reach its own cell even when the other
    was loaded first with global scope (ELF: -Bsymbolic)."""

    def test_each_library_binds_its_own_cells(self):
        import ctypes
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        libs = []
        for name, k in (("a", 1), ("b", 2)):
            path = Path(tmp.name) / f"{name}.ilk"
            (path / "impl" / "c99").mkdir(parents=True)
            (path / "spec.ilk").write_text("== s\n-- col f : -> long\n\\in     k\n\\law    ret = 0\n\\ev     rand 1: · tol abs 0\n"
                                           "\\cap    leaf\n\n-- col g : -> long\n\\in     f\n\\law    ret = 0\n"
                                           "\\ev     rand 1: · tol abs 0\n\\cap    leaf\n")
            (path / "impl" / "c99" / "f.c").write_text(f'#include "ilk.h"\nlong ilk_f__c99(void) {{ return {k}; }}\n')
            (path / "impl" / "c99" / "g.c").write_text('#include "ilk.h"\nlong ilk_g__c99(void) { return ilk_f(); }\n')
            prog = ilk.parse(path)
            with mock.patch.object(ilk, "TARGET", ["c99"]), mock.patch.object(ilk, "device_tiers", return_value=[]):
                libs.append(ilk.write_build(prog, {"f": "c99", "g": "c99"}, Path(tmp.name) / "build" / name)["cpu"])
        a = ctypes.CDLL(str(libs[0]), mode=ctypes.RTLD_GLOBAL)
        b = ctypes.CDLL(str(libs[1]))
        self.assertEqual(a.ilk_g(), 1)
        self.assertEqual(b.ilk_g(), 2, "b's ilk_g called a's ilk_f: the libraries interpose")


FIXTURES = Path(__file__).resolve().parent / "fixtures"


class Prove(unittest.TestCase):
    """`ilk prove` on a passing and a failing *.ilk.lean fixture. Skips when Lean is absent."""

    def setUp(self):
        import prove
        self.prove = prove
        if not prove.find_tool("lake"):
            self.skipTest("Lean (lake) not installed here")

    def run_prove(self, name):
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            return ilk.main(["ilk.py", "prove", str(FIXTURES / name)])

    def test_good_fixture_passes(self):
        self.assertEqual(self.run_prove("prove-good.ilk"), 0)

    def test_bad_fixture_fails(self):
        self.assertEqual(self.run_prove("prove-bad.ilk"), 1)

    def test_weakened_restatement_fails(self):
        self.assertEqual(self.run_prove("prove-weak.ilk"), 1)

    def test_tier_law_must_be_proved_too(self):
        with tempfile.TemporaryDirectory() as d:
            pkg = Path(d) / "prove-good.ilk"
            shutil.copytree(FIXTURES / "prove-good.ilk", pkg)
            (pkg / "laws" / "add.aarch64.ilk.lean").write_text("def law_aarch64 : Prop := ∀ a : Nat, a + 0 = a\n")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(ilk.main(["ilk.py", "prove", str(pkg)]), 1)       # no law_aarch64_proof
            f = pkg / "impl" / "aarch64" / "add.ilk.lean"
            f.write_text(f.read_text() + "theorem law_aarch64_proof : law_aarch64 := fun a => Nat.add_zero a\n")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                self.assertEqual(ilk.main(["ilk.py", "prove", str(pkg)]), 0)


def _toml(d):
    """Write a dict of tables of lists/strings/ints as TOML (the stdlib only reads it)."""
    def val(v):
        return "[" + ", ".join(val(x) for x in v) + "]" if isinstance(v, list) else json.dumps(v)
    out = [f"{k} = {val(v)}" for k, v in d.items() if not isinstance(v, dict)]
    for k, v in d.items():
        if isinstance(v, dict):
            out.append(f"[{k}]")
            out += [f"{a} = {val(b)}" for a, b in v.items()]
    return "\n".join(out) + "\n"


class SubsetGate(unittest.TestCase):
    """The static pass of the Lean subset gate, on fixtures/subset/*.ilk.lean. Needs no Lean."""

    def setUp(self):
        import subset_gate
        self.g = subset_gate
        self.subset = subset_gate.load_subset()

    def findings(self, name, scope="pkg", subset=None):
        f = FIXTURES / "subset" / f"{name}.ilk.lean"
        return self.g.check_source(f.read_text(), scope, subset or self.subset, f"{name}.ilk.lean")

    def assertFinds(self, name, rule, line, scope="pkg"):
        got = [(f.rule, f.line) for f in self.findings(name, scope)]
        self.assertIn((rule, line), got, f"{name}: {got}")

    def test_each_forbidden_item_is_rejected_with_its_line(self):
        self.assertFinds("sorry", "forbidden-token", 1)
        self.assertFinds("axiom", "forbidden-token", 1)
        self.assertFinds("native_decide", "forbidden-token", 1)
        self.assertFinds("skipKernelTC", "option", 1)
        self.assertFinds("exit", "command", 2)
        self.assertFinds("exit", "forbidden-token", 3)
        self.assertFinds("tactic", "tactic", 2)     # the unadmitted tactic itself (`trivial`); `by` is no finding now
        self.assertFinds("import", "import", 1)
        self.assertFinds("attribute", "attribute", 1)
        self.assertFinds("macro", "command", 1)
        self.assertFinds("opaque", "forbidden-token", 1)
        self.assertFinds("classical", "forbidden-token", 1)
        self.assertFinds("eval", "command", 1)
        self.assertFinds("indented_instance", "command", 2)

    def test_comments_and_strings_are_not_code(self):
        self.assertEqual(self.findings("clean"), [])

    def test_finding_format_is_file_line_col(self):
        self.assertTrue(str(self.findings("sorry")[0]).startswith("sorry.ilk.lean:1:"))

    def test_lib_scope_allows_structure_and_own_imports_only(self):
        self.assertEqual(self.g.check_source("structure S where\n  x : Nat\n", "lib", self.subset), [])
        self.assertTrue(self.g.check_source("structure S where\n  x : Nat\n", "pkg", self.subset))
        self.assertEqual(self.g.check_source("import IlkLean.Basic\n", "pkg", self.subset), [])
        self.assertEqual(self.g.check_source("import IlkLean.Basic\n", "lib", self.subset), [])
        self.assertTrue(self.g.check_source("import Std.Tactic.BVDecide\n", "lib", self.subset))

    def test_set_option_never_is_not_admissible(self):
        sub = json.loads(json.dumps(self.subset))
        sub["options"]["allowed"].append("debug.skipKernelTC")
        self.assertTrue([f for f in self.findings("skipKernelTC", subset=sub) if f.rule == "option"])

    def test_admitted_tactics_pass_and_others_are_named(self):
        sub = json.loads(json.dumps(self.subset))
        sub["tactics"]["allowed"] = ["intro", "exact", "constructor"]
        src = "theorem t : ∀ a : Nat, a = a ∧ a = a := by\n  intro a\n  constructor <;> exact rfl\n"
        self.assertEqual(self.g.check_source(src, "pkg", sub), [])
        got = self.g.check_source(src.replace("exact", "simp"), "pkg", sub)
        self.assertEqual([(f.rule, f.line) for f in got], [("tactic", 3)])
        self.assertIn("simp", got[0].msg)
        alt = "theorem t (n : Nat) : n = n := by\n  induction n with\n  | zero => rfl\n  | succ k ih => simp\n"
        sub["tactics"]["allowed"] = ["induction", "rfl"]
        self.assertEqual([(f.line, f.msg.split("`")[1]) for f in self.g.check_source(alt, "pkg", sub)], [(4, "simp")])

    def test_the_library_is_inside_its_own_subset(self):
        import prove
        self.assertEqual(self.g.check_files(prove.lib_files(), "lib", self.subset), [])

    def test_decoder_table_is_exactly_the_admitted_isa(self):
        # The model may decode only admitted encodings, and every admitted one must be in the model
        # (an admission rests on the hardware diff test of the model's own entry: ilk/lean/difftest/).
        import re
        lean = Path(__file__).resolve().parent / "lean"
        table = re.findall(r'id := "([A-Za-z0-9_]+)"', (lean / "IlkLean/A64/Decode.lean").read_text())
        self.assertEqual(sorted(table), sorted(self.subset["isa"]["allowed"]))
        self.assertEqual(len(table), len(set(table)))
        admissions = (lean / "ADMISSIONS.md").read_text()
        for enc in table:
            self.assertIn(f"`{enc}`", admissions, f"{enc} has no ADMISSIONS.md entry")

    def test_setup_decoder_matches_admission_and_hardware_cases(self):
        import re
        lean = Path(__file__).resolve().parent / "lean"
        admitted = self.subset["isa"]["setup_words"]
        self.assertEqual(len(set(admitted)), len(admitted))
        for path, start, end in [
            ("IlkLean/A64/Setup.lean", "def setupExtra", "def setupExec"),
            ("difftest/a64native.c", "static const uint32_t words[]", "};"),
        ]:
            body = (lean / path).read_text().split(start, 1)[1].split(end, 1)[0]
            self.assertEqual(admitted, [int(w, 16) for w in re.findall(r"0x[0-9a-f]{8}", body)])
        self.assertIn("## A-0017 ", (lean / "ADMISSIONS.md").read_text())

    def test_wasm_decoder_list_is_exactly_the_admitted(self):
        # The WebAssembly model decodes only what `admitted` (IlkLean/Wasm/Decode.lean) names, and that list must equal
        # subset.toml [wasm], each name with an ADMISSIONS.md entry (its evidence: the engines' difftest, lean/difftest/wasm/).
        import re
        lean = Path(__file__).resolve().parent / "lean"
        src = (lean / "IlkLean/Wasm/Decode.lean").read_text()
        block = src[src.index("def admitted"):src.index("]", src.index("def admitted"))]
        names = re.findall(r'"([a-z0-9_.]+)"', block)
        self.assertEqual(sorted(names), sorted(self.subset["wasm"]["allowed"]))
        self.assertEqual(len(names), len(set(names)))
        arms = set(re.findall(r'ok(?:Idx|Mem)? "([a-z0-9_.]+)"', src))
        self.assertLessEqual(set(names), arms, "an admitted name no decoder arm reads")
        admissions = (lean / "ADMISSIONS.md").read_text()
        for n in names:
            self.assertIn(f"`{n}`", admissions, f"{n} has no ADMISSIONS.md entry")

    def test_wasm_admissions_have_four_engine_evidence(self):
        results = Path(__file__).resolve().parent / "lean/difftest/wasm/results"
        covered = set()
        for path in sorted(results.glob("phase[0-9].json")):
            report = json.loads(path.read_text())
            self.assertEqual(report["verdict"], "WASM DIFFTEST PASS", path)
            self.assertEqual({s.split()[0] for s in report["engines"]},
                             {"wasmtime", "v8", "spidermonkey", "javascriptcore"})
            self.assertEqual(report["engine_comparisons"], 3 * report["cases"])
            self.assertFalse(report["errors"] or report["short_coverage"] or
                             report["first_engine_disagreements"] or report["first_model_disagreements"])
            covered.update(n for n, count in report["coverage"].items() if count >= 100000)
        self.assertEqual(covered, set(self.subset["wasm"]["allowed"]))

    def test_axiom_judgement(self):
        out = ("'a' does not depend on any axioms\n'b' depends on axioms: [propext, Quot.sound]\n"
               "'c' depends on axioms: [propext, Classical.choice]\n"
               "'d' depends on axioms: [d._native.native_decide.ax_1_1]\n'e' depends on axioms: [sorryAx]\n")
        bad = self.g.audit_axioms(out, list("abcde") + ["missing"], self.subset)
        self.assertEqual([n for n, _ in bad], ["c", "d", "e", "missing"])
        self.assertIn("native", bad[1][1])


class ProveGate(unittest.TestCase):
    """`ilk prove` with the gate in front of Lean. Skips when Lean is absent."""

    def setUp(self):
        import prove
        self.prove = prove
        if not prove.find_tool("lake"):
            self.skipTest("Lean (lake) not installed here")

    def run_prove(self, name, subset=None):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            rc = self.prove.run(FIXTURES / name, None, subset)
        return rc, buf.getvalue()

    def amended(self, d, tactics=(), unforbid=()):
        import subset_gate
        sub = subset_gate.load_subset()
        # on top of the live allowlist: the ILK library is gated too (scope lib), and it uses the admitted tactics
        sub["tactics"]["allowed"] = sorted(set(sub["tactics"]["allowed"]) | set(tactics))
        sub["forbidden"]["tokens"] = [t for t in sub["forbidden"]["tokens"] if t not in unforbid]
        p = Path(d) / "subset.toml"
        p.write_text(_toml(sub))
        return p

    def test_forbidden_proofs_are_rejected_before_lean(self):
        # prove-tactic uses `intro` and `exact`, which are not admitted (ADMISSIONS.md: `refine` stands in for both)
        for name, word in (("prove-sorry", "sorry"), ("prove-native", "native_decide"), ("prove-tactic", "`intro`")):
            rc, out = self.run_prove(name + ".ilk")
            self.assertEqual(rc, 1, name)
            self.assertIn("outside the Lean subset", out)
            self.assertIn(word, out)
            self.assertRegex(out, r"prove-[a-z]+\.ilk/impl/aarch64/add\.ilk\.lean:\d+:\d+")

    def test_admitted_tactics_pass(self):
        with tempfile.TemporaryDirectory() as d:
            sub = self.amended(d, tactics=["intro", "exact"])
            rc, out = self.run_prove("prove-tactic.ilk", sub)
        self.assertEqual(rc, 0, out)
        self.assertIn("subset gate", out)

    def test_axiom_audit_rejects_classical_and_native(self):
        with tempfile.TemporaryDirectory() as d:
            sub = self.amended(d, tactics=["by_cases", "exact"])
            rc, out = self.run_prove("prove-classical.ilk", sub)
            self.assertEqual(rc, 1, out)
            self.assertIn("Classical.choice", out)
            sub = self.amended(d, tactics=["native_decide"], unforbid=["native_decide"])
            rc, out = self.run_prove("prove-native.ilk", sub)
            self.assertEqual(rc, 1, out)
            self.assertIn("native", out)


class ProveFiles(unittest.TestCase):
    """The parts of `ilk prove` that need no Lean."""

    def test_leaf_call_is_checked_and_part_of_caller_identity(self):
        import prove
        import labels
        with tempfile.TemporaryDirectory() as d:
            pkg = Path(d) / "link.ilk"
            tier = pkg / "impl/aarch64"
            tier.mkdir(parents=True)
            (pkg / "laws").mkdir()
            for col in ("caller", "leaf"):
                (pkg / f"laws/{col}.ilk.lean").write_text("def ok : Prop := True\n")
                (tier / f"{col}.ilk.lean").write_text("theorem ok_proof : ok := True.intro\n")
            binding = pkg / "laws/leaf.aarch64.ilk.lean"
            binding.write_text("def input := 1\n")
            (pkg / "laws/caller.aarch64.ilk.lean").write_text("-- @calls leaf\n")
            args = pkg, "caller", "aarch64", tier / "caller.ilk.lean"
            before = labels.proof_inputs(*args)
            self.assertIsNotNone(before)
            for src in (tier / "leaf.ilk.lean", binding, pkg / "laws/leaf.ilk.lean"):
                self.assertIn(src, prove.proof_sources(*args))
                src.write_text(src.read_text() + "-- changed\n")
                after = labels.proof_inputs(*args)
                self.assertNotEqual(before[0]["text"], after[0]["text"])
                before = after
            from unittest.mock import patch
            err = io.StringIO()
            with patch.object(labels, "listing_drift", side_effect=lambda p, c, t: "stale" if c == "leaf" else None), \
                    contextlib.redirect_stderr(err):
                self.assertEqual(prove.run(pkg, ["caller"]), 1)
            self.assertIn("leaf/aarch64: stale", err.getvalue())
            binding.write_text("-- @calls caller\n")
            with self.assertRaisesRegex(ValueError, "not a leaf"):
                prove.generate(*args)
            for names, reason in [("leaf leaf", "distinct"), ("../leaf", "invalid"), ("absent", "missing")]:
                with self.subTest(names=names), self.assertRaisesRegex(ValueError, reason):
                    (pkg / "laws/caller.aarch64.ilk.lean").write_text(f"-- @calls {names}\n")
                    prove.generate(*args)

    def test_proof_discovery_and_col_filter(self):
        import prove
        with tempfile.TemporaryDirectory() as d:
            for n in ("a.ilk.lean", "ab.ilk.lean", "_h.ilk.lean", "b.lean", "b.s"):
                f = Path(d) / "impl" / "t" / n
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text("")
            self.assertEqual([c for c, _, _ in prove.proof_files(d)], ["a", "ab"])
            self.assertEqual([c for c, _, _ in prove.proof_files(d, ["a"])], ["a"])

    def test_assembly_order_and_law_checks(self):
        import prove
        pkg = FIXTURES / "prove-good.ilk"
        text, segs, laws, status = prove.assemble(pkg, "add", "aarch64", pkg / "impl/aarch64/add.ilk.lean")
        self.assertEqual(laws, ["comm"])
        self.assertEqual(status[0], "draft")
        order = [text.index(x) for x in ("import IlkLean", "namespace prove_good.add", "end prove_good.add",
                                         "open prove_good.add", "theorem comm_proof",
                                         "example : prove_good.add.comm := comm_proof")]
        self.assertEqual(order, sorted(order))
        self.assertEqual(text.count("import "), 1)

    def test_tier_law_is_spliced_after_the_cell_words(self):
        import prove
        with tempfile.TemporaryDirectory() as d:
            pkg = Path(d) / "prove-good.ilk"
            shutil.copytree(FIXTURES / "prove-good.ilk", pkg)
            (pkg / "laws" / "add.aarch64.ilk.lean").write_text("def law_aarch64 : Prop := True\n")
            (pkg / "laws" / "add.c99.ilk.lean").write_text("def law_c99 : Prop := True\n")
            text, segs, laws, _ = prove.assemble(pkg, "add", "aarch64", pkg / "impl/aarch64/add.ilk.lean")
            self.assertEqual(laws, ["comm", "law_aarch64"])
            self.assertNotIn("law_c99", text)
            order = [text.index(x) for x in ("def comm", "def law_aarch64", "open prove_good.add", "theorem comm_proof",
                                             "example : prove_good.add.law_aarch64 := law_aarch64_proof")]
            self.assertEqual(order, sorted(order))
            self.assertIn(pkg / "laws" / "add.aarch64.ilk.lean", prove.proof_sources(pkg, "add", "aarch64", "p"))

    def test_tier_law_is_spliced_after_the_law_and_needs_a_proof(self):
        import prove
        with tempfile.TemporaryDirectory() as d:
            d = Path(d) / "p.ilk"
            for rel, text in (("laws/x.ilk.lean", "-- status: UNRATIFIED\ndef shape (n : Nat) : Prop := n = n\ndef a : Prop := True\n"),
                              ("laws/x.t.ilk.lean", "def law_t : Prop := shape 1\n"),
                              ("laws/x.u.ilk.lean", "def law_u : Prop := False\n"),
                              ("impl/t/x.ilk.lean", "theorem a_proof : a := trivial\ntheorem law_t_proof : law_t := rfl\n")):
                (d / rel).parent.mkdir(parents=True, exist_ok=True)
                (d / rel).write_text(text)
            proof = d / "impl/t/x.ilk.lean"
            text, segs, laws, _ = prove.assemble(d, "x", "t", proof)
            self.assertEqual(laws, ["a", "law_t"])                      # another tier's law is not this proof's
            self.assertNotIn("law_u", text)
            order = [text.index(x) for x in ("def a : Prop", "end p.x", "namespace p.x\ndef law_t", "open p.x",
                                             "theorem a_proof", "example : p.x.law_t := law_t_proof")]
            self.assertEqual(order, sorted(order))
            self.assertIn(d / "laws/x.t.ilk.lean", prove.proof_sources(d, "x", "t", proof))   # the gate reads it
            self.assertIn(d / "laws/x.t.ilk.lean", [src for _, src, _ in segs])               # errors map back to it

    def test_missing_law_is_an_error(self):
        import prove
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "impl" / "t" / "x.ilk.lean"
            f.parent.mkdir(parents=True)
            f.write_text("")
            with self.assertRaises(ValueError):
                prove.assemble(d, "x", "t", f)

    def test_align_ignores_laws_and_proofs(self):
        t = Pkg()
        t.write("c99/leaf.ilk.lean", "-- a proof\n")
        t.write("c99/_lemmas.ilk.lean", "-- lemmas\n")
        t.write("aarch64/leaf.ilk.lean", "-- a proof in a tier with no cell\n")
        (t.path / "laws").mkdir()
        (t.path / "laws" / "leaf.ilk.lean").write_text("-- status: UNRATIFIED\n")
        base = Pkg()
        t.prog()
        base.prog()
        self.assertEqual(t.errors, base.errors)


if __name__ == "__main__":
    unittest.main()
