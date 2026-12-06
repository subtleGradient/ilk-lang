"""Shared input and runner setup for the line-oriented Python demos."""

import os
import sys
from pathlib import Path


PACKAGE = Path(__file__).resolve().parents[1]


def use_runner(demo):
    if "MAYAZ_BIN" not in os.environ:
        runner = PACKAGE / "bin" / "mayaz"
        os.execv(runner, [str(runner), demo, *sys.argv[1:]])


def open_model():
    sys.path.insert(0, str(PACKAGE.parent))
    from mayaz_ctypes import Model

    return Model()


def read_lines(parser, source, sample):
    """Use the sample by default, a UTF-8 file by path, or stdin with '-'."""
    try:
        if source is None:
            text = sample
        elif source == "-":
            text = sys.stdin.read()
        else:
            text = Path(source).read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(str(error))
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        parser.error("input contains no nonblank lines")
    return lines
