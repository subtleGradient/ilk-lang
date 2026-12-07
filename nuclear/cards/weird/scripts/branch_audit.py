"""Audit IAEA Live Chart decay branches against NUBASE2020 operators.

The Live Chart API has no operator column for decay branches (it has one for
half-lives only), so ENSDF "%SF LE 12.5", "%B+P>0", "%B-2N<37" and "%X AP n"
arrive as bare numbers. This script lists, for every ground state:

  * kind=limit_as_value: NUBASE2020 gives a limit or "?" for a mode and
    the API gives a bare number (or 0) for the same mode. detail is one of
    limit_api_equals_limit (strongest: NUBASE "<37", API "37"),
    limit_api_other_number, limit_api_zero, question_api_zero,
    question_api_number, question_api_100 (usually ENSDF's own "%B-=100"
    convention for an unmeasured mode; weakest);
  * kind=sum_over_100: the API's mutually exclusive primary modes sum to more
    than 100 % beyond the stated uncertainties.

Inputs (read only):  ../../build/raw/nubase_4.mas20.txt
                     ../../data/ensdf/raw/levels/*.csv     (per-nuclide, current)
                     ../../data/ensdf/raw/ground_states_all.csv (bulk export)
Output:              ../livechart-branch-audit.csv

Run from this directory:  python3 -I branch_audit.py
NUBASE is a proxy for the ENSDF text; spot checks against ENSDF are listed in
../livechart-dropped-branch-operators.md. Rows here are candidates.
"""
import csv, glob, math, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
CARDS = os.path.normpath(os.path.join(HERE, "..", ".."))
NUBASE = os.path.join(CARDS, "build", "raw", "nubase_4.mas20.txt")
LEVELS = os.path.join(CARDS, "data", "ensdf", "raw", "levels")
BULK = os.path.join(CARDS, "data", "ensdf", "raw", "ground_states_all.csv")
OUT = os.path.join(HERE, "..", "livechart-branch-audit.csv")

# canonical mode names (NUBASE and API spell them differently)
def canon(m):
    m = m.strip().upper().replace(" ", "")
    m = {"EC+B+": "B+", "EC": "B+", "B+": "B+", "E": "B+",
         "ECP": "B+P", "B+P": "B+P", "EC+B+P": "B+P",
         "ECA": "B+A", "B+A": "B+A", "EC2P": "B+2P", "B+2P": "B+2P",
         "B+3P": "B+3P", "EC3P": "B+3P", "ECSF": "B+SF", "B+SF": "B+SF"}.get(m, m)
    m = re.sub(r"\{\+(\d+)\}", r"\1", m)          # API "{+24}Ne" -> 24NE
    return m

# exclusive primary modes: a nucleus decays by exactly one of these
PRIMARY = {"A", "SF", "B-", "B+", "IT", "P", "2P", "N", "2N", "3N", "4N", "2B-", "2B+", "2EC"}
def is_cluster(m): return bool(re.fullmatch(r"\d+[A-Z]{1,2}", m))

def num(s):
    try: return float(s)
    except (TypeError, ValueError): return None

def nubase_gs():
    out = {}
    for line in open(NUBASE, encoding="utf-8", errors="replace"):
        if line.startswith("#") or len(line) < 120: continue
        a, zzzi = int(line[0:3]), line[4:8]
        if zzzi[3] != "0": continue                    # ground states only
        z = int(zzzi[:3]); n = a - z
        modes = {}
        for part in line[119:].strip().split(";"):
            part = part.strip()
            m = re.match(r"([A-Za-z0-9+\-]+?)\s*(<=|>=|=|<|>|~|\s\?|\?)\s*([0-9.eE+\-]*)\s*([0-9]*)", part)
            if not m or m.group(1) == "IS": continue
            modes[canon(m.group(1))] = (m.group(2).strip(), m.group(3), part)
        out[(z, n)] = modes
    return out

def api_rows(row):
    res = {}
    for i in (1, 2, 3):
        m = row.get(f"decay_{i}", "")
        if m:
            res[canon(m)] = (row.get(f"decay_{i}_%", ""), row.get(f"unc_{i}", ""), m)
    return res

def main():
    nb = nubase_gs()
    per = {}
    for f in glob.glob(os.path.join(LEVELS, "*.csv")):
        for r in csv.DictReader(open(f, encoding="utf-8")):
            if r.get("idx") == "0":
                per[(int(r["z"]), int(r["n"]))] = r
    bulk = {(int(r["z"]), int(r["n"])): r for r in csv.DictReader(open(BULK, encoding="utf-8"))}
    rows = []
    for key in sorted(set(per) | set(bulk)):
        for table, src in (("levels_L0", per), ("ground_states_all", bulk)):
            r = src.get(key)
            if not r: continue
            am = api_rows(r)
            nm = nb.get(key, {})
            label = f"{key[0]+key[1]}{r['symbol']}"
            cutoff = r.get("ENSDF_publication_cut-off") or r.get("ENSDFpublicationcut-off", "")
            for m, (v, u, raw) in am.items():
                if m in nm and nm[m][0] in ("<", ">", "<=", ">=", "?"):
                    op, nv, npart = nm[m]
                    x = num(v)
                    if x is None:
                        continue                               # API blank: nothing invented
                    same = num(nv) is not None and math.isclose(x, num(nv), rel_tol=1e-6)
                    if op == "?":
                        sub = ("question_api_zero" if x == 0 else
                               "question_api_100" if x == 100 else   # ENSDF "assumed 100" convention
                               "question_api_number")
                    else:
                        sub = ("limit_api_zero" if x == 0 else
                               "limit_api_equals_limit" if same else "limit_api_other_number")
                    rows.append(dict(nuclide=label, z=key[0], n=key[1], table=table, kind="limit_as_value",
                                     detail=sub, api=f"{raw}={v}" + (f"({u})" if u else ""), nubase2020=npart,
                                     ensdf_cutoff=cutoff))
            prim = [(m, num(v), num(u) or 0.0) for m, (v, u, raw) in am.items()
                    if (m in PRIMARY or is_cluster(m)) and num(v) is not None]
            s = sum(p[1] for p in prim)
            su = math.sqrt(sum(p[2] ** 2 for p in prim))
            if s > 100 + max(su, 0.5):
                # explained by a NUBASE limit/question on one of the modes?
                lim = [m for m, _, _ in prim if m in nm and nm[m][0] in ("<", ">", "<=", ">=", "?", "~")]
                rows.append(dict(nuclide=label, z=key[0], n=key[1], table=table, kind="sum_over_100",
                                 detail=f"sum={s:g};unc={su:.3g};nubase_limit_modes={'+'.join(lim) or 'none'}",
                                 api=";".join(f"{m}={v:g}" for m, v, _ in prim),
                                 nubase2020=";".join(p[2] for p in nm.values()), ensdf_cutoff=cutoff))
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["nuclide", "z", "n", "table", "kind", "detail", "api", "nubase2020", "ensdf_cutoff"])
        w.writeheader(); w.writerows(rows)
    from collections import Counter
    c = Counter((r["table"], r["kind"], r["detail"].split(";")[0] if r["kind"] == "limit_as_value" else
                 ("explained_by_nubase_limit" if "modes=none" not in r["detail"] else "unexplained")) for r in rows)
    for k, v in sorted(c.items()): print(k, v)
    print("rows:", len(rows), "->", os.path.relpath(OUT))

if __name__ == "__main__":
    main()
