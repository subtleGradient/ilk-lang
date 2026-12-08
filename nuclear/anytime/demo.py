"""HTML for the morning demo: inline SVG and PNG, no scripts, no network. Run morning.py."""

import base64
import math
import struct
import zlib
from html import escape

MAX_Z, MAX_N = 118, 184
RAMP = [(247, 248, 218), (153, 213, 190), (49, 151, 153), (28, 92, 127), (38, 40, 87)]
GREEN, ORANGE, GREY, BLUE = "#17675e", "#b25c23", "#8a8a80", "#3b5ba5"
X0, X1, Y0, Y1 = 78, 700, 20, 340          # plot box
LX0, LX1 = -6.3, 1.3                       # log10 seconds
LY0, LY1 = -17.0, 0.0                      # log10 fm; errors below 1e-17 sit on the floor


def xy(seconds, error):
    x = X0 + (X1 - X0) * (math.log10(seconds) - LX0) / (LX1 - LX0)
    y = Y1 - (Y1 - Y0) * (math.log10(max(error, 10**LY0)) - LY0) / (LY1 - LY0)
    return round(x, 1), round(y, 1)


def text(x, y, body, anchor="start", color="#252921"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}">{escape(body)}</text>'


def dot(point, color, title, r=3.5, hollow=False):
    fill = "#faf9f5" if hollow else color
    return (f'<circle cx="{point[0]}" cy="{point[1]}" r="{r}" fill="{fill}" stroke="{color}">'
            f"<title>{escape(title)}</title></circle>")


def curve(t, g):
    """Time per query against distance from his full calculation, both logarithmic."""
    marks = []
    for decade, label in ((-6, "1 µs"), (-5, "10 µs"), (-4, "100 µs"), (-3, "1 ms"),
                          (-2, "10 ms"), (-1, "100 ms"), (0, "1 s"), (1, "10 s")):
        x, _ = xy(10**decade, 1)
        marks.append(f'<path d="M{x} {Y0}V{Y1}" stroke="#e4e3dd"/>' + text(x, Y1 + 18, label, "middle"))
    for exponent in (0, -3, -6, -9, -12, -15):
        _, y = xy(1, 10.0**exponent)
        marks.append(f'<path d="M{X0} {y}H{X1}" stroke="#e4e3dd"/>'
                     + text(X0 - 6, y + 4, f"1e{exponent}", "end"))
    marks.append(text(X0 - 6, Y1 + 4, "0", "end"))
    if t["quadrature"]:
        level = max(t["quadrature"].values())
        _, y = xy(1, level)
        marks.append(f'<path d="M{X0} {y}H{X1}" stroke="{BLUE}" stroke-dasharray="6 4"/>'
                     + text(X1, y - 7, f"his grid vs a 48³ grid, printed winners: up to {level:.3f} fm", "end", BLUE))
    for r in sorted(t["rows"], key=lambda r: r["held_out"]):
        pts = [xy(r["preview_s"], r["preview_err"]), xy(r["projected_s"], r["projected_err"]),
               xy(r["reference_s"], 0)]
        name = f"{r['core']} ×{r['factor']:.2f}"
        marks.append(f'<polyline fill="none" stroke="{GREEN if r["held_out"] else GREY}" stroke-opacity=".45" '
                     f'points="{" ".join(f"{x},{y}" for x, y in pts)}"/>')
        marks.append(dot(pts[0], ORANGE, f"{name} preview: {r['preview_s']*1e3:.3f} ms, {r['preview_err']:.4f} fm"))
        marks.append(dot(pts[1], GREEN, f"{name} projected: {r['projected_s']*1e3:.2f} ms, {r['projected_err']:.1e} fm"))
        marks.append(dot(pts[2], "#252921", f"{name} his full calculation: {r['reference_s']:.3f} s", hollow=True))
    if g:
        per = g["timings"][0]  # the batch of nine distinct geometries
        seconds = per["median_launch_sync_ms"] / 1e3 / per["configs"]
        px, py = xy(seconds, g["projection_rmse_fm"])
        marks.append(f'<path d="M{px} {py - 6}l6 6l-6 6l-6-6z" fill="{BLUE}"><title>GPU preview, warm, amortised: '
                     f'{seconds*1e6:.2f} µs per geometry, RMSE {g["projection_rmse_fm"]:.3f} fm</title></path>')
        marks.append(text(px + 10, py - 8, "GPU preview*", color=BLUE))
    marks += [text(250, 72, "instant preview", color=ORANGE), text(330, 290, "radius-only projection", color=GREEN),
              text(X1, Y1 - 10, "his full calculation", "end"),
              text((X0 + X1) / 2, Y1 + 38, "time per query (log)", "middle"),
              text(12, Y0 - 6, "|difference from his value|, fm (log)")]
    note = "Each line is one geometry. Green lines: ²⁰Ne and ⁴⁰Ca, held out. Hover a point for numbers."
    if g:
        note += (" *GPU diamond: warm launch time for nine geometries, divided by nine; excludes setup and"
                 " configuration preparation, and uses a cruder formula than the orange previews.")
    return (f'<figure><svg viewBox="0 0 720 385" role="img" aria-label="Speed against fidelity">{"".join(marks)}</svg>'
            f"<figcaption>{note}</figcaption></figure>")


