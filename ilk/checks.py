"""checks: the version of a piece of the tool, derived from the code it can reach. Stdlib only.

The convention it serves (what a check is, what a record names, what an edit voids) is in ilk.py's docstring, "Checks".
This module only answers: which code can `roots` run, and what is its hash?

How the code is found. The tool's source is read, not run. From each root, a name of ilk.py (or `file.py:name`, or `file.py:*`
for everything in it), it follows:
  * every global name a definition mentions, to the module-level definitions (functions, classes, constants, imports) of it;
  * every attribute it mentions (`x.attr`), to any class with a method of that name and, across modules, any definition of
    that name in a module reached so far: what `x` is isn't known, so all of them count;
  * every `import M` with an ilk/M.py or ilk/mc/M.py beside it, to that module (its loose module-level statements count whole);
  * every string that is the name of a file of the tool (abicall.c, a64.toml; not .py), to that file's bytes, and of a
    folder in third_party/, to every file in it.
So it errs towards too much. What it can't see is a function reached only by a computed name: there is one such
place, ilk.judge's call of check_<name>, and that is what the roots are for. test_check.py traces real checks and fails
when one enters a function its version doesn't cover.

What is hashed: the text of each definition without its comments, docstrings and blank lines, plus the files. The hash
doesn't depend on the host, so any host can tell whether another platform's record is up to date."""
from __future__ import annotations

import ast
import hashlib
import io
import symtable
import tokenize
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAIN = "ilk.py"


# Code whose result is in the cell hash, so a record already depends on what it returns: the walk stops here. An edit that
# changes the result for a cell changes that cell's hash; one that doesn't, changed nothing the check saw.
INPUTS = {
    "ilk.py:parse": "the package as read: the signature, contract text and files are in the cell hash",
    "ilk.py:cell_hash": "the cell hash itself",
    "mc/mclist.py": "the listing reader: the words it reads are in the cell hash, and the listing gate compares the build with them",
}


