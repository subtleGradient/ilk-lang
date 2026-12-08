"""Frozen comparison: run from repository root, with Python assertions enabled."""
import csv
import json
from collections import Counter
from datetime import datetime, timezone
from decimal import Decimal as N
from pathlib import Path
import platform
import socket
from statistics import median
import subprocess
import sys

from freeze import D, RECEIPT, SCORE, sha, verify
from plots import panels

ROOT = Path(D)
GROUPS = ("1–4", "5–15", "16–39", "40–99", "100–199", "≥200")
TOL = N("0.30")


def group(a):
    return GROUPS[sum(int(a) >= k for k in (5, 16, 40, 100, 200))]


def p90(xs):
    return sorted(xs)[(9*len(xs)+9)//10-1]


def read(name):
    with (ROOT / name).open(newline="") as f:
        return list(csv.DictReader(f))


def write(out, name, rows):
    with (out / name).open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def errors(value, ref, uncertainty, half):
    e = value - N(ref)
    span = N(uncertainty) + half
    return dict(signed=e, absolute=abs(e), abs_lo=max(N(0), abs(e)-span), abs_hi=abs(e)+span)


def eligible(v, c):
    return bool(c["rms_fm"] and v["observable"] == "rms_charge_radius" and
                v["unit"] == "fm" and v["state"] == "gs" and not v["final_state"] and
                v["comparison_admissibility"] != "proxy_reference")


def variant(v, c):
    receipt = Path(v["stdout_path"]).with_suffix(".receipt.txt")
    row = dict(v, replay_receipt=str(receipt), rms_fm=c["rms_fm"], rms_unc_fm=c["rms_unc_fm"])
    # Every inventory field was mapped to a verified nearest fixed-point formatter in protocol.md.
    q = N(1).scaleb(N(v["value"]).as_tuple().exponent)
    row.update(print_increment=q, print_half_width=q/2, signed="", absolute="", abs_lo="", abs_hi="")
    if eligible(v, c):
        row.update(errors(N(v["value"]), c["rms_fm"], c["rms_unc_fm"], q/2))
    return row


def descriptive(rows):
    return [r for r in rows if r["signed"] != "" and r["comparison_admissibility"] == "descriptive"]


def census_inputs():
    coverage = read("coverage.csv")
    variants = read("upstream-radius-variants.csv")
    index = {(c["Z"], c["A"]):c for c in coverage}
    assert len(index) == len(coverage) == 3558
    assert sum(bool(c["rms_fm"]) for c in coverage) == 908
    assert sum(bool(c["preliminary_rms_fm"] and not c["rms_fm"]) for c in coverage) == 48
    assert sum(bool(c["preliminary_rms_fm"] and c["rms_fm"]) for c in coverage) == 99
    counts = Counter()
    for v in variants:
        c = index[v["Z"], v["A"]]
        assert v["nuclide"] == c["nuclide"] and v["source_line"] == str(c["source_line"])
        match = eligible(v, c)
        assert match == (v["match"] == "published_gs_rms")
        counts[v["comparison_admissibility"] if match else v["match"]] += 1
    assert counts == {"descriptive":28,"fit_target":2,"signed_mean_square_only":2,"proxy_reference":1}
    assert len({v["nuclide"] for v in variants if v["match"] == "published_gs_rms"}) == 13
    return coverage, variants, index


def manifest_digest(m):
    return sha(json.dumps(m, sort_keys=True).encode())


def preflight(rev, m):
    import fixtures
    verify(m)
    passed = fixtures.run()
    subprocess.run(["python3", D+"census.py"], check=True)
    verify(m)
    census_inputs()
    host = socket.gethostname().split(".")[0]
    assert host == "tosh"
    receipt = dict(revision=rev, manifest_sha256=manifest_digest(m), files=m, fixtures=passed,
                   host=host, python=platform.python_version(), scoring=SCORE,
                   utc=datetime.now(timezone.utc).isoformat(), counts="3558/908; 33/30/28/13")
    with Path(RECEIPT).open("x") as f:
        f.write(json.dumps(receipt, indent=2, sort_keys=True)+"\n")


def statistics(chart, identities):
    summary = []
    for label in ("all", *GROUPS):
        subset = [c for c in chart if label in ("all", group(c["A"]))]
        published = [c for c in subset if c["rms_fm"]]
        ids = [i for i in identities if label in ("all", group(i["A"]))]
        s = dict(bin=label, atlas=len(subset), published=len(published),
                 paired_identities=len(ids), descriptive_rows=sum(i["n"] for i in ids))
        for col, statistic, name in (
            ("signed", median, "law_median_signed"), ("absolute", median, "law_median_abs"),
            ("absolute", p90, "law_p90_abs"), ("abs_lo", p90, "law_p90_lo"),
            ("abs_hi", p90, "law_p90_hi"),
        ):
            s[name] = statistic([c[col] for c in published]) if published else ""
        for col in ("m", "m_lo", "m_hi", "law_abs", "law_lo", "law_hi"):
            for name, fn in (("median",median), ("p90",p90)):
                s[f"paired_{name}_{col}"] = fn([i[col] for i in ids]) if ids else ""
        s["singleton_panel"] = ", ".join(k for k,n in (("law",len(published)),("paired",len(ids))) if n==1)
        summary.append(s)
    return summary


def verdict(pass_upper, fail_lower):
    return "pass" if pass_upper else "stop" if fail_lower else "inconclusive"


def score():
    import fixtures
    receipt = json.loads(Path(RECEIPT).read_text())
    verify(receipt["files"])
    assert receipt["manifest_sha256"] == manifest_digest(receipt["files"])
    assert receipt["scoring"] == SCORE and receipt["fixtures"] == fixtures.run()
    coverage, variants, index = census_inputs()
    for c in coverage:
        c.update(law_fm="", signed="", absolute="", abs_lo="", abs_hi="")
        if c["rms_fm"]:
            pred = (N(3)/5).sqrt()*N("1.2")*N(c["A"])**(N(1)/3)
            c.update(law_fm=pred, **errors(pred,c["rms_fm"],c["rms_unc_fm"],0))
    all_rows = [variant(v,index[v["Z"],v["A"]]) for v in variants]
    matched = [r for r in all_rows if r["signed"] != ""]
    ds = descriptive(matched)
    ids = []
    for c in sorted(coverage,key=lambda c:(int(c["A"]),int(c["Z"]))):
        rows = [v for v in ds if v["nuclide"] == c["nuclide"]]
        if rows:
            ids.append(dict(Z=c["Z"], A=c["A"], nuclide=c["nuclide"], n=len(rows),
                            m=median([v["absolute"] for v in rows]), m_lo=median([v["abs_lo"] for v in rows]),
                            m_hi=median([v["abs_hi"] for v in rows]), law_abs=c["absolute"],
                            law_lo=c["abs_lo"],law_hi=c["abs_hi"]))
    assert len(ids)==13 and len(ds)==28
    summary = statistics(coverage,ids)
    bulk = [s for s in summary if s["bin"] in GROUPS[2:] and s["published"]]
    wins = sum(i["m_hi"] < i["law_lo"] for i in ids)
    possible = sum(i["m_lo"] < i["law_hi"] for i in ids)
    decision = dict(law=verdict(all(s["law_p90_hi"]<=TOL for s in bulk),
                                any(s["law_p90_lo"]>TOL for s in bulk)),
                    coverage_audit=verdict(summary[0]["paired_median_m_hi"]<=TOL and wins>=7,
                                           summary[0]["paired_median_m_lo"]>TOL or possible<7),
                    guaranteed_paired_wins=wins, possible_paired_wins=possible)
    out = ROOT / "results"
    out.mkdir(exist_ok=True)
    for name, data in (("chart.csv",coverage),("variants.csv",all_rows),("identities.csv",ids),
                       ("summary.csv",summary),("decisions.csv",[decision])):
        write(out,name,data)
    panels(out,[c for c in coverage if c["rms_fm"]],matched)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions are required")
    if sys.argv[1:] == ["score"]:
        score()
    elif len(sys.argv)==4 and sys.argv[1]=="preflight":
        preflight(sys.argv[2],json.loads(sys.argv[3]))
    else:
        sys.exit("Use freeze.py for preflight or compare.py score")
