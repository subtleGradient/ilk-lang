"""Frozen alternative receipts are read-only. See ../STRICT-CROSS.md."""
from functools import wraps


def held(path):
    """Block both direct calls and CLI dispatch before opening files or acquiring a slot."""
    def wrap(fn):
        @wraps(fn)
        def refuse(*args, **kwargs):
            raise SystemExit(f"{path} {fn.__name__}: evidence held; see STRICT-CROSS.md before a fresh freeze")
        return refuse
    return wrap
