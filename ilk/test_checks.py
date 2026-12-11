"""Tests for the checks' versions (checks.py; the rule is in ilk.py's docstring, "Checks"): which edit of the tool voids what.

    python3 ilk/test_checks.py        # also run by ilk/test_ilk.py; the Commands and Trace cases need NumPy and gcc: run them on tosh or cake

Versions are read from a copy of the tool that a test edits, so nothing is mocked. Commands runs the copy's own `check`
and `status` on a small package, as a person would; Trace runs the real checks and compares what they entered with
what their versions cover."""
from __future__ import annotations

import ast
import contextlib
import io
import json
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
import unittest.mock
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import checks  # noqa: E402
import ilk  # noqa: E402

try:
    import numpy as np
except ImportError:  # pragma: no cover
    np = None
NATIVE = np is not None and shutil.which("gcc")

DUMMY = '''def check_dummy(b, c, tier):
    """A check nobody has run yet."""
    return 1, 0.0, [], ["dummy"]


def cmd_check('''
ALL = {"rand", "empty", "exh", "golden", "pairs", "bounded"}
E2E = {"golden", "pairs"}

# (what, file, old text, new text, the checks it voids, whether it voids the sweep memos)
EDITS = [
    # one check, or its own helpers
    ("check_rand", "ilk.py", "seed=1000 + i, **b.how", "seed=1001 + i, **b.how", {"rand"}, False),
    ("check_exh", "ilk.py", 'm = (b.sweeps.setdefault(', 'm = (b.sweeps.setdefault(*(), ', {"exh"}, False),
    ("run_empty's seeds", "ilk.py", "seed=3000 + j", "seed=3001 + j", {"empty", "bounded"}, False),
    ("empty_lines", "ilk.py", "if not vals or min(vals) < 1:", "if not vals or min(vals) < 2:", {"empty", "bounded"}, False),
    ("cap_floors' pattern", "ilk.py", 'FLOOR_LE = re.compile(r"\\b(\\d+)', 'FLOOR_LE = re.compile(r"(\\d+)', {"empty", "bounded"}, False),
    ("golden_check", "ilk.py", 'fn = hook(prog, "golden")', 'fn = hook(prog, "golden2")', E2E, False),
    ("the pairs check", "ilk.py", "return check_golden(b, c, tier, lines)", "return check_golden(b, c, tier, lines[:1])", {"pairs"}, False),
    # the sweep and its judge
    ("exh_judge", "ilk.py", "ok = (err <= t) |", "ok = (err < t) |", {"exh"}, True),
    ("EXH_CHUNK", "ilk.py", "EXH_CHUNK = 1 << 20", "EXH_CHUNK = 1 << 19", {"exh"}, True),
    ("exh_memo_key", "ilk.py", '"exh memo 2"', '"exh memo 3"', {"exh"}, False),       # the key itself changes
    # shared code: case generation, comparison, law evaluation, the native call
    ("DIST", "ilk.py", "rng.uniform(lo, hi, shp)", "rng.uniform(lo, hi + 1, shp)", {"rand", "empty", "bounded"}, False),
    ("run_cell's tolerance", "ilk.py", "ok = (err <= tol) |", "ok = (err < tol) |", {"rand", "empty", "bounded"}, False),
    ("the law's helpers", "ilk.py", "eps=1e-5", "eps=1e-6", {"rand", "empty", "exh", "bounded"}, True),
    ("Arr's canaries", "ilk.py", "GUARD = 64", "GUARD = 32", {"rand", "empty", "exh", "bounded"}, True),
    ("cell_call", "ilk.py", 'kind in ("base", "cpu")', 'kind in ("cpu",)', {"rand", "empty", "bounded"}, False),
    ("abicall.c", "abicall.c", "#define ABI_ARGS 32", "#define ABI_ARGS 16", {"rand", "empty", "bounded"}, False),
    ("a64_call.h", "bounded/a64_call.h", "#define NEAR 256", "#define NEAR 128", {"rand", "empty", "bounded"}, False),
    ("parse_ev", "ilk.py", 'dom.split(";")', 'dom.split(",")', ALL, False),
    # what every check goes through: the build, the listing gate, the verdict
    ("write_build", "ilk.py", '*links, *name, "-lm"]', '*links, *name, "-lm", "-g"]', ALL - {"bounded"}, False),
    ("the flags", "ilk.py", 'CFLAGS = ["-O2"', 'CFLAGS = ["-O3"', ALL, False),
    ("a generated header", "ilk.py", "def gen_glsl_h(prog, c: Column) -> str:", "def gen_glsl_h(prog, c: Column, x=1) -> str:", ALL - {"bounded"}, False),
    ("the gate", "mcgate.py", "PAD = (0, NOP)", "PAD = (0,)", ALL - {"bounded"}, False),
    ("judge", "ilk.py", "    if not cases:\n        fails.append", "    if cases < 2:\n        fails.append", ALL - {"bounded"}, False),
    ("the bounded harness", "bounded/bounded.py", '"-O2", "-Wall"', '"-O1", "-Wall"', {"bounded"}, False),
    # nothing a verdict depends on
    ("a new check", "ilk.py", "def cmd_check(", DUMMY, set(), False),
    ("a comment in run_cell", "ilk.py", "# small domain: run all of it (counsel F22, F23)", "# reworded", set(), False),
    ("a docstring", "ilk.py", '"""One evidence line: returns', '"""Reworded: returns', set(), False),
    ("cmd_profile", "ilk.py", "reps = 10", "reps = 20", set(), False),
    ("what cmd_check prints", "ilk.py", "'FAIL' if fails else top:10s", "'FAIL' if fails else top:12s", set(), False),
    ("the listing reader (its words are in the cell hash)", "mc/mclist.py", 'CDN_TAG = "mc-v1"', 'CDN_TAG = "mc-v2"', set(), False),
    ("labels.py", "labels.py", 'note = "never checked"', 'note = "not checked"', set(), False),
]


