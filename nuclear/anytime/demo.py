"""Generate a standalone charge-radius chart using only local development data."""

import argparse
import ast
import base64
import csv
import hashlib
import json
import math
import re
import struct
import zlib
import zipfile
from collections import defaultdict
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import perf_counter

HERE = Path(__file__).resolve().parent
MAX_Z, MAX_N = 118, 184
RAMP = [(247, 248, 218), (153, 213, 190), (49, 151, 153), (28, 92, 127), (38, 40, 87)]
OBSERVED = (26, 96, 86)
BRACKETED = (224, 172, 85)
OUTSIDE = (230, 228, 223)


def first_draft(coords):
    try:
        from radius import baseline
    except ModuleNotFoundError as exc:
        if exc.name != "numpy":
            raise
        # radius.baseline's uniform-sphere expression for standard-library Python.
        return [math.sqrt(3 / 5) * 1.2 * (z + n)**(1 / 3) for z, n in coords]
    z, n = zip(*coords)
    return baseline(z, n).tolist()


def receipt_lines(mode):
    """Report each accelerator's own population and timing scope."""
    lines = []
    for host in ("gold", "tosh", "cake"):
        path = HERE / f"{host}_{mode}.json"
        if not path.exists():
            continue
        data = json.loads(path.read_text())
        if data.get("dataset", data.get("data")) != mode:
            raise ValueError(f"{path.name}: dataset mismatch")
        rows = data.get("rows", data.get("eligible_rows"))
        lines.append(f"{path.name} · {rows} rows")
        if host == "gold":
            scores = data["pooled_oof"]
            lines.append(f"  Out-of-fold RMSE {scores['rmse_fm']:.5f} fm; MAE {scores['mae_fm']:.5f} fm.")
            lines.append(f"  Dispatch to finish: {float(data['dispatch_finish_seconds'])*1000:.3f} ms.")
        elif host == "tosh":
            for name in ("baseline", "residual"):
                scores = data[f"{name}_scores"]
                lines.append(f"  {name}: RMSE {scores['rmse_fm']:.5f} fm; MAE {scores['mae_fm']:.5f} fm.")
            lines.append(f"  Warm synchronized launch median: {data['warm_launch_sync_median_ms']:.3f} ms.")
        else:
            for name, rmse in data["rmse_fm"].items():
                lines.append(f"  {name}: out-of-fold RMSE {rmse:.5f} fm.")
            elapsed = sum(r["fit_and_predict_wall_ms"] for r in data["receipts"])
            lines.append(f"  Fit and predict, summed over folds: {elapsed:.3f} ms.")
    return lines


def radius_color(value, low, high):
    pos = (len(RAMP) - 1) * (value - low) / (high - low or 1)
    i = min(len(RAMP) - 2, max(0, int(pos)))
    return tuple(round(a + (b - a) * (pos - i)) for a, b in zip(RAMP[i], RAMP[i + 1]))


def png_uri(colors):
    """Small RGB raster, one pixel per (Z,N); no image library or JS needed."""
    width = MAX_N + 1
    pixels = bytes(channel for color in colors for channel in color)
    stride = 3 * width
    scanlines = b"".join(b"\0" + pixels[i:i + stride] for i in range(0, len(pixels), stride))

    def chunk(tag, payload):
        return (struct.pack(">I", len(payload)) + tag + payload
                + struct.pack(">I", zlib.crc32(tag + payload)))

    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", width, MAX_Z, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(scanlines)) + chunk(b"IEND", b""))
    return "data:image/png;base64," + base64.b64encode(png).decode("ascii")


def figure(title, caption, colors):
    return f"""<figure><h3>{escape(title)}</h3>
    <div class="chart"><span class="top">Z {MAX_Z}</span>
    <span class="bottom">1</span><img alt="{escape(caption)}" src="{png_uri(colors)}">
    <div class="axis"><span>0</span><span>Neutrons (N)</span><span>{MAX_N}</span></div></div>
    <figcaption>{escape(caption)}</figcaption></figure>"""