def table(head, rows):
    cells = lambda tag, row: "".join(f"<{tag}>{escape(str(c))}</{tag}>" for c in row)
    body = "".join(f"<tr>{cells('td', row)}</tr>" for row in rows)
    return f'<div class="scroll"><table><thead><tr>{cells("th", head)}</tr></thead><tbody>{body}</tbody></table></div>'


def theory_section(t, g):
    rows = t["rows"]
    speeds = [r["speedup"] for r in rows]
    heavy = max(rows, key=lambda r: r["speedup"])
    tiles = [(f"{t['max_err']:.0e} fm", "worst difference from his radius"),
             (f"{max(speeds):.0f}×", f"best speedup ({heavy['core']}); smallest {min(speeds):.0f}×"),
             (f"{heavy['projected_s']*1e3:.0f} ms", f"instead of {heavy['reference_s']:.1f} s for {heavy['core']}")]
    out = ["<h2>Speed against fidelity</h2><div class='tiles'>",
           "".join(f"<div><b>{escape(a)}</b><span>{escape(b)}</span></div>" for a, b in tiles), "</div>",
           f"<p>His Hamiltonian is not needed for the radius. Integrating only the radius operator on his final "
           f"Euler grid gives his number. Compared against his unmodified Python (<code>{escape(t['pin'])}</code>) on "
           f"{escape(t['host'])}, one run per timing.</p>", curve(t, g)]
    out.append(table(("Core", "Scale", "Preview fm", "Projected fm", "His fm", "Preview |Δ|", "Projected |Δ|",
                      "Preview ms", "Projected ms", "His s", "Speedup", "With setup"),
                     [(r["core"] + (" †" if r["held_out"] else ""), f"×{r['factor']:.2f}", f"{r['preview_fm']:.6f}",
                       f"{r['projected_fm']:.6f}", f"{r['reference_fm']:.6f}", f"{r['preview_err']:.4f}",
                       f"{r['projected_err']:.1e}", f"{r['preview_s']*1e3:.3f}", f"{r['projected_s']*1e3:.2f}",
                       f"{r['reference_s']:.3f}", f"{r['speedup']:.0f}×", f"{r['speedup_with_prep']:.0f}×")
                      for r in rows]))
    b = t["batch"]
    out.append(f"<p>† held out. {t['batch_n']} fresh scales in one batch: preview "
               f"{b['preview']['seconds']*1e3:.1f} ms, projected {b['projected']['seconds']*1e3:.1f} ms, his "
               f"{b['reference']['seconds']:.2f} s; worst projected difference {t['batch_err']['projected']:.1e} fm.</p>")
    out.append("<p><strong>What this is not.</strong> The speedup is for the radius of a given geometry. It does not "
               "choose the shape or scale, compute energies, or test anything against experiment. ×0.97 and ×1.03 are "
               "trial geometries, not new nuclides. ‘Exact’ means exact to his finite grid, which itself differs from "
               "a fine grid by the dashed line.</p>")
    return "".join(out)


