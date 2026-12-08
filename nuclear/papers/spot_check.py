#!/usr/bin/env python3
"""Check generated papers against the raw source files, not against the CSVs make_paper.py reads.

Usage, from the repo root:  python3 -I nuclear/papers/spot_check.py > nuclear/papers/spot-check.md

Sources: cards/build/raw/{mass_1,nubase_4}.mas20.txt (AME2020, NUBASE2020), cards/data/ensdf/raw/
(LiveChart levels and gammas as served) and cards/data/raw/decay_rads/ (checked against the manifest
hashes). The raw caches are gitignored, so this runs only where they exist. Stdlib only.
Reports 10 random papers one by one, then the same checks over every paper.
"""
import csv, hashlib, random, re, sys
from pathlib import Path

NUC = Path(__file__).resolve().parents[1]
DATA = NUC / "cards/data"
SEED, SAMPLE = 20261207, 10
CHECKS = ("mass excess (AME2020)", "B/A (AME2020)", "T½ (NUBASE2020)", "Jπ (NUBASE2020)", "decay modes (NUBASE2020)",
          "parents (NUBASE2020)", "levels (ENSDF)", "γ transitions (ENSDF)", "radiation γ and α lines (decay_rads)")


def fnum(s):
    s = s.strip().replace("#", ".")
    try:
        return float(s)
    except ValueError:
        return None


def ame():
    out = {}
    for line in (NUC / "cards/build/raw/mass_1.mas20.txt").read_text().splitlines():
        try:
            n, z = int(line[4:9]), int(line[9:14])
        except ValueError:
            continue
        out[z, n] = (fnum(line[28:42]), fnum(line[42:54]), "#" in line[28:42], fnum(line[54:67]))
    return out


def nubase():
    out = {}
    for line in (NUC / "cards/build/raw/nubase_4.mas20.txt").read_text().splitlines():
        if line.startswith("#") or line[7] != "0":
            continue
        a, z = int(line[0:3]), int(line[4:7])
        modes = [m.group(1) for p in line[119:].split(";") if (m := re.match(r"\s*([A-Za-z0-9+\-]+)", p)) and m.group(1) != "IS"]
        out[z, a - z] = {"t": line[69:78].strip(), "unit": line[78:80].strip(), "jp": line[88:102].split("T=")[0].strip(), "modes": modes}
    return out


def table_rows(text, start, end):
    """Data rows of the tables between two headings."""
    block = text.split(start, 1)[1].split(end, 1)[0] if start in text else ""
    return [[c.strip() for c in line.strip("|").split("|")] for line in block.splitlines()
            if line.startswith("| ") and not line.startswith(("| #", "| Initial", "| Radiation", "| Parent", "| Quantity"))]


def cell(text, label):
    m = re.search(r"^\| " + re.escape(label) + r" \| (.*?) \| (.*?) \|$", text, re.M)
    return (m.group(1), m.group(2)) if m else ("", "")


def head_number(s):
    return fnum(s.split()[0]) if s.split() else None


def close(a, b):
    return a is not None and b is not None and abs(a - b) <= 1e-9 * max(1.0, abs(b))


def raw_rows(kind, z, n):
    hit = list((DATA / "ensdf/raw" / kind).glob(f"{z:03d}-{n:03d}_*.csv"))
    if not hit:
        return []
    rows = list(csv.reader(hit[0].read_text(encoding="utf-8").splitlines()))
    return [dict(zip(rows[0], r)) for r in rows[1:] if r]


