#!/usr/bin/env python3
"""Build the post-AME2020 blind set from curated.txt (+ curated_other.txt) and the cached texts.

Run from data/post2020/:  python3 -I scripts/build.py
Writes post2020_masses.csv, post2020_other.csv, properties_long.csv, sources.csv.
Every value is re-found in raw/txt/<arxiv>.txt (within +-6 lines of the curated line);
the quote column is the source text around it, whitespace-collapsed.
"""
import csv, hashlib, math, os, re, sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARDS = os.path.join(HERE, "..", "..")
NUC = os.path.join(CARDS, "data", "measured", "nuclides.csv")

sym2z, ame, gs = {}, {}, {}
for r in csv.DictReader(open(NUC)):
    sym2z[r["element"]] = int(r["Z"])
    if r["kind"] == "ground":
        gs[(int(r["Z"]), int(r["N"]))] = r
        if r["mass_excess_keV"]:
            ame[(int(r["Z"]), int(r["N"]))] = (float(r["mass_excess_keV"]), float(r["mass_excess_unc_keV"] or 0),
                                               r["mass_excess_label"] != "measured")
papers = {r["arxiv"]: r for r in csv.DictReader(open(os.path.join(HERE, "raw/papers.csv")))}
extra = os.path.join(HERE, "raw/papers-extra.csv")
if os.path.exists(extra):
    for r in csv.DictReader(open(extra)):
        papers.setdefault(r["arxiv"], r)


FRIB = "https://www.nndc.bnl.gov/discovery/abstracts/"
MANIFEST = {r["file"]: r["sha256"] for r in csv.DictReader(open(os.path.join(HERE, "raw/manifest.csv")))}


def norm(s):
    return re.sub(r"[\s  ]", "", s.replace("−", "-").replace("–", "-"))


def nuclide(s):
    m = re.fullmatch(r"(\d+)([A-Z][a-z]?)", s.strip())
    A, el = int(m.group(1)), m.group(2)
    Z = sym2z[el]
    return Z, A - Z, A


def find(aid, line, val):
    lines = open(os.path.join(HERE, "raw/txt", aid + ".txt"), errors="replace").read().split("\n")
    target = norm(val)
    best = None
    for d in sorted(range(-6, 7), key=abs):
        i = line - 1 + d
        if not 0 <= i < len(lines):
            continue
        L = lines[i]
        # numbers with optional thousands-space groups, followed by optional (unc)
        ms = list(re.finditer(r"[-−–]?\s?\d+(?:[   ]\d{3})*(?:\.\d+)?", L)) + \
            list(re.finditer(r"[-−–]?\d+(?:\.\d+)?", L))
        for m in ms:
            if norm(m.group(0)) != target:
                continue
            rest = L[m.end():m.end() + 12]
            pm = re.match(r"\s?\((\d+(?:\.\d+)?)\)", rest)
            best = (i, m, pm)
            break
        if best:
            break
    if not best:
        return None
    i, m, pm = best
    unc = None
    if pm:
        par = pm.group(1)
        if "." in par:
            unc = float(par)
        else:
            dec = len(target.split(".")[1]) if "." in target else 0
            unc = int(par) * 10 ** (-dec)
    prev = lines[i - 1].strip() if i > 0 else ""
    nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
    quote = " ".join((prev + " / " + lines[i].strip() + (" / " + nxt if aid.startswith("frib/") else "")).split())
    return i + 1, unc, quote[:500]


def read_curated(path):
    rows, meta = [], {}
    for raw in open(path):
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        if s.startswith("@"):
            p = [x.strip() for x in s[1:].split("|")]
            meta[p[0]] = dict(facility=p[1], technique=p[2], topic=p[3] if len(p) > 3 else "")
            continue
        p = [x.strip() for x in s.split("|")]
        p += [""] * (7 - len(p))
        rows.append(p)
    return rows, meta


def fmt(x):
    return "" if x is None else (f"{x:.6g}" if abs(x) < 1e6 else f"{x:.10g}")


