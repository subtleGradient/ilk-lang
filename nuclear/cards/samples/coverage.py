#!/usr/bin/env python3
"""Coverage of the dossier deck over the sampler's population, and the "hole boost" reweighting.

Stdlib only. Usage (from the repo root):

    python3 -B nuclear/cards/samples/coverage.py          # (re)write samples/coverage.md
    python3 -B nuclear/cards/samples/sample.py --seed S --n 10 --boost-holes 3

The same functions are used by sample.py --boost-holes, so coverage.md documents exactly
the multipliers the next boosted draw will use (for the dossiers present at that moment).
"""
import csv
import glob
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sample as S  # noqa: E402

DOSSIERS = os.path.join(HERE, "..", "dossiers")

Z_BANDS = [(0, 8, "Z 0–8"), (9, 20, "Z 9–20"), (21, 50, "Z 21–50"), (51, 82, "Z 51–82"),
           (83, 103, "Z 83–103"), (104, 118, "Z 104–118"), (119, 999, "Z ≥ 119")]
SIDES = [(-999, -10, "far p-rich (ΔN ≤ −10)"), (-9, -4, "p-rich (−9…−4)"), (-3, 3, "valley (−3…+3)"),
         (4, 9, "n-rich (+4…+9)"), (10, 999, "far n-rich (ΔN ≥ +10)")]
ION_CLASSES = ["negative", "q 1–3", "q 4 … Z−3", "He-like", "H-like", "bare"]


def valley_n(pop):
    """N of the most existence-weighted known nuclide per Z (stable or longest-lived)."""
    best = {}
    for cid, label, w, note in pop["nuclide_known"]:
        z, n = S.nz_from_id(cid)
        if z not in best or w > best[z][0]:
            best[z] = (w, n)
    return {z: n for z, (w, n) in best.items()}


def region(z, n, vn):
    v = vn.get(z, int(round(1.5 * z)))
    dn = n - v
    zb = next(lbl for lo, hi, lbl in Z_BANDS if lo <= z <= hi)
    sd = next(lbl for lo, hi, lbl in SIDES if lo <= dn <= hi)
    return zb, sd


def ion_class(z, q):
    if q < 0:
        return "negative"
    if q == z:
        return "bare"
    if q == z - 1:
        return "H-like"
    if q == z - 2:
        return "He-like"
    return "q 1–3" if q <= 3 else "q 4 … Z−3"


def card_key(cid, vn):
    """Coverage cell for a card id: ('region', zb, side) | ('ion', class) | ('ryd', Z) | ('hand', id)."""
    p = cid.split("-")
    if p[0] == "nuc":
        z, n = int(p[1]), int(p[2])
        return ("region",) + region(z, n, vn)
    if p[0] == "ion":
        z = int(p[1])
        qs = p[3][1:]
        q = -int(qs[1:]) if qs.startswith("m") else int(qs)
        return ("ion", ion_class(z, q))
    if p[0] == "atom" and len(p) >= 4 and p[3].startswith("ryd"):
        return ("ryd", int(p[1]))
    return ("hand", cid)


def drawn(before_seed=None):
    """card_id -> (stratum, category) for every card that has a dossier OR appears in a draw log.

    Counting logged draws (not only written dossiers) lets several boosted batches be drawn
    back to back, each seeing the previous ones."""
    have = {os.path.basename(f)[:-3] for f in glob.glob(os.path.join(DOSSIERS, "*.md"))}
    info = {}
    for f in sorted(glob.glob(os.path.join(HERE, "draws-*.csv"))):
        try:
            seed = int(os.path.basename(f)[6:-4])
        except ValueError:
            continue
        if before_seed is not None and seed >= before_seed:
            continue
        with open(f, newline="") as fh:
            rows = [l for l in fh if not l.startswith("#")]
        for r in csv.DictReader(rows):
            stratum = r.get("stratum") or "existence"
            info.setdefault(r["card_id"], (stratum, r["category"]))
    # Ids renamed after drawing (schema migration) are matched by dossier filename only.
    if before_seed is not None:
        # Reproducible mode: only logged draws from earlier seeds count, so a seed replays
        # exactly whatever was drawn or written later.
        return dict(info)
    return {c: info.get(c, ("?", "?")) for c in have | set(info)}