def check(z, n, AME, NB, feeders, manifest):
    """{check name: (ok or None if nothing to compare, what was compared)}."""
    text = (NUC / "papers" / f"nuc-{z}-{n}.md").read_text(encoding="utf-8").replace("]\\(", "](")
    res = {}
    me, ume, est, ba = AME[z, n]
    v, tag = cell(text, "Mass excess")
    got_u = fnum(v.split("±")[1].split()[0]) if "±" in v else None
    # NUBASE-independent: AME2020 mass table. The CSV rounds `#` values, so allow their printed precision.
    ok = head_number(v) is not None and abs(head_number(v) - me) <= (1.0 if est else 1e-6) and ("systematics" in tag) == est
    ok = ok and got_u is not None and abs(got_u - ume) <= (1.0 if est else 1e-6)
    res[CHECKS[0]] = (ok, f"{v}; AME {me} ± {ume}{' #' if est else ''}")
    v, _ = cell(text, "B/A")
    if ba is None or v == "—":
        res[CHECKS[1]] = (None, "none")
    else:
        res[CHECKS[1]] = (abs(head_number(v) - ba) <= (1.0 if est else 1e-4), f"{v}; AME {ba}")
    nb = NB[z, n]
    v, _ = cell(text, "T½")  # first T½ row is NUBASE2020
    if nb["t"].startswith("stbl"):
        ok = v.startswith("stable")
    elif nb["t"].startswith("p-unst") or not nb["t"] or nb["t"][0] in "<>":
        ok = None
    else:
        ok = close(head_number(v.lstrip("<>~ ")), fnum(nb["t"].lstrip("<>~"))) and (nb["unit"] in v.split())
    res[CHECKS[2]] = (ok, f"{v}; NUBASE {nb['t']} {nb['unit']}")
    v, _ = cell(text, "Jπ")
    bare = lambda s: re.sub(r"[*# ]", "", s)
    res[CHECKS[3]] = (None, "none") if not nb["jp"] else (bare(v) == bare(nb["jp"]), f"{v}; NUBASE {nb['jp']}")
    modes_cell = re.findall(r"^\| Modes \| (.*?) \| evaluated, NUBASE2020 \|$", text, re.M)
    got = [m.split("=")[0].split()[0].rstrip("<>~?") for m in modes_cell[0].split(";")] if modes_cell and modes_cell[0] != "—" else []
    got = [re.match(r"[A-Za-z0-9+\-]+", m).group() for m in got]
    res[CHECKS[4]] = (None if not nb["modes"] and not got else got == nb["modes"], f"{' '.join(got)}; NUBASE {' '.join(nb['modes'])}")
    listed = re.findall(r"\(?`(nuc-\d+-\d+)`", text.split("### 4.1 Parents", 1)[1].split("isobaric neighbours", 1)[0])
    listed = {tuple(map(int, c.split("-")[1:])) for c in listed}
    # A parent row's link repeats the card id; compare the set of parent states.
    want = feeders.get((z, n), set())
    res[CHECKS[5]] = (None if not want and not listed else listed == want, f"{len(listed)} listed, {len(want)} in NUBASE scan")

    lv = raw_rows("levels", z, n)
    if not lv:
        res[CHECKS[6]] = (None, "no ENSDF levels")
    else:
        shown = {}
        for start, end in (("### 6.1", "### 6.2"), ("### 6.3", "## 7.")):
            for r in table_rows(text, start, end):
                if r[0].isdigit():
                    shown[int(r[0])] = r[1]
        bad = 0
        for r in lv:
            s = shown.get(int(r["idx"]))
            if s is None:
                bad += 1
            elif not r["energy_shift"] and r["energy"]:
                bad += not close(head_number(s), fnum(r["energy"]))
        res[CHECKS[6]] = (bad == 0 and len(shown) == len(lv), f"{len(shown)} shown, {len(lv)} raw, {bad} mismatched")
    gm = raw_rows("gammas", z, n)
    shown = sorted(head_number(r[1]) or 0.0 for r in table_rows(text, "### 6.2", "### 6.3") if len(r) == 7)
    want = sorted(fnum(r["energy"]) or 0.0 for r in gm)
    res[CHECKS[7]] = ((None, "none") if not gm and not shown else
                      (len(shown) == len(want) and all(map(close, shown, want)), f"{len(shown)} shown, {len(want)} raw"))

    want, seen = [], False
    for t in ("g", "a"):
        name = f"raw/decay_rads/nuc-{z}-{n}-{t}.csv"
        p = DATA / name
        if not p.exists() or nb["t"].startswith("stbl"):
            continue
        seen = True
        assert hashlib.sha256(p.read_bytes()).hexdigest() == manifest[name], f"hash mismatch {name}"
        rows = list(csv.reader(p.read_text(encoding="utf-8").strip().splitlines()))
        for r in (dict(zip(rows[0], x)) for x in rows[1:] if x):
            if fnum(r.get("p_energy", "")) == 0 and not r.get("p_energy_shift") and (r["p_z"], r["p_n"]) == (str(z), str(n)):
                want.append((t, r["energy"], r["intensity"]))
    got = []
    for r in table_rows(text, "## 5. Emitted radiation", "## 6."):
        if len(r) == 4 and r[0].startswith(("γ", "α")) and "none listed" not in r[2]:
            part = lambda s: "" if s == "—" else s.split(" ± ")[0]
            got.append(("a" if r[0].startswith("α") else "g", part(r[1]), part(r[2])))
    res[CHECKS[8]] = ((None, "none") if not seen and not got else
                      (sorted(got) == sorted(want), f"{len(got)} shown, {len(want)} raw"))
    return res


