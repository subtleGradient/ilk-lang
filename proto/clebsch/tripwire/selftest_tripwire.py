"""Self-test of tripwire v0. Light (seconds, numpy + scipy; bun for the JS parity). Prints PASS/FAIL per check.

    uv run --no-project --with numpy --with scipy python proto/clebsch/tripwire/selftest_tripwire.py [--reserved]

1. His own gated star placements pass every state item (his placement, his static V, every predicate). With
   --reserved the reserved placements are checked too, and only counts are printed.
2. Printed static V of every captured Module 02 architecture is reproduced by his eval_assembly on the capture.
3. Small changes trip: a 0.01 fm shift of one 4He knot; a 0.1 deg turn about its own axis; a tube crossing.
4. A path aborts at the first deviation with a receipt, and a locked path refuses to restart.
5. Toy models: a tether fails law:invariance; a model that relabels badly fails it too; per-nuclide and fitted
   terms fail G0; a file with his 4He coordinates is caught as memorised.
6. tripwire.js gives the same answers as tripwire.py (V_M02, contact ratio, linking, placement deviation).
"""
import json
import math
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tripwire as T  # noqa: E402

RES = []


def check(name, ok, detail=""):
    RES.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


def rot(axis, deg):
    a = np.asarray(axis, float) / np.linalg.norm(axis)
    t = math.radians(deg)
    K = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
    return np.eye(3) + math.sin(t) * K + (1 - math.cos(t)) * K @ K


