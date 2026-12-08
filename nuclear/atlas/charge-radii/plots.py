"""Static full-range SVG panels; offsets run perpendicular to the error axis."""
from html import escape
from itertools import groupby


def text(x, y, s, color="#222"):
    return f'<text x="{x}" y="{y}" fill="{color}">{escape(str(s))}</text>'


def line(x, y, xx, yy, color="#ccc"):
    return f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="{color}"/>'


def dot(x, y, color, label, radius=3):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"><title>{escape(label)}</title></circle>'


def save(path, height, parts):
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 {height}" '
                    'font-family="sans-serif" font-size="13">\n'
                    '<rect width="100%" height="100%" fill="white"/>\n' + "\n".join(parts) + "\n</svg>\n")


def panels(out, chart, matched):
    title = "Signed error (output − evaluated rms), fm; positive means too large"
    errors = [float(r["signed"]) for r in chart]
    lo, hi = min(0, *errors), max(0, *errors)
    y = lambda v: 400 - 320 * (float(v) - lo) / (hi - lo)
    max_a = max(int(r["A"]) for r in chart)
    x = lambda a: 100 + 800 * int(a) / max_a
    parts = [text(30, 27, "Fixed uniform-sphere law · 908 published identities"), text(30, 50, title)]
    for val in sorted({lo, 0, hi}):
        parts += [line(100, y(val), 910, y(val)), text(30, y(val)+4, f"{val:.3f}")]
    for a in (1, 50, 100, 150, 200, max_a):
        parts.append(text(x(a)-5, 425, a))
    parts.append(text(450, 451, "Mass number A"))
    for r in chart:
        parts.append(dot(x(r["A"]), y(r["signed"]), "#156585", r["nuclide"], 2))
    save(out / "chart.svg", 470, parts)

    by_key = {r["nuclide"]:r for r in chart}
    marks = [(r, r["variant"], r["comparison_admissibility"]) for r in matched]
    vals = [float(r["signed"]) for r in matched] + [float(by_key[r["nuclide"]]["signed"]) for r in matched]
    lo, hi = min(0, *vals), max(0, *vals)
    x = lambda v: 345 + 570 * (float(v) - lo) / (hi - lo)
    parts = [text(20, 26, "Matched light identities · all 30 printed variants and 13 law marks"),
             text(20, 50, title)]
    row_y = 94
    for name, rows in groupby(sorted(marks, key=lambda t:(int(t[0]["A"]),int(t[0]["Z"]))),
                              key=lambda t:t[0]["nuclide"]):
        parts += [line(20,row_y-12,940,row_y-12), text(20,row_y,name)]
        for r, label, kind in [(by_key[name], "fixed law", "law"), *rows]:
            color = {"law":"#555", "descriptive":"#156585", "fit_target":"#a14309"}[kind]
            if kind == "fit_target":
                label += " (fit target)"
            parts += [text(72,row_y,label,color), dot(x(r["signed"]),row_y-4,color,label)]
            row_y += 18
        row_y += 10
    for v in sorted({lo,0,hi}):
        parts.insert(0,line(x(v),76,x(v),row_y))
        parts.append(text(x(v)-12,73,f"{v:.3f}"))
    save(out / "matched.svg", row_y+10, parts)
