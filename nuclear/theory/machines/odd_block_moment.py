#!/usr/bin/env python3
"""Machine #5 `odd-block-moment`: magnetic dipole moments of odd-A ground states.

Prereg: nuclear/theory/results/odd-block-moment-prereg.md (commit b4ae6d0).
Theory: NG (Nuclear Geometry.tex @ d2bda8d) L1003-1006 (mu_t, mu_h, Delta mu_IV),
L1199 (hub g_l = 3/7, 4/7 and mu(7Li), mu(7Be)), L1363 (hole sign rule),
Table L550-568 (ovalised nucleon moments).
Input that is a different property: the measured ground-state J^pi (A-OM-4).

Run: python3 -B nuclear/theory/machines/odd_block_moment.py   (stdlib only)
"""
import csv, hashlib, json, math, os, re, statistics, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ENSDF = os.path.join(ROOT, "cards", "data", "ensdf", "properties_long.csv")
OUT_JSON = os.path.join(ROOT, "cards", "data", "derived", "odd-block-moment.json")
OUT_CSV = os.path.join(ROOT, "theory", "results", "odd-block-moment-residuals.csv")
UPSTREAM = "d2bda8d83b861568d0b79c8ab5d3c7d25769c766"
PREREG = "b4ae6d0"

# NG Table L550-568
MU_P_OVAL, MU_N_OVAL = 2.8192, -1.9260          # parameter-free ovalised (A17)
MU_P_EMP, MU_N_EMP = 2.792847, -1.913043         # empirical, as printed by NG
DMU_IV = 0.1886                                  # NG L1003
MAGIC = (2, 8, 20, 28, 50, 82, 126)
EXCLUDED = {"nuc-0-1", "nuc-1-0", "nuc-1-2", "nuc-2-1", "nuc-3-4", "nuc-4-3"}  # NG-reported (prereg §5)
BLOCK = {"n": (0, 1), "p": (1, 1), "t": (1, 3), "h": (2, 3)}   # (charge, mass number)


