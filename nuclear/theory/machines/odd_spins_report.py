"""Tables and scores for the odd-spins task (ours). Pure Python, no NumPy.

    python3 odd_spins_report.py RESULT.json            markdown tables to stdout
    python3 odd_spins_report.py RESULT.json --score    also the preregistered score block

Scored grid: M05 at the author's (r_m, n_g) = (18 fm, 320); Woods-Saxon at h = 0.01 fm,
box 25 fm. A scored root whose value moves by more than BOX_TOL between the smallest and the
largest box is flagged "box-limited" but still scored at the scored grid (prereg rule).

Preregistered score (forecast mode; frozen in the prereg commit, see
nuclear/theory/results/odd-spins-prereg.md):
  S  = number correct of: gs J^pi of 57Ni, 57Cu, 55Ni, 55Co (lowest particle root / highest
       hole root), plus the ordering eps(1p3/2) < eps(0f5/2) < eps(1p1/2) in 57Ni and 57Cu.
       6 items.
  E1 = mean |eps_model - eps_meas| over the four measured-gs orbitals (1p3/2 in 57Ni and
       57Cu, 0f7/2 hole in 55Ni and 55Co); eps_meas = -S_n or -S_p (AME2020).
  E2 = mean |Ex_model - Ex_meas| over Ex(0f5/2), Ex(1p1/2) in 57Ni and 57Cu, with
       Ex_model = eps(orbital) - eps(1p3/2); Ex_meas = lowest ENSDF level of that J^pi.
  M05 earns credit only if S_M05 >= S_WS and E1_M05 < E1_WS and E2_M05 < E2_WS, against
  the Universal Woods-Saxon set. Seminole is in-sample on these nuclei and is shown for
  reference only.
"""
import json
import sys

BOX_TOL = 0.1  # MeV
SCORED = "18/320"
BOXES = ("18/320", "36/640")
WS_SETS = ("universal", "seminole")


def m05_orbs(d, lab):
    for core, g in d["m05"].items():
        if lab in g[SCORED]:
            return {k: g[k][lab] for k in g}
    raise KeyError(lab)


def box_flag_m05(d, lab, orb):
    g = m05_orbs(d, lab)
    a, b = (g[k]["orbitals"][orb]["eps"] for k in BOXES)
    return abs(b - a) > BOX_TOL


def box_flag_ws(d, pset, lab, orb):
    sh = d["ws"][pset][lab]["conv_shift"]["h=0.01,box=40.0"][orb]
    return abs(sh) > BOX_TOL


def model_view(d, model, lab):
    """(eps per orbital, gs dict, box-flag fn) for 'm05' or a WS set."""
    if model == "m05":
        g = m05_orbs(d, lab)[SCORED]
        eps = {k: v["eps"] for k, v in g["orbitals"].items()}
        return eps, g["gs"], (lambda o: box_flag_m05(d, lab, o))
    w = d["ws"][model][lab]
    return w["orbitals"], w["gs"], (lambda o: box_flag_ws(d, model, lab, o))


def gs_orbital_of(meas):
    """The measured gs orbital: the first orbital listed with Ex = 0."""
    for o, v in meas["orbitals"].items():
        if v is not None and abs(v["Ex_MeV"]) < 1e-9:
            return o
    return None


def table(d):
    labs = list(d["measured"].keys())
    lines = []
    lines.append("| nucleus | measured gs | model | predicted gs (lowest root) | ε(meas-gs orbital) model / meas | Δ | "
                 "excited orbitals: Ex model / meas (MeV) |")
    lines.append("|---|---|---|---|---|---|---|")
    for lab in labs:
        meas = d["measured"][lab]
        go = gs_orbital_of(meas)
        e_meas = meas["orbitals"][go]["eps_MeV"]
        for model in ("m05",) + WS_SETS:
            eps, gs, flag = model_view(d, model, lab)
            ok = "✓" if gs["jp"] == meas["gs_jp"] else "✗"
            e_mod = eps[go]
            exc = []
            for o, v in meas["orbitals"].items():
                if o == go or v is None:
                    continue
                exm = eps[o] - e_mod
                sign = 1 if meas["kind"] == "particle" else -1
                exc.append(f"{o} {sign * exm:+.2f} / {v['Ex_MeV']:.2f}{' (box)' if flag(o) else ''}")
            name = {"m05": "M05 3A", "universal": "WS Universal", "seminole": "WS Seminole (in-sample)"}[model]
            lines.append(f"| {lab if model == 'm05' else ''} | {meas['gs_jp'] if model == 'm05' else ''} | {name} | "
                         f"{gs['orbital']} {gs['jp']} {ok} ({gs['eps']:+.3f}) | {e_mod:+.3f}{' (box)' if flag(go) else ''} "
                         f"/ {e_meas:+.3f} | {e_mod - e_meas:+.3f} | {'; '.join(exc)} |")
    return "\n".join(lines)


