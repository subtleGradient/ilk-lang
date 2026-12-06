"""Regression tests for ilk.py's evidence identity and `merge`. Stdlib only (no NumPy, no native build):

    python3 ilk/test_ilk.py            # from the repository root
    python3 -m unittest discover -s ilk -p 'test_*.py'

Each test builds a small package in a temporary folder; nothing outside it is read or written but ilk.py itself."""
from __future__ import annotations

import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ilk  # noqa: E402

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

    def assertUnitChanged(self, why):
        unit, _ = self.identities()
        self.assertNotEqual(unit, self.unit0, why)

    def test_fixture_has_an_end_to_end_driver(self):
        prog = self.pkg.prog()
        self.assertTrue(ilk.end_to_end(prog.col("drive")))
        self.assertFalse(ilk.end_to_end(prog.col("leaf")))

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


def rec(checked, h="h"):
    return {"status": "pass", "hash": h, "checked": checked}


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
        for k in [k for k in ilk._ONCE if isinstance(k, tuple) and k[0] in ("hooks", "checker")]:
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


class Merge(unittest.TestCase):
    """Here is the M1 (linux-aarch64). The M4 (darwin-arm64) was merged earlier; tosh's (linux-x86_64) ledger began
    as a copy of an older M1 ledger, so it still holds old darwin-arm64 and linux-aarch64 records."""

    def setUp(self):
        self.pkg = Pkg()
        self.addCleanup(self.pkg.tmp.cleanup)
        self.prog = self.pkg.prog()
        p = mock.patch.object(ilk, "os_arch", return_value="linux-aarch64")
        p.start()
        self.addCleanup(p.stop)
        self.ours = {"cells": {"drive/c99@linux-aarch64": rec("2026-12-06 09:00", "m1"),
                               "drive/c99@darwin-arm64": rec("2026-12-06 10:00", "m4-fresh"),
                               "drive/metal@darwin-arm64": rec("2026-12-06 10:00", "m4-fresh")},
                     "history": [], "bud": {"leaf w @darwin-arm64": {"us": {"c99": 1.0}, "at": "2026-12-06 10:00"}}}
        ilk.save_ledger(self.prog, self.ours)

    def merge(self, other):
        f = self.pkg.root / "other.json"
        f.write_text(json.dumps(other))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(ilk.cmd_merge(self.prog, str(f)), 0)
        return ilk.load_ledger(self.prog), out.getvalue()

    def test_stale_copy_leaves_fresher_records(self):
        tosh = {"cells": {"drive/c99@linux-aarch64": rec("2026-12-05 08:00", "m1-old"),
                          "drive/c99@darwin-arm64": rec("2026-12-05 08:00", "m1-era-copy"),
                          "drive/c99@linux-x86_64": rec("2026-12-06 11:00", "tosh"),
                          "drive/x86_64_v3@linux-x86_64": rec("2026-12-06 11:00", "tosh")},
                "history": [{"at": "2026-12-06 11:00:00", "cmd": "check"}],
                "bud": {"leaf w @darwin-arm64": {"us": {"c99": 9.0}, "at": "2026-12-05 08:00"},
                        "leaf w @linux-x86_64": {"us": {"c99": 2.0}, "at": "2026-12-06 11:00"}}}
        led, out = self.merge(tosh)
        cells = led["cells"]
        self.assertEqual(cells["t:drive/c99@darwin-arm64"]["hash"], "m4-fresh")
        self.assertEqual(cells["t:drive/metal@darwin-arm64"]["hash"], "m4-fresh")
        self.assertEqual(cells["t:drive/c99@linux-aarch64"]["hash"], "m1")
        self.assertEqual(cells["t:drive/c99@linux-x86_64"]["hash"], "tosh")
        self.assertEqual(led["bud"]["t:leaf w @darwin-arm64"]["us"]["c99"], 1.0)
        self.assertEqual(led["bud"]["t:leaf w @linux-x86_64"]["us"]["c99"], 2.0)
        self.assertIn("merged 2 records for linux-x86_64", out)
        self.assertIn("skipped darwin-arm64", out)
        self.assertEqual(len(led["history"]), 1)

    def test_fresh_records_replace_wholesale(self):
        m4 = {"cells": {"drive/c99@darwin-arm64": rec("2026-12-06 12:00", "m4-newer")}, "history": []}
        led, out = self.merge(m4)
        self.assertEqual(led["cells"]["t:drive/c99@darwin-arm64"]["hash"], "m4-newer")
        self.assertNotIn("t:drive/metal@darwin-arm64", led["cells"], "their platform's records are replaced wholesale")
        self.assertIn("merged 1 records for darwin-arm64", out)

    def test_remerge_is_a_noop(self):
        m4 = {"cells": {k: v for k, v in self.ours["cells"].items() if k.endswith("@darwin-arm64")}, "history": []}
        led, out = self.merge(m4)
        self.assertEqual(led["cells"], {"t:" + k: v for k, v in self.ours["cells"].items()})
        self.assertIn("skipped darwin-arm64", out)

    def test_never_takes_this_hosts_records(self):
        other = {"cells": {"drive/c99@linux-aarch64": rec("2027-01-01 00:00", "imposter")}, "history": []}
        led, _ = self.merge(other)
        self.assertEqual(led["cells"]["t:drive/c99@linux-aarch64"]["hash"], "m1")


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


if __name__ == "__main__":
    unittest.main()
