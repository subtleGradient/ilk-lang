"""clebsch.ilk's hooks for ilk: the only Python of this package that ilk loads (ilk/ilk.py, "Hooks").

The package's files live in proto/clebsch/: the executable spec ref/spec.py (the laws call it `spec`), the binding
and the loop. ilk imports this module by path; it puts nothing on sys.path but ref/'s own folder, for spec's use.
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "clebsch"
SPEC = ROOT / "ref" / "spec.py"


def _spec():
    name = "clebsch_spec"
    if name not in sys.modules:
        s = importlib.util.spec_from_file_location(name, SPEC)
        m = importlib.util.module_from_spec(s)
        sys.modules[name] = m
        s.loader.exec_module(m)
    return sys.modules[name]


def law_helpers(np) -> dict:
    return {"spec": _spec()}


def law_sources():
    return [SPEC]
