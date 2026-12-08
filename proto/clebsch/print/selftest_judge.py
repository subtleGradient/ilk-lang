"""Self-test for judge v0 on a synthetic reference and synthetic plates only.

    python3 proto/clebsch/print/selftest_judge.py

No real reference value and no real model plate is read. It checks that the podium bootstrap,
description length, in_fit exclusion and A-axis projection behave as judge-v0.toml says, and that
plates round-trip through the on-disk CSV + JSON format.
"""
import csv
import json
import math
import random
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import judge  # noqa: E402

C = judge.CFG["description_length"]["gaussian_c"]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'ok  ' if ok else 'FAIL'} {name}{'  ' + detail if detail else ''}")
    if not ok:
        FAILS.append(name)


def synthetic_reference():
    """A smooth fake binding surface; splits by a fixed pattern (not the real rules)."""
    cells = []
    for Z in range(1, 25):
        for N in range(max(0, Z - 4), Z + 7):
            A = Z + N
            if A < 2:
                continue
            v = 8000 - 9000 / A ** (1 / 3) - 100 * (N - Z) ** 2 / A
            split = ("lockbox" if N in (Z - 4, Z + 6) or (Z + 2 * N) % 11 == 0
                     else "holdout" if (3 * Z + N) % 5 == 0 else "dev")
            cells.append({"card_id": f"nuc-{Z}-{N}", "Z": Z, "N": N, "A": A,
                          "value": v, "unc": 1.0, "split": split})
    return cells