def theory_figure(rows):
    if not rows:
        return ""
    rows = sorted(rows, key=lambda r: r["reference_fm"])
    low = math.floor(min(r[k] for r in rows for k in ("reference_fm", "preview_fm", "projected_fm")))
    high = math.ceil(max(r[k] for r in rows for k in ("reference_fm", "preview_fm", "projected_fm")))
    marks = []
    for i, row in enumerate(rows):
        y = 16 + 23*i
        marks.append(f'<text x="0" y="{y+4}">{escape(row["core"])}</text>')
        marks.append(f'<path d="M60 {y}h360" stroke="#deded8"/>')
        for key, color, size in (("preview_fm", "#b25c23", 3), ("reference_fm", "#17675e", 5),
                                 ("projected_fm", "#faf9f5", 2)):
            x = 60 + 360*(row[key]-low)/(high-low)
            marks.append(f'<circle cx="{x:.3f}" cy="{y}" r="{size}" fill="{color}"/>')
    ticks = 23*len(rows) + 16
    return f"""<figure class="theory"><h2>Fixed-geometry radius</h2>
    <svg viewBox="0 0 445 {ticks+12}" role="img" aria-label="Radi i by core, detailed below">
    {''.join(marks)}<text x="60" y="{ticks}">{low} fm</text>
    <text x="420" y="{ticks}" text-anchor="end">{high} fm</text></svg>
    <figcaption>Orange: identity preview. Green: M05 reference. White center: radius-only projection.</figcaption></figure>"""


def render(coords, first, calibrated, model, observations, physics, theory_rows, notes, synthetic):
    series = first + calibrated
    low, high = min(series), max(series)
    estimates = figure("First draft", "Uniform charged sphere from radius.baseline, in fm.", (radius_color(v, low, high) for v in first))
    estimates += figure(model, "Calibrated on nonnegative dev.csv folds, in fm.",
                        (radius_color(v, low, high) for v in calibrated))
    ranges = defaultdict(list)
    for z, n in observations:
        ranges[z].append(n)
    bounds = {z: (min(ns), max(ns)) for z, ns in ranges.items()}

    def coverage(z, n):
        if (z, n) in observations:
            return OBSERVED
        if z in bounds and bounds[z][0] < n < bounds[z][1]:
            return BRACKETED
        return OUTSIDE

    domain = figure("Development coverage", "Each cell is one proton and neutron count.",
                    (coverage(z, n) for z, n in coords))
    gradient = ", ".join(f"rgb{color}" for color in RAMP)
    legend = " ".join(f'<span><i style="background:rgb{color}"></i>{name}</span>'
                      for color, name in [(OBSERVED, "Measured in dev"), (BRACKETED, "Gap within chain"),
                                          (OUTSIDE, "Extrapolation")])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Charge radius · Morning chart</title>
