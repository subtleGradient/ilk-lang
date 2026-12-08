#!/usr/bin/env python3
"""The morning demo: print a theory-first summary and write one standalone HTML page.

    python3 nuclear/anytime/morning.py

Reads committed receipts only. Standard library, no network, no physics recomputed and nothing
fitted, so it is instant anywhere. The page goes to nuclear/anytime/out/morning.html (ignored by git).
Measured radii are read only from dev.csv's nonnegative folds, for the empirical coverage chart.
"""

import argparse
import ast
import csv
import hashlib
import json
import re
import struct
import zipfile
from pathlib import Path
from statistics import median

import demo

HERE = Path(__file__).resolve().parent
CONVERGED = HERE.parent / "theory/results/m05-fast-kernel-work/converged-cake.json"
OUT = HERE / "out" / "morning.html"
MAX_Z, MAX_N = 118, 184
# Tonight's other lanes. Anything matching is shown; sources and binaries are not receipts.
FAMILIES = {
    "gpu_proj": "Projection on the GPU",
    "scale_": "Scale dependence",
    "fastsearch": "Faster shape search",
    "diffseed": "Diffusion-seeded shapes",
}
# Some lanes report under theory/results rather than beside this file.
REPORTS = {"scale_": "*scale-sensitivity*.md", "fastsearch": "*fast*search*.md", "diffseed": "*diff*seed*.md"}
RECEIPT_SUFFIXES = {".json", ".jsonl", ".md", ".csv", ".txt", ".log"}


def load(name):
    return json.loads((HERE / name).read_text())


def theory():
    data = load("amt_receipt.json")
    rows = data["rows"]
    for row in rows:
        row["preview_err"] = abs(row["preview_fm"] - row["reference_fm"])
        row["projected_err"] = abs(row["projected_fm"] - row["reference_fm"])
        row["speedup"] = row["reference_s"] / row["projected_s"]
        row["speedup_with_prep"] = ((row["reference_s"] + row["prep_s"])
                                    / (row["projected_s"] + row["prep_s"]))
        row["held_out"] = row["core"] in data["held_out"]
    batch = {k: dict(values=v[0], seconds=v[1])
             for k, v in data["batch_values_fm_and_seconds"].items()}
    n = len(data["batch_queries"])
    batch_err = {k: max(abs(a - b) for a, b in zip(batch[k]["values"], batch["reference"]["values"]))
                 for k in ("preview", "projected")}
    # His finite Euler grid against a much finer one (compiled kernel, same printed winners).
    quadrature = {}
    if CONVERGED.exists():
        fine = {r["core"]: r["r_E"] for r in json.loads(CONVERGED.read_text())["runs"]
                if r["set"] == "printed" and r["N"] == 48}
        quadrature = {r["core"]: abs(r["reference_fm"] - fine[r["core"]])
                      for r in rows if r["factor"] == 1 and r["core"] in fine}
    return dict(host=data["host"], pin=data["pin"], rows=rows, batch=batch, batch_n=n,
                batch_err=batch_err, quadrature=quadrature,
                max_err=max(max(r["projected_err"] for r in rows), batch_err["projected"]))


def gpu():
    path = HERE / "tosh_amt_receipt.json"
    if not path.exists():
        return None
    data = load(path.name)
    return dict(data, max_abs=max(abs(w["difference_fm"]) for w in data["winners"].values()),
                min_abs=min(abs(w["difference_fm"]) for w in data["winners"].values()))


def tonight():
    found = {}
    for prefix, title in FAMILIES.items():
        paths = sorted(HERE.glob(prefix + "*"))
        files = [read_receipt(p) for p in paths if p.is_file() and p.suffix in RECEIPT_SUFFIXES]
        if prefix in REPORTS:
            files = [read_receipt(p) for p in sorted((HERE.parent / "theory/results").glob(REPORTS[prefix]))] + files
        # Raw run directories are work in progress: count them, don't present them as results.
        raw = [f"{len(list(p.rglob('*')))} raw files in {p.name}/" for p in paths if p.is_dir()]
        found[prefix] = dict(title=title, files=files, raw=", ".join(raw))
    return found


def read_receipt(path):
    """Show a receipt of unknown schema without interpreting it."""
    name = path.name if path.parent == HERE else f"{path.parent.name}/{path.name}"
    item = dict(name=name, text=path.read_text(errors="replace"), facts=[])
    if path.suffix == ".md":
        short = re.search(r"^## In short\n(.*?)(?=^## |\Z)", item["text"], re.M | re.S)
        item["short"] = short.group(1).strip() if short else ""
        item["draft"] = "PLACEHOLDER" in item["text"]
    if path.suffix == ".json":
        try:
            item["data"] = json.loads(item["text"])
            item["facts"] = list(scalars(item["data"]))
        except ValueError:
            item["facts"] = [("status", "unreadable JSON (still being written?)")]
    return item