def write_plate(d, pid, axes, rows, strokes=3):
    with open(d / f"{pid}.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(judge.CFG["plate"]["csv_columns"])
        for r in rows:
            w.writerow([r.get("card_id", ""), r.get("Z", ""), r.get("N", ""), r["A"],
                        repr(r["value"]), "", 1 if r.get("in_fit") else 0])
    (d / f"{pid}.json").write_text(json.dumps({
        "id": pid, "label": pid, "family": "synthetic", "strokes": strokes,
        "strokes_breakdown": {"constants": strokes}, "fitted_on": "synthetic", "axes": axes,
        "compute_s": 0.0, "provenance": "selftest_judge.py"}))


def zn_rows(cells, f, in_fit=lambda c: False, keep=lambda c: True):
    return [{"card_id": c["card_id"], "Z": c["Z"], "N": c["N"], "A": c["A"],
             "value": c["value"] + f(c), "in_fit": in_fit(c)} for c in cells if keep(c)]


def main():
    cells = synthetic_reference()
    by = {s: sum(1 for c in cells if c["split"] == s) for s in ("dev", "holdout", "lockbox")}
    print(f"synthetic reference: {len(cells)} cells {by}")
    rng = random.Random(1)
    noise_a = {c["card_id"]: rng.gauss(0, 50) for c in cells}
    # good-b: equal to good-a on the lockbox by construction (its errors are good-a's lockbox
    # errors, shifted one cell along), so the paired differences sum to exactly zero there.
    lock = [c["card_id"] for c in cells if c["split"] == "lockbox"]
    noise_b = {c["card_id"]: rng.gauss(0, 50) for c in cells}
    noise_b.update({cid: noise_a[lock[(i + 1) % len(lock)]] for i, cid in enumerate(lock)})
    sign = {c["card_id"]: (1 if i % 2 else -1) for i, c in enumerate(cells)}

    with tempfile.TemporaryDirectory() as td:
        d = Path(td)
        write_plate(d, "good-a", "ZN", zn_rows(cells, lambda c: noise_a[c["card_id"]]))
        write_plate(d, "good-b", "ZN", zn_rows(cells, lambda c: noise_b[c["card_id"]]))
        write_plate(d, "worse", "ZN", zn_rows(cells, lambda c: 3 * noise_a[c["card_id"]] + 200))
        # Perfect, but drops a third of the lockbox: not eligible for the podium.
        write_plate(d, "perfect-sparse", "ZN",
                    zn_rows(cells, lambda c: 0.0, keep=lambda c: c["split"] != "lockbox" or c["Z"] % 3))
        # Exact +-100 keV residuals on every cell: DL is known in closed form.
        write_plate(d, "pm100", "ZN", zn_rows(cells, lambda c: 100.0 * sign[c["card_id"]]), strokes=5)
        # Perfect on every lockbox/holdout cell only because they were in its fit (a lookup):
        # the flagged cells must not count there. Elsewhere it is off by 1000 keV.
        write_plate(d, "lookup", "ZN",
                    zn_rows(cells, lambda c: 0.0 if c["split"] != "dev" else 1000.0,
                            in_fit=lambda c: c["split"] != "dev"))
        # The same lookup with its in_fit cells' values wrecked: holdout/lockbox/podium unchanged.
        write_plate(d, "lookup-wrecked", "ZN",
                    zn_rows(cells, lambda c: 9e5 if c["split"] != "dev" else 1000.0,
                            in_fit=lambda c: c["split"] != "dev"))
        # An A-axis plate equal to the most-bound isobar at every A, plus 10 keV.
        proj = judge.project_a(cells)
        write_plate(d, "a-axis", "A", [{"A": A, "value": c["value"] + 10.0} for A, c in proj.items()])
        plates = judge.load_plates(d)

    check("plates round-trip through CSV + JSON", len(plates) == 8, f"{len(plates)} loaded")
    board = judge.score(plates, cells)
    s = {b["id"]: b for b in board["board"]}
    zn = {pid: b["podium"]["ZN"] for pid, b in s.items() if "ZN" in b["podium"]}

    # --- podium bootstrap
    print("\npodium (ZN):")
    for pid, r in sorted(zn.items()):
        p = r["p_le_best"]
        print(f"  {pid:15s} cov={r['coverage']:.2f} mse={r['mse_keV2'] if r['mse_keV2'] is None else round(r['mse_keV2'])}"
              f" eligible={r['eligible']} p={'-' if p is None else f'{p:.3f}'} podium={r['on_podium']}")
    best = zn["good-a"]["best"]
    check("best plate is one of the two equal-quality plates", best in ("good-a", "good-b"), best)
    check("best plate has p = 1 and is on the podium", zn[best]["p_le_best"] == 1.0 and zn[best]["on_podium"])
    other = "good-b" if best == "good-a" else "good-a"
    check("equal lockbox MSE by construction", abs(zn[other]["mse_keV2"] - zn[best]["mse_keV2"]) < 1e-6)
    check("statistically equal plate shares the podium", zn[other]["on_podium"],
          f"p={zn[other]['p_le_best']:.3f}")
    check("clearly worse plate is off the podium", zn["worse"]["eligible"] and not zn["worse"]["on_podium"],
          f"p={zn['worse']['p_le_best']:.3f}")
    check("perfect plate under 90% lockbox coverage is not eligible",
          zn["perfect-sparse"]["coverage"] < 0.9 and not zn["perfect-sparse"]["eligible"],
          f"coverage={zn['perfect-sparse']['coverage']:.2f}")
    rerun = judge.score(plates, cells)
    check("bootstrap is deterministic (seed 0)",
          [b["podium"] for b in rerun["board"]] == [b["podium"] for b in board["board"]])
    x = [rng.gauss(0, 1) for _ in range(100)]
    d = x + [-v for v in x]  # exactly zero mean, symmetric
    check("bootstrap_p of an all-zero difference is 1", judge.bootstrap_p([0.0] * 50, 2000, 0) == 1.0)
    check("bootstrap_p of an all-positive difference is 0", judge.bootstrap_p([1.0] * 50, 2000, 0) == 0.0)
    p0 = judge.bootstrap_p(d, 2000, 0)
    check("bootstrap_p of a zero-mean difference is near 0.5", 0.2 < p0 < 0.8, f"p={p0:.3f}")

    # --- description length
    print("\ndescription length:")
    for pid in sorted(s):
        dl = s[pid]["description_length"]
        print(f"  {pid:15s} bits={dl['bits']:9.1f} raw={dl['raw_bits']:9.1f} ratio={dl['ratio']:.3f}"
              f" n={dl['n']} uncovered={dl['uncovered']} sigma_r={dl['sigma_r_keV']}")
    vals = [c["value"] for c in cells]
    mu = sum(vals) / len(vals)
    sv = math.sqrt(sum((v - mu) ** 2 for v in vals) / len(vals))
    raw = len(cells) * math.log2(C * sv)
    dl = s["pm100"]["description_length"]
    want = 32 * 5 + len(cells) * math.log2(C * 100.0)
    check("DL matches 32k + n log2(4.133 sigma_r) for exact +-100 keV residuals",
          abs(dl["bits"] - want) < 1e-6 and abs(dl["sigma_r_keV"] - 100.0) < 1e-9,
          f"{dl['bits']:.3f} vs {want:.3f}")
    check("raw bits = cells * log2(4.133 sigma_values)", abs(dl["raw_bits"] - raw) < 1e-6)
    empty = {"meta": {}, "rows": {}}
    e = judge.description_length(empty["rows"], judge.axis_cells(cells, "ZN"), 0)
    check("an empty plate with no strokes costs exactly raw (ratio 1)", abs(e["ratio"] - 1.0) < 1e-12)
    sp = s["perfect-sparse"]["description_length"]
    want_sp = 32 * 3 + sp["uncovered"] * math.log2(C * sv)
    check("uncovered cells cost raw bits; perfect covered cells cost 0 (max(0, .) clamp)",
          sp["uncovered"] > 0 and abs(sp["bits"] - want_sp) < 1e-6)
    tiny = {k: {"value": c["value"] + 0.1, "in_fit": False} for k, c in judge.axis_cells(cells, "ZN").items()}
    t = judge.description_length(tiny, judge.axis_cells(cells, "ZN"), 0)
    check("residuals below 1/4.133 keV cost 0 bits, not negative", t["bits"] == 0.0)

    # --- in_fit exclusion
    print("\nin_fit exclusion:")
    lk, lw = s["lookup"]["splits"], s["lookup-wrecked"]["splits"]
    for pid in ("lookup", "lookup-wrecked"):
        sp_ = s[pid]["splits"]
        print(f"  {pid:15s} " + "  ".join(f"{k}: scored={v['scored']}/{v['cells']} rms={v['rms_keV']}"
                                          for k, v in sp_.items()))
    check("in_fit cells are excluded from holdout and lockbox",
          lk["holdout"]["scored"] == 0 and lk["lockbox"]["scored"] == 0)
    check("in_fit cells still count on dev", lk["dev"]["scored"] == by["dev"])
    check("in_fit values cannot move holdout, lockbox or podium scores",
          lk["holdout"] == lw["holdout"] and lk["lockbox"] == lw["lockbox"]
          and zn["lookup"] == zn["lookup-wrecked"])
    check("a plate whose lockbox is all in_fit is not eligible for the podium",
          zn["lookup"]["coverage"] == 0.0 and not zn["lookup"]["eligible"])
    check("in_fit cells still count in description length",
          s["lookup-wrecked"]["description_length"]["bits"] > s["lookup"]["description_length"]["bits"])

    # --- A-axis projection
    print("\nA-axis projection:")
    a = s["a-axis"]
    print(f"  a-axis: rms per split {[(k, v['rms_keV']) for k, v in a['splits'].items()]}")
    check("A plate is compared with the most-bound isobar (10 keV offset reads as 10 keV)",
          all(v["rms_keV"] is None or abs(v["rms_keV"] - 10.0) < 1e-9 for v in a["splits"].values()))
    check("A plate enters only the A podium", set(a["podium"]) == {"A"})
    check("ZN plates are also read on the A axis", "A" in s["good-a"]["podium"])
    pa = s["pm100"]["podium"]["A"]
    check("ZN plate read on A uses the isobar's own residual",
          pa["mse_keV2"] is not None and abs(pa["mse_keV2"] - 1e4) < 1e-6)

    print(f"\njudge {judge.identity()}: {'ALL OK' if not FAILS else f'{len(FAILS)} FAILED: {FAILS}'}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