def summary(d):
    """Descriptive totals over every system in the file (replay use; not the prereg score)."""
    out = []
    for model in ("m05",) + WS_SETS:
        n = ok = 0
        eg, ex, exb = [], [], 0
        for lab, meas in d["measured"].items():
            eps, gs, flag = model_view(d, model, lab)
            n += 1
            ok += gs["jp"] == meas["gs_jp"]
            go = gs_orbital_of(meas)
            eg.append(abs(eps[go] - meas["orbitals"][go]["eps_MeV"]))
            sign = 1 if meas["kind"] == "particle" else -1
            for o, v in meas["orbitals"].items():
                if o == go or v is None:
                    continue
                if flag(o) or flag(go):
                    exb += 1
                    continue
                ex.append(abs(sign * (eps[o] - eps[go]) - v["Ex_MeV"]))
        out.append(f"| {model} | {ok}/{n} | {sum(eg) / len(eg):.2f} | {sum(ex) / len(ex):.2f} (n={len(ex)}, "
                   f"{exb} box-limited skipped) |")
    return "| model | gs J^π | MAE ε(gs orbital) MeV | MAE Ex MeV |\n|---|---|---|---|\n" + "\n".join(out)


def score(d, model):
    items = []
    e1, e2 = [], []
    for lab in ("57Ni", "57Cu", "55Ni", "55Co"):
        meas = d["measured"][lab]
        eps, gs, flag = model_view(d, model, lab)
        items.append((f"{lab} gs {gs['jp']} vs {meas['gs_jp']}", gs["jp"] == meas["gs_jp"]))
        go = gs_orbital_of(meas)
        e1.append((lab, eps[go], meas["orbitals"][go]["eps_MeV"], flag(go)))
        if lab in ("57Ni", "57Cu"):
            a, b, c = eps["1p3/2"], eps["0f5/2"], eps["1p1/2"]
            items.append((f"{lab} order p3/2<f5/2<p1/2 (model {a:+.2f},{b:+.2f},{c:+.2f})", a < b < c))
            for o in ("0f5/2", "1p1/2"):
                e2.append((f"{lab} {o}", eps[o] - a, meas["orbitals"][o]["Ex_MeV"], flag(o) or flag("1p3/2")))
    S = sum(1 for _, ok in items if ok)
    E1 = sum(abs(m - x) for _, m, x, _ in e1) / len(e1)
    E2 = sum(abs(m - x) for _, m, x, _ in e2) / len(e2)
    return {"S": S, "items": items, "E1": E1, "e1": e1, "E2": E2, "e2": e2}


def main():
    d = json.load(open(sys.argv[1]))
    print(f"host {d['env']['host']}, wall {d['wall_s']} s, peak RSS {d['peak_rss_mib']} MiB, "
          f"M05 {d['env']['pin']}, own sha {d['env']['own_sha256']}\n")
    print(table(d))
    print()
    print(summary(d))
    if "--score" in sys.argv:
        res = {m: score(d, m) for m in ("m05",) + WS_SETS}
        for m, r in res.items():
            print(f"\n### {m}: S = {r['S']}/6, E1 = {r['E1']:.3f} MeV, E2 = {r['E2']:.3f} MeV")
            for t, ok in r["items"]:
                print(f"- {'✓' if ok else '✗'} {t}")
            for lab, mo, x, fl in r["e1"]:
                print(f"- E1 {lab}: {mo:+.3f} vs {x:+.3f} (Δ {mo - x:+.3f}){' box-limited' if fl else ''}")
            for lab, mo, x, fl in r["e2"]:
                print(f"- E2 {lab}: {mo:+.3f} vs {x:+.3f} (Δ {mo - x:+.3f}){' box-limited' if fl else ''}")
        m, u = res["m05"], res["universal"]
        credit = m["S"] >= u["S"] and m["E1"] < u["E1"] and m["E2"] < u["E2"]
        print(f"\nVERDICT: M05 {'EARNS' if credit else 'does NOT earn'} credit vs WS Universal "
              f"(S {m['S']} vs {u['S']}, E1 {m['E1']:.3f} vs {u['E1']:.3f}, E2 {m['E2']:.3f} vs {u['E2']:.3f}); "
              f"WS Universal spins {'perfect' if u['S'] == 6 else 'not perfect'} ({u['S']}/6)")


if __name__ == "__main__":
    main()