def scalars(node, prefix=""):
    """Top-level and one-deep scalar fields; long arrays are summarised by their length."""
    if isinstance(node, dict):
        for key, value in node.items():
            name = f"{prefix}.{key}" if prefix else str(key)
            if isinstance(value, (dict, list)):
                if not prefix and isinstance(value, dict):
                    yield from scalars(value, name)
                else:
                    yield name, f"[{len(value)} entries]"
            else:
                yield name, value
    else:
        yield prefix or "rows", f"[{len(node)} entries]"


def empirical():
    report, final = load("validation.json"), load("final-dev.json")
    if final["validation_sha256"] != hashlib.sha256((HERE / "validation.json").read_bytes()).hexdigest():
        raise SystemExit("final-dev.json does not belong to validation.json")
    gold, tosh, cake = (load(f"{h}_dev.json") for h in ("gold", "tosh", "cake"))
    native = [
        ("gold", "Apple M1 GPU ensemble", gold["pooled_oof"],
         f"{1000 * float(gold['dispatch_finish_seconds']):.2f} ms dispatch"),
        ("tosh", "GTX 1080 local residual", tosh["residual_scores"],
         f"{1000 * tosh['warm_launch_sync_median_ms']:.1f} µs warm launch"),
        ("cake", "M4 residual diffusion, pass 64",
         dict(rmse_fm=cake["rmse_fm"]["64"], mae_fm=cake["mae_fm"]["64"]),
         f"{sum(r['fit_and_predict_wall_ms'] for r in cake['receipts']):.0f} ms, five folds"),
    ]
    observed = set()
    with (HERE / "dev.csv").open(newline="") as stream:
        for row in csv.DictReader(stream):
            if int(row["fold"]) >= 0:  # coordinates only
                observed.add((int(row["Z"]), int(row["N"])))
    return dict(report=report, final=final, native=native, observed=observed,
                grid=winner_grid(report))


def winner_grid(report):
    """Read the frozen (Z,N) grid from benchmark.py's NumPy archive without NumPy."""
    path = HERE / "winner.npz"
    if hashlib.sha256(path.read_bytes()).hexdigest() != report["checkpoint_sha256"]:
        raise SystemExit("winner.npz differs from validation.json")
    with zipfile.ZipFile(path) as archive, archive.open("grid.npy") as stream:
        if stream.read(8) != b"\x93NUMPY\x01\x00":
            raise SystemExit("unsupported checkpoint grid encoding")
        size, = struct.unpack("<H", stream.read(2))
        meta = ast.literal_eval(stream.read(size).decode("ascii").strip())
        if meta["shape"] != (MAX_Z, MAX_N + 1) or meta["fortran_order"] or meta["descr"] != "<f8":
            raise SystemExit("unexpected checkpoint grid layout")
        return struct.unpack(f"<{MAX_Z * (MAX_N + 1)}d", stream.read())