def _docstrings(tree) -> set:
    """The (first, last) lines of every docstring: a string statement opening a module, class or function."""
    out = set()
    for n in ast.walk(tree):
        if isinstance(n, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and n.body:
            d = n.body[0]
            if isinstance(d, ast.Expr) and isinstance(d.value, ast.Constant) and isinstance(d.value.value, str):
                out.add(d)
    return out


def _scopes(table, into: dict):
    """{top-level def name: (globals, locals) over it and everything nested in it}"""
    for child in table.get_children():
        g, loc = into.setdefault(child.get_name(), (set(), set()))
        todo = [child]
        while todo:
            t = todo.pop()
            todo += t.get_children()
            for s in t.get_symbols():
                (g if s.is_global() else loc).add(s.get_name())
    return into


class Module:
    """One source file of the tool: its module-level definitions, their bare text and what each mentions."""

    def __init__(self, path: Path, tool: Path):
        self.path, self.name = path, path.relative_to(tool).as_posix()
        src = path.read_text(encoding="utf-8")
        self.lines = src.splitlines(keepends=True)
        tree = ast.parse(src)
        self.cut = {}                              # line -> column where its comment starts
        for t in tokenize.generate_tokens(io.StringIO(src).readline):
            if t.type == tokenize.COMMENT:
                self.cut[t.start[0]] = t.start[1]
        docs = _docstrings(tree)
        self.skip = {i for d in docs for i in range(d.lineno, d.end_lineno + 1)}
        self.docs = {id(d.value) for d in docs}
        scopes = _scopes(symtable.symtable(src, str(path), "exec"), {})
        self.defs, self.methods, self.loose = {}, {}, []
        for n in tree.body:
            if n in docs or (isinstance(n, ast.If) and ast.unparse(n.test).startswith("__name__ ==")):
                continue
            if isinstance(n, (ast.FunctionDef, ast.ClassDef)):
                names = [n.name]
                if isinstance(n, ast.ClassDef):
                    for m in n.body:
                        if isinstance(m, ast.FunctionDef):
                            self.methods.setdefault(m.name, set()).add(n.name)
            elif isinstance(n, (ast.Import, ast.ImportFrom)):
                names = [a.asname or a.name.split(".")[0] for a in n.names]
            elif isinstance(n, (ast.Assign, ast.AnnAssign)):
                names = [x.id for x in ast.walk(n) if isinstance(x, ast.Name) and isinstance(x.ctx, ast.Store)]
            else:
                names = []
            entry = (self.text(n), *self.mentions(n, scopes))
            for name in names:
                self.defs.setdefault(name, []).append(entry)
            if not names:
                self.loose.append(entry)

    def text(self, n) -> str:
        first = min([n.lineno] + [d.lineno for d in getattr(n, "decorator_list", [])])
        out = []
        for i in range(first, n.end_lineno + 1):
            if i not in self.skip:
                s = self.lines[i - 1].rstrip("\n")
                s = (s[:self.cut[i]] if i in self.cut else s).rstrip()
                out += [s] if s.strip() else []
        return "\n".join(out)

    def mentions(self, n, scopes) -> tuple:
        """(names, attributes, strings, imported modules) of one module-level statement."""
        names, attrs, strings, mods = set(), set(), set(), set()
        for x in ast.walk(n):
            if isinstance(x, ast.Name):
                names.add(x.id)
            elif isinstance(x, ast.Attribute):
                attrs.add(x.attr)
            elif isinstance(x, ast.Constant) and isinstance(x.value, str) and id(x) not in self.docs:
                strings.add(x.value)
            elif isinstance(x, ast.Import):
                mods |= {a.name.split(".")[0] for a in x.names}
            elif isinstance(x, ast.ImportFrom):
                mods.add((x.module or "").split(".")[0])
                attrs |= {a.name for a in x.names}
        if isinstance(n, (ast.FunctionDef, ast.ClassDef)):     # a name only ever local here is no global
            g, loc = scopes.get(n.name, (set(), set()))
            outer = [*getattr(n, "decorator_list", []), *(n.args.defaults + n.args.kw_defaults if isinstance(n, ast.FunctionDef) else n.bases)]
            names -= (loc - g) - {x.id for d in outer if d is not None for x in ast.walk(d) if isinstance(x, ast.Name)}
        return names, attrs, strings, mods


class Tool:
    """The tool's source folder, parsed on demand. `cover(roots)` is what the roots reach; `version(roots)` its hash."""

    def __init__(self, folder=HERE):
        self.folder = Path(folder).resolve()
        self.modules = {}
        self.files = {}                            # bare name -> path: the files a string can name
        for f in sorted(self.folder.rglob("*")):
            parts = f.relative_to(self.folder).parts
            if f.is_file() and f.suffix not in (".py", ".pyc") and parts[0] not in ("lean", "fixtures", "third_party"):
                self.files.setdefault(f.name, []).append(f)
        third = self.folder / "third_party"
        self.folders = {d.name: sorted(f for f in d.rglob("*") if f.is_file()) for d in third.iterdir() if d.is_dir()} if third.is_dir() else {}

    def module(self, rel: str) -> Module:
        if rel not in self.modules:
            self.modules[rel] = Module(self.folder / rel, self.folder)
        return self.modules[rel]

    def sibling(self, name: str) -> "str | None":
        return next((p for p in (f"{name}.py", f"mc/{name}.py") if (self.folder / p).is_file()), None)

    def cover(self, roots) -> dict:
        """{"<module>:<name>" | "<file>": text or bytes} for everything the roots can reach."""
        out, reached, attrs, todo = {}, [], set(), []

        def define(rel, name, must=False):
            m = self.module(rel)
            if rel in INPUTS or f"{rel}:{name}" in INPUTS:
                return
            if name in m.defs:
                if f"{rel}:{name}" not in out:
                    out[f"{rel}:{name}"] = "\n".join(e[0] for e in m.defs[name])
                    todo.extend((rel, e) for e in m.defs[name])
            elif must:
                raise KeyError(f"{rel} defines no {name}")

        def reach(rel):
            if rel not in reached and rel not in INPUTS:
                reached.append(rel)
                m = self.module(rel)
                if m.loose:
                    out[f"{rel}:(loose)"] = "\n".join(e[0] for e in m.loose)
                    todo.extend((rel, e) for e in m.loose)
                for a in attrs:                        # the attributes seen before this module was
                    attribute(rel, a)

        def attribute(rel, a):
            for cls in self.module(rel).methods.get(a, ()):
                define(rel, cls)
            if len(reached) > 1:
                define(rel, a)

        for r in roots:
            rel, _, name = r.rpartition(":")
            rel = rel or MAIN
            reach(rel)
            for n in (list(self.module(rel).defs) if name == "*" else [name]):
                define(rel, n, must=True)
        while todo:
            rel, (_text, names, ats, strings, mods) = todo.pop()
            for n in names:
                define(rel, n)
            for m in mods:
                if self.sibling(m):
                    if len(reached) == 1 and self.sibling(m) not in reached:
                        first = reached[0]             # a second module: now attributes may name definitions too
                        reach(self.sibling(m))
                        for a in attrs:
                            attribute(first, a)
                    reach(self.sibling(m))
            for a in ats - attrs:
                attrs.add(a)
                for r in list(reached):
                    attribute(r, a)
            for s in strings:
                for f in self.files.get(s, []) + self.folders.get(s, []):
                    out[f.relative_to(self.folder).as_posix()] = f.read_bytes()
        return out

    def version(self, roots) -> str:
        h = hashlib.sha256(b"ilk check version 1\0")
        for k, v in sorted(self.cover(roots).items()):
            h.update(k.encode() + b"\0" + (v if isinstance(v, bytes) else v.encode()) + b"\0")
        return h.hexdigest()[:12]
