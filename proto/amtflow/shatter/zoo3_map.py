"""Admission only. A row, recipe and even a self-hashed ledger cannot authorize a run."""
from dataclasses import asdict
import json
import re

import ensemble3
from record3 import canonical, digest


# Out-of-band pins of finalized launch ledgers, never supplied by the submitter.
# No frozen campaign exists. E3/v1 has issued only retired development seeds.
_TRUSTED_LEDGERS = frozenset()
_SHA = re.compile("[0-9a-f]{64}")
_RUN = re.compile("e3:[0-9a-f]{64}")


def _identity(record, source):
    if (type(record) is not dict or record.get("kind") != "evidence"
            or record.get("synthetic") is not False):
        raise ValueError(f"{source} refused: not evidence")
    if record.get("generator") != ensemble3.VERSION:
        raise ValueError(f"{source} refused: unknown generator")
    key = record.get("run_id")
    if type(key) is not str or not _RUN.fullmatch(key):
        raise ValueError(f"{source} refused: run namespace")
    return key


def _index(raw, pins):
    if type(raw) is not bytes or digest(raw) not in pins:
        raise ValueError("no trusted launch ledger")
    ledger = json.loads(raw)
    if (type(ledger) is not dict or canonical(ledger) != raw
            or ledger.get("schema") != "e3-custody/1"
            or type(ledger.get("freeze")) is not str or not _SHA.fullmatch(ledger["freeze"])
            or type(ledger.get("runs")) is not list or not ledger["runs"]):
        raise ValueError("invalid launch ledger")
    index = {}
    for entry in ledger["runs"]:
        key = entry.get("run_id") if type(entry) is dict else None
        if type(key) is not str or not _RUN.fullmatch(key) or key in index:
            raise ValueError("invalid or duplicate ledger run")
        index[key] = entry
    return ledger["freeze"], index


def _verify_binding(freeze, entry, recipe, rows, content):
    """Byte and identity checks only. Success here does not grant evidence status."""
    key = entry["run_id"]
    if (recipe.get("run_id") != key or recipe.get("freeze") != freeze
            or recipe.get("generator") != ensemble3.VERSION
            or entry.get("generator") != ensemble3.VERSION):
        raise ValueError("run/recipe mismatch")
    spec = recipe.copy()
    claimed = spec.pop("sha256", None)
    actual = digest(canonical(spec))
    if claimed != actual or entry.get("recipe_sha256") != actual:
        raise ValueError("recipe hash mismatch")
    if type(content) is not bytes or not content or entry.get("content_sha256") != digest(content):
        raise ValueError("content hash mismatch")
    if not rows or entry.get("rows_sha256") != digest(canonical(rows)):
        raise ValueError("row batch hash mismatch")
    for row in rows:
        if (row.get("run_id") != key or row.get("generator") != ensemble3.VERSION
                or row.get("recipe_sha256") != actual
                or row.get("content_sha256") != entry["content_sha256"]):
            raise ValueError("row binding mismatch")

    launch = entry.get("launch")
    if (type(launch) is not dict or launch.get("version") != ensemble3.VERSION
            or launch.get("status") != "ready" or launch.get("break_enabled") is not True
            or type(launch.get("recipe")) is not dict):
        raise ValueError("missing or ineligible launch")
    try:
        drive = ensemble3.Recipe(**launch["recipe"])
    except TypeError as exc:
        raise ValueError("malformed launch recipe") from exc
    drive.validate()  # includes the independent block/purpose allowlist
    if (drive.control != "main" or type(launch.get("block")) is not int
            or launch["block"] != drive.seed // 8
            or canonical(asdict(drive)) != canonical(launch["recipe"])
            or canonical(recipe.get("drive")) != canonical(launch["recipe"])
            or launch.get("modes") != ensemble3.mode_id(drive, ensemble3.modes(drive))):
        raise ValueError("launch binding mismatch")
    return drive


def build_input_map(recipes, rows, *, ledger=None, contents=None):
    """All-or-nothing. Pass immutable run bytes, not a filename or claimed digest."""
    # Check and return the same detached JSON, even if an iterator reuses a row.
    result = {}
    for row in rows:
        row = json.loads(canonical(row))
        key = _identity(row, "row")
        result.setdefault(key, []).append(row)
    selected = {}
    for key in result:
        if type(recipes) is not dict or key not in recipes:
            raise ValueError("unbound run")
        selected[key] = json.loads(canonical(recipes[key]))
        if _identity(selected[key], "recipe") != key:
            raise ValueError("unbound run")
    freeze, index = _index(ledger, _TRUSTED_LEDGERS)
    if not result or type(contents) is not dict:
        raise ValueError("missing rows or content")
    for key, batch in result.items():
        entry = index.get(key)
        if entry is None or _identity(entry, "ledger") != key:
            raise ValueError("run absent from ledger")
        drive = _verify_binding(freeze, entry, selected[key], batch, contents.get(key))
        if drive.seed < 8 or drive.purpose != "fresh":
            raise ValueError("no fresh evidence custody")
    return result