def gpu_section(g):
    if not g:
        return "<h2>GPU preview</h2><p>pending</p>"
    cold = g["single_batch_end_to_end_ms"]
    return (f"<h2>GPU preview</h2><p>{escape(g['gpu'].split(',')[0])}, double precision. Direct packet density: no "
            f"exchange, no projection. It sits {g['min_abs']:.3f}–{g['max_abs']:.3f} fm below his projected radius "
            f"(RMSE {g['projection_rmse_fm']:.3f} fm). Nine geometries: {cold:.0f} ms cold, "
            f"{g['timings'][0]['median_launch_sync_ms']*1e3:.1f} µs warm.</p>"
            + table(("Core", "Preview fm", "Projected fm", "Difference fm"),
                    [(k, f"{w['intrinsic_fm']:.4f}", f"{w['projected_fm']:.4f}", f"{w['difference_fm']:+.4f}")
                     for k, w in g["winners"].items()]))


def gpu_projection_rows(files):
    """(device, precision, geometries, worst fm, GPU/s, CPU NumPy/s, reference host) from gpu_proj_*.json."""
    rows = []
    for f in files:
        data = f.get("data")
        if not isinstance(data, dict) or "runs" not in data:
            continue
        for precision, run in data["runs"].items():
            rows.append((data.get("device", data["host"]), {"float": "FP32", "double": "FP64"}.get(precision, precision),
                         run["configs"], run["max_abs_err_fm"], run["configs_per_s"],
                         run["cpu_numpy_configs_per_s"], data["reference_host"]))
    return rows


def gpu_projection_table(rows):
    return ("<p>The full radius projection, batched on a GPU, over jittered copies of the nine winners (our trial "
            "geometries). Difference is against our CPU radius-only projection, not a fresh run of his code. The CPU "
            "rate is single-process NumPy on the reference host, so for other devices the ratio crosses machines.</p>"
            + table(("Device", "Precision", "Geometries", "Worst |Δ| fm", "GPU per s", "CPU per s", "Ratio", "CPU host"),
                    [(d, p, n, f"{e:.1e}", f"{g:,.0f}", f"{c:,.0f}", f"{g/c:.0f}×", h)
                     for d, p, n, e, g, c, h in rows]))


def gpu_energy_runs(files):
    return [f["data"] for f in files
            if isinstance(f.get("data"), dict) and f["name"].startswith("gpu_proj_energy") and "cores" in f["data"]]


def gpu_energy_table(run):
    return (f"<h4>Energies too: {escape(run['device'])}, FP32{', fast math' if run['fast_math'] else ''}</h4>"
            "<p>His projected energy on batches of jittered geometries, against the compiled double-precision kernel "
            "(itself checked against his Python). ‘Pipeline’ includes preparation on the host. The CPU column is one "
            "thread, not the whole CPU.</p>"
            + table(("Core", "Geometries", "Worst |ΔE_LOCV4| MeV", "GPU only per s", "Pipeline per s",
                     "C 1 thread per s", "Pipeline ratio"),
                    [(k, c["configs"], f"{c['max_abs_err_locv_MeV']:.1e}", f"{c['gpu_configs_per_s']:,.0f}",
                      f"{c['pipeline_configs_per_s']:,.0f}", f"{c['c_1thread_configs_per_s']:,.2f}",
                      f"{c['pipeline_configs_per_s']/c['c_1thread_configs_per_s']:.0f}×")
                     for k, c in run["cores"].items()]))