def main():
    AME, NB = ame(), nubase()
    with open(DATA / "decay_rads_manifest.csv", newline="") as f:
        manifest = {r["path"]: r["sha256"] for r in csv.DictReader(f)}
    keys = sorted(NB)
    # Independent parent scan: daughter = parent + (ΔZ, ΔN) of the emitted particles.
    el = {"C": 6, "O": 8, "F": 9, "Ne": 10, "Mg": 12, "Si": 14}
    part = {"n": (0, 1), "p": (1, 0), "d": (1, 1), "t": (1, 2), "A": (2, 2)}
    feeders = {}
    for (z, n), d in NB.items():
        for mode in d["modes"]:
            for m in re.split(r"(?<=[a-z])\+(?=\d)", mode):
                if m == "IT" or m.endswith("SF"):
                    continue
                dz, dn = 0, 0
                if c := re.fullmatch(r"(\d+)(C|O|F|Ne|Mg|Si)", m):
                    dz, dn = -el[c[2]], -(int(c[1]) - el[c[2]])
                else:
                    rest = m
                    for head, step in (("2B-", (2, -2)), ("2B+", (-2, 2)), ("B-", (1, -1)), ("B+", (-1, 1)), ("EC", (-1, 1)), ("e+", (-1, 1))):
                        if rest.startswith(head):
                            dz, dn, rest = step[0], step[1], rest[len(head):]
                            break
                    for count, p in re.findall(r"(\d*)([npdtA])", rest):
                        dz -= part[p][0] * int(count or 1)
                        dn -= part[p][1] * int(count or 1)
                if z + dz >= 0 and n + dn >= 0:
                    feeders.setdefault((z + dz, n + dn), set()).add((z, n))
    results = {k: check(*k, AME, NB, feeders, manifest) for k in keys}
    sample = sorted(random.Random(SEED).sample(keys, SAMPLE))
    o = ["# Spot check of the generated papers", "",
         "Written by [spot_check.py](spot_check.py) (regenerate; do not hand-edit). It compares paper text with the raw AME2020 and "
         "NUBASE2020 files, the raw LiveChart ENSDF responses and the cached `decay_rads` responses (hashes against the "
         "[manifest](../cards/data/decay_rads_manifest.csv)). It does not check the arithmetic rows, mass models, moments, "
         "β rows or electron and X-ray rows.", "",
         f"## {SAMPLE} random papers (seed {SEED})", "", "`ok` = matches; `n/a` = nothing to compare; **FAIL** = mismatch.", "",
         "| Paper | " + " | ".join(CHECKS) + " |", "|---" * (len(CHECKS) + 1) + "|"]
    word = {True: "ok", False: "**FAIL**", None: "n/a"}
    for z, n in sample:
        o.append(f"| [nuc-{z}-{n}](nuc-{z}-{n}.md) | " + " | ".join(word[results[z, n][c][0]] for c in CHECKS) + " |")
    o += ["", "What was compared:", ""]
    for z, n in sample:
        o.append(f"- `nuc-{z}-{n}`: " + "; ".join(f"{c}: {results[z, n][c][1]}" for c in (CHECKS[0], CHECKS[2], CHECKS[6], CHECKS[7], CHECKS[8])
                                               if results[z, n][c][0] is not None))
    o += ["", f"## Same checks over all {len(keys)} papers", "", "| Check | ok | FAIL | n/a | Failing (first 10) |", "|---|---|---|---|---|"]
    total = 0
    for c in CHECKS:
        vals = [results[k][c][0] for k in keys]
        bad = [f"`nuc-{z}-{n}`" for z, n in keys if results[z, n][c][0] is False]
        total += len(bad)
        o.append(f"| {c} | {vals.count(True)} | {vals.count(False)} | {vals.count(None)} | {' '.join(bad[:10]) or '—'} |")
    sys.stdout.write("\n".join(o) + "\n")
    for c in CHECKS:
        for k in [k for k in keys if results[k][c][0] is False][:3]:
            print("FAIL", c, k, results[k][c][1], file=sys.stderr)
    print("failures", total, file=sys.stderr)


if __name__ == "__main__":
    main()
