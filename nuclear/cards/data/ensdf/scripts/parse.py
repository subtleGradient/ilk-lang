#!/usr/bin/env python3
"""Turn the raw IAEA LiveChart (ENSDF) cache under raw/ into tidy CSVs.

Inputs : raw/ground_states_all.csv, raw/levels/*.csv, raw/gammas/*.csv,
         ../../build/raw/nubase_4.mas20.txt (read only, for isomer <-> level matching)
Outputs: manifest.csv, levels.csv, gammas.csv, moments.csv, abundances.csv,
         properties_long.csv (shared long format, cards/schema.md section 3),
         nubase_level_map.csv, parse_errors.csv, sources.csv

Rules: values are copied as printed by the source; only unit normalisation
(half-lives to seconds, ENSDF compact half-life uncertainties to absolute) is
computed here. Limits (GT/GE/LT/LE) are never written as values: they go to
*_bound columns and flags. Anything that does not parse goes to parse_errors.csv.
Usage: python3 -I parse.py
"""
import csv, glob, hashlib, json, math, os, re, sys
from decimal import Decimal, InvalidOperation

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW = os.path.join(ROOT, "raw")
NUBASE = os.path.normpath(os.path.join(ROOT, "..", "..", "build", "raw", "nubase_4.mas20.txt"))
# Whole-chart audit of Live Chart decay branches vs NUBASE2020 operators (cards/weird/).
BRANCH_AUDIT = os.path.normpath(os.path.join(ROOT, "..", "..", "weird", "livechart-branch-audit.csv"))
SRC = "iaea-livechart-ensdf"
SRC_NUBASE_MAP = "iaea-livechart-ensdf"
NOTE = "ensdf-livechart"

# time units -> seconds. Year as used by the LiveChart API's own half_life_sec
# (365.2422 d = 31556925.97 s, checked against its output; NUBASE2020 uses the same year).
TUNIT = {"as": Decimal("1e-18"), "fs": Decimal("1e-15"), "ps": Decimal("1e-12"),
         "ns": Decimal("1e-9"), "us": Decimal("1e-6"), "ms": Decimal("1e-3"),
         "s": Decimal(1), "m": Decimal(60), "h": Decimal(3600), "d": Decimal(86400),
         "Y": Decimal("31556925.974592")}
# widths -> T1/2 = hbar ln2 / Gamma ; hbar in eV s (CODATA 2018, exact-derived)
HBAR_EV_S = Decimal("6.582119569e-16")
LN2 = Decimal(2).ln()
WUNIT = {"eV": Decimal(1), "keV": Decimal(1000), "MeV": Decimal(10**6)}
LIMIT = {"GT": "lower_limit", "GE": "lower_limit", "LT": "upper_limit", "LE": "upper_limit"}

errors = []
COVERAGE = {}


def err(table, key, field, raw, why):
    errors.append({"table": table, "key": key, "field": field, "raw": raw, "problem": why})


def dec(s):
    try:
        return Decimal(s)
    except (InvalidOperation, TypeError):
        return None


def fmt(d):
    """Decimal -> compact string with ~10 significant digits, no binary float noise."""
    if d is None:
        return ""
    if d == 0:
        return "0"
    q = format(d.normalize(), "")
    s = "%.10g" % d
    return s if len(s) < len(q) else q


def compact_unc(value, unc):
    """ENSDF compact uncertainty (digits apply to the last printed digits of value)."""
    m = re.fullmatch(r"([+-]?)(\d*)(?:\.(\d*))?(?:[Ee]([+-]?\d+))?", value)
    if not m or not re.fullmatch(r"\d+", unc):
        return None
    decimals = len(m.group(3) or "")
    exp = int(m.group(4) or 0)
    return Decimal(unc).scaleb(exp - decimals)


def read_rows(path):
    """Rows as dicts; the levels table repeats the header 'unc_hl' (compact, then seconds)."""
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.reader(f)
        try:
            head = [c.strip().lower() for c in next(rd)]
        except StopIteration:
            return []
        seen = {}
        keys = []
        for c in head:
            seen[c] = seen.get(c, 0) + 1
            keys.append(c if seen[c] == 1 else f"{c}#{seen[c]}")
        out = []
        for row in rd:
            if not row:
                continue
            if len(row) != len(keys):
                err(os.path.relpath(path, ROOT), "", "", ",".join(row)[:200], f"{len(row)} cells vs {len(keys)} header")
                continue
            out.append(dict(zip(keys, (x.strip() for x in row))))
        return out


def card(z, n, idx=0):
    return f"nuc-{z}-{n}" if int(idx) == 0 else f"nuc-{z}-{n}-L{int(idx)}"


