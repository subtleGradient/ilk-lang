"""amtflow.ilk's hooks for ilk: the law helpers are proto/amtflow/ref/spec.py, the float64 executable spec."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "amtflow"
SPEC = ROOT / "ref" / "spec.py"


def _spec():
    name = "amtflow_spec"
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
