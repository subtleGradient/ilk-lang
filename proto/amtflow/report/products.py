"""Writing and reading the report's data products (REPORT-SHAPE §4-§6) with the SYNTHETIC rule of §9.

A table is {header: {schema, units, prereg_sha256, generated, synthetic_fraction, sources}, rows: [...]}; every row
carries stratum, grid_N, n_seeds, synthetic and runs (the run ids it came from). A figure-data file is JSON
{id, figure, header, axes, units, runs, synthetic, synthetic_fraction, arrays: {name: nested lists}}; when the JSON
would exceed 200 kB the arrays go to <id>.npz beside it and the JSON lists them under `npz`.
"""
from __future__ import annotations

import io
import json
import time
from pathlib import Path

import numpy as np

try:
    from . import schema as S
except ImportError:
    import schema as S

FIG_JSON_LIMIT = 200_000


def _clean(x):
    if isinstance(x, dict):
        return {str(k): _clean(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_clean(v) for v in x]
    if isinstance(x, np.ndarray):
        return _clean(x.tolist())
    if isinstance(x, (np.floating, float)):
        x = float(x)
        return None if x != x else ("inf" if x == float("inf") else "-inf" if x == float("-inf") else x)
    if isinstance(x, np.integer):
        return int(x)
    if isinstance(x, np.bool_):
        return bool(x)
    return x


def fnum(v):
    """A number read back from a table: "inf", "-inf", "nan" strings (how JSON carries them) to floats; None stays."""
    if isinstance(v, str):
        return {"inf": float("inf"), "-inf": float("-inf"), "nan": float("nan")}.get(v, None)
    return v


def header(units=None, rows=(), sources=None):
    n = len(rows)
    syn = sum(1 for r in rows if r.get("synthetic", True))
    return {"schema": S.SCHEMA, "units": units or {}, "prereg_sha256": S.PREREG_SHA256,
            "generated": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "synthetic_fraction": (syn / n) if n else 1.0, "sources": sources or {}}


def row(stratum=None, grid_N=None, n_seeds=None, synthetic=True, runs=(), **cols):
    return {"stratum": stratum, "grid_N": grid_N, "n_seeds": n_seeds, "synthetic": bool(synthetic), "runs": list(runs), **cols}


def write_table(out: Path, name, rows, units=None, sources=None):
    out.mkdir(parents=True, exist_ok=True)
    doc = {"table": name, "header": header(units, rows, sources), "rows": rows}
    (out / f"{name}.json").write_text(json.dumps(_clean(doc), indent=None, separators=(",", ":")) + "\n")
    return doc


def read_table(path: Path):
    return json.loads(Path(path).read_text())


def write_figdata(out: Path, fid, arrays: dict, axes=None, units=None, runs=(), synthetic=True, synthetic_fraction=None, extra=None):
    out.mkdir(parents=True, exist_ok=True)
    frac = (1.0 if synthetic else 0.0) if synthetic_fraction is None else float(synthetic_fraction)
    hdr = header(units, [{"synthetic": synthetic}])
    hdr["synthetic_fraction"] = frac
    doc = {"id": fid, "figure": S.FIGDATA[fid], "header": hdr, "axes": axes or {},
           "units": units or {}, "runs": list(runs), "synthetic": bool(synthetic), "synthetic_fraction": frac,
           **(extra or {})}
    body = _clean({k: np.asarray(v) if not isinstance(v, (dict, list, str)) else v for k, v in arrays.items()})
    text = json.dumps({**doc, "arrays": body}, separators=(",", ":"))
    npz = out / f"{fid}.npz"
    if len(text) > FIG_JSON_LIMIT:
        num = {k: np.asarray(v, np.float32 if np.asarray(v).dtype.kind == "f" else None) for k, v in arrays.items()
               if not isinstance(v, (dict, str)) and np.asarray(v).dtype.kind in "fiub"}
        buf = io.BytesIO()
        np.savez_compressed(buf, **num)
        npz.write_bytes(buf.getvalue())
        rest = {k: v for k, v in body.items() if k not in num}
        text = json.dumps({**_clean(doc), "npz": npz.name, "npz_arrays": {k: list(v.shape) for k, v in num.items()},
                           "arrays": rest}, separators=(",", ":"))
    elif npz.exists():
        npz.unlink()
    (out / f"{fid}.json").write_text(text + "\n")
    return doc


def read_figdata(path: Path):
    path = Path(path)
    doc = json.loads(path.read_text())
    if doc.get("npz"):
        with np.load(path.parent / doc["npz"]) as z:
            doc["arrays"].update({k: z[k] for k in z.files})
    return doc