def half_life(r, table, key, unc_s_field):
    """Return dict of normalised half-life columns and flags."""
    hl, op, unc, unit = r["half_life"], r["operator_hl"], r["unc_hl"], r["unit_hl"]
    raw = " ".join(x for x in (op, hl, unit, unc) if x)
    out = {"half_life_raw": raw, "half_life_s": "", "half_life_unc_s": "", "half_life_bound_s": "",
           "half_life_flags": [], "width_keV": "", "width_unc_keV": ""}
    fl = out["half_life_flags"]
    if hl == "":
        return out
    if hl.upper() == "STABLE":
        fl.append("stable")
        return out
    v = dec(hl)
    if v is None:
        err(table, key, "half_life", raw, "half-life value not numeric")
        fl.append("unparsed")
        return out
    if unit in TUNIT:
        sec = v * TUNIT[unit]
        scale = TUNIT[unit]
        inverse = False
    elif unit in WUNIT:
        if v == 0:
            err(table, key, "half_life", raw, "zero width")
            return out
        gamma_ev = v * WUNIT[unit]
        sec = HBAR_EV_S * LN2 / gamma_ev
        inverse = True
        fl.append("from_width")
        out["width_keV"] = fmt(gamma_ev / 1000)
    else:
        err(table, key, "unit_hl", raw, "unknown half-life unit")
        fl.append("unparsed")
        return out
    if unit != "s":
        fl.append(f"raw_unit={unit}")
    # limits / approximations
    if op in LIMIT:
        lim = LIMIT[op]
        if inverse:  # a bound on the width is the opposite bound on T1/2
            lim = {"lower_limit": "upper_limit", "upper_limit": "lower_limit"}[lim]
        fl.append(lim)
        if op in ("GE", "LE"):
            fl.append("inclusive")
        out["half_life_bound_s"] = fmt(sec)
        if inverse:  # the width is a bound too: never leave it in the value column
            fl.append(f"width_bound_keV={out['width_keV']}")
            out["width_keV"] = ""
        return out
    if op == "AP":
        fl.append("approx")
    elif op:
        err(table, key, "operator_hl", raw, "unknown operator")
        fl.append(f"operator={op}")
    out["half_life_s"] = fmt(sec)
    # uncertainty
    if unc:
        am = re.fullmatch(r"\+(\d+)-(\d+)", unc)
        if am:
            up, dn = compact_unc(hl, am.group(1)), compact_unc(hl, am.group(2))
            if inverse:  # T = c/G: +dG lowers T
                up_s = sec - HBAR_EV_S * LN2 / ((v + up) * WUNIT[unit])
                dn_s = HBAR_EV_S * LN2 / ((v - dn) * WUNIT[unit]) - sec if v - dn > 0 else None
                plus_s, minus_s = dn_s, up_s
                out["width_unc_keV"] = ""
            else:
                plus_s, minus_s = up * scale, dn * scale
            if plus_s is None:
                err(table, key, "unc_hl", raw, "asymmetric width uncertainty reaches zero width")
            else:
                fl.append(f"unc_plus={fmt(plus_s)}")
                fl.append(f"unc_minus={fmt(minus_s)}")
                out["half_life_unc_s"] = fmt(max(plus_s, minus_s))
            if inverse:
                fl.append(f"width_unc_plus_keV={fmt(up * WUNIT[unit] / 1000)}")
                fl.append(f"width_unc_minus_keV={fmt(dn * WUNIT[unit] / 1000)}")
        else:
            u = compact_unc(hl, unc)
            if u is None:
                err(table, key, "unc_hl", raw, "uncertainty not parsed")
            elif inverse:
                out["width_unc_keV"] = fmt(u * WUNIT[unit] / 1000)
                out["half_life_unc_s"] = fmt(sec * u / v)  # first-order, symmetric
                fl.append("unc_first_order")
            else:
                out["half_life_unc_s"] = fmt(u * scale)
    # cross-check against the API's own seconds column
    api = dec(r.get("half_life_sec", ""))
    if api is not None and sec != 0 and abs(api - sec) / sec > Decimal("1e-6"):
        fl.append("api_seconds_differ")
        err(table, key, "half_life_sec", f"{raw} api={api} ours={fmt(sec)}", "API half_life_sec differs from our conversion (ours kept)")
    api_u = dec(r.get(unc_s_field, ""))
    if api_u is not None and out["half_life_unc_s"] and not am_asym(unc):
        ours = Decimal(out["half_life_unc_s"])
        if ours and abs(api_u - ours) / ours > Decimal("0.02") and "unc_first_order" not in fl:
            fl.append("api_unc_differs")
            err(table, key, unc_s_field, f"{raw} api={api_u} ours={out['half_life_unc_s']}", "API uncertainty in seconds differs from compact-notation conversion (ours kept)")
    return out


