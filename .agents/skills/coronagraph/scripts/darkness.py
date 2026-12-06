#!/usr/bin/env python3
"""coronagraph darkness report. Python 3.11+ standard library only.

Usage:
    python3 darkness.py sky.toml [--top N] [--dark N] [--per-slice K] [--min-side M]
      --top N        cells to list (default 12)
      --dark N       least-visited dark sides to list (default 6)
      --per-slice K  max listed cells that reuse one slice (default 2)
      --min-side M   ignore cells resting on a side with fewer than M stars
                     (default 2 for skies of 30+ stars, else 1)

See example-sky.toml for the input format. Older .json inputs also work.
Placements are "H", "T", or "?". A missing placement counts as "?".
Convention: heads is the lit (crowded) side. The report says so when the
stars actually crowd the tails side.

The report has five parts:
  1. Slices: the lit side and the dark share of each one. Lit isn't good;
     it's just crowded.
  2. Least-visited dark sides, always listed, darkest first, with the stars
     already living there. A side no star visits is a fish-water edge. Big,
     varied skies rarely have one, so observers aim at the least-visited
     sides instead.
  3. Surprising cells: for each pair of slices, (a, b) combinations that are
     empty, or thin (observed at most a quarter of what independence
     predicts, with at least 3 expected). They're ranked by the deficit
     (expected minus observed), with at most K listed cells per slice, so
     one rare slice can't crowd the list. Cells resting on a side with fewer
     than M stars are skipped (one-star artifacts).
  4. Wildcards: stars with 3 or more "?" placements. Resolve them; they blur
     distances.
  5. Glimpses: the nearest star by distance over ALL slices, where a
     mismatch counts 1, a "?" on either side counts 0.5, and a match counts
     0; the rare sides it occupies (dark share of 10% or less); the
     surprising cells it occupies; and a darkness label. Distance 0 means
     the current slices can't tell it from a star: it's a halo, or a slice
     is missing.
"""
import itertools
import json
import sys
import tomllib

SIDES = ("H", "T")
RARE = 0.10


def fail(msg):
    raise SystemExit(f"darkness.py: {msg}")


def cell_text(s):
    return str(s).replace("|", "/")


def num(x):
    return f"{x:g}"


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


def option(args, flag, default):
    if flag not in args:
        return default
    i = args.index(flag)
    try:
        value = int(args[i + 1])
    except (IndexError, ValueError):
        fail(f"{flag} needs an integer")
    del args[i:i + 2]
    return value