def counts(pop, vn, d):
    cat_n, cell_n = {}, {}
    for cid, (stratum, cat) in d.items():
        cat_n[(stratum, cat)] = cat_n.get((stratum, cat), 0) + 1
        k = card_key(cid, vn)
        cell_n[k] = cell_n.get(k, 0) + 1
    return cat_n, cell_n


def boost(pop, sub, cat_w, sub_w, B, before_seed=None):
    """Return boosted copies (pop, sub, cat_w, sub_w) plus the counts used.

    Rules (documented in README.md and coverage.md):
      category/subclass weight  x (1 + B/(1 + dossiers already drawn from it))
      item weight               x (1 + B/(1 + dossiers already in its coverage cell))
      item already in the deck (dossier or logged draw) x 0, i.e. boosted draws are without
      replacement across the whole deck
    B = 0 reproduces the unboosted sampler exactly.
    """
    vn = valley_n(pop)
    d = drawn(before_seed)
    cat_n, cell_n = counts(pop, vn, d)

    def item_mult(cid):
        m = 1.0 + B / (1.0 + cell_n.get(card_key(cid, vn), 0))
        if cid in d:
            m = 0.0
        return m

    pop2 = {c: [(x[0], x[1], x[2] * item_mult(x[0]), x[3]) for x in lst] for c, lst in pop.items()}
    sub2 = {c: [(x[0], x[1], x[2] * item_mult(x[0]), x[3]) for x in lst] for c, lst in sub.items()}
    cat_w2 = {c: w * (1.0 + B / (1.0 + cat_n.get(("existence", c), 0))) for c, w in cat_w.items()}
    sub_w2 = {c: w * (1.0 + B / (1.0 + cat_n.get(("expensive", c), 0))) for c, w in sub_w.items()}
    return pop2, sub2, cat_w2, sub_w2, (cat_n, cell_n, vn, d)


