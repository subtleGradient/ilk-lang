#!/usr/bin/env python3
"""coronagraph darkness report. Python 3.11+ standard library only.

Usage:
    python3 darkness.py sky.toml [--top N]     # N empty cells to list (default 12)

See example-sky.toml for the input format. Older .json inputs also work.
Placements are "H", "T", or "?". A missing placement counts as "?".
Convention: heads is the lit (crowded) side. The report says so when the
stars actually crowd the tails side.

The report has four parts:
  1. The lit side of each slice. Lit isn't good; it's just crowded.
  2. Fish-water edges: slices where every star placed on them is on one side.
     The other side has never been visited.
  3. Surprising empty cells: for each pair of slices, (a, b) combinations that
     no star occupies, ranked by how many stars independence predicts there.
     A high expectation with nothing observed means the two sides always
     travel together, which is a hidden bias.
  4. Glimpses: the nearest star by Hamming distance over slices both have
     placed; fish-water flips; empty cells occupied; and a darkness label.
     Distance 0 means the current slices can't tell the glimpse from a star:
     it's a halo, or a slice is missing.
"""
import itertools
import json
import sys
import tomllib

SIDES = ("H", "T")


def fail(msg):
    raise SystemExit(f"darkness.py: {msg}")


def cell_text(s):
    return str(s).replace("|", "/")


def load(path):
    try:
        with open(path, "rb") as f:
            sky = json.load(f) if path.endswith(".json") else tomllib.load(f)
    except (OSError, ValueError) as exc:
        fail(f"{path}: {exc}")
    slices = sky.get("slices") or fail("no slices")
    ids = [s.get("id") or fail(f"slice without id: {s}") for s in slices]
    if len(set(ids)) != len(ids):
        fail("duplicate slice ids")
    for group in ("stars", "glimpses"):
        for name, place in (sky.get(group) or {}).items():
            extra = set(place) - set(ids)
            if extra:
                fail(f"{group} '{name}' uses unknown slices {sorted(extra)}")
            bad = {k: v for k, v in place.items() if v not in ("H", "T", "?")}
            if bad:
                fail(f"{group} '{name}' has bad placements {bad} (use H, T, or ?)")
    if len(sky.get("stars") or {}) < 2:
        fail("need at least two stars")
    return sky, slices, ids


def side(place, sid):
    v = place.get(sid, "?")
    return v if v in SIDES else None