def main(argv):
    args = argv[1:]
    top = option(args, "--top", 12)
    ndark = option(args, "--dark", 6)
    per_slice = option(args, "--per-slice", 2)
    min_side = option(args, "--min-side", None)
    if len(args) != 1:
        fail("usage: darkness.py sky.toml [--top N] [--dark N] [--per-slice K] [--min-side M]")
    sky, slices, ids = load(args[0])
    stars = sky["stars"]
    if min_side is None:
        min_side = 2 if len(stars) >= 30 else 1
    glimpses = sky.get("glimpses") or {}
    by_id = {s["id"]: s for s in slices}

    def label(sid, s):
        return by_id[sid].get("heads" if s == "H" else "tails", s)

    out = [f"# Darkness report: {cell_text(sky.get('category', '?'))}", "",
           f"{len(stars)} stars · {len(slices)} slices · {len(glimpses)} glimpses", ""]

    # 1. slices
    dark_of, share, fish = {}, {}, {}
    out += ["## Slices (heads = lit side by convention)", "",
            "| Slice | Razor | Heads | Tails | H | T | ? | Dark share | Edge |",
            "|---|---|---|---|---|---|---|---|---|"]
    for s in slices:
        sid = s["id"]
        h = sum(side(p, sid) == "H" for p in stars.values())
        t = sum(side(p, sid) == "T" for p in stars.values())
        dark = "T" if h >= t else "H"
        dark_of[sid] = dark
        known = h + t
        minority = t if dark == "T" else h
        share[sid] = minority / known if known else None
        edge = ""
        if known >= 2 and minority == 0:
            fish[sid] = dark
            edge = "**fish-water**"
        elif known >= 4 and (minority == 1 or share[sid] <= 0.05):
            edge = "faint"
        elif known >= 4 and share[sid] <= RARE:
            edge = "dim"
        if dark == "H":
            edge = (edge + " · " if edge else "") + "lit side is tails: consider swapping"
        sh = "—" if share[sid] is None else f"{share[sid]:.0%}"
        out.append(f"| {sid} | {cell_text(s.get('razor', ''))} | {cell_text(s.get('heads', ''))} "
                   f"| {cell_text(s.get('tails', ''))} | {h} | {t} | {len(stars) - h - t} | {sh} | {edge} |")
    out.append("")

    # 2. least-visited dark sides
    ranked = sorted((sid for sid in ids if share[sid] is not None), key=lambda x: (share[x], x))
    out += ["## Least-visited dark sides (aim here; fish-water edges first)", "",
            "| Slice | Dark side | Stars there | Share | Who lives there |", "|---|---|---|---|---|"]
    for sid in ranked[:ndark]:
        d = dark_of[sid]
        there = [n for n, p in stars.items() if side(p, sid) == d]
        who = ", ".join(cell_text(n) for n in there[:5]) + (f" (+{len(there) - 5})" if len(there) > 5 else "")
        out.append(f"| {sid} | {cell_text(label(sid, d))} | {len(there)} | {share[sid]:.0%} | {who or '— (fish-water)'} |")
    out.append("")

    # 3. surprising cells (empty or thin), diversified
    cells = []  # (deficit, kind, exp, obs, i, a, j, b)
    side_count = {(x, s): sum(side(p, x) == s for p in stars.values()) for x in ids for s in SIDES}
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
                if exp <= 0:
                    continue  # a marginal is zero: that's a fish-water edge, reported above
                if min(side_count[(i, a)], side_count[(j, b)]) < min_side:
                    continue  # one-star artifact: the cell rests on a side almost nobody occupies
                if obs == 0:
                    cells.append((exp, "empty", exp, obs, i, a, j, b))
                elif exp >= 3 and obs <= exp / 4:
                    cells.append((exp - obs, "thin", exp, obs, i, a, j, b))
    cells.sort(key=lambda c: -c[0])
    cell_set = {(c[4], c[5], c[6], c[7]) for c in cells}
    listed, uses = [], {}
    for c in cells:
        if len(listed) >= top:
            break
        if uses.get(c[4], 0) >= per_slice or uses.get(c[6], 0) >= per_slice:
            continue
        listed.append(c)
        uses[c[4]] = uses.get(c[4], 0) + 1
        uses[c[6]] = uses.get(c[6], 0) + 1
    out += ["## Surprising cells (empty, or thin versus independence)", ""]
    if listed:
        out += ["| Cell | Means | Kind | Observed | Expected |", "|---|---|---|---|---|"]
        for _, kind, exp, obs, i, a, j, b in listed:
            out.append(f"| {i}={a} × {j}={b} | {cell_text(label(i, a))} AND {cell_text(label(j, b))} "
                       f"| {kind} | {obs} | {exp:.1f} |")
        if len(cells) > len(listed):
            out.append(f"\n{len(cells) - len(listed)} more surprising cells (use --top or --per-slice).")
    else:
        out.append("none (or too few placements)")
    out.append("")

    # 4. wildcards
    wild = sorted(((sum(side(p, x) is None for x in ids), n) for n, p in stars.items()), reverse=True)
    wild = [(k, n) for k, n in wild if k >= 3]
    if wild:
        out += ["## Wildcard stars (3+ `?`; resolve them, they blur distances)", "",
                ", ".join(f"{cell_text(n)} ({k})" for k, n in wild), ""]

    # 5. glimpses
    if glimpses:
        rows = []
        for g, gp in glimpses.items():
            best, near = None, []
            for s, sp in stars.items():
                d = 0.0
                for x in ids:
                    a, b = side(gp, x), side(sp, x)
                    d += 0.5 if a is None or b is None else (a != b)
                if best is None or d < best:
                    best, near = d, [s]
                elif d == best:
                    near.append(s)
            rare = [x for x in ids if share[x] is not None and share[x] <= RARE and side(gp, x) == dark_of[x]]
            occ = sum((i, side(gp, i), j, side(gp, j)) in cell_set
                      for i, j in itertools.combinations(ids, 2) if side(gp, i) and side(gp, j))
            unknown = sum(side(gp, x) is None for x in ids)
            if best == 0:
                lab = "glare: halo, or a missing slice"
            elif best <= 1 and not rare:
                lab = "halo?"
            else:
                lab = "dark"
            if unknown > len(ids) // 2:
                lab += " (mostly unplaced)"
            rows.append((best, len(rare), occ, g, near, rare, unknown, lab))
        rows.sort(key=lambda r: (-r[0], -r[1], -r[2], r[3]))
        out += ["## Glimpses (ordered by darkness, not value)", "",
                "| Glimpse | Nearest star | Distance | Rare sides | Cells | ? | Label |",
                "|---|---|---|---|---|---|---|"]
        for d, _, occ, g, near, rare, unknown, lab in rows:
            nearest = ", ".join(near[:3]) + (f" (+{len(near) - 3})" if len(near) > 3 else "")
            out.append(f"| {cell_text(g)} | {cell_text(nearest)} | {num(d)} "
                       f"| {', '.join(rare) or '—'} | {occ} | {unknown} | {lab} |")
        out.append("")
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv)