def write_md(B=4.0):
    pop, _ = S.build_population()
    sub = S.build_expensive(pop)
    pop2, sub2, cw2, sw2, (cat_n, cell_n, vn, d) = boost(pop, sub, S.CATEGORY_WEIGHTS, S.EXPENSIVE_SUBCLASS_WEIGHTS, B)
    L = []
    L.append("# Coverage of the dossier deck\n")
    L.append("Generated by [`coverage.py`](coverage.py) from the dossiers in [`../dossiers/`](../dossiers/) and the draw logs `draws-*.csv`. Regenerate after each batch:\n")
    L.append("```sh\npython3 -B nuclear/cards/samples/coverage.py\n```\n")
    L.append("**%d cards drawn (dossiers plus logged draws).** The multipliers below are the ones `sample.py --boost-holes %g` would apply *now*. See [Hole boost](README.md#hole-boost-reweighting) for the rule.\n" % (len(d), B))

    def total_share(lst, mult=None):
        t = sum(x[2] for x in lst)
        return t

    L.append("## By stratum and category\n")
    L.append("| Stratum | Category / subclass | Dossiers | Population (patterns) | Weight now | Boosted weight (B = %g) |" % B)
    L.append("|---|---|---:|---:|---:|---:|")
    for c, w in S.CATEGORY_WEIGHTS.items():
        L.append("| existence | `%s` | %d | %d | %.2f | %.2f |" % (c, cat_n.get(("existence", c), 0), len(pop[c]), w, cw2[c]))
    for c, w in S.EXPENSIVE_SUBCLASS_WEIGHTS.items():
        L.append("| expensive | `%s` | %d | %d | %.2f | %.2f |" % (c, cat_n.get(("expensive", c), 0), len(sub[c]), w, sw2[c]))
    unk = sum(v for k, v in cat_n.items() if k[0] == "?")
    if unk:
        L.append("| ? | id renamed after drawing | %d | | | |" % unk)
    L.append("")

    # Region grid: dossiers per cell and the share of nuclide weight (existence stratum) in it.
    L.append("## Nuclide cards by chart region\n")
    L.append("Rows are Z bands. Columns give ΔN = N − N_valley, where N_valley is the N of the stable or longest-lived isotope of that element (1.5 Z for Z ≥ 119). Cells read `cards / % of sampler nuclide weight`, using known + beyond + isomers in the existence stratum, unboosted. **Bold zero = hole.**\n")
    allnuc = pop["nuclide_known"] + pop["nuclide_beyond"] + pop["isomer"]
    wt = {}
    for cid, label, w, note in allnuc:
        z, n = S.nz_from_id(cid)
        k = region(z, n, vn)
        wt[k] = wt.get(k, 0.0) + w
    tot = sum(wt.values())
    L.append("| Z band | " + " | ".join(s for _, _, s in SIDES) + " |")
    L.append("|---|" + "---:|" * len(SIDES))
    holes = []
    for _, _, zb in Z_BANDS:
        cells = []
        for _, _, sd in SIDES:
            nd = cell_n.get(("region", zb, sd), 0)
            share = 100.0 * wt.get((zb, sd), 0.0) / tot
            if nd == 0 and share >= 0.05:
                holes.append((share, zb, sd))
            cells.append(("**0**" if nd == 0 else str(nd)) + " / %.1f %%" % share)
        L.append("| %s | %s |" % (zb, " | ".join(cells)))
    L.append("")
    holes.sort(reverse=True)
    L.append("**Biggest undrawn regions** by sampler weight: " + "; ".join("%s, %s (%.1f %%)" % (zb, sd, sh) for sh, zb, sd in holes[:8]) + ".\n")

    L.append("## Ions by charge class\n")
    L.append("| Class | Dossiers |")
    L.append("|---|---:|")
    for c in ION_CLASSES:
        nd = cell_n.get(("ion", c), 0)
        L.append("| %s | %s |" % (c, "**0**" if nd == 0 else nd))
    L.append("")

    L.append("## Rydberg elements\n")
    L.append("| Element | Dossiers |")
    L.append("|---|---:|")
    for z, nn, w in S.RYDBERG_ELEMENTS:
        nd = cell_n.get(("ryd", z), 0)
        L.append("| %d%s | %s |" % (z + nn, S.sym(z), "**0**" if nd == 0 else nd))
    L.append("")

    L.append("## Hand-listed categories: undrawn entries\n")
    for title, lst in (("Exotic atoms", S.EXOTIC_ATOMS), ("Antimatter", S.ANTIMATTER), ("Hypernuclei", S.HYPERNUCLEI), ("Anions", S.ANIONS)):
        un = [x for x in lst if x[0] not in d]
        L.append(("- **%s**: %d of %d undrawn: %s." % (title, len(un), len(lst), ", ".join("`%s` (%s)" % (x[0], x[1]) for x in un))) if un else "- **%s**: all %d drawn." % (title, len(lst)))
    for title, lst in (("Cluster states", S.CLUSTER_STATES), ("Metastable atoms", S.METASTABLE)):
        un = [x for x in lst if x[0] not in d]
        L.append(("- **%s**: %d of %d undrawn: %s." % (title, len(un), len(lst), ", ".join("`%s` (%s)" % (x[0], x[1]) for x in un))) if un else "- **%s**: all %d drawn." % (title, len(lst)))
    for title, lst in (("Halo list", S.HALO), ("Shape/isomer list", S.SHAPE)):
        un = [x for x in lst if x[0] not in d]
        L.append(("- **%s**: %d of %d undrawn: %s." % (title, len(un), len(lst), ", ".join("`%s`" % x[0] for x in un))) if un else "- **%s**: all %d drawn." % (title, len(lst)))
    L.append("")
    out = os.path.join(HERE, "coverage.md")
    open(out, "w").write("\n".join(L) + "\n")
    print("wrote", os.path.relpath(out), "-", len(d), "dossiers;", len(holes), "region holes")


if __name__ == "__main__":
    write_md(float(sys.argv[1]) if len(sys.argv) > 1 else 4.0)