def am_asym(u):
    return bool(re.fullmatch(r"\+\d+-\d+", u or ""))


def j_values(jp):
    """All spin values named in a Jpi string, as Decimals (empty if none)."""
    out = []
    for m in re.finditer(r"(\d+)(?:/(\d+))?", jp or ""):
        out.append(Decimal(m.group(1)) / Decimal(m.group(2) or 1))
    return out


def forbidden(prop, jp):
    """mu needs J >= 1/2, Q needs J >= 1; only judged when every listed J agrees."""
    js = j_values(jp)
    if not js or re.search(r"GE|GT|LE|LT|TO", jp):
        return False
    need = Decimal("0.5") if prop == "magnetic_moment" else Decimal(1)
    return all(j < need for j in js)


def jp_flags(jp):
    fl = []
    if not jp:
        return fl
    if "(" in jp:
        fl.append("tentative")
    if "[" in jp:
        fl.append("jp_bracketed")
    if "#" in jp:
        fl.append("jp_systematics")
    body = jp.replace("(", " ").replace(")", " ")
    if re.search(r"\bGE\b|\bGT\b", jp):
        fl.append("jp_lower_limit")
    if re.search(r"\bLE\b|\bLT\b", jp):
        fl.append("jp_upper_limit")
    if " TO " in jp:
        fl.append("jp_range")
    elif len([t for t in body.split() if t not in ("GE", "GT", "LE", "LT")]) > 1:
        fl.append("jp_multiple")
    if re.fullmatch(r"\(?[+-]\)?", jp):
        fl.append("parity_only")
    if not re.search(r"\d", jp):
        if "parity_only" not in fl:
            fl.append("jp_no_spin")
    return fl


def energy_cols(r, table, key):
    e, sh, unc, ripl = r.get("energy", ""), r.get("energy_shift", ""), r.get("unc_e", ""), r.get("ripl_shift", "")
    out = {"energy_keV": "", "energy_unc_keV": "", "energy_offset_keV": "", "energy_shift": sh,
           "ripl_shift_keV": ripl, "energy_flags": []}
    if e and dec(e) is None:
        err(table, key, "energy", e, "energy not numeric")
        return out
    if unc and dec(unc) is None:
        err(table, key, "unc_e", unc, "energy uncertainty not numeric")
        unc = ""
    if sh:
        out["energy_offset_keV"] = e or "0"
        out["energy_flags"].append(f"unknown_offset={sh}")
        if ripl:
            out["energy_flags"].append("ripl_offset_available")
    else:
        out["energy_keV"] = e
        out["energy_unc_keV"] = unc
    return out


def write(name, rows, cols):
    path = os.path.join(ROOT, name)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n", extrasaction="raise")
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k, "") for k in cols})
    print(f"{name}: {len(rows)} rows", file=sys.stderr)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def manifest():
    log = {}
    lp = os.path.join(RAW, "fetch_log.jsonl")
    if os.path.exists(lp):
        for line in open(lp):
            rec = json.loads(line)
            log[rec["path"]] = rec  # last fetch wins
    rows, bad = [], 0
    for p in sorted(glob.glob(os.path.join(RAW, "**", "*.*"), recursive=True)):
        if p.endswith(".jsonl") or p.endswith(".tmp"):
            continue
        rel = os.path.relpath(p, ROOT)
        rec = log.get(rel, {})
        s = sha256(p)
        if rec.get("sha256") and rec["sha256"] != s:
            bad += 1
            err("manifest", rel, "sha256", s, "file on disk differs from fetch log")
        rows.append({"path": rel, "url": rec.get("url", ""), "fetched_utc": rec.get("fetched_utc", ""),
                     "http_status": rec.get("status", ""), "bytes": os.path.getsize(p), "sha256": s})
    write("manifest.csv", rows, ["path", "url", "fetched_utc", "http_status", "bytes", "sha256"])


def nubase_states():
    """NUBASE2020 non-ground states: (z, n, i, letter, E keV string, dE, '#' flag)."""
    out = []
    if not os.path.exists(NUBASE):
        return out
    for line in open(NUBASE, encoding="latin-1"):
        if line.startswith("#") or len(line) < 60:
            continue
        a, zi = int(line[0:3]), line[4:8]
        z, i = int(zi[:3]), int(zi[3])
        if i == 0:
            continue
        exc = line[42:54].strip()
        dexc = line[54:65].strip()
        out.append({"z": z, "n": a - z, "i": i, "letter": line[16:17].strip(),
                    "exc_raw": exc, "dexc_raw": dexc, "orig": line[65:67].strip(),
                    "jp": line[88:102].strip()})
    return out