def main(reserved=False):
    split = "all" if reserved else "dev"
    # 1, 2
    n_ok = n_all = 0
    for it in T.curated(split, "placement"):
        if not it["gated"]:
            continue
        res = T.check_state(it["nuclide"], it["state"], split, stop_at_first=False)
        n_all += 1
        n_ok += all(r["ok"] for r in res)
        if not reserved:
            check(f"his star {it['nuclide']} passes its own items", all(r["ok"] for r in res),
                  "; ".join(f"{r['item']}" for r in res if not r["ok"]))
    if reserved:
        check("his gated star placements (dev + reserved) pass their own items", n_ok == n_all, f"{n_ok}/{n_all}")
    bad = []
    for it in T.curated(split, "static_v"):
        v = T.v_m02(T.as_state(it["state"]))
        if abs(v - it["value"]) > it["tolerance"]:
            bad.append(it["id"] if not reserved else "reserved")
    check("printed static V reproduced on every captured architecture", not bad, str(bad[:4]))
    # 3
    he4 = next(it for it in T.curated("dev", "placement") if it["nuclide"] == "4He")
    st = T.as_state(he4["state"])
    tol = he4["tolerance"]
    s1 = {**st, "C": st["C"].copy()}
    s1["C"][0] = s1["C"][0] + np.array([2 * tol["pair_distance_fm"], 0, 0])
    r = T.check_state("4He", s1)
    check(f"a {2 * tol['pair_distance_fm']:.4f} fm shift of one 4He knot (2x tolerance) trips the placement",
          not r[-1]["ok"] and r[-1]["item"] == "place:4He", json.dumps(r[-1]["deviation"]))
    s1h = {**st, "C": st["C"].copy()}
    s1h["C"][0] = s1h["C"][0] + np.array([0.4 * tol["pair_distance_fm"], 0, 0])
    r = T.check_state("4He", s1h, skip=("static_v",))
    check("a shift of 0.4x tolerance does not trip the placement",
          all(x["ok"] for x in r if x["item"] == "place:4He"))
    s2 = {**st, "F": st["F"].copy()}
    e3 = s2["F"][1][:, 2]
    s2["F"][1] = rot(e3, 2 * tol["relative_turn_deg"]) @ s2["F"][1]
    r = T.check_state("4He", s2)
    check(f"a {2 * tol['relative_turn_deg']:.3f} deg turn of one knot about its own axis trips", not r[-1]["ok"],
          json.dumps(r[-1]["deviation"]))
    s3 = {**st, "C": st["C"].copy(), "kinds": st["kinds"]}
    s3["C"][1] = s3["C"][0] + np.array([0.05, 0, 0])
    r = T.check_state("4He", s3, skip=("placement", "static_v"), stop_at_first=False)
    crossed = [x for x in r if x["item"] == "pred:no-crossing"][0]
    check("two knots 0.05 fm apart trip no-crossing", not crossed["ok"], f"ratio {crossed['value']:.3f}")
    relaxed = T.ROOT / "proto/clebsch/wallchart/data/live-relaxed/nuc-2-2.json"
    if relaxed.exists():
        r = T.check_state("4He", T.load_state_file(relaxed), stop_at_first=False)
        v = [x for x in r if x["item"] == "V:4He:m02-4He"][0]
        check("the r1 relaxed 4He (V = -817) trips placement and static V",
              not v["ok"] and not [x for x in r if x["item"] == "place:4He"][0]["ok"], f"V = {v['value']:.2f}")
    # 4
    tmp = Path(tempfile.mkdtemp())
    old_kills, old_locks = T.KILLS, T.LOCKS
    T.KILLS, T.LOCKS = tmp / "kills", tmp / "locks"
    try:
        tw = T.Tripwire("selftest/4He", "4He", model_id="toy")
        assert tw.check(st, 0) is None
        try:
            tw.check(s1, 7)
            check("path aborts at the first deviation", False)
        except T.TripwireAbort as e:
            rec = e.receipt
            check("path aborts at the first deviation, with a receipt", rec["step"] == 7 and rec["item"] == "place:4He"
                  and (T.ROOT / rec["grave"]).exists() if False else rec["step"] == 7 and rec["item"] == "place:4He",
                  f"{rec['item']} at step {rec['step']}")
            check("the receipt is buried", any(T.KILLS.glob("*.json")))
        try:
            T.Tripwire("selftest/4He", "4He", model_id="toy")
            check("a tripped path refuses to restart", False)
        except RuntimeError:
            check("a tripped path refuses to restart", True)
    finally:
        T.KILLS, T.LOCKS = old_kills, old_locks
        shutil.rmtree(tmp)
    # 5
    class Toy:
        name, h = "toy", 0.01

        def __init__(self, tether=False, relabel_bug=False, terms=None, files=()):
            self.tether, self.bug, self.terms, self.files = tether, relabel_bug, terms, list(files)

        def identity(self):
            return "toy"

        def manifest(self):
            return {"terms": self.terms or [{"name": "free", "provenance": ["OURS: toy"], "params": {}}],
                    "files": self.files}

        def system(self, kinds):
            return {"kinds": kinds, "anchor": None}

        def energy(self, s, x, R):
            if self.tether:
                if s["anchor"] is None:
                    s["anchor"] = np.array(x)
                return 0.5 * 100 * ((np.asarray(x) - s["anchor"]) ** 2).sum((1, 2))
            if self.bug:                         # depends on which index holds which knot
                return np.asarray(x)[:, 0, 0] * 0 + np.linalg.norm(np.asarray(x)[:, 0] - np.asarray(x)[:, 1], axis=-1)
            return np.zeros(len(x))

    inv, fails, *_ = T.law_invariance(Toy(tether=True), he4["state"])
    check("a tether fails law:invariance", not inv["ok"], fails[0] if fails else "")
    inv, fails, *_ = T.law_invariance(Toy(relabel_bug=True), he4["state"])
    check("a label-dependent energy fails law:invariance", not inv["ok"], fails[-1] if fails else "")
    inv, fails, *_ = T.law_invariance(Toy(), he4["state"])
    check("a free model passes law:invariance", inv["ok"])
    a = T.audit_manifest(Toy(terms=[{"name": "per-nuclide well", "provenance": ["OURS: x"], "params": {"k": 1},
                                     "per_nuclide": True},
                                    {"name": "fitted", "provenance": ["tex l.850"], "params": {},
                                     "fitted_to": ["place:4He"]},
                                    {"name": "made up", "provenance": ["lean no_such_theorem"], "params": {}}]))
    check("G0 fails per-nuclide, fitted and unresolvable terms", not a["pass"] and len(a["fails"]) == 3,
          "; ".join(a["fails"]))
    a = T.audit_manifest(Toy(terms=[{"name": "V", "provenance": ["M02 l.258-306", "lean noether_lorentz_spin_conservation",
                                                                   "tex l.850"], "params": {}}]))
    check("G0 resolves tex, module and Lean provenance", a["pass"], json.dumps(a["terms"][0]["provenance"]))
    f = Path(tempfile.mkdtemp()) / "memo.py"
    c = he4["state"]["C"][0]
    f.write_text(f"X0 = [{c[0]:.6f}, {c[1]:.6f}, {c[2]:.6f}]\nG = 0.707107\n")
    a = T.audit_manifest(Toy(files=[f]))
    check("his 4He coordinates in a model file are caught; 1/sqrt2 is not", not a["pass"] and
          all("0.707107" not in x for x in a["fails"]), "; ".join(a["fails"][:2]))
    shutil.rmtree(f.parent)
    # 6
    if shutil.which("bun"):
        T.export_js() if not T.STATES_FILE.exists() else None
        states = [it for it in T.curated("dev", "placement") if it["gated"]] + \
            [it for it in T.curated("dev", "static_v")][:6]
        payload = [{"nuclide": it["nuclide"], "state": it["state"]} for it in states]
        pp = Path(tempfile.mkdtemp()) / "in.json"
        pp.write_text(json.dumps(payload))
        js = f"""
const TW = require({json.dumps(str(T.JS_FILE))});
const data = JSON.parse(require('fs').readFileSync({json.dumps(str(T.STATES_FILE))}, 'utf8'));
const tw = TW.create(data);
const cases = JSON.parse(require('fs').readFileSync({json.dumps(str(pp))}, 'utf8'));
const out = cases.map(c => {{ const s = {{kinds: c.state.kinds, C: c.state.C, F: c.state.F, names: c.state.names}};
  return {{V: s.kinds.length > 1 ? tw.vM02(s) : 0, contact: tw.minContact(s)[0], link: tw.linking(s)[0],
          ok: tw.check(c.nuclide, s).every(r => r.ok)}}; }});
console.log(JSON.stringify(out));"""
        jf = pp.parent / "t.cjs"
        jf.write_text(js)
        out = json.loads(subprocess.run(["bun", str(jf)], capture_output=True, text=True, check=True).stdout)
        dv = dc = dl = 0.0
        okall = True
        for c, o in zip(payload, out):
            st = T.as_state(c["state"])
            dv = max(dv, abs(o["V"] - (T.v_m02(st) if len(st["kinds"]) > 1 else 0)))
            pc = T.min_contact_ratio(st)[0]
            dc = max(dc, abs((o["contact"] or 0) - (pc or 0)))
            dl = max(dl, abs(o["link"] - T.linking(st)[0]))
            okall &= o["ok"] == all(r["ok"] for r in T.check_state(c["nuclide"], st))
        check("tripwire.js = tripwire.py on his placements", dv < 1e-8 and dc < 1e-9 and dl < 1e-9 and okall,
              f"|dV| {dv:.2e} MeV, |dcontact| {dc:.2e}, |dlink| {dl:.2e}, verdicts agree {okall}")
        # the JS path on a perturbed 4He
        js2 = f"""
const TW = require({json.dumps(str(T.JS_FILE))});
const tw = TW.create(JSON.parse(require('fs').readFileSync({json.dumps(str(T.STATES_FILE))}, 'utf8')));
const s = {json.dumps({"kinds": st["kinds"], "C": s1["C"].tolist(), "F": st["F"].tolist()})};
let got = null; const p = tw.path("selftest/4He", "4He", {{onTrip: r => got = r}});
p.check(s, 3); console.log(JSON.stringify(got));"""
        jf.write_text(js2)
        rec = json.loads(subprocess.run(["bun", str(jf)], capture_output=True, text=True, check=True).stdout)
        check("tripwire.js path trips on the same 0.01 fm shift", rec and rec["item"] == "place:4He" and rec["step"] == 3,
              json.dumps(rec["deviation"]) if rec else "")
        shutil.rmtree(pp.parent)
    else:
        check("bun available for the JS parity test", False)
    n = sum(ok for _, ok in RES)
    print(f"\n{n}/{len(RES)} checks pass")
    return 0 if n == len(RES) else 1


if __name__ == "__main__":
    sys.exit(main("--reserved" in sys.argv))