def summary(t, g, new, e):
    rows = t["rows"]
    speed = [r["speedup"] for r in rows]
    prep = [r["speedup_with_prep"] for r in rows]
    out = [
        f"BINYAMIN'S M05 · charge radius · upstream {t['pin']} · CPU receipt on {t['host']}",
        f"Radius-only projection vs his full calculation: worst difference {t['max_err']:.1e} fm"
        f" over {len(rows)} geometries + {t['batch_n']} fresh scales.",
        f"Speed vs his unmodified Python: {min(speed):.0f}x to {max(speed):.0f}x, median {median(speed):.0f}x"
        f" (counting shared setup: {min(prep):.0f}x to {max(prep):.0f}x).",
        f"Batch of {t['batch_n']}: his {t['batch']['reference']['seconds']:.2f} s ->"
        f" ours {1000 * t['batch']['projected']['seconds']:.1f} ms.",
        "",
        "core   scale  preview ms  |err| fm   projected ms  |err| fm    his s   speedup",
    ]
    for r in sorted(rows, key=lambda r: (r["reference_s"], r["factor"])):
        out.append(f"{r['core']:5} x{r['factor']:.2f}  {1000 * r['preview_s']:9.3f}  {r['preview_err']:.4f}"
                   f"     {1000 * r['projected_s']:9.2f}  {r['projected_err']:.1e}  {r['reference_s']:7.3f}"
                   f"  {r['speedup']:6.0f}x" + ("  held out" if r["held_out"] else ""))
    if t["quadrature"]:
        out += ["", f"Caveat: 'exact' means exact to HIS grid. At the printed winners his grid differs from a 48^3 grid by up to"
                    f" {max(t['quadrature'].values()):.4f} fm (compiled kernel, cake)."]
    out += ["Fixed geometries only: no shape or scale search, no energies, no claim about experiment."]
    if g:
        out += ["", f"GPU preview (tosh GTX 1080; no exchange, no projection): {g['min_abs']:.3f}-{g['max_abs']:.3f} fm"
                    f" below projected, RMSE {g['projection_rmse_fm']:.3f} fm;"
                    f" {1000 * g['timings'][0]['median_launch_sync_ms']:.1f} µs per warm batch of 9,"
                    f" {g['single_batch_end_to_end_ms']:.0f} ms cold."]
    out += ["", "TONIGHT'S OTHER LANES"]
    for item in new.values():
        names = ", ".join(f["name"] for f in item["files"])
        state = names or (f"pending ({item['raw']}, no report yet)" if item["raw"] else "pending")
        out.append(f"  {item['title']:26} {state}")
        for f in item["files"]:
            if f.get("short"):
                out.append(f"      {f['name']}{' (DRAFT, unfinished)' if f['draft'] else ''} says:")
                out += [f"        - {claim}" for claim in re.findall(r"^\d+\. \*\*(.+?)\*\*", f["short"], re.M)]
        for host, device, na, orders, cpu_s, gpu_s, energy, gradient in demo.search_rows(item["files"]):
            if orders == "14,14,14":
                out.append(f"      {device}: gradient for {na} alphas {1000 * gpu_s:.0f} ms vs CPU adjoint"
                           f" {1000 * cpu_s:.0f} ms ({cpu_s / gpu_s:.1f}x), max error {gradient:.1e} MeV/fm")
        for device, precision, n, err, rate, cpu, host in demo.gpu_projection_rows(item["files"]):
            out.append(f"      {device} {precision}: {n} jittered geometries, worst {err:.1e} fm vs our CPU projection;"
                       f" {rate:,.0f}/s vs {cpu:,.0f}/s NumPy on {host} ({rate / cpu:.0f}x)")
        for run in demo.gpu_energy_runs(item["files"]):
            cores = run["cores"].values()
            ratios = [c["pipeline_configs_per_s"] / c["c_1thread_configs_per_s"] for c in cores]
            out.append(f"      {run['device']} FP32 ENERGY{' fast-math' if run['fast_math'] else ''}: worst"
                       f" {max(c['max_abs_err_locv_MeV'] for c in cores):.1e} MeV (E_LOCV4) vs C double;"
                       f" {min(ratios):.0f}x-{max(ratios):.0f}x the 1-thread C kernel, setup included")
    report, final = e["report"], e["final"]
    out += ["", "EMPIRICAL COMPARATORS · fits to measured radii · NOT Binyamin's model, NOT AMT",
            f"Blocked CV, {report['cv_rows']} radii, {report['cv_elements']} elements (RMSE / MAE, fm):"]
    for host, what, scores, timing in e["native"]:
        out.append(f"  {host:5} {what:32} {scores['rmse_fm']:.5f} / {scores['mae_fm']:.5f}   {timing}")
    base = report["results"]["baseline"]
    out.append(f"  {'ref':5} {'uniform sphere, 1.2 A^(1/3)':32} {base['rmse_fm']:.5f} / {base['mae_fm']:.5f}")
    out.append(f"Final dev, scored once ({final['winner']}, frozen): {final['n']} radii, {final['elements']}"
               f" elements, RMSE {final['rmse_fm']:.5f} fm, MAE {final['mae_fm']:.5f} fm.")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output", type=Path, default=OUT, help="HTML destination")
    for old in ("--radius-only", "--empirical-not-amt"):  # accepted from the earlier command
        parser.add_argument(old, action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    t, g, new, e = theory(), gpu(), tonight(), empirical()
    text = summary(t, g, new, e)
    print(text)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(demo.render(t, g, new, e), encoding="utf-8")
    print(f"\nPage: {args.output.resolve().as_uri()}")
    if t["max_err"] >= 1e-8:
        raise SystemExit("FAIL: radius-only projection no longer reproduces upstream (>= 1e-8 fm)")


if __name__ == "__main__":
    main()