def odd_block(z, n):
    """A8 partition: the one half-integer-spin block of an odd-A nucleus."""
    a = z + n
    if a == 1:
        return "p" if z == 1 else "n"
    if (z, n) == (1, 2):
        return "t"
    if (z, n) == (2, 1):
        return "h"
    if (z, n) == (3, 8):
        return "t"  # 11Li: 3t + 2n (NG L1374), A-OM-5
    na = min(z // 2, n // 2)
    zp, np_ = z - 2 * na, n - 2 * na
    if zp == 1 and np_ >= 2:
        return "t"
    if zp >= 2 and np_ == 1:
        return "h"
    if zp == 1 and np_ == 0:
        return "p"
    if zp == 0 and np_ == 1:
        return "n"
    if zp % 2 == 1:      # (z'>=3 odd, 0)  -> pairs + p
        return "p"
    if np_ % 2 == 1:     # (0, n'>=3 odd) -> pairs + n
        return "n"
    raise ValueError((z, n))


def parse_jp(s):
    """Return (J, parity, tentative) for a single-candidate J^pi, else None."""
    if not s:
        return None
    tent = "(" in s or "[" in s
    t = s.replace("(", "").replace(")", "").replace("[", "").replace("]", "").strip()
    cands = t.split()
    if len(cands) != 1:
        return None
    m = re.fullmatch(r"(\d+)/2([+-])", cands[0])
    if not m:
        return None
    return int(m.group(1)) / 2.0, (1 if m.group(2) == "+" else -1), tent


def l_from_jp(j, par):
    for l in (int(j - 0.5), int(j + 0.5)):
        if (-1) ** l == par:
            return l
    raise ValueError


def single_particle(j, l, gl, mus):
    if abs(j - (l + 0.5)) < 1e-9:
        return gl * l + mus
    return gl * j * (j + 1.5) / (j + 1) - mus * j / (j + 1)


def g_l_cluster(z, a, blk):
    q, b = BLOCK[blk]
    if a == b:
        return 0.0
    return (q * (a - b) / b + (z - q) * b / (a - b)) / a


def is_cal(z):
    return int(hashlib.sha256(f"Z={z}".encode()).hexdigest(), 16) % 2 == 0


def q68(xs):
    xs = sorted(xs)
    if not xs:
        return None
    k = 0.68 * (len(xs) - 1)
    lo, hi = math.floor(k), math.ceil(k)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def a_band(a):
    for lo, hi in ((1, 40), (41, 100), (101, 150), (151, 190)):
        if lo <= a <= hi:
            return f"A{lo}-{hi}"
    return "A191+"


def stats(rs):
    if not rs:
        return {"n": 0}
    return {"n": len(rs), "rms": round(math.sqrt(sum(r * r for r in rs) / len(rs)), 4),
            "mean": round(sum(rs) / len(rs), 4),
            "median_abs": round(statistics.median(abs(r) for r in rs), 4)}


def main():
    rows = list(csv.DictReader(open(ENSDF, newline="")))
    jp, mu = {}, {}
    for r in rows:
        cid = r["card_id"]
        if not re.fullmatch(r"nuc-\d+-\d+", cid):
            continue
        if r["property"] == "spin_parity":
            jp[cid] = r
        elif r["property"] == "magnetic_moment":
            mu[cid] = r

    recs = []
    for cid, jr in jp.items():
        _, z, n = cid.split("-")
        z, n = int(z), int(n)
        a = z + n
        if a % 2 == 0:
            continue
        p = parse_jp(jr["value"])
        if p is None:
            continue
        j, par, tent = p
        l = l_from_jp(j, par)
        blk = odd_block(z, n)
        species = "p" if blk in ("p", "t") else "n"
        gl = z / a
        mus = MU_P_OVAL if species == "p" else MU_N_OVAL
        mus_emp = MU_P_EMP if species == "p" else MU_N_EMP
        prim = single_particle(j, l, gl, mus)
        vlit = single_particle(j, l, gl, mus_emp)
        vclu = single_particle(j, l, g_l_cluster(z, a, blk), mus)
        gl_s = 1.0 if species == "p" else 0.0
        sch = single_particle(j, l, gl_s, mus_emp)
        schq = single_particle(j, l, gl_s, 0.7 * mus_emp)
        odd_count = z if species == "p" else n
        rec = dict(card_id=cid, Z=z, N=n, A=a, jp=jr["value"], jp_label=jr["label"],
                   jp_flags=jr["flags"], J=j, parity=par, l=l,
                   branch="l+1/2" if abs(j - l - 0.5) < 1e-9 else "l-1/2",
                   block=blk, species=species, g_l=round(gl, 6),
                   mu_model=prim, mu_vlit=vlit, mu_vclu=vclu, mu_schmidt=sch, mu_schmidt_q=schq,
                   band=a_band(a), near_magic=any(abs(odd_count - m) <= 1 for m in MAGIC),
                   cal=is_cal(z), excluded=cid in EXCLUDED, tentative=tent)
        m = mu.get(cid)
        if m:
            rec["mu_exp"] = float(m["value"])
            rec["mu_exp_unc"] = float(m["unc"]) if m["unc"] else None
        rec["scored"] = ("mu_exp" in rec and not rec["excluded"] and jr["label"] == "measured"
                         and "jp_bracketed" not in jr["flags"])
        recs.append(rec)
    recs.sort(key=lambda r: (r["Z"], r["N"]))

    scored = [r for r in recs if r["scored"]]
    models = {"model": "mu_model", "V-lit": "mu_vlit", "V-clu": "mu_vclu",
              "schmidt_free": "mu_schmidt", "schmidt_quenched": "mu_schmidt_q"}

    def res(sub, key):
        return [r[key] - r["mu_exp"] for r in sub]

    subsets = {"all": scored, "firm_jp": [r for r in scored if not r["tentative"]]}
    for b in ("A1-40", "A41-100", "A101-150", "A151-190", "A191+"):
        subsets[b] = [r for r in scored if r["band"] == b]
    for s in ("p", "n"):
        subsets[f"odd_{'proton' if s == 'p' else 'neutron'}"] = [r for r in scored if r["species"] == s]
    for br in ("l+1/2", "l-1/2"):
        subsets[f"J={br}"] = [r for r in scored if r["branch"] == br]
    subsets["near_magic"] = [r for r in scored if r["near_magic"]]
    subsets["not_near_magic"] = [r for r in scored if not r["near_magic"]]

    metrics = {}
    for name, sub in subsets.items():
        metrics[name] = {m: stats(res(sub, k)) for m, k in models.items()}
        for m, k in models.items():
            if m.startswith("schmidt"):
                continue
            for c in ("schmidt_free", "schmidt_quenched"):
                ck = models[c]
                if sub:
                    fr = sum(abs(r[k] - r["mu_exp"]) < abs(r[ck] - r["mu_exp"]) for r in sub) / len(sub)
                    metrics[name][m][f"frac_closer_than_{c}"] = round(fr, 4)

    # error model (prereg §6)
    unc = {}
    cover = {}
    for s in ("p", "n"):
        cal = [abs(r["mu_model"] - r["mu_exp"]) for r in scored if r["species"] == s and r["cal"]]
        unc[s] = q68(cal)
        held = [abs(r["mu_model"] - r["mu_exp"]) for r in scored if r["species"] == s and not r["cal"]]
        cover[s] = {"n_cal": len(cal), "q68": round(unc[s], 4), "n_held": len(held),
                    "held_coverage": round(sum(h <= unc[s] for h in held) / len(held), 4)}

    ov = metrics["all"]
    verdict = {}
    for c in ("schmidt_free", "schmidt_quenched"):
        verdict[c] = bool(ov["model"]["rms"] < ov[c]["rms"] and ov["model"][f"frac_closer_than_{c}"] > 0.5)

    values = {}
    for r in recs:
        v = {"value": round(r["mu_model"], 4), "unc": round(unc[r["species"]], 3), "unit": "mu_N",
             "in_fit": False,
             "unc_calibrated": bool(r["scored"] and r["cal"])}
        notes = [f"block={r['block']}", f"l={r['l']}", f"jp_input={r['jp']}"]
        if r["excluded"]:
            notes.append("ng_reported_not_scored")
        if r["jp_label"] != "measured":
            notes.append("jp_input_conventional")
        if "jp_bracketed" in r["jp_flags"]:
            notes.append("jp_input_bracketed")
        if r["tentative"]:
            notes.append("jp_input_tentative")
        v["flags"] = ";".join(notes)
        values[r["card_id"]] = v

    out = {"machine": "odd-block-moment", "property": "magnetic_moment",
           "upstream_rev": UPSTREAM,
           "assumptions": ["A1", "A8", "A14", "A17", "A-OM-1", "A-OM-2", "A-OM-3", "A-OM-4", "A-OM-5"],
           "label": "derived",
           "audit": {"prereg": PREREG,
                     "input_other_property": "measured ground-state spin_parity (ENSDF L0) sets l",
                     "fitted_parameters": 0,
                     "split": "sha256('Z=<Z>') % 2 == 0 -> calibration (error model only)",
                     "unc_q68_by_odd_species": cover,
                     "excluded_ng_reported": sorted(EXCLUDED),
                     "metrics_scored_by_subset": metrics,
                     "n_predicted": len(recs), "n_with_mu": sum("mu_exp" in r for r in recs),
                     "verdict": {"beats_" + k: v for k, v in verdict.items()},
                     "n_values": len(values), "n_scored": len(scored)},
           "values": values}
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, "w") as f:
        json.dump(out, f, indent=1, sort_keys=False)
        f.write("\n")
    cols = ["card_id", "Z", "N", "A", "jp", "jp_label", "J", "parity", "l", "branch", "block", "species",
            "g_l", "mu_model", "mu_vlit", "mu_vclu", "mu_schmidt", "mu_schmidt_q", "mu_exp", "mu_exp_unc",
            "band", "near_magic", "cal", "excluded", "tentative", "scored"]
    with open(OUT_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in recs:
            rr = dict(r)
            for k in ("mu_model", "mu_vlit", "mu_vclu", "mu_schmidt", "mu_schmidt_q"):
                rr[k] = f"{r[k]:.4f}"
            w.writerow(rr)
    print(json.dumps({"n_predicted": len(recs), "n_scored": len(scored), "verdict": verdict,
                      "unc": cover}, indent=1))
    for name in subsets:
        line = [f"{name:16s} n={metrics[name]['model'].get('n', 0):4d}"]
        for m in models:
            s = metrics[name][m]
            if s.get("n"):
                line.append(f"{m}={s['rms']:.3f}")
        if metrics[name]["model"].get("n"):
            line.append(f"closer_vs_free={metrics[name]['model']['frac_closer_than_schmidt_free']:.2f}")
            line.append(f"closer_vs_q={metrics[name]['model']['frac_closer_than_schmidt_quenched']:.2f}")
        print("  ".join(line))


if __name__ == "__main__":
    sys.exit(main())