def main():
    rows, meta = read_curated(os.path.join(HERE, "curated.txt"))
    out, errors = [], []
    for aid, nucl, line, val, unc_o, flags, note in rows:
        Z, N, A = nuclide(nucl)
        f = find(aid, int(line), val)
        if not f:
            errors.append(f"NOT FOUND {aid} {nucl} L{line} {val}")
            continue
        ln, unc, quote = f
        if unc_o:
            unc = float(unc_o)
        if unc is None:
            errors.append(f"NO UNC {aid} {nucl} L{line} {val}")
            continue
        v = float(norm(val))
        if "negative_sign_split_across_lines" in flags:
            v = -v
        if "raw_unit=MeV" in flags:
            v, unc = v * 1000, unc * 1000
        card = f"nuc-{Z}-{N}"
        am = ame.get((Z, N))
        fl = [x for x in flags.split(";") if x]
        if am:
            d = v - am[0]
            if (not am[2]) and abs(d) <= 0.25 * max(unc, am[1]) and am[1] <= 1.3 * unc:
                fl.append("likely_in_ame2020")
        else:
            d = None
            fl.append("not_in_ame2020")
        pm = papers.get(aid, {})
        mt = meta.get(aid, {})
        if aid.startswith("frib/"):
            pm = dict(journal_ref=mt.get("topic", ""), published=mt.get("topic", "")[-5:-1])
        out.append(dict(card_id=card, nuclide=nucl, Z=Z, N=N, A=A, property="mass_excess", value=fmt(v), unc=fmt(unc),
                        unit="keV", ame2020_value=fmt(am[0]) if am else "", ame2020_unc=fmt(am[1]) if am else "",
                        ame2020_estimated=("1" if am[2] else "0") if am else "",
                        new_minus_ame2020_keV=fmt(round(d, 2)) if d is not None else "",
                        z_vs_ame2020=fmt(round(d / math.hypot(unc, am[1]), 2)) if am and math.hypot(unc, am[1]) > 0 else "",
                        arxiv=aid, doi=pm.get("doi", ""), journal_ref=pm.get("journal_ref", ""),
                        published=pm.get("published", ""), facility=mt.get("facility", ""),
                        technique=mt.get("technique", ""), flags=";".join(fl), note=note,
                        txt_line=ln, quote=quote))
    for e in errors:
        print(e, file=sys.stderr)
    # choose one value per card for scoring: smallest unc among rows not flagged likely_in_ame2020/isomer
    best = {}
    for r in out:
        k = r["card_id"]
        if {"superseded", "isomer_misassigned", "gs_isomer_mixture"} & set(r["flags"].split(";")):
            continue
        if k not in best or float(r["unc"]) < float(best[k]["unc"]):
            best[k] = r
    for r in out:
        r["scoring_pick"] = "1" if best.get(r["card_id"]) is r else "0"
    cols = list(out[0].keys())
    with open(os.path.join(HERE, "post2020_masses.csv"), "w", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=cols)
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (r["Z"], r["N"], r["published"])))
    print(len(out), "mass rows;", len(best), "nuclides;", len(errors), "errors")
    return out


