#!/usr/bin/env python3
"""Parse cached raw files in ../raw/ into tidy CSVs in ../ (data/atomic/).

Usage: python3 -I scripts/parse.py
Never invents values: anything that does not parse cleanly goes to parse_errors.csv.
Values are kept as the decimal strings the source printed; the only arithmetic is
the exact decimal shift mole fraction -> percent for isotopic_abundance.
"""
import csv, glob, gzip, html, os, re
from decimal import Decimal

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath(os.path.join(HERE, ".."))
RAW = os.path.join(OUT, "raw")
N_LEVELS = 5  # first levels kept per neutral atom

LONG_COLS = ["card_id", "property", "value", "unc", "unit", "label", "source_id", "note_id", "flags", "raw"]
errors = []
long_rows = []


def err(source_file, locator, raw, problem):
    errors.append(dict(source_file=source_file, locator=locator, raw=raw, problem=problem))


def emit(card_id, prop, value, unc, unit, label, source_id, flags=(), raw="", note_id=""):
    assert value != "" and value is not None
    long_rows.append(dict(card_id=card_id, property=prop, value=value, unc=unc or "", unit=unit,
                          label=label, source_id=source_id, note_id=note_id,
                          flags=";".join(f for f in flags if f), raw=raw))


def excel_cell(s):
    """ASD CSV wraps every cell as ="..." to stop spreadsheets reformatting it."""
    s = s.strip()
    if s.startswith('="') and s.endswith('"'):
        return s[2:-1]
    return s


DEC = re.compile(r"^-?\d+(\.\d*)?([eE][-+]?\d+)?$")


def paren_unc(s):
    """'1.00782503223(9)' -> ('1.00782503223', '0.00000000009', estimated?).
    Returns None if the string does not have that shape."""
    m = re.fullmatch(r"(\d+)(?:\.(\d+))?\((\d+)(#?)\)", s)
    if not m:
        return None
    ip, fp, u, hsh = m.groups()
    val = ip + ("." + fp if fp is not None else "")
    nd = len(fp) if fp else 0
    uq = Decimal(u).scaleb(-nd)
    return val, format(uq, "f"), bool(hsh)


