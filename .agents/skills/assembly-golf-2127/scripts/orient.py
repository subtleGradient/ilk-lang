#!/usr/bin/env python3
"""assembly-golf-2127 orientation calculator. Python 3 standard library only.

Usage:
    python3 orient.py scores.json     # or "-" to read stdin

Input (JSON):
    {
      "frame": {"intent": "...", "targets": "...", "cutoff": "late 2026",
                "track": "implementation parity", "landing": "2026-landing"},
      "alternatives": {
        "X": {"label": "short name",
              "ob": ["E3: needs HTTP/9"],          # anachronisms; [] if in bounds
              "vetoes": ["B3"],                     # subset of J2, B3
              "scores": {"R1": 4, "R2": 4, "...": 0, "B3": 1},
              "bites": {"R1": "hand-kept C++ is the only record"}},   # optional
        "Y": {...}
      }
    }

Scores are integers 0-5 (lower is closer to 2127 par), or null / "?" for
unknown. A veto forces its axis to 5. Two alternatives print one comparison.
Three or more print every pair plus a ranking (pairwise wins, then
strong-tier strokes).

Decision order, matching SKILL.md Step 6: bounds, vetoes, dominance,
strong tier (margin 2), lean tier (margin 2), slight (any nonzero total),
parallel.
"""
import itertools
import json
import sys

AXES = [  # id, family, name, confidence
    ("R1", "Recipe", "Intent Primacy", "lean"),
    ("R2", "Recipe", "Faithful Lenses", "lean"),
    ("R3", "Recipe", "Assertion Ledger", "strong"),
    ("J1", "Judge", "Independent Judges", "strong"),
    ("J2", "Judge", "Fitted Evidence", "lean"),
    ("J3", "Judge", "Witnessability", "strong"),
    ("M1", "Machine", "Target Specificity", "strong"),
    ("M2", "Machine", "Budgets and Conservation", "strong"),
    ("M3", "Machine", "Determinism and Authenticity", "strong"),
    ("B1", "Boundary", "Caged Capabilities", "strong"),
    ("B2", "Boundary", "Boring Edges", "strong"),
    ("B3", "Boundary", "Keys and Exit", "lean"),
]
IDS = [a[0] for a in AXES]
CONF = {a[0]: a[3] for a in AXES}
NAME = {a[0]: a[2] for a in AXES}
VETO_AXES = {"J2", "B3"}
MARGIN = 2
MAX_UNKNOWN = 3


def fail(msg):
    raise SystemExit(f"orient.py: {msg}")


def normalize(key, alt):
    raw = alt.get("scores", {})
    extra = set(raw) - set(IDS)
    if extra:
        fail(f"{key}: unknown axes {sorted(extra)}")
    scores = {}
    for ax in IDS:
        v = raw.get(ax)
        if v is None or v == "?":
            scores[ax] = None
        elif isinstance(v, int) and not isinstance(v, bool) and 0 <= v <= 5:
            scores[ax] = v
        else:
            fail(f"{key}.{ax}: score must be an integer 0-5, null, or '?'; got {v!r}")
    vetoes = list(alt.get("vetoes", []))
    bad = set(vetoes) - VETO_AXES
    if bad:
        fail(f"{key}: vetoes must be among {sorted(VETO_AXES)}; got {sorted(bad)}")
    for ax in vetoes:
        scores[ax] = 5
    return {"key": key, "label": alt.get("label", key), "ob": list(alt.get("ob", [])),
            "vetoes": vetoes, "scores": scores, "bites": alt.get("bites", {})}


def compare(a, b):
    """Return the verdict for a vs b. Positive deltas mean `a` is closer to par."""
    sa, sb = a["scores"], b["scores"]
    common = [x for x in IDS if sa[x] is not None and sb[x] is not None]
    unknown = [x for x in IDS if x not in common]
    strong = sum(sb[x] - sa[x] for x in common if CONF[x] == "strong")
    lean = sum(sb[x] - sa[x] for x in common if CONF[x] == "lean")
    res = {"a": a, "b": b, "common": common, "unknown": unknown,
           "strong": strong, "lean": lean, "total": strong + lean,
           "crossed": (abs(strong) >= MARGIN and abs(lean) >= MARGIN
                       and (strong > 0) != (lean > 0)),
           "provisional": len(unknown) > MAX_UNKNOWN or bool(a["ob"] and b["ob"])}

    def decide(winner, rule):
        res["winner"], res["rule"] = winner, rule
        loser = None if winner is None else (b if winner is a else a)
        res["crossings"] = [] if loser is None else [
            x for x in common if loser["scores"][x] < winner["scores"][x]]
        return res

    if bool(a["ob"]) != bool(b["ob"]):
        return decide(b if a["ob"] else a, "bounds")
    if bool(a["vetoes"]) != bool(b["vetoes"]):
        return decide(b if a["vetoes"] else a, "veto")
    a_le = all(sa[x] <= sb[x] for x in common)
    b_le = all(sb[x] <= sa[x] for x in common)
    if a_le != b_le:
        return decide(a if a_le else b, "dominant")
    if abs(strong) >= MARGIN:
        return decide(a if strong > 0 else b, "strong tier")
    if abs(lean) >= MARGIN:
        return decide(a if lean > 0 else b, "lean tier")
    if res["total"]:
        return decide(a if res["total"] > 0 else b, "slight")
    return decide(None, "parallel")