def copy_tool(to: Path) -> Path:
    shutil.copytree(HERE, to, ignore=shutil.ignore_patterns("lean", "fixtures", "__pycache__", "test_*"))
    return to


def versions(tool: Path) -> dict:
    t = checks.Tool(tool)
    names = set(re.findall(r"^def check_(\w+)", (tool / "ilk.py").read_text(), re.M)) | {"bounded"}
    return {n: t.version(ilk.version_roots(n)) for n in names}


def memo(tool: Path) -> str:
    return checks.Tool(tool).version(["run_exh", "law_namespace"])


class Versions(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tool = copy_tool(Path(tmp.name) / "ilk")

    def test_what_each_edit_voids(self):
        v0, m0 = versions(self.tool), memo(self.tool)
        self.assertEqual(set(v0), ALL)
        for what, name, old, new, want, sweeps in EDITS:
            with self.subTest(edit=what):
                f = self.tool / name
                src = f.read_text()
                self.assertIn(old, src, "the edit's anchor")
                f.write_text(src.replace(old, new, 1))
                v, m = versions(self.tool), memo(self.tool)
                f.write_text(src)
                self.assertEqual({n for n in v0 if v[n] != v0[n]}, want)
                self.assertEqual(m != m0, sweeps, "the sweep memos")
        self.assertEqual(versions(self.tool), v0)

    def test_versions_do_not_depend_on_where_the_tool_is(self):
        self.assertEqual(versions(self.tool)["rand"], ilk.code_version(*ilk.version_roots("rand")))

    def test_only_comments_docstrings_and_blank_lines_are_left_out(self):
        """The hashed text of every definition parses to the code that runs: nothing else is dropped."""
        def bare(tree):
            docs = {id(d) for d in checks._docstrings(tree)}
            for n in ast.walk(tree):
                if hasattr(n, "body") and isinstance(n.body, list):
                    n.body = [x for x in n.body if id(x) not in docs] or [ast.Pass()]
            return ast.dump(tree)
        for name in ("ilk.py", "mcgate.py", "bounded/bounded.py", "checks.py"):
            m = checks.Module(HERE / name, HERE)
            for n in ast.parse((HERE / name).read_text()).body:
                if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                    text = m.defs[n.name][0][0]
                    if not all(isinstance(x, ast.Expr) and isinstance(x.value, ast.Constant) for x in n.body):
                        with contextlib.suppress(IndentationError):      # a nested body that was only a docstring
                            self.assertEqual(bare(ast.parse(text)), bare(ast.Module([n], [])), f"{name}:{n.name}")

    def test_covered_code_reaches_nothing_by_a_computed_name(self):
        """The walk can't follow these; judge's and checks_of's look-up of check_<name> is what version_roots is for."""
        for n in ALL:
            for k, text in checks.Tool().cover(ilk.version_roots(n)).items():
                if isinstance(text, str) and k not in ("ilk.py:judge", "ilk.py:checks_of"):
                    self.assertNotRegex(text, r"\bglobals\(\)|\bvars\(\)|sys\.modules\[__name__\]|\bexec\(", k)


SPEC = r"""@generator   test

== s
-- col f : out y[n] · in x[n] · int n
\in     double it
\law    y[:n] = 2 * x[:n]
\ev     exh f32 [1, 1.001]: every float32 in the range · tol abs 0, rel 1e-7
        rand 4: n ∈ {1, 5}; x ~ N(0, 1) · tol abs 0, rel 1e-7
\cap    leaf

-- col g : out y[n] · in x[n] · int n
\in     negate it
\law    y[:n] = -x[:n]
\ev     rand 4: n ∈ {1, 5}; x ~ N(0, 1) · tol abs 0, rel 0
\cap    leaf

-- col d : ptr m · out y[n] · in x[n] · int n
\in     a driver
\law    y[:n] = x[:n]
\ev     golden 2: two items · tol abs 0, rel 0
        pairs 2: the same, back to back · tol abs 0, rel 0
\cap    leaf · pre: n ≥ 1
"""
CELLS = {"f": "2.0f * x[i]", "g": "-x[i]", "d": "x[i]"}


def small_package(root: Path) -> Path:
    pkg = root / "t.ilk"
    (pkg / "impl" / "c99").mkdir(parents=True)
    (pkg / "spec.ilk").write_text(SPEC)
    (pkg / "hooks.py").write_text("def golden(lib, symbol, handle, ev, weights):\n    return {'cases': 2, 'worst': 0.0, 'fails': []}\n")
    for n, e in CELLS.items():                              # d takes the model handle: a driver
        (pkg / "impl" / "c99" / f"{n}.c").write_text(
            f"void ilk_{n}__c99({'void *m, ' if n == 'd' else ''}float *y, const float *x, long n) {{ for (long i = 0; i < n; i++) y[i] = {e}; }}\n")
    return pkg


@unittest.skipUnless(NATIVE, "needs numpy and gcc")
class Commands(unittest.TestCase):
    """The task's three promises, by the commands a person runs."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.tool, self.pkg = copy_tool(self.root / "tool"), small_package(self.root / "p")
        self.ilk("check")
        self.before = self.labels()

    def ilk(self, cmd, *args):
        r = subprocess.run([sys.executable, "-B", str(self.tool / "ilk.py"), cmd, str(self.pkg), *args], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        return r.stdout

    def labels(self) -> dict:
        """{column: (label, [missing items])} as `ilk status` prints them"""
        out = {}
        for m in re.finditer(r"^  t:(\w+)/c99@\S+\s+(\S+)(?: · missing: (.*))?$", self.ilk("status"), re.M):
            out[m.group(1)] = (m.group(2), (m.group(3) or "").split(", "))
        self.assertEqual(set(out), set(CELLS))
        return out

    def edit(self, old, new, name="ilk.py"):
        f = self.tool / name
        self.assertIn(old, f.read_text())
        f.write_text(f.read_text().replace(old, new, 1))

    def checked(self) -> dict:
        led = json.loads((self.pkg.parent / "ledger.json").read_text())
        return {k.split(":")[1].split("/")[0]: v for k, v in led["cells"].items()}

    def test_a_record_names_the_checks_it_passed(self):
        got = {c: set(r["checks"]) for c, r in self.checked().items()}
        self.assertEqual(got, {"f": {"exh", "rand", "empty"}, "g": {"rand", "empty"}, "d": {"golden", "pairs", "empty"}})
        self.assertEqual({c: l for c, (l, _) in self.before.items()}, {"f": "swept", "g": "sampled", "d": "golden"})

    def test_adding_a_check_keeps_every_label(self):
        self.edit("def cmd_check(", DUMMY)
        self.assertEqual(self.labels(), {c: (l, m + ["check dummy (not run)"]) for c, (l, m) in self.before.items()})
        self.ilk("check", "--col", "g")                          # once run, it's missing only where it wasn't
        now = self.labels()
        self.assertEqual(now["g"], self.before["g"])
        self.assertIn("check dummy (not run)", now["f"][1])
        self.assertIn("dummy", self.checked()["g"]["evidence"])

    def test_changing_a_check_voids_only_what_used_it(self):
        self.edit("seed=1000 + i, **b.how", "seed=1001 + i, **b.how")       # check_rand
        now, why = self.labels(), "check rand (changed since its run)"
        self.assertEqual(now["d"], self.before["d"])
        self.assertEqual(now["f"], ("swept", ["sampled", *self.before["f"][1], why]))
        self.assertEqual(now["g"], ("built", ["sampled", *self.before["g"][1], why]))

    def test_changing_shared_code_voids_every_check_that_uses_it(self):
        self.edit("ok = (err <= tol) |", "ok = (err < tol) |")              # run_cell: rand and empty
        now = self.labels()
        self.assertEqual((now["f"][0], now["g"][0], now["d"][0]), ("swept", "built", "golden"))
        self.assertIn("check empty (changed since its run)", now["d"][1])
        self.edit("libs = write_build(prog, eff, scratch(prog))\n", "libs = write_build(prog, dict(eff), scratch(prog))\n")     # bench: all
        self.assertEqual({l for l, _ in self.labels().values()}, {"built"})

    def test_a_build_binds_nothing_a_new_check_has_not_seen(self):
        def binds():
            code = (f"import sys; sys.path.insert(0, {str(self.tool)!r}); import ilk; p = ilk.parse({str(self.pkg)!r}); "
                    "print(sorted(ilk.binding(p, ilk.load_ledger(p))))")
            return subprocess.run([sys.executable, "-B", "-c", code], capture_output=True, text=True, check=True).stdout.strip()
        self.assertEqual(binds(), "['d', 'f', 'g']")
        self.edit("def cmd_check(", DUMMY)
        self.assertEqual(binds(), "[]")

    def test_the_sweep_memo_survives_an_unrelated_edit(self):
        def judged():
            return int(re.search(r"(\d+) outputs judged", self.ilk("check", "--col", "f")).group(1))
        self.assertEqual(judged(), 0)
        self.edit("def cmd_check(", DUMMY)
        self.edit("seed=1000 + i, **b.how", "seed=1001 + i, **b.how")
        self.edit("#define ABI_ARGS 32", "#define ABI_ARGS 31", "abicall.c")
        self.assertEqual(judged(), 0, "a new check, another check and the native call: not the sweep")
        self.edit("eps=1e-5", "eps=1e-6")
        self.assertGreater(judged(), 0, "the law's helpers are the reference")


@unittest.skipUnless(NATIVE, "needs numpy and gcc")
class Trace(unittest.TestCase):
    """The walk of checks.py against what really runs: every tool function entered while a check works, and every tool
    file opened, must be under that check's version."""
    opened = None

    @classmethod
    def setUpClass(cls):
        def hook(event, args):
            if cls.opened is not None and event == "open" and isinstance(args[0], (str, Path)):
                cls.opened.add(str(args[0]))
        sys.addaudithook(hook)

    def run_traced(self, fn):
        entered = set()

        def prof(frame, event, _arg):
            if event == "call":
                entered.add((frame.f_code.co_filename, frame.f_code.co_firstlineno))
        type(self).opened = opened = set()
        threading.setprofile(prof)
        sys.setprofile(prof)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                got = fn()
        finally:
            sys.setprofile(None)
            threading.setprofile(None)
            type(self).opened = None
        return got, self.names(entered), {p for p in opened}

    def names(self, entered) -> set:
        """{"ilk.py:run_cell"} for code objects of the tool: the module-level definition each lies in"""
        out = set()
        for file, line in entered:
            p = Path(file)
            if p.is_relative_to(HERE) and not p.name.startswith("test_"):
                rel = p.relative_to(HERE).as_posix()
                for n in ast.parse(p.read_text()).body:
                    if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                        first = min([n.lineno] + [d.lineno for d in n.decorator_list])
                        if first <= line <= n.end_lineno:
                            out.add(f"{rel}:{n.name}")
        return out

    def test_a_check_enters_only_what_its_version_covers(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        pkg = small_package(Path(tmp.name))
        prog = ilk.parse(pkg)
        self.traced(prog, [(c, n, t) for c in prog.columns for n in ilk.checks_of(c) for t in ("c99",)])

    def test_the_same_on_the_real_common_package(self):
        prog = ilk.parse(HERE.parent / "proto" / "common.ilk")
        cols = [c for c in prog.columns if c.name in ("gemm", "softmax", "colscale", "rope_heads")]
        self.traced(prog, [(c, n, t) for c in cols for n in ilk.checks_of(c) for t in ilk.checked_tiers(prog) if c.impl(t)])

    def traced(self, prog, todo):
        with tempfile.TemporaryDirectory() as tmp, unittest.mock.patch.object(ilk, "scratch", lambda p: Path(tmp) / "b"):
            for k in [k for k in ilk._ONCE if isinstance(k, tuple) and k[0] in ("abicall", "cpu-probe", "probe", "hooks")]:
                del ilk._ONCE[k]
            eff = ilk.effective(prog, {})                   # the binding: an input, in the unit hash by value
            b, common, opened0 = self.run_traced(lambda: ilk.bench(prog, eff, None, Path(tmp) / "memo"))
            self.assertIn("ilk.py:write_build", common)
            for c, n, t in todo:
                real = ilk.checks_of
                with unittest.mock.patch.object(ilk, "checks_of", lambda c, n=n: {n: real(c)[n]}):   # judge with this check alone
                    v, entered, opened = self.run_traced(lambda: ilk.judge(b, c, t))
                cover = ilk._ONCE["tool"].cover(ilk.version_roots(n)) if "tool" in ilk._ONCE else checks.Tool().cover(ilk.version_roots(n))
                with self.subTest(column=c.name, check=n, tier=t):
                    inputs = {k for k in common | entered if k in checks.INPUTS or k.split(":")[0] in checks.INPUTS}
                    self.assertEqual(sorted((common | entered) - set(cover) - inputs), [])
                    self.assertIn(f"ilk.py:check_{n}", entered)
                    files = {Path(p).relative_to(HERE).as_posix() for p in opened0 | opened if Path(p).is_relative_to(HERE)}
                    data = {f for f in files if not f.endswith((".py", ".pyc")) and not f.startswith("mc/")}
                    self.assertEqual(sorted(data - set(cover)), [])


IN_GIT = shutil.which("git") and subprocess.run(["git", "-C", str(HERE), "cat-file", "-e", "1cb3c84^{commit}"], capture_output=True).returncode == 0


@unittest.skipUnless(IN_GIT, "needs the repository's history (the old tool)")
class Migration(unittest.TestCase):
    def test_only_a_record_the_old_tool_still_accepts_is_moved(self):
        led = json.loads(subprocess.run(["git", "-C", str(HERE), "show", "1cb3c84:proto/ledger.json"], capture_output=True, check=True).stdout)
        good, wrong, gold = "hlike:h1s/c99@darwin-arm64", "hlike:h1s/c99@linux-x86_64", "common:gemm/c99@linux-aarch64"
        led["cells"] = {k: led["cells"][k] for k in (good, wrong, gold)}
        led["cells"][wrong]["hash"] = "0" * 16
        failed = {**led["cells"][good], "status": "fail"}
        led["cells"]["hlike:h1s_gas/c99@darwin-arm64"] = failed
        with tempfile.TemporaryDirectory() as tmp:
            f = Path(tmp) / "ledger.json"
            f.write_text(json.dumps(led))
            subprocess.run([sys.executable, "-B", str(HERE / "migrate_checks.py"), str(f)], capture_output=True, check=True)
            new = json.loads(f.read_text())["cells"]
        self.assertEqual({k for k in new if new[k] != led["cells"][k]}, {good})
        self.assertEqual(set(new[good]["checks"]), {"rand", "empty"})
        self.assertEqual({f: v for f, v in new[good].items() if f not in ("hash", "checks")},
                         {f: v for f, v in led["cells"][good].items() if f != "hash"})


if __name__ == "__main__":
    unittest.main()
