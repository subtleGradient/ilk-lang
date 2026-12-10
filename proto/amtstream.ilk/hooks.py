"""amtstream.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

The package's own files live in proto/amtstream/: the Python reference amtstream.py (writer, reader, CLI, and the
codec laws the c99 cells are checked against: the laws call it `ref`), the browser reader amtstream.js, the
container evidence (test_amtstream.py, test_js.mjs, browser_check.sh), the sample stream and README.md.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "amtstream"
REF = ROOT / "amtstream.py"


def _ref():
    name = "amtstream_ref"
    if name not in sys.modules:
        s = importlib.util.spec_from_file_location(name, REF)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    return sys.modules[name]


def law_helpers(np) -> dict:
    return {"ref": _ref()}


def law_sources():
    return [REF]