def nubase_gs():
    """NUBASE2020 ground states: (z, n) -> {'jp': text, 'discovery': year text}."""
    out = {}
    if not os.path.exists(NUBASE):
        return out
    for line in open(NUBASE, encoding="latin-1"):
        if line.startswith("#") or len(line) < 60 or line[7] != "0":
            continue
        a, z = int(line[0:3]), int(line[4:7])
        m = re.search(r"IS=([\d.]+)", line[119:])
        out[(z, a - z)] = {"jp": line[88:102].strip(), "discovery": line[114:118].strip(),
                           "IS": m.group(1) if m else ""}
    return out


NOT_IN_NUBASE = []
BULK_DIFF = []


def main():
    gs_rows = read_rows(os.path.join(RAW, "ground_states_all.csv"))
    gs_by = {(int(r["z"]), int(r["n"])): r for r in gs_rows}
    nub = nubase_gs()
    long, levels, gammas, moments, abund = [], [], [], [], []

    def L(cid, prop, value, unc="", unit="", flags=(), raw="", src=SRC, label="measured"):
        # The LiveChart API carries no marker separating evaluated experimental values from
        # evaluator assumptions (e.g. ENSDF writes 0+ for unobserved even-even nuclides).
        # Guard with NUBASE2020: a ground-state card absent from NUBASE2020 is never 'measured'.
        flags = list(flags)
        m = re.fullmatch(r"nuc-(\d+)-(\d+)", cid)
        if m and nub and (int(m.group(1)), int(m.group(2))) not in nub:
            label = "conventional"
            flags.append("not_in_nubase")
        long.append({"card_id": cid, "property": prop, "value": value, "unc": unc, "unit": unit,
                     "label": label, "source_id": src, "note_id": NOTE,
                     "flags": ";".join(flags), "raw": raw})

    def moment_rows(r, cid, z, n, idx, table, ufield_mu, ufield_q, energy, status="adopted_level"):
        """Moments of one state. Returns {prop: value} of rows written."""
        got = {}
        for prop, vf, uf, unit in (("magnetic_moment", "magnetic_dipole", ufield_mu, "mu_N"),
                                   ("quadrupole_moment", "electric_quadrupole", ufield_q, "b")):
            v, u = r.get(vf, ""), r.get(uf, "")
            if not v:
                if u:
                    err(table, cid, uf, u, "uncertainty without value")
                continue
            if dec(v) is None or (u and dec(u) is None):
                err(table, cid, vf, f"{v} {u}", "moment not numeric")
                continue
            st = status
            if forbidden(prop, r.get("jp", "")):
                st = status + ";forbidden_by_jp"
                err(table, cid, vf, f"{v} jp={r.get('jp', '')}", f"{prop} impossible for every J in the stated Jpi; kept in moments.csv only")
            got[prop] = v
            moments.append({"card_id": cid, "z": z, "n": n, "a": z + n, "symbol": r["symbol"],
                            "level_idx": idx, "level_energy_keV": energy, "jp": r.get("jp", ""),
                            "property": prop, "value": v, "unc": u, "unit": unit, "api_table": table, "status": st,
                            "source_id": SRC, "ref_note": "LiveChart: from IAEA INDC(NDS)-0794/-0816 (mu), -0833 (Q); no per-value reference in API",
                            "ensdf_cutoff": r.get("ensdfpublicationcut-off", r.get("ensdf_publication_cut-off", ""))})
            if idx == 0 and table == "levels" and st == "adopted_level":
                L(cid, prop, v, u, unit, raw=f"levels L0 {vf}={v};unc={u}")
        return got

    # ---- per-nuclide levels files (read once). Their L0 row is the ground state.
    # The bulk ground_states table (nuclides=all) is stale for ~460 nuclides and puts
    # excited-level moments on ground states (cards/weird/livechart-bulk-ground-states.md),
    # so ground-state Jpi, half-life and moments come from L0. The bulk table is used only
    # as the nuclide index and for abundances (absent from the levels group; all 288
    # equal NUBASE2020 exactly, checked below).
    level_files = {}
    for p in sorted(glob.glob(os.path.join(RAW, "levels", "*.csv"))):
        zz, nn = (int(x) for x in os.path.basename(p).split("_")[0].split("-"))
        level_files[(zz, nn)] = (p, read_rows(p))
    l0 = {k: next((r for r in rows if r.get("idx") == "0"), None) for k, (p, rows) in level_files.items()}
    branch_audit = {}
    if os.path.exists(BRANCH_AUDIT):
        for r in csv.DictReader(open(BRANCH_AUDIT, newline="", encoding="utf-8")):
            if r["table"] == "levels_L0":
                branch_audit.setdefault((int(r["z"]), int(r["n"])), []).append(r["detail"] or r["kind"])
    else:
        err("inputs", "", "", BRANCH_AUDIT, "branch audit CSV missing; livechart_operator_lost flags not set")

    # ---- ground states
    for (z, n), rb in sorted(gs_by.items()):
        cid = card(z, n)
        key = f"gs {z}-{n}"
        r = l0.get((z, n))
        jp = r["jp"] if r else ""
        if r is None:
            err("ground_states", key, "levels L0", "", "no per-nuclide ground-state row; bulk-table Jpi not used")
        elif rb["jp"] != jp or rb.get("ensdfpublicationcut-off", "") != r.get("ensdf_publication_cut-off", ""):
            BULK_DIFF.append({"card_id": cid, "bulk_jp": rb["jp"], "levels_l0_jp": jp,
                              "bulk_cutoff": rb.get("ensdfpublicationcut-off", ""),
                              "levels_cutoff": r.get("ensdf_publication_cut-off", "")})
        nb = nub.get((z, n))
        if nub and nb is None:
            src = r or {}
            NOT_IN_NUBASE.append({"card_id": cid, "z": z, "n": n, "a": z + n, "symbol": rb["symbol"], "jp": jp,
                                  "half_life_raw": " ".join(x for x in (src.get("operator_hl", ""), src.get("half_life", ""), src.get("unit_hl", ""), src.get("unc_hl", "")) if x),
                                  "ensdf_cutoff": src.get("ensdf_publication_cut-off", ""), "ensdf_authors": src.get("ensdf_authors", "")})
        if jp:
            fl, lab = jp_flags(jp), "measured"
            if nb is not None and not nb["discovery"]:
                fl.append("not_observed_nubase2020")  # nucleus not observed: Jpi can only be assumed
                lab = "conventional"
            elif nb is not None and "#" in nb["jp"]:
                fl.append("nubase_jp_systematics")  # NUBASE2020 marks this gs Jpi as from systematics
                lab = "conventional"
            L(cid, "spin_parity", jp, flags=fl, raw=jp, label=lab)
        a, ua = rb["abundance"], rb["unc_a"]
        if a:
            nis = nb.get("IS", "") if nb else ""
            if dec(a) is None or (ua and dec(ua) is None):
                err("ground_states", key, "abundance", f"{a} {ua}", "abundance not numeric")
            elif not (nis and dec(nis) == dec(a)):
                err("ground_states", key, "abundance", f"{a} {ua} nubase={nis}", "bulk-table abundance not confirmed by NUBASE2020; not used")
            else:
                abund.append({"card_id": cid, "z": z, "n": n, "a": z + n, "symbol": rb["symbol"],
                              "abundance_pct": a, "unc_pct": ua, "source_id": SRC})
                L(cid, "natural_abundance", a, ua, "%", flags=["livechart_bulk_table", "equals_nubase2020"],
                  raw=f"abundance={a};unc_a={ua}")
        elif rb["unc_a"]:
            err("ground_states", key, "unc_a", rb["unc_a"], "uncertainty without value")

    # ---- levels
    have_levels = set()
    for (zz, nn), (p, rows) in sorted(level_files.items()):
        have_levels.add((zz, nn))
        nlev, emax, emax_unc, shifted = 0, None, "", 0
        for r in rows:
            z, n = int(r["z"]), int(r["n"])
            if (z, n) != (zz, nn):
                err("levels", os.path.basename(p), "z,n", f"{z},{n}", "row for another nuclide")
                continue
            idx = r["idx"]
            cid = card(z, n, idx)
            key = f"{z}-{n} L{idx}"
            ec = energy_cols(r, "levels", key)
            hl = half_life(r, "levels", key, "unc_hl#2")
            jp = r["jp"]
            iso = r.get("isospin", "")
            dm = []
            for k in (1, 2, 3):
                m = r.get(f"decay_{k}", "")
                if m:
                    pct = r.get(f"decay_{k}_%", "")
                    u = r.get(f"unc_{k}", "")
                    dm.append(m + (f"={pct}" if pct else "") + (f"({u})" if u else ""))
            dflags = []
            if dm:
                # the API has no operator column for branches: LE/LT/GT/>0 are served as numbers
                dflags.append("no_branch_operator_in_api")
            if idx == "0" and (z, n) in branch_audit:
                dflags.append("livechart_operator_lost")
                dflags += [f"audit={d.replace(';', '|')}" for d in branch_audit[(z, n)]]
            levels.append({"card_id": cid, "gs_card_id": card(z, n), "z": z, "n": n, "a": z + n,
                           "symbol": r["symbol"], "level_idx": idx,
                           "energy_keV": ec["energy_keV"], "energy_unc_keV": ec["energy_unc_keV"],
                           "energy_shift": ec["energy_shift"], "energy_offset_keV": ec["energy_offset_keV"],
                           "ripl_shift_keV": ec["ripl_shift_keV"],
                           "jp": jp, "jp_order": r.get("jp_order", ""), "jp_flags": ";".join(jp_flags(jp)),
                           "half_life_s": hl["half_life_s"], "half_life_unc_s": hl["half_life_unc_s"],
                           "half_life_bound_s": hl["half_life_bound_s"], "width_keV": hl["width_keV"],
                           "width_unc_keV": hl["width_unc_keV"], "half_life_raw": hl["half_life_raw"],
                           "half_life_flags": ";".join(hl["half_life_flags"]),
                           "decay_modes": " ".join(dm), "decay_flags": ";".join(dflags), "isospin": iso,
                           "magnetic_moment_mu_N": r.get("magnetic_dipole", ""), "magnetic_moment_unc": r.get("unc_mn", ""),
                           "quadrupole_moment_b": r.get("electric_quadrupole", ""), "quadrupole_moment_unc": r.get("unc_eq", ""),
                           "energy_flags": ";".join(ec["energy_flags"]),
                           "ensdf_cutoff": r.get("ensdf_publication_cut-off", ""), "ensdf_authors": r.get("ensdf_authors", ""),
                           "extraction_date": r.get("extraction_date", "")})
            moment_rows(r, cid, z, n, int(idx), "levels", "unc_mn", "unc_eq", ec["energy_keV"] or (ec["energy_shift"] + "+" + ec["energy_offset_keV"]))
            nlev += 1
            if ec["energy_shift"]:
                shifted += 1
            elif ec["energy_keV"]:
                e = Decimal(ec["energy_keV"])
                if emax is None or e > emax:
                    emax, emax_unc = e, ec["energy_unc_keV"]
        if nlev:
            gcid = card(zz, nn)
            fl = ["includes_ground_state"]
            if shifted:
                fl.append(f"levels_with_unknown_offset={shifted}")
            L(gcid, "ensdf_level_count", str(nlev), "", "1", flags=fl)
            if emax is not None and emax > 0:
                fl2 = [f"levels_with_unknown_offset={shifted}"] if shifted else []
                L(gcid, "ensdf_max_level_energy", ec_str(emax), emax_unc, "keV", flags=fl2)

    # ---- audit the ground_states table's moments against the levels table.
    # The ground_states table attaches excited-state moments to ground states for
    # hundreds of nuclides (e.g. 12C gs "Q=0.06 b" is the 2+ level's value), so it is
    # never used for properties_long; its disagreements are listed in moments.csv.
    by_nuc = {}
    for lv in levels:
        by_nuc.setdefault((lv["z"], lv["n"]), []).append(lv)
    for (z, n), r in sorted(gs_by.items()):
        lv = by_nuc.get((z, n), [])
        l0 = next((x for x in lv if x["level_idx"] == "0"), None)
        for prop, vf, uf, col in (("magnetic_moment", "magnetic_dipole", "unc_md", "magnetic_moment_mu_N"),
                                  ("quadrupole_moment", "electric_quadrupole", "unc_eq", "quadrupole_moment_b")):
            v = r.get(vf, "")
            if not v or dec(v) is None:
                continue
            ref = l0[col] if l0 else ""
            if ref and dec(ref) == dec(v):
                continue
            hit = [x for x in lv if x["level_idx"] != "0" and x[col] and dec(x[col]) == dec(v)]
            if hit:
                st = "gs_table_value_of_" + hit[0]["card_id"].rsplit("-", 1)[1]
            elif ref:
                st = "gs_table_differs_from_levels_L0"
            else:
                st = "gs_table_only"
            jp0 = l0[(z, n)]["jp"] if l0.get((z, n)) else r["jp"]  # judge against the current (L0) Jpi
            sub = {"symbol": r["symbol"], "jp": jp0, vf: v, uf: r.get(uf, "")}  # this one moment only
            moment_rows(sub, card(z, n), z, n, 0, "ground_states", "unc_md", "unc_eq", "0", status=st)

    # ---- gammas
    for p in sorted(glob.glob(os.path.join(RAW, "gammas", "*.csv"))):
        for r in read_rows(p):
            z, n = int(r["z"]), int(r["n"])
            si, ei = r["start_level_idx"], r["end_level_idx"]
            key = f"{z}-{n} L{si}->L{ei} g{r['gamma_idx']}"
            for f in ("energy", "unc_en", "relative_intensity", "unc_ri", "mixing_ratio", "unc_mr",
                      "b_e1", "b_e2", "b_m1", "b_m2", "tot_conv_coeff", "tce_unc", "start_level_energy", "end_level_energy"):
                if r.get(f) and dec(r[f]) is None:
                    err("gammas", key, f, r[f], "not numeric")
            gammas.append({"gs_card_id": card(z, n), "z": z, "n": n, "a": z + n, "symbol": r["symbol"],
                           "start_card_id": card(z, n, si), "start_level_idx": si,
                           "start_level_energy_keV": r["start_level_energy"], "start_level_jp": r["start_level_jp"],
                           "end_card_id": card(z, n, ei) if ei != "" else "", "end_level_idx": ei,
                           "end_level_energy_keV": r["end_level_energy"], "end_level_jp": r["end_level_jp"],
                           "gamma_idx": r["gamma_idx"], "energy_keV": r["energy"], "energy_unc_keV": r["unc_en"],
                           "relative_intensity": r["relative_intensity"], "relative_intensity_unc": r["unc_ri"],
                           "multipolarity": r["multipolarity"], "mixing_ratio": r["mixing_ratio"], "mixing_ratio_unc": r["unc_mr"],
                           "b_e1_wu": r["b_e1"], "b_e2_wu": r["b_e2"], "b_m1_wu": r["b_m1"], "b_m2_wu": r["b_m2"],
                           "total_conversion_coeff": r["tot_conv_coeff"], "total_conversion_coeff_unc": r["tce_unc"],
                           "flags": ";".join(x for x in ("tentative_multipolarity" if "(" in r["multipolarity"] else "",
                                                          "assumed_multipolarity" if "[" in r["multipolarity"] else "",
                                                          "end_level_unknown" if ei == "" else "") if x),
                           "ensdf_cutoff": r.get("ensdf_publication_cut-off", ""), "ensdf_authors": r.get("ensdf_authors", "")})

    # ---- NUBASE isomer <-> ENSDF level matching (same_state_as)
    lev_by = {}
    for lv in levels:
        lev_by.setdefault((lv["z"], lv["n"]), []).append(lv)
    nmap = []
    for s in nubase_states():
        if s["i"] in (8, 9):
            continue  # IAS: not matched here
        mcid = f"nuc-{s['z']}-{s['n']}-m{s['i']}"
        row = {"nubase_card_id": mcid, "z": s["z"], "n": s["n"], "nubase_letter": s["letter"],
               "nubase_exc_keV": s["exc_raw"], "nubase_dexc_keV": s["dexc_raw"], "nubase_jp": s["jp"],
               "ensdf_card_id": "", "ensdf_energy_keV": "", "ensdf_unc_keV": "", "delta_keV": "",
               "ensdf_jp": "", "ensdf_half_life_raw": "", "match": ""}
        e = dec(s["exc_raw"].replace("#", ""))
        cands = lev_by.get((s["z"], s["n"]), [])
        if "#" in s["exc_raw"] or e is None:
            row["match"] = "nubase_energy_estimated_or_missing"
        elif not cands:
            row["match"] = "no_ensdf_levels"
        else:
            de = dec(s["dexc_raw"].replace("#", "")) or Decimal(0)
            best = None
            for lv in cands:
                if lv["energy_shift"] or not lv["energy_keV"] or lv["level_idx"] == "0":
                    continue
                d = Decimal(lv["energy_keV"]) - e
                ue = dec(lv["energy_unc_keV"]) or Decimal(0)
                tol = max(Decimal("0.5"), 3 * (de ** 2 + ue ** 2).sqrt(), abs(e) * Decimal("1e-4"))
                # prefer levels with a half-life when energies tie
                score = (abs(d) > tol, abs(d), 0 if lv["half_life_raw"] else 1)
                if best is None or score < best[0]:
                    best = (score, lv, d, tol)
            if best is None:
                row["match"] = "no_absolute_ensdf_levels"
            else:
                (outside, _, _), lv, d, tol = best
                row.update({"ensdf_card_id": lv["card_id"], "ensdf_energy_keV": lv["energy_keV"],
                            "ensdf_unc_keV": lv["energy_unc_keV"], "delta_keV": fmt(d), "ensdf_jp": lv["jp"],
                            "ensdf_half_life_raw": lv["half_life_raw"]})
                if outside:
                    row["match"] = "nearest_only"
                else:
                    near = [x for x in cands if not x["energy_shift"] and x["energy_keV"] and x is not lv
                            and abs(Decimal(x["energy_keV"]) - e) <= tol]
                    row["match"] = "ambiguous" if near else "unique"
                    if not near:
                        L(mcid, "same_state_as", lv["card_id"], unit="",
                          flags=[f"delta_keV={fmt(d)}"], raw=f"NUBASE {s['exc_raw']} keV vs ENSDF {lv['energy_keV']} keV")
        nmap.append(row)

    # ---- write
    write("properties_long.csv", long, ["card_id", "property", "value", "unc", "unit", "label", "source_id", "note_id", "flags", "raw"])
    write("levels.csv", levels, ["card_id", "gs_card_id", "z", "n", "a", "symbol", "level_idx", "energy_keV", "energy_unc_keV",
                                 "energy_shift", "energy_offset_keV", "ripl_shift_keV", "energy_flags", "jp", "jp_order", "jp_flags",
                                 "half_life_s", "half_life_unc_s", "half_life_bound_s", "width_keV", "width_unc_keV",
                                 "half_life_raw", "half_life_flags", "decay_modes", "decay_flags", "isospin",
                                 "magnetic_moment_mu_N", "magnetic_moment_unc", "quadrupole_moment_b", "quadrupole_moment_unc",
                                 "ensdf_cutoff", "ensdf_authors", "extraction_date"])
    write("gammas.csv", gammas, list(gammas[0].keys()) if gammas else ["gs_card_id"])
    write("moments.csv", moments, ["card_id", "z", "n", "a", "symbol", "level_idx", "level_energy_keV", "jp", "property",
                                   "value", "unc", "unit", "api_table", "status", "source_id", "ref_note", "ensdf_cutoff"])
    write("not_in_nubase.csv", NOT_IN_NUBASE, ["card_id", "z", "n", "a", "symbol", "jp", "half_life_raw", "ensdf_cutoff", "ensdf_authors"])
    write("bulk_vs_levels_gs.csv", BULK_DIFF, ["card_id", "bulk_jp", "levels_l0_jp", "bulk_cutoff", "levels_cutoff"])
    write("abundances.csv", abund, ["card_id", "z", "n", "a", "symbol", "abundance_pct", "unc_pct", "source_id"])
    write("nubase_level_map.csv", nmap, ["nubase_card_id", "z", "n", "nubase_letter", "nubase_exc_keV", "nubase_dexc_keV",
                                         "nubase_jp", "ensdf_card_id", "ensdf_energy_keV", "ensdf_unc_keV", "delta_keV",
                                         "ensdf_jp", "ensdf_half_life_raw", "match"])
    # coverage
    # API return codes (single number instead of CSV): 0 = valid request, no data;
    # 1-5 request errors; 6 = unknown server error.
    nodata = {"levels": set(), "gammas": set()}
    for field in nodata:
        for p in sorted(glob.glob(os.path.join(RAW, field, "*.invalid"))):
            zz, nn = (int(x) for x in os.path.basename(p).split("_")[0].split("-"))
            body = open(p, encoding="utf-8", errors="replace").read().strip()
            if body == "0":
                nodata[field].add((zz, nn))
            else:
                err("fetch", f"{zz}-{nn}", field, body[:80], "API returned an error code instead of data")
    have_gammas = {tuple(int(x) for x in os.path.basename(p).split("_")[0].split("-"))
                   for p in glob.glob(os.path.join(RAW, "gammas", "*.csv"))}
    for z, n in sorted(set(gs_by) - have_levels - nodata["levels"]):
        err("coverage", f"{z}-{n}", "levels", "", "no levels response cached")
    for z, n in sorted(set(gs_by) - have_gammas - nodata["gammas"]):
        err("coverage", f"{z}-{n}", "gammas", "", "no gammas response cached")
    COVERAGE.update({"ground_states": len(gs_by), "levels_with_data": len(have_levels),
                     "levels_no_data": len(nodata["levels"]), "gammas_with_data": len(have_gammas),
                     "gammas_no_data": len(nodata["gammas"])})
    manifest()
    write("parse_errors.csv", errors, ["table", "key", "field", "raw", "problem"])
    write("sources.csv", [{
        "source_id": SRC,
        "citation": "IAEA Nuclear Data Section, LiveChart of Nuclides data download API (relnsd v1): ENSDF adopted levels/gammas; moments from INDC(NDS)-0794, -0816, -0833 (N.J. Stone); abundances as served by the API",
        "url": "https://nds.iaea.org/relnsd/v1/data",
        "edition": "API doc: ENSDF April 2022 snapshot; per-nuclide ENSDF cut-off dates in levels.csv; extraction_date column",
        "retrieved": min((r["fetched_utc"][:10] for r in csv.DictReader(open(os.path.join(ROOT, "manifest.csv"))) if r["fetched_utc"]), default=""),
        "sha256": "see data/ensdf/manifest.csv",
        "notes": "see data/ensdf/README.md"}], ["source_id", "citation", "url", "edition", "retrieved", "sha256", "notes"])


def report():
    print(json.dumps(COVERAGE), file=sys.stderr)


def ec_str(d):
    return format(d, "f")


if __name__ == "__main__":
    main()
    report()
