#!/usr/bin/env python3
"""Tables for m05-fast-kernel.md from speed-*.json and converged-*.json (stdlib only).

  report.py           print every table
  report.py --write   also put them into ../m05-fast-kernel.md after the <!-- tables:NAME --> markers
"""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

W = Path(__file__).resolve().parent
CORES = ["16O", "20Ne", "24Mg", "28Si", "32S", "36Ar", "40Ca", "52Fe", "56Ni"]


def runs(name):
    p = W / name
    return {(r["kind"], r["core"], r["set"], r["N"]): r for r in json.loads(p.read_text())["runs"]
            if "error" not in r} if p.exists() else {}


def gas(st, na):
    """Dominant-term counts per projection, derived from the C kernel's counters (not instrumented)."""
    n2, rows, centres, lanes = na * na, st["rows"], st["centres"], st["centre_lanes"]
    ls = lanes // (centres * na)
    py_exp = 5 * rows * n2 + 29 * rows
    py_mac = 4 * rows * n2 * n2 + 30 * rows * n2 + 11 * 28 * rows
    c_exp = 5 * lanes + 29 * 2 * centres
    c_mac = (15 + 3 + 6) * lanes + 12 * centres * ls + 11 * 28 * 2 * centres
    return py_exp, py_mac, c_exp, c_mac


def f(x):
    return "—" if x is None else (f"{x:.0f}" if x >= 100 else f"{x:.1f}" if x >= 10 else f"{x:.2f}")


# on tosh the Python baseline is the one-BLAS-thread rerun (see speed-tosh-pydefault.json for why)
PY_FILE = {"cake": "speed-cake.json", "tosh": "speed-tosh-py1.json"}


def speed(host):
    d = {k: v for k, v in runs(f"speed-{host}.json").items() if k[0] != "py"}
    d.update({k: v for k, v in runs(PY_FILE[host]).items() if k[0] == "py"})
    return d


def section_speed():
  for host in ("cake", "tosh"):
    d = speed(host)
    if not d:
        continue
    for n in (32, 48):
        print(f"\n### {host}, N = {n}\n")
        print("| core | reps | Python wall s | Python CPU s | C 1 thread s | C all CPUs s | Py / C1 | Py / Call | "
              "peak MiB Py / C | max rel diff |")
        print("|---|---|---|---|---|---|---|---|---|---|")
        tot = {"py": 0.0, "pyc": 0.0, "c1": 0.0, "call": 0.0}
        full = True
        for c in CORES:
            py, c1, ca = (d.get((k, c, "printed", n)) for k in ("py", "c1", "call"))
            if not (py and c1 and ca):
                full = False
            rel = max(abs(a / b - 1) for a, b in zip(ca["acc"], py["acc"])) if py and ca else None
            for k, r in (("py", py), ("c1", c1), ("call", ca)):
                tot[k] += r["wall_s"] if r else 0.0
            tot["pyc"] += py["cpu_s"] if py else 0.0
            g = lambda r, key: r[key] if r else None
            ratio = lambda a, b: f"{a['wall_s'] / b['wall_s']:.0f}×" if a and b else "—"
            print(f"| {c} | {ca['stats']['representatives']} | {f(g(py, 'wall_s'))} | {f(g(py, 'cpu_s'))} | "
                  f"{f(g(c1, 'wall_s'))} | {f(g(ca, 'wall_s'))} | {ratio(py, c1)} | {ratio(py, ca)} | "
                  f"{f(g(py, 'peak_rss_MiB'))} / {f(g(ca, 'peak_rss_MiB'))} | {'—' if rel is None else f'{rel:.1e}'} |")
        if full:
            print(f"| **all nine** | | **{f(tot['py'])}** | {f(tot['pyc'])} | **{f(tot['c1'])}** | "
                  f"**{f(tot['call'])}** | **{tot['py'] / tot['c1']:.0f}×** | **{tot['py'] / tot['call']:.0f}×** | | |")
        loads = [r["load_before"][0] for k, r in d.items() if k[3] == n]
        print(f"\n1-minute load before the runs: {min(loads):.0f}–{max(loads):.0f}.")