def other():
    path = os.path.join(HERE, "curated_other.txt")
    rows, meta = [], {}
    for raw in open(path):
        t = raw.strip()
        if not t or t.startswith("#"):
            continue
        p = [x.strip() for x in t[1:].split("|")] if t.startswith("@") else [x.strip() for x in t.split("|")]
        if t.startswith("@"):
            meta[p[0]] = dict(facility=p[1], technique=p[2], topic=p[3] if len(p) > 3 else "")
            continue
        p += [""] * (9 - len(p))
        rows.append(p)
    radii = {}
    for r in csv.DictReader(open(NUC)):
        if r["kind"] == "ground" and r["charge_radius_fm"]:
            radii[(int(r["Z"]), int(r["N"]))] = (float(r["charge_radius_fm"]), float(r["charge_radius_unc_fm"] or 0))
    out, errors = [], []
    for aid, nucl, prop, line, val, unc_o, unit, flags, note in rows:
        Z, N, A = nuclide(nucl)
        f = find(aid, int(line), val)
        if not f:
            errors.append(f"NOT FOUND {aid} {nucl} {prop} L{line} {val}")
            continue
        ln, unc, quote = f
        if unc_o:
            unc = float(unc_o)
        if unc is None:
            errors.append(f"NO UNC {aid} {nucl} L{line} {val}")
            continue
        v = float(norm(val))
        fl = [x for x in flags.split(";") if x]
        scale = {"raw_unit=ms": 1e-3, "raw_unit=us": 1e-6, "raw_unit=ns": 1e-9, "raw_unit=h": 3600.0,
                 "raw_unit=min": 60.0, "raw_unit=MeV": 1000.0}
        k = 1.0
        for t in fl:
            k *= scale.get(t, 1.0)
        neg = -1.0 if "negated_decay_energy" in fl else 1.0
        v = neg * v * k
        unc = unc * k
        fl = [f"{t.split('=')[0]}={float(t.split('=')[1]) * k:.6g}" if t.startswith(("unc_plus=", "unc_minus=")) else t for t in fl]
        flags = ";".join(fl)
        g = gs.get((Z, N), {})
        if prop == "charge_radius":
            ref = radii.get((Z, N))
            refv, refu, refsrc = (ref[0], ref[1], "radii-angeli-marinova-2013") if ref else ("", "", "")
        elif prop == "half_life":
            refv, refu, refsrc = g.get("half_life_s", ""), g.get("half_life_unc_s", ""), "nubase2020"
            if refv != "" and g.get("half_life_label") != "measured":
                refsrc = "nubase2020 (estimate #)"
        else:
            refv = refu = refsrc = ""
        pm = papers.get(aid, {})
        mt = meta.get(aid, {})
        if aid.startswith("frib/"):
            pm = dict(journal_ref=mt.get("topic", ""), published=mt.get("topic", "")[-5:-1])
        out.append(dict(card_id=f"nuc-{Z}-{N}", nuclide=nucl, Z=Z, N=N, A=A, property=prop, value=fmt(v), unc=fmt(unc),
                        unit=unit, prior_value=fmt(float(refv)) if refv != "" else "", prior_unc=fmt(float(refu)) if refu != "" else "",
                        prior_source=refsrc if refv != "" else "",
                        arxiv=aid, doi=pm.get("doi", ""), journal_ref=pm.get("journal_ref", ""), published=pm.get("published", ""),
                        facility=mt.get("facility", ""), technique=mt.get("technique", ""),
                        flags=";".join([x for x in flags.split(";") if x] + ([] if refv != "" else [f"new_{prop}"])),
                        note=note, txt_line=ln, quote=quote))
    for e in errors:
        print(e, file=sys.stderr)
    with open(os.path.join(HERE, "post2020_other.csv"), "w", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(sorted(out, key=lambda r: (r["property"], r["Z"], r["N"], r["published"])))
    print(len(out), "other rows;", len(errors), "errors")
    return out


def long_format(masses, others):
    """Schema section 3 long format, label measured (banana), flag post_ame2020."""
    cols = ["card_id", "property", "value", "unc", "unit", "label", "source_id", "note_id", "flags", "raw",
            "ref", "ref_url", "ref_year"]
    rows, sources = [], {}
    for r in masses + others:
        frib = r["arxiv"].startswith("frib/")
        sid = ("post2020:frib-discovery:" + r["arxiv"][5:]) if frib else "post2020:arXiv:" + r["arxiv"]
        pen = "Penning" in r["technique"]
        note = {"mass_excess": "penning-trap-mass" if pen else "", "charge_radius": "charge-radius",
                "half_life": "half-life"}.get(r["property"], "separation-energies" if r["property"].startswith("s_") else "")
        fl = ["post_ame2020", "facility=" + re.sub(r"[;,]", " ", r["facility"]).strip()]
        fl += [x for x in r["flags"].split(";") if x]
        if r["property"] == "mass_excess":
            fl.append("ame2020_estimated" if r["ame2020_estimated"] == "1" else "")
            if r.get("scoring_pick") == "1":
                fl.append("blind_scoring_pick")
        fl = [x for x in fl if x]
        rows.append(dict(card_id=r["card_id"], property=r["property"], value=r["value"], unc=r["unc"], unit=r["unit"],
                         label="measured", source_id=sid, note_id=note, flags=";".join(fl), raw=r["quote"][-160:],
                         ref=(r["journal_ref"] if frib else ("doi:" + r["doi"]) if r["doi"] else "arXiv:" + r["arxiv"]),
                         ref_url=(FRIB + r["arxiv"][5:].replace("-", "/") + ".pdf" if frib else
                                  ("https://doi.org/" + r["doi"]) if r["doi"] else "https://arxiv.org/abs/" + r["arxiv"]),
                         ref_year=(r["journal_ref"] and re.findall(r"\((\d{4})\)", r["journal_ref"])[-1:] or [r["published"][:4]])[0]))
        if sid not in sources:
            sha = MANIFEST.get("pdf/" + r["arxiv"] + ".pdf", "")
            if frib:
                p = dict(title="FRIB Discovery of Nuclides Project abstract (quotes " + r["journal_ref"] + ")",
                         journal_ref=r["journal_ref"], published=r["published"])
            p = p if frib else papers.get(r["arxiv"], {})
            sources[sid] = dict(source_id=sid,
                                citation=f"{p.get('title', '')} ({r['facility']}); {p.get('journal_ref', '') or 'arXiv preprint'}",
                                url=(FRIB + r["arxiv"][5:].replace("-", "/") + ".pdf") if frib else "https://arxiv.org/abs/" + r["arxiv"],
                                edition=p.get("published", ""),
                                retrieved="2026-12-07", sha256=sha, notes=f"raw/pdf/{r['arxiv']}.pdf; doi {p.get('doi', '')}")
    with open(os.path.join(HERE, "properties_long.csv"), "w", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(HERE, "sources.csv"), "w", newline="") as fo:
        w = csv.DictWriter(fo, fieldnames=["source_id", "citation", "url", "edition", "retrieved", "sha256", "notes"])
        w.writeheader()
        w.writerows(sorted(sources.values(), key=lambda r: r["source_id"]))
    print(len(rows), "long rows;", len(sources), "sources")


if __name__ == "__main__":
    m = main()
    o = other()
    long_format(m, o)
