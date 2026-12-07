"""Generate the frozen chart-wide Stage 4A predictions without scoring them."""

import ast
import csv
import hashlib
import json
import math
import time
import traceback
from pathlib import Path

from m05final_common import M05_PATH, ROOT, SHA256, env_info, load_m05, peak_rss_mib

NUCLEAR = Path(ROOT) / "nuclear"
TABLE = NUCLEAR / "cards/data/comparators/alpha_decay.csv"
TABLE_HASH = "4fffde6eaa1d79ec012eb0a917125ec715904cbcb755c48d3cae1f44bb4f9927"
M05_HASH = "f49585c12193a5d1c3b29949edcc0bf976c6e8d425407f8e97ee23587b0b94ff"
RESULT = NUCLEAR / "theory/results/alpha-chartwide"
EXPOSED = {"nuc-84-128", "nuc-86-130", "nuc-88-132", "nuc-90-134", "nuc-92-146"}
RAW_FIELDS = (
    "card_id", "Z", "N", "A", "q_alpha_keV", "G", "status",
    "barrier_peak_MeV", "r_in_fm", "r_exit_fm", "two_S", "m05_half_life_s",
)


def roster():
    if hashlib.sha256(TABLE.read_bytes()).hexdigest() != TABLE_HASH:
        raise ValueError("Comparator table differs from the preregistered snapshot")
    with TABLE.open(newline="") as handle:
        return [r for r in csv.DictReader(handle) if r["card_id"] not in EXPOSED]


def capture_alpha_wkb(m05):
    """Keep the upstream lexical closure, but execute only its α setup."""
    tree = ast.parse(Path(M05_PATH).read_bytes(), filename=M05_PATH)
    stage = next(n for n in tree.body if getattr(n, "name", "") ==
                 "run_stage4_continuum_halflife_mapper")
    alpha_setup = [n for n in stage.body if 1629 <= n.lineno <= 1652]
    alpha = alpha_setup[-1]
    if not isinstance(alpha, ast.FunctionDef) or alpha.name != "heavy_alpha_wkb":
        raise ValueError("Could not locate the pinned Stage 4A function")
    specs = next(n for n in stage.body if n.lineno == 1696)
    stage.body = stage.body[1:4] + alpha_setup + [
        ast.Return(value=ast.Name(id=alpha.name, ctx=ast.Load()))
    ]
    scope = vars(m05).copy()
    exec(compile(ast.fix_missing_locations(ast.Module(body=[stage], type_ignores=[])),
                 M05_PATH, "exec"), scope)
    eng = m05.SuperNucleonEngine(b_core=1.43)
    return scope[stage.name](eng, None), ast.literal_eval(specs.value)


def replay(wkb, specs):
    expected = ["2.42e-08", "1.52e-05", "8.29e-03", "6.17e-01", "5.33e+17"]
    ids = {f"nuc-{zd + 2}-{ad - zd + 2}" for _, ad, zd, _, _, _ in specs}
    if ids != EXPOSED or len(specs) != len(expected):
        raise ValueError("Unexpected upstream replay roster")
    checked = {}
    for (label, ad, zd, g, q, _), want in zip(specs, expected, strict=True):
        (_, _, _, _, lifetime) = wkb(ad, zd, g, q)
        if f"{lifetime:.2e}" != want:
            raise ValueError(f"{label}: expected upstream {want}, got {lifetime}")
        checked[label] = float(lifetime)
    return checked


def predict(row, wkb):
    record = {key: row[key] for key in RAW_FIELDS[:5]}
    a, z, n = (int(row[key]) for key in ("A", "Z", "N"))
    g = 24 if n > 126 else 22
    record["G"] = g
    try:
        values = wkb(a - 4, z - 2, g, float(row["q_alpha_keV"]) / 1000)
    except IndexError as exc:
        frame = traceback.extract_tb(exc.__traceback__)[-1]
        if frame.filename != M05_PATH or frame.lineno != 1673:
            raise
        record["status"] = "no_sampled_barrier"
        return record
    peak, r_in, r_exit, action, lifetime = map(float, values)
    record.update(barrier_peak_MeV=peak, r_in_fm=r_in, r_exit_fm=r_exit, two_S=action)
    if math.isfinite(lifetime) and lifetime > 0:
        record.update(status="ok", m05_half_life_s=lifetime)
    else:
        record["status"] = "invalid_lifetime"
    return record


def main():
    start = time.perf_counter()
    if SHA256 != M05_HASH:
        raise ValueError("Shared loader pin differs from the preregistered source")
    m05 = load_m05()
    wkb, specs = capture_alpha_wkb(m05)
    exposed = replay(wkb, specs)
    predictions = [predict(row, wkb) for row in roster()]
    with RESULT.with_name("alpha-chartwide-run.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, RAW_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(predictions)
    receipt = {
        **env_info(), "table_sha256": TABLE_HASH, "n_forecast": len(predictions),
        "exposed_replay_half_life_s": exposed, "wall_s": time.perf_counter() - start,
        "peak_rss_mib": peak_rss_mib(),
    }
    RESULT.with_name("alpha-chartwide-run.json").write_text(json.dumps(receipt, indent=2) + "\n")


if __name__ == "__main__":
    main()