def section_gas():
  d = runs("speed-cake.json")
  print()
  print("| core | quadruple rows | centres | exp Python | exp C | MAC Python | MAC C | MAC ratio |")
  print("|---|---|---|---|---|---|---|---|")
  for c in CORES:
      r = d.get(("call", c, "printed", 48))
      if r:
          pe, pm, ce, cm = gas(r["stats"], r["na"])
          print(f"| {c} | {r['stats']['rows']:.3g} | {r['stats']['centres']:.3g} | {pe:.3g} | {ce:.3g} | {pm:.3g} | "
                f"{cm:.3g} | {pm / cm:.0f}× |")

def section_converged():
    for host in ("cake", "tosh"):
        d = runs(f"converged-{host}.json")
        if not d:
            continue
        for which in ("printed", "variational"):
            print(f"\n### Converged, {which} winners, {host}\n")
            print("| core | architecture | s fm | E_C3 | E_LOCV4 | r_E | E_LOCV4 N48 − N40 | wall s N=48 |")
            print("|---|---|---|---|---|---|---|---|")
            wall = cpu = 0.0
            for c in CORES:
                r = d.get(("call", c, which, 48))
                r40 = d.get(("call", c, which, 40))
                if not r:
                    continue
                wall += r["wall_s"]
                cpu += r["cpu_s"]
                delta = f"{r['E_LOCV4'] - r40['E_LOCV4']:+.4f}" if r40 else "—"
                print(f"| {c} | {r['arch']} | {r['scale_fm']:.2f} | {r['E_C3']:.3f} | {r['E_LOCV4']:.3f} | "
                      f"{r['r_E']:.4f} | {delta} | {f(r['wall_s'])} |")
            print(f"\nAll nine at N = 48: {wall:.1f} s wall, {cpu:.1f} s CPU.")

    # cross-host agreement of the converged numbers
    a, b = runs("converged-cake.json"), runs("converged-tosh.json")
    both = set(a) & set(b)
    if both:
        m = max(abs(x / y - 1) for k in both for x, y in zip(a[k]["acc"], b[k]["acc"]))
        print(f"\ncake vs tosh over {len(both)} converged runs: max relative difference {m:.1e}")


def section_hosts():
    print("\n| run | host | wall s | peak RSS MiB |")
    print("|---|---|---|---|")
    for host in ("cake", "tosh"):
        d = speed(host)
        for kind, label in (("py", "Python"), ("c1", "C, 1 thread"), ("call", "C, all CPUs")):
            for n in (32, 48):
                r = [v for k, v in d.items() if k[0] == kind and k[3] == n]
                if r:
                    print(f"| {label}, N = {n}, {len(r)} cores | {host} | {sum(x['wall_s'] for x in r):.1f} | "
                          f"{max(x['peak_rss_MiB'] for x in r):.0f} |")
        c = runs(f"converged-{host}.json")
        if c:
            print(f"| converged runs, {len(c)} projections | {host} | {sum(x['wall_s'] for x in c.values()):.1f} | "
                  f"{max(x['peak_rss_MiB'] for x in c.values()):.0f} |")
    for host in ("cake", "tosh"):
        p = W / f"speed-{host}.json"
        if p.exists():
            e = json.loads(p.read_text())["env"]
            print(f"\n{host}: {e['platform']}, {e['cpus']} CPUs, Python {e['python']}, NumPy {e['numpy']}, "
                  f"SciPy {e['scipy']}, {e['cc']}.")


SECTIONS = {"speed": section_speed, "gas": section_gas, "converged": section_converged, "hosts": section_hosts}
doc = W.parent / "m05-fast-kernel.md"
text = doc.read_text()
for name, fn in SECTIONS.items():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        fn()
    body = buf.getvalue().strip("\n").replace("### ", "#### " if name != "gas" else "#### ")
    print(buf.getvalue())
    block = f"<!-- tables:{name} -->\n\n{body}\n\n<!-- /tables -->"
    pattern = rf"<!-- tables:{name} -->(?:.*?<!-- /tables -->)?"
    text = re.sub(pattern, lambda m: block, text, count=1, flags=re.S)
if "--write" in sys.argv:
    doc.write_text(text)