<style>
*{{box-sizing:border-box}} body{{margin:0;color:#252921;background:#faf9f5;font:16px/1.5 system-ui,sans-serif}}
main{{max-width:68rem;margin:auto;padding:clamp(1rem,4vw,3rem);font-variant-numeric:tabular-nums}}
h1,h2,h3{{line-height:1.2;font-weight:600;letter-spacing:-.025em}}h1{{font-size:clamp(2rem,5vw,4rem);margin:.3em 0}}
section{{margin-top:2rem;border-top:1px solid #25292133;padding-top:.5rem}}p{{max-width:77ch}}
figure{{margin:0}}.wrap{{container-type:inline-size}}.pair{{display:grid;gap:1.5rem}}
@container(min-width:42rem){{.pair{{grid-template-columns:1fr 1fr}}}}
.chart{{display:grid;grid-template-columns:3rem 1fr;grid-template-rows:1fr 1fr auto;column-gap:.5rem}}
.chart img{{grid-area:1/2/3/3;width:100%;image-rendering:pixelated}}
.top,.bottom{{text-align:right}}.bottom{{align-self:end}}.axis{{grid-column:2;display:flex;justify-content:space-between}}
figcaption{{margin-top:.5rem}}.key{{display:flex;flex-wrap:wrap;gap:1rem}}i{{display:inline-block;width:.9rem;height:.9rem;margin-right:.35rem}}
.scale{{display:inline-block;width:8rem;height:.8rem;background:linear-gradient(to right,{gradient})}}
.single,.theory{{max-width:33rem}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.6}}
.matrix{{white-space:pre;overflow:auto}}svg{{width:100%;height:auto;font:13px system-ui}}
</style><main><header><small>NUCLEAR / ANYTIME</small><h1>Binyamin’s charge radii</h1>
{theory_figure(theory_rows)}<pre class="matrix" tabindex="0">{escape(physics)}</pre></header>
<section><h2>Empirical comparators</h2><p>These models fill a rectangular grid. A colored cell does not establish that a nucleus exists or that Binyamin’s theory covers it.</p>
<p>Shared scale: {low:.2f} <span class="scale"></span> {high:.2f} fm</p>
<div class="wrap"><div class="pair">{estimates}</div></div></section>
<section><h2>Where the model has data</h2><p class="key">{legend}</p><div class="single">{domain}</div>
<p>A gap has a development measurement on either side at the same Z. All remaining unmeasured coordinates are extrapolations.</p></section>
<section><h2>Development evidence and elapsed time</h2><pre>{escape(notes)}</pre></section>
<section><h2>Synthetic evidence</h2><p>Each worker used its own invented labels. These scores do not measure experimental accuracy.</p><pre>{escape(synthetic)}</pre></section></main></html>"""


def development():
    with (HERE / "dev.csv").open(newline="") as stream:
        reader = csv.DictReader(stream)
        if reader.fieldnames != ["Z", "N", "r_fm", "fold"]:
            raise ValueError("dev.csv must have Z,N,r_fm,fold")
        rows = {}
        for row in reader:
            fold = int(row["fold"])
            if fold == -1:
                continue
            key = int(row["Z"]), int(row["N"])
            r = float(row["r_fm"])
            if fold < 0 or key in rows or not 0 < r < math.inf:
                raise ValueError("invalid development row")
            rows[key] = (r, fold)
    return rows


def fit_trend(xs, ys):
    # OLS on the first-draft radii; equivalent to the intercept + A^(1/3) trend.
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx)**2 for x in xs)
    return my - slope * mx, slope


def comparator_errors(values, labels, folds):
    held = [0.] * len(values)
    for group in sorted(set(folds)):
        train = [i for i, fold in enumerate(folds) if fold != group]
        intercept, slope = fit_trend([values[i] for i in train], [labels[i] for i in train])
        for i, fold in enumerate(folds):
            if fold == group:
                held[i] = intercept + slope * values[i]
    for name, predictions in (("First draft", values), ("Calibrated trend", held)):
        errors = [p - r for p, r in zip(predictions, labels)]
        rmse = math.sqrt(sum(e*e for e in errors) / len(errors))
        mae = sum(map(abs, errors)) / len(errors)
        yield f"{name}: RMSE {rmse:.5f} fm; MAE {mae:.5f} fm."


def physics_report(observations):
    # amt_check receipts contain only model outputs, not experimental tables.
    path = HERE / "amt_receipt.json"
    if path.exists():
        data = json.loads(path.read_text())
        rows = data.get("rows", [])
        if not rows or not isinstance(rows[0], dict) or "projected_fm" not in rows[0]:
            raise ValueError("amt_receipt.json missing model results")
        lines = [f"M05 Stage 2A · {path.name} · host {data['host']}",
                 "Fixed diagonal alpha-cluster geometries; winner scale × 1.00 only below.",
                 "Other chart cells have no M05 prediction in this view.",
                 "", "Core    Preview   Projected   M05 ref.   |Δ ref.|   Δ measured    Project ms",
                 "              Radii and differences in fm; time is projection only."]
        for row in rows:
            if row["factor"] != 1:
                continue
            core = row["core"]
            # Each alpha contributes two protons and two neutrons.
            mass = int(re.match(r"\d+", core).group())
            observed = observations.get((mass // 2, mass // 2))
            value = row["projected_fm"]
            residual = f"{value-observed[0]:+.5f}" if observed else "—"
            lines.append(f"{core:6} {row['preview_fm']:8.5f}   {value:8.5f}   {row['reference_fm']:8.5f}"
                         f"   {abs(value-row['reference_fm']):.1e}   {residual:>10}   {row['projected_s']*1000:10.3f}")
        lines.extend(["", "|Δ ref.| compares projection with upstream M05 at identical geometry.",
                      "Δ measured = projection − eligible dev.csv radius; — means no matched measurement.",
                      "Agreement with M05 measures numerical fidelity, not agreement with experiment."])
        return "\n".join(lines), [row for row in rows if row["factor"] == 1]
    return ("M05 Stage 2A fixed-geometry solver: amt_radius.py.\n"
            "Physics results pending: no local amt_check receipt. Reference-model and experimental errors unavailable."), []


def checkpoint_grid(receipt):
    """Read the single little-endian float grid in benchmark.py's NumPy v1 archive."""
    path = HERE / "winner.npz"
    if hashlib.sha256(path.read_bytes()).hexdigest() != receipt["checkpoint_sha256"]:
        raise ValueError("winner.npz differs from validation.json")
    with zipfile.ZipFile(path) as archive, archive.open("grid.npy") as stream:
        if stream.read(8) != b"\x93NUMPY\x01\x00":
            raise ValueError("unsupported checkpoint grid encoding")
        size, = struct.unpack("<H", stream.read(2))
        meta = ast.literal_eval(stream.read(size).decode("ascii").strip())
        if (meta["shape"] != (MAX_Z, MAX_N + 1) or meta["fortran_order"]
                or meta["descr"] not in ("<f4", "<f8")):
            raise ValueError("unexpected checkpoint grid dimensions or dtype")
        fmt = "f" if meta["descr"] == "<f4" else "d"
        return struct.unpack(f"<{MAX_Z*(MAX_N+1)}{fmt}", stream.read())


def selected_chart(coords, notes):
    path = HERE / "validation.json"
    if not path.exists():
        return None
    receipt = json.loads(path.read_text())
    winner = receipt["winner"]
    result = receipt["results"][winner]
    notes.extend([f"Selected model: {winner} (validation.json, {receipt['backend']}, {receipt['platform']}).",
                  f"  Blocked dev RMSE {result['rmse_fm']:.5f} fm; MAE {result['mae_fm']:.5f} fm.",
                  f"  Recorded fit {result['fit_ms']:.3f} ms; {receipt['grid_rows']:,}-cell inference "
                  f"{result['chart_inference_ms']:.3f} ms."])
    try:
        from benchmark import predict_winner
    except ModuleNotFoundError as exc:
        if exc.name != "numpy":
            raise
        start = perf_counter()
        grid = checkpoint_grid(receipt)
        values = [grid[(z-1)*(MAX_N+1)+n] for z, n in coords]
    else:
        start = perf_counter()
        values = predict_winner(*zip(*coords)).tolist()
    notes.append(f"  This run: checkpoint verification, load and grid lookup {(perf_counter()-start)*1000:.3f} ms.")
    return values, f"Selected calibration · {winner}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="HTML destination (default: a new temp file)")
    args = parser.parse_args()
    if args.output and args.output.suffix.lower() != ".html":
        parser.error("choose a .html output file")
    rows = development()
    physics, theory_rows = physics_report(rows)
    print(f"Binyamin | rms charge radius (fm)\n{physics}\n", flush=True)
    coords = [(z, n) for z in range(MAX_Z, 0, -1) for n in range(MAX_N + 1)]
    start = perf_counter()
    first = first_draft(coords)
    elapsed = perf_counter() - start
    notes = [f"First draft: {len(coords):,} grid estimates in {elapsed*1000:.3f} ms (including model import)."]
    print(notes[0], flush=True)
    values = first_draft(list(rows))
    labels, folds = zip(*rows.values())
    start = perf_counter()
    intercept, slope = fit_trend(values, labels)
    fit_ms = (perf_counter() - start) * 1000
    start = perf_counter()
    calibrated = [intercept + slope * v for v in first]
    predict_ms = (perf_counter() - start) * 1000
    notes.extend([f"Calibrated trend: fit {fit_ms:.3f} ms; apply to first-draft grid {predict_ms:.3f} ms.",
                  f"Experimental comparison: {len(rows)} dev.csv rows; {len(set(folds))} held-out development blocks.",
                  *comparator_errors(values, labels, folds),
                  "Scores are model discrepancies against measured radii. Measurement uncertainties are unavailable.",
                  ""])
    model = "Calibrated linear trend"
    selected = selected_chart(coords, notes)
    if selected:
        calibrated, model = selected
    notes.extend(["", *receipt_lines("dev")])
    synthetic = "\n".join(receipt_lines("synthetic")) or "No synthetic receipts available."
    print("\n".join(notes[1:]), "\n\nSynthetic (invented labels)\n" + synthetic)
    html = render(coords, first, calibrated, model, rows, physics, theory_rows, "\n".join(notes), synthetic)
    with NamedTemporaryFile("w", encoding="utf-8", prefix="charge-radius-", suffix=".html",
                            dir=args.output.parent if args.output else None, delete=False) as out:
        out.write(html)
    path = Path(out.name)
    if args.output:
        path = path.replace(args.output)
    print(f"\nChart: {path.resolve().as_uri()}")


if __name__ == "__main__":
    main()