# ---------------------------------------------------------------- ionization energies
def parse_ie():
    src = "raw/ie_H-Ds.csv"
    cm = {}
    with open(os.path.join(RAW, "ie_H-Ds_cm-1.csv"), newline="", encoding="utf-8") as f:
        for i, r in enumerate(csv.reader(f)):
            if r and r[0].startswith('="'):
                c = [excel_cell(x) for x in r]
                cm[(c[0], c[2])] = (c[10], c[12])
    rows = []
    with open(os.path.join(RAW, "ie_H-Ds.csv"), newline="", encoding="utf-8") as f:
        rd = csv.reader(f)
        header = next(rd)
        for lineno, r in enumerate(rd, start=2):
            if not r or not r[0].startswith('="'):
                continue  # footnotes
            c = [excel_cell(x) for x in r]
            if r[-1] == "":
                c = c[:-1]
            if len(c) != 14:
                err(src, f"line {lineno}", ",".join(r), f"expected 14 columns, got {len(c)}")
                continue
            (z, spname, charge, elname, seq, shells, conf, glevel, ionlevel,
             pre, energy, suf, unc, refs) = c
            try:
                Z = int(z); q = int(charge)
            except ValueError:
                err(src, f"line {lineno}", ",".join(r), "Z or charge not an integer"); continue
            sym = spname.split(" ")[0]
            if (pre, suf) == ("", ""):
                kind = "measured"
            elif (pre, suf) == ("[", "]"):
                kind = "semiempirical"
            elif (pre, suf) == ("(", ")"):
                kind = "theoretical"
            else:
                err(src, f"line {lineno}", ",".join(r), f"unknown bracket pair {pre!r}{suf!r}"); continue
            if energy and not DEC.match(energy):
                err(src, f"line {lineno}", ",".join(r), f"energy not decimal: {energy!r}"); continue
            if unc and not DEC.match(unc):
                err(src, f"line {lineno}", ",".join(r), f"uncertainty not decimal: {unc!r}"); continue
            e_cm, u_cm = cm.get((z, charge), ("", ""))
            rows.append(dict(Z=Z, element=sym, element_name=elname, spectrum=spname, ion_charge=q,
                             isoelectronic_sequence=seq, ground_shells=shells, ground_config=conf,
                             ground_level=glevel, ionized_level=ionlevel,
                             ionization_energy_eV=energy, unc_eV=unc,
                             ionization_energy_cm1=e_cm, unc_cm1=u_cm,
                             value_kind=kind if energy else "", asd_bracket=(pre + suf) if energy else "",
                             refs=refs))
    cols = list(rows[0].keys())
    with open(os.path.join(OUT, "ionization_energies.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)

    for r in rows:
        Z, q = r["Z"], r["ion_charge"]
        spectrum_cards = [f"atom-{Z}"] if q == 0 else [f"ion-{Z}-q{q}"]
        refs = "asd_ref=" + r["refs"] if r["refs"] else ""
        if r["ionization_energy_eV"]:
            kind = r["value_kind"]
            label = "measured" if kind == "measured" else "conventional"
            flags = [kind if kind != "measured" else "", refs,
                     "unc_unknown" if not r["unc_eV"] else ""]
            raw = f'{r["asd_bracket"][:1]}{r["ionization_energy_eV"]}{r["asd_bracket"][1:]} eV'
            # element card: n-th ionization energy, n = charge + 1
            emit(f"atom-{Z}", f"ionization_energy[{q + 1}]", r["ionization_energy_eV"], r["unc_eV"], "eV",
                 label, "nist-asd-ie", flags, raw, "nist-asd-ionization-energy")
            # ion card (q >= 1) gets its own first ionization energy
            if q >= 1:
                emit(f"ion-{Z}-q{q}", "ionization_energy[1]", r["ionization_energy_eV"], r["unc_eV"], "eV",
                     label, "nist-asd-ie", flags + [f"same_value_as=atom-{Z}:ionization_energy[{q + 1}]"],
                     raw, "nist-asd-ionization-energy")
        for card in spectrum_cards:
            if r["ground_config"]:
                emit(card, "electron_configuration", r["ground_config"], "", "", "conventional", "nist-asd-ie",
                     ["asd_largest_eigenvector_component"], r["ground_config"], "nist-asd-ground-level")
            if r["ground_level"]:
                emit(card, "ground_term", r["ground_level"], "", "", "conventional", "nist-asd-ie",
                     ["asd_notation", "asd_largest_eigenvector_component"], r["ground_level"], "nist-asd-ground-level")
    return rows


# ---------------------------------------------------------------- isotopic compositions
def parse_compositions():
    src = "raw/nist_compositions_all.html"
    text = open(os.path.join(RAW, "nist_compositions_all.html"), encoding="utf-8", errors="replace").read()
    text = html.unescape(re.sub(r"<[^>]+>", "\n", text)).replace("\xa0", " ")
    blocks = re.findall(r"Atomic Number = (.*?)\n\s*Atomic Symbol = (.*?)\n\s*Mass Number = (.*?)\n"
                        r"\s*Relative Atomic Mass = (.*?)\n\s*Isotopic Composition = (.*?)\n"
                        r"\s*Standard Atomic Weight = (.*?)\n\s*Notes = (.*?)\n", text)
    n_headers = text.count("Atomic Number =")
    if n_headers != len(blocks):
        err(src, "whole file", "", f"{n_headers} 'Atomic Number' headers but {len(blocks)} complete blocks")
    rows, saw = [], {}
    for z, sym, a, mass, comp, saw_txt, notes in blocks:
        z, sym, a, mass, comp, saw_txt, notes = (x.strip() for x in (z, sym, a, mass, comp, saw_txt, notes))
        loc = f"Z={z} A={a}"
        try:
            Z, A = int(z), int(a)
        except ValueError:
            err(src, loc, "", "Z or A not integer"); continue
        N = A - Z
        pm = paren_unc(mass) if mass else None
        if mass and pm is None:
            err(src, loc, mass, "relative atomic mass not in value(unc) form")
        pc = None
        if comp:
            pc = paren_unc(comp)
            if pc is None and DEC.match(comp):
                pc = (comp, "", False)  # exact value, e.g. '1' for monoisotopic
            if pc is None:
                err(src, loc, comp, "isotopic composition not parseable")
        rows.append(dict(Z=Z, symbol=sym, A=A, N=N,
                         relative_atomic_mass=pm[0] if pm else "", relative_atomic_mass_unc=pm[1] if pm else "",
                         mass_from_systematics="yes" if pm and pm[2] else "",
                         isotopic_composition=pc[0] if pc else "", isotopic_composition_unc=pc[1] if pc else "",
                         nist_standard_atomic_weight=saw_txt, notes=notes,
                         raw_mass=mass, raw_composition=comp))
        saw.setdefault(Z, (saw_txt, notes))
        if pc:
            v = format(Decimal(pc[0]).scaleb(2).normalize(), "f")
            u = format(Decimal(pc[1]).scaleb(2).normalize(), "f") if pc[1] else ""
            # NIST/SIAM: the (u) covers the range of probable natural variation plus
            # experimental error, so it is not a 1-sigma; carry it in flags.
            emit(f"atom-{Z}-{N}", "isotopic_abundance", v, "", "%", "measured", "nist-isotopic-compositions",
                 ["raw_unit=mole_fraction", f"range_unc={u}" if u else "",
                  ("nist_notes=" + notes.replace(";", ",")) if notes else ""],
                 comp, "isotopic-composition")
    cols = list(rows[0].keys())
    with open(os.path.join(OUT, "isotopic_compositions.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    return rows, saw


# ---------------------------------------------------------------- CIAAW standard atomic weights
def parse_ciaaw_table(fname):
    src = "raw/" + fname
    t = open(os.path.join(RAW, fname), encoding="utf-8", errors="replace").read()
    out = {}
    for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", t, flags=re.S):
        cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).replace("\xa0", " ").strip()
                 for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, flags=re.S)]
        if len(cells) < 4 or not cells[0].isdigit():
            continue
        Z = int(cells[0])
        out[Z] = dict(symbol=cells[1], name=cells[2], raw=cells[3],
                      notes=",".join(ch for ch in "".join(cells[4:]) if not ch.isspace()))
    if len(out) != 118:
        err(src, "table", "", f"expected 118 element rows, got {len(out)}")
    return out


def interpret_aw(raw):
    s = raw.replace(" ", "").replace(" ", "")
    if s in ("—", "-", "–", ""):
        return dict(kind="none")
    m = re.fullmatch(r"\[(\d+\.\d+),(\d+\.\d+)\]", s)
    if m:
        return dict(kind="interval", lo=m.group(1), hi=m.group(2))
    m = re.fullmatch(r"(\d+\.\d+)±(\d+\.\d+)", s)
    if m:  # abridged table prints 'x ± y'
        return dict(kind="value", value=m.group(1), unc=m.group(2))
    p = paren_unc(s)
    if p and not p[2]:
        return dict(kind="value", value=p[0], unc=p[1])
    if DEC.match(s):
        return dict(kind="value", value=s, unc="")
    return dict(kind="error")


def parse_weights(nist_saw):
    full = parse_ciaaw_table("ciaaw_atomic_weights.html")
    abr = parse_ciaaw_table("ciaaw_abridged.html")
    rows = []
    for Z in sorted(full):
        f, a = full[Z], abr.get(Z, {})
        fi, ai = interpret_aw(f["raw"]), interpret_aw(a.get("raw", ""))
        if fi["kind"] == "error":
            err("raw/ciaaw_atomic_weights.html", f"Z={Z}", f["raw"], "standard atomic weight not parseable")
        if a and ai["kind"] == "error":
            err("raw/ciaaw_abridged.html", f"Z={Z}", a["raw"], "abridged atomic weight not parseable")
        ns = nist_saw.get(Z, ("", ""))
        rows.append(dict(Z=Z, symbol=f["symbol"], element=f["name"], ciaaw_raw=f["raw"], ciaaw_kind=fi["kind"],
                         value=fi.get("value", ""), unc=fi.get("unc", ""),
                         interval_low=fi.get("lo", ""), interval_high=fi.get("hi", ""), ciaaw_notes=f["notes"],
                         abridged_raw=a.get("raw", ""), abridged_value=ai.get("value", ""), abridged_unc=ai.get("unc", ""),
                         abridged_interval_low=ai.get("lo", ""), abridged_interval_high=ai.get("hi", ""),
                         nist_compositions_raw=ns[0], nist_compositions_notes=ns[1]))
        flags = ["ciaaw_notes=" + f["notes"] if f["notes"] else ""]
        if fi["kind"] == "value":
            # CIAAW's (u) is not a 1-sigma: values of normal materials lie in value +- u "with
            # great certitude". Keep it out of the 1-sigma column and carry it in flags.
            emit(f"atom-{Z}", "atomic_weight", fi["value"], "", "u", "measured", "ciaaw-saw-2021-2024",
                 flags + [f"ciaaw_unc={fi['unc']}" if fi["unc"] else ""], f["raw"], "standard-atomic-weight")
        elif fi["kind"] == "interval":
            for which, v in (("lower", fi["lo"]), ("upper", fi["hi"])):
                emit(f"atom-{Z}", f"atomic_weight[interval_{which}]", v, "", "u", "measured",
                     "ciaaw-saw-2021-2024", flags + ["interval_bound"], f["raw"], "standard-atomic-weight")
        if ai.get("kind") == "value":
            emit(f"atom-{Z}", "atomic_weight[abridged]", ai["value"], "", "u", "measured", "ciaaw-saw-2021-2024",
                 [f"ciaaw_unc={ai['unc']}" if ai["unc"] else "", "abridged_5_digits"], a["raw"],
                 "standard-atomic-weight")
    cols = list(rows[0].keys())
    with open(os.path.join(OUT, "atomic_weights.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    return rows


# ---------------------------------------------------------------- first levels of neutral atoms
def parse_levels():
    rows = []
    for path in sorted(glob.glob(os.path.join(RAW, "levels", "levels_*_I.csv.gz"))):
        name = os.path.basename(path)
        src = "raw/levels/" + name
        m = re.match(r"levels_(\d+)_([A-Za-z]+)_I\.csv\.gz", name)
        Z, sym = int(m.group(1)), m.group(2)
        body = gzip.open(path, "rt", encoding="utf-8", errors="replace").read()
        if not body.startswith("Configuration"):
            msg = re.sub(r"<[^>]+>", " ", body)
            msg = re.sub(r"\s+", " ", html.unescape(msg)).strip()[:200]
            err(src, f"Z={Z}", msg, "no level table returned")
            continue
        rd = csv.reader(body.splitlines())
        header = [h.strip() for h in next(rd)]
        k = 0
        for lineno, r in enumerate(rd, start=2):
            if k >= N_LEVELS:
                break
            if not r or not r[0].startswith('="'):
                continue
            c = dict(zip(header, (excel_cell(x) for x in r)))
            if c.get("Term", "") == "Limit":
                continue  # ionization limit row (next ion's ground), not a level of this atom
            lev = c.get("Level (cm-1)", "")
            pre, suf = c.get("Prefix", ""), c.get("Suffix", "")
            conf = c.get("Configuration", "")
            if not DEC.match(lev or "x"):
                # limit rows, blank or annotated energies: record and skip
                # stop: later levels would get a misleading index k
                err(src, f"line {lineno}", ",".join(r), f"level energy not a plain decimal: {lev!r}; stopped this atom")
                break
            k += 1
            kind = {("", ""): "measured", ("[", "]"): "semiempirical", ("(", ")"): "theoretical"}.get((pre, suf))
            if kind is None:
                # e.g. '+x': level system not connected to the ground level (unknown offset x).
                # Stop so that index k stays "k-th level above ground in ASD order".
                err(src, f"line {lineno}", ",".join(r), f"unknown bracket pair {pre!r}{suf!r}; stopped this atom"); break
            row = dict(Z=Z, element=sym, spectrum=f"{sym} I", index=k, configuration=conf,
                       term=c.get("Term", ""), J=c.get("J", ""), g=c.get("g", ""),
                       level_cm1=lev, unc_cm1=c.get("Uncertainty (cm-1)", ""), value_kind=kind,
                       lande_g=c.get("Lande", ""), leading_percentages=c.get("Leading percentages", "").strip(),
                       ref=c.get("Reference", ""))
            rows.append(row)
            label = "measured" if kind == "measured" else "conventional"
            fl = [kind if kind != "measured" else "", "asd_ref=" + row["ref"] if row["ref"] else ""]
            card = f"atom-{Z}"
            if k > 1:  # level 1 is the ground level, 0 by definition: not a measurement
              emit(card, f"atomic_level_energy[{k}]", lev, row["unc_cm1"], "cm-1", label, "nist-asd-levels",
                   fl + ([] if row["unc_cm1"] else ["unc_unknown"]), f"{pre}{lev}{suf}", "nist-asd-levels")
            desc = " ".join(x for x in (conf, row["term"], ("J=" + row["J"]) if row["J"] else "") if x)
            emit(card, f"atomic_level_designation[{k}]", desc, "", "", "conventional", "nist-asd-levels",
                 ["asd_notation", "asd_largest_eigenvector_component"], desc, "nist-asd-levels")
    if rows:
        cols = list(rows[0].keys())
        with open(os.path.join(OUT, "neutral_atom_levels.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, cols, lineterminator="\n"); w.writeheader(); w.writerows(rows)
    return rows


def write_sources():
    man = {}
    with open(os.path.join(RAW, "manifest.csv"), newline="") as f:
        for r in csv.DictReader(f):
            man[r["file"]] = r
    def m(fn, k):
        return man.get(fn, {}).get(k, "")
    srcs = [
        dict(source_id="nist-asd-ie",
             citation="Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra Database (ver. 5.12), Ionization Energies. DOI 10.18434/T4W30F",
             url=m("ie_H-Ds.csv", "url"), edition="ASD 5.12", retrieved=m("ie_H-Ds.csv", "retrieved_utc"),
             sha256=m("ie_H-Ds.csv", "sha256"),
             notes="eV output; cm-1 copy in raw/ie_H-Ds_cm-1.csv. [ ]=semi-empirical, ( )=theoretical/not from evaluated experiment"),
        dict(source_id="nist-asd-levels",
             citation="Kramida, A., Ralchenko, Yu., Reader, J., and NIST ASD Team (2024). NIST Atomic Spectra Database (ver. 5.12), Energy Levels. DOI 10.18434/T4W30F",
             url="https://physics.nist.gov/cgi-bin/ASD/energy1.pl (one query per neutral spectrum; see raw/manifest.csv)",
             edition="ASD 5.12", retrieved=m("levels/levels_001_H_I.csv.gz", "retrieved_utc"), sha256="per file in raw/manifest.csv",
             notes=f"first {N_LEVELS} levels per neutral atom, cm-1"),
        dict(source_id="nist-isotopic-compositions",
             citation="Coursey, J.S., Schwab, D.J., Tsai, J.J., and Dragoset, R.A., Atomic Weights and Isotopic Compositions (NIST Standard Reference Database 144), NIST PML",
             url=m("nist_compositions_all.html", "url"), edition="online, retrieved date",
             retrieved=m("nist_compositions_all.html", "retrieved_utc"), sha256=m("nist_compositions_all.html", "sha256"),
             notes="representative isotopic compositions (IUPAC SIAM/CIAAW); relative atomic masses are AME-based"),
        dict(source_id="ciaaw-saw-2021-2024",
             citation="CIAAW Standard Atomic Weights table (based on Prohaska et al., Pure Appl. Chem. 94, 573 (2022) 'Standard atomic weights of the elements 2021', with 2024 revisions for Gd, Lu, Zr)",
             url=m("ciaaw_atomic_weights.html", "url"), edition="2021 + 2024 revisions",
             retrieved=m("ciaaw_atomic_weights.html", "retrieved_utc"), sha256=m("ciaaw_atomic_weights.html", "sha256"),
             notes="interval [a,b] for elements with natural variation; value(u) otherwise; u is not a 1-sigma"),
    ]
    with open(os.path.join(OUT, "sources.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["source_id", "citation", "url", "edition", "retrieved", "sha256", "notes"], lineterminator="\n")
        w.writeheader(); w.writerows(srcs)


def main():
    ie = parse_ie()
    comp, saw = parse_compositions()
    aw = parse_weights(saw)
    lv = parse_levels()
    write_sources()
    with open(os.path.join(OUT, "properties_long.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, LONG_COLS, lineterminator="\n"); w.writeheader(); w.writerows(long_rows)
    with open(os.path.join(OUT, "parse_errors.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, ["source_file", "locator", "raw", "problem"], lineterminator="\n")
        w.writeheader(); w.writerows(errors)
    print(f"ie rows {len(ie)}; isotopes {len(comp)}; weights {len(aw)}; levels {len(lv)}; "
          f"long rows {len(long_rows)}; parse errors {len(errors)}")


if __name__ == "__main__":
    main()