def main(argv):
    args = argv[1:]
    top = 12
    if "--top" in args:
        i = args.index("--top")
        try:
            top = int(args[i + 1])
        except (IndexError, ValueError):
            fail("--top needs an integer")
        del args[i:i + 2]
    if len(args) != 1:
        fail("usage: darkness.py sky.toml [--top N]")
    sky, slices, ids = load(args[0])
    stars = sky["stars"]
    glimpses = sky.get("glimpses") or {}
    by_id = {s["id"]: s for s in slices}
    out = [f"# Darkness report: {cell_text(sky.get('category', '?'))}", "",
           f"{len(stars)} stars · {len(slices)} slices · {len(glimpses)} glimpses", ""]

    # 1-2. lit sides and fish-water edges
    counts = {}
    out += ["## Slices (heads = lit side by convention)", "",
            "| Slice | Razor | Heads | Tails | H | T | ? | Lit | Edge |",
            "|---|---|---|---|---|---|---|---|---|"]
    fish = {}  # sid -> dark side
    for s in slices:
        sid = s["id"]
        h = sum(side(p, sid) == "H" for p in stars.values())
        t = sum(side(p, sid) == "T" for p in stars.values())
        counts[sid] = (h, t)
        lit = "H" if h > t else "T" if t > h else "split"
        edge = ""
        if h + t >= 2 and (h == 0 or t == 0):
            fish[sid] = "T" if t == 0 else "H"
            edge = "**fish-water**"
        elif h + t >= 4 and min(h, t) == 1:
            edge = "faint (one star dark)"
        if lit == "T":
            edge = (edge + " · " if edge else "") + "lit side is tails: consider swapping"
        out.append(f"| {sid} | {cell_text(s.get('razor', ''))} | {cell_text(s.get('heads', ''))} "
                   f"| {cell_text(s.get('tails', ''))} | {h} | {t} | {len(stars) - h - t} | {lit} | {edge} |")
    out.append("")
    if fish:
        out += ["## Fish-water edges (never-visited sides)", ""]
        for sid, dark in fish.items():
            label = by_id[sid].get("tails" if dark == "T" else "heads", dark)
            out.append(f"- **{sid}** {cell_text(by_id[sid].get('razor', ''))}: every star is on the "
                       f"{'heads' if dark == 'T' else 'tails'} side, so **{cell_text(label)}** is dark sky")
        out.append("")

    # 3. surprising empty cells
    empty = []  # (expected, i, a, j, b)
    for i, j in itertools.combinations(ids, 2):
        both = [p for p in stars.values() if side(p, i) and side(p, j)]
        n = len(both)
        if n < 2:
            continue
        for a in SIDES:
            pa = sum(side(p, i) == a for p in both) / n
            for b in SIDES:
                pb = sum(side(p, j) == b for p in both) / n
                obs = sum(side(p, i) == a and side(p, j) == b for p in both)
                exp = n * pa * pb
                if obs == 0 and exp > 0:  # marginal-zero cells are fish-water, reported above
                    empty.append((exp, i, a, j, b))
    empty.sort(key=lambda e: -e[0])
    empty_set = {(i, a, j, b) for _, i, a, j, b in empty}
    out += ["## Surprising empty cells (expected under independence, observed 0)", ""]
    if empty:
        out += ["| Cell | Means | Expected |", "|---|---|---|"]
        for exp, i, a, j, b in empty[:top]:
            la = by_id[i].get("heads" if a == "H" else "tails", a)
            lb = by_id[j].get("heads" if b == "H" else "tails", b)
            out.append(f"| {i}={a} × {j}={b} | {cell_text(la)} AND {cell_text(lb)} | {exp:.1f} |")
        if len(empty) > top:
            out.append(f"\n{len(empty) - top} more empty cells (use --top).")
    else:
        out.append("none (or too few placements)")
    out.append("")

    # 4. glimpses
    if glimpses:
        rows = []
        for g, gp in glimpses.items():
            best, near = None, []
            for s, sp in stars.items():
                common = [x for x in ids if side(gp, x) and side(sp, x)]
                if not common:
                    continue
                d = sum(side(gp, x) != side(sp, x) for x in common)
                if best is None or d < best:
                    best, near = d, [s]
                elif d == best:
                    near.append(s)
            flips = [x for x, dark in fish.items() if side(gp, x) == dark]
            cells = sum((i, side(gp, i), j, side(gp, j)) in empty_set
                        for i, j in itertools.combinations(ids, 2)
                        if side(gp, i) and side(gp, j))
            unknown = sum(side(gp, x) is None for x in ids)
            if best is None:
                label = "unplaced"
            elif best == 0:
                label = "glare: halo, or a missing slice"
            elif best == 1 and not flips:
                label = "halo?"
            else:
                label = "dark"
            if unknown > len(ids) // 2:
                label += " (mostly unplaced)"
            rows.append(((best if best is not None else -1), len(flips), cells, g, near,
                         flips, unknown, label))
        rows.sort(key=lambda r: (-r[0], -r[1], -r[2], r[3]))
        out += ["## Glimpses (ordered by darkness, not value)", "",
                "| Glimpse | Nearest star | Distance | Fish-water flips | Empty cells | ? | Label |",
                "|---|---|---|---|---|---|---|"]
        for d, _, cells, g, near, flips, unknown, label in rows:
            nearest = ", ".join(near[:3]) + (f" (+{len(near) - 3})" if len(near) > 3 else "")
            out.append(f"| {cell_text(g)} | {cell_text(nearest) or '—'} | {d if d >= 0 else '—'} "
                       f"| {', '.join(flips) or '—'} | {cells} | {unknown} | {label} |")
        out.append("")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv)