def lead(d, a, b):
    if d == 0:
        return "even"
    return f"{a['key'] if d > 0 else b['key']} by {abs(d)}"


def render(res, frame):
    a, b = res["a"], res["b"]
    sa, sb = a["scores"], b["scores"]
    out = [f"### Assembly Golf 2127: {a['label']} ({a['key']}) vs {b['label']} ({b['key']})", ""]
    if frame:
        keys = ["intent", "targets", "cutoff", "track", "landing"]
        out.append("Frame: " + " · ".join(str(frame[k]) for k in keys if k in frame))
    env = [f"{x['key']} " + (("OB: " + "; ".join(x["ob"])) if x["ob"] else "in bounds")
           for x in (a, b)]
    out += ["Envelope: " + " · ".join(env), ""]
    bites = bool(a["bites"] or b["bites"])
    head = "| Axis | Conf | {} | {} | Closer |".format(a["key"], b["key"])
    out += [head + (" Bite |" if bites else ""),
            "|---|---|---|---|---|" + ("---|" if bites else "")]
    for ax in IDS:
        va, vb = sa[ax], sb[ax]
        cell = lambda v, x: "?" if v is None else f"{v}{' V' if ax in x['vetoes'] else ''}"
        closer = "?" if ax not in res["common"] else lead(vb - va, a, b)
        row = f"| {ax} {NAME[ax]} | {CONF[ax]} | {cell(va, a)} | {cell(vb, b)} | {closer} |"
        if bites:
            row += " {} / {} |".format(a["bites"].get(ax, "—"), b["bites"].get(ax, "—"))
        out.append(row)
    ta = sum(sa[x] for x in res["common"])
    tb = sum(sb[x] for x in res["common"])
    out.append(f"| **Total** (known on both) | | {ta} | {tb} | {lead(tb - ta, a, b)} |"
               + (" |" if bites else ""))
    out.append("")
    vet = [f"{x['key']}: {', '.join(x['vetoes'])}" for x in (a, b) if x["vetoes"]]
    out.append("Vetoes: " + ("; ".join(vet) if vet else "none"))
    out.append(f"Tiers: strong {lead(res['strong'], a, b)} · lean {lead(res['lean'], a, b)}")
    if res["winner"] is None:
        orient = f"{a['key']} ∥ {b['key']} · parallel"
    else:
        w = res["winner"]
        l = b if w is a else a
        orient = f"{w['key']} ≻ {l['key']} · {res['rule']}"
        if res["crossed"]:
            orient += " · crossed (strong and lean tiers disagree)"
        orient += " · crossings: " + (", ".join(res["crossings"]) or "none")
    if res["provisional"]:
        orient += " · PROVISIONAL"
    out.append("Orientation: " + orient)
    gaps = sorted(res["common"], key=lambda x: -abs(sb[x] - sa[x]))
    hinges = [x for x in gaps if sb[x] != sa[x]][:3]
    out.append("Hinge axes: " + (", ".join(hinges) or "none"))
    out.append("Unknowns: " + (", ".join(res["unknown"]) or "none"))
    out.append("Release decision: the user's call; not scored.")
    return "\n".join(out)


def main(argv):
    if len(argv) != 2:
        fail("usage: orient.py scores.json   (or - for stdin)")
    src = sys.stdin if argv[1] == "-" else open(argv[1], encoding="utf-8")
    with src:
        data = json.load(src)
    alts = data.get("alternatives", {})
    if len(alts) < 2:
        fail("need at least two alternatives")
    norm = [normalize(k, v) for k, v in alts.items()]
    frame = data.get("frame", {})
    results = [compare(a, b) for a, b in itertools.combinations(norm, 2)]
    print("\n\n".join(render(r, frame) for r in results))
    if len(norm) > 2:
        wins = {x["key"]: 0 for x in norm}
        for r in results:
            if r["winner"] is not None:
                wins[r["winner"]["key"]] += 1
        strong = {x["key"]: sum(v for k, v in x["scores"].items()
                                if v is not None and CONF[k] == "strong") for x in norm}
        order = sorted(wins, key=lambda k: (-wins[k], strong[k]))
        print("\n### Ranking (pairwise wins, then strong-tier strokes)\n")
        for i, k in enumerate(order, 1):
            print(f"{i}. {k}: {wins[k]} win{'' if wins[k] == 1 else 's'}, "
                  f"strong-tier strokes {strong[k]}")


if __name__ == "__main__":
    main(sys.argv)