def search_rows(files):
    """(host, device, alphas, grid, CPU adjoint s, GPU finite-difference s, |dE| MeV, max gradient error)."""
    rows = []
    for f in files:
        data = f.get("data")
        if f["name"].startswith("fastsearch_gpu_compare") and isinstance(data, dict):
            rows += [(data["host"], data["device"], r["na"], ",".join(map(str, r["orders"])), r["cpu_adjoint_s"],
                      r["gpu_fd_s"], abs(r["E_error_MeV"]), r["max_gradient_error"]) for r in data["rows"]]
    return rows


def search_table(rows):
    return ("<h4>One energy gradient: GPU finite differences against the CPU adjoint</h4>"
            + table(("Device", "Alphas", "Grid", "CPU adjoint ms", "GPU ms", "Ratio", "|ΔE| MeV", "Max gradient error"),
                    [(d, n, o, f"{c*1e3:.0f}", f"{g*1e3:.0f}", f"{c/g:.1f}×", f"{e:.1e}", f"{gr:.1e}")
                     for _, d, n, o, c, g, e, gr in rows]))


def tonight_section(new):
    out = ["<h2>Tonight’s other lanes</h2><p>Shown as their receipts state them; this page does not check them.</p>"]
    for item in new.values():
        if not item["files"]:
            raw = f" ({item['raw']}, no report yet)" if item["raw"] else ""
            out.append(f"<h3>{escape(item['title'])} <small>pending{escape(raw)}</small></h3>")
            continue
        out.append(f"<h3>{escape(item['title'])}</h3>")
        projections = gpu_projection_rows(item["files"])
        if projections:
            out.append(gpu_projection_table(projections))
        out += [gpu_energy_table(run) for run in gpu_energy_runs(item["files"])]
        if search_rows(item["files"]):
            out.append(search_table(search_rows(item["files"])))
        for f in item["files"]:
            if f.get("short"):
                draft = " <small>draft, unfinished</small>" if f["draft"] else ""
                out.append(f"<h4>{escape(f['name'])}{draft}</h4><div class='report'>{escape(f['short'])}</div>")
        for f in item["files"]:
            body = ""
            if f["facts"]:
                body += table(("Field", "Value"), [(k, v) for k, v in f["facts"][:60]])
            body += f"<pre>{escape(f['text'][:20000])}</pre>"
            out.append(f"<details><summary>{escape(f['name'])}"
                       f"</summary>{body}</details>")
    return "".join(out)


def png_uri(colors):
    width = MAX_N + 1
    pixels = bytes(channel for color in colors for channel in color)
    stride = 3 * width
    scanlines = b"".join(b"\0" + pixels[i:i + stride] for i in range(0, len(pixels), stride))

    def chunk(tag, payload):
        return struct.pack(">I", len(payload)) + tag + payload + struct.pack(">I", zlib.crc32(tag + payload))

    png = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", width, MAX_Z, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(scanlines)) + chunk(b"IEND", b""))
    return "data:image/png;base64," + base64.b64encode(png).decode("ascii")


def radius_color(value, low, high):
    pos = (len(RAMP) - 1) * (value - low) / (high - low or 1)
    i = min(len(RAMP) - 2, max(0, int(pos)))
    return tuple(round(a + (b - a) * (pos - i)) for a, b in zip(RAMP[i], RAMP[i + 1]))


def bars(items):
    """items: (label, rmse, color)."""
    top = max(v for _, v, _ in items)
    marks = []
    for i, (label, value, color) in enumerate(items):
        y = 8 + 24 * i
        width = 400 * value / top
        marks.append(text(0, y + 12, label)
                     + f'<rect x="230" y="{y}" width="{width:.1f}" height="16" fill="{color}"/>'
                     + text(round(236 + width, 1), y + 12, f"{value:.4f}"))
    return (f'<svg viewBox="0 0 700 {24 * len(items) + 10}" role="img" aria-label="RMSE by model">'
            f'{"".join(marks)}</svg>')


def empirical_section(e):
    report, final = e["report"], e["final"]
    results = report["results"]
    items = [(f"{host}: {what}", scores["rmse_fm"], ORANGE) for host, what, scores, _ in e["native"]]
    items += [("CPU: shell + kernel", results["shell_kernel"]["rmse_fm"], GREY),
              ("CPU: nearest neighbours", results["neighbor"]["rmse_fm"], GREY),
              ("uniform sphere, 1.2 A^(1/3)", results["baseline"]["rmse_fm"], GREY)]
    items.sort(key=lambda item: item[1])
    items.append((f"FINAL dev: frozen {final['winner']}", final["rmse_fm"], GREEN))
    grid = e["grid"]
    low, high = min(grid), max(grid)
    colors, cover = [], []
    for z in range(MAX_Z, 0, -1):
        for n in range(MAX_N + 1):
            value = grid[(z - 1) * (MAX_N + 1) + n]
            colors.append(radius_color(value, low, high))
            cover.append((23, 103, 94) if (z, n) in e["observed"] else (230, 228, 223))
    charts = "".join(
        f'<figure><img alt="{escape(alt)}" src="{png_uri(c)}"><figcaption>{escape(alt)}</figcaption></figure>'
        for alt, c in ((f"Frozen {final['winner']} model, {low:.1f} fm (pale) to {high:.1f} fm (dark).", colors),
                       ("Green: radii in the development folds it learned from. Everything else is extrapolation.", cover)))
    return (f"<h2>Empirical comparators <small>not AMT, not Binyamin’s model</small></h2>"
            f"<p><strong>These are fits to measured charge radii.</strong> They exist to give the theory something "
            f"strong to be compared with later. RMSE in fm: orange and grey are blocked cross-validation "
            f"({report['cv_rows']} radii, {report['cv_elements']} elements, whole elements held out); green is the "
            f"single final-dev score ({final['n']} radii, {final['elements']} elements, MAE {final['mae_fm']:.4f} fm)."
            f"</p>{bars(items)}"
            + table(("Host", "Model", "CV RMSE fm", "CV MAE fm", "Timing"),
                    [(h, w, f"{s['rmse_fm']:.5f}", f"{s['mae_fm']:.5f}", tm) for h, w, s, tm in e["native"]])
            + "<p>Timings measure different things on different machines; do not rank hosts by them.</p>"
            + f"<div class='pair'>{charts}</div><p>Axes: neutrons 0–{MAX_N} left to right, protons 1–{MAX_Z} bottom "
              "to top. A coloured cell does not mean the nucleus exists.</p>")


STYLE = """
*{box-sizing:border-box} body{margin:0;color:#252921;background:#faf9f5;font:16px/1.5 system-ui,sans-serif}
main{max-width:64rem;margin:auto;padding:1.5rem;font-variant-numeric:tabular-nums}
h1,h2,h3{line-height:1.2;letter-spacing:-.02em} section{border-top:1px solid #25292133;margin-top:2.5rem}
small{font-weight:400;color:#6d6d64} figure{margin:1rem 0} svg{width:100%;height:auto;font:12px system-ui}
.tiles{display:flex;flex-wrap:wrap;gap:2rem}.tiles b{display:block;font-size:2.4rem;color:#17675e}
.scroll{overflow-x:auto} table{border-collapse:collapse;font-size:.85rem;white-space:nowrap}
th,td{text-align:right;padding:.2rem .55rem;border-bottom:1px solid #25292118} th:first-child,td:first-child{text-align:left}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.8rem;max-height:30rem;overflow:auto}
.report{white-space:pre-wrap;max-width:75ch}
.pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(20rem,1fr));gap:1rem}
.pair img{width:100%;image-rendering:pixelated} figcaption{font-size:.85rem;color:#55564e}
"""


def render(t, g, new, e):
    sections = (theory_section(t, g), gpu_section(g), tonight_section(new), empirical_section(e))
    return ('<!doctype html><html lang="en"><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1">'
            f"<title>Morning · M05 charge radius</title><style>{STYLE}</style><main>"
            "<h1>Binyamin’s M05, made fast: charge radius</h1>"
            + "".join(f"<section>{s}</section>" for s in sections) + "</main></html>")
