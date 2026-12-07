#!/usr/bin/env python3
"""Rebuild the generated tables of ../m04-fast-kernel.md from runs/<host>/{py,c,c-1t}.json and compare-*.json.

    report.py [--write]      print the tables; --write puts each between its <!-- tables:NAME --> markers
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOC = HERE.parent / "m04-fast-kernel.md"
HOSTS = ("cake", "tosh")
RUNS = (("py", "upstream Python, 1 BLAS thread"), ("c-1t", "C kernels, 1 thread"), ("c", "C kernels, all CPUs"))
FUNCS = ("slater_ie_covariant", "delta_t_gordon_perp", "q2_slater_batch", "delta_t_box_unified", "r2_ilam_cov")


def load(host, name):
    p = HERE / "runs" / host / f"{name}.json"
    return json.loads(p.read_text()) if p.exists() else None


def stage_times(run):
    t = [float(re.search(r"\+\s*([0-9.]+)s", s["line"]).group(1)) for s in run["stages"]]
    return [b - a for a, b in zip([0.0] + t[:-1], t)]


def speed():
    out = []
    for h in HOSTS:
        py = load(h, "py")
        if not py:
            continue
        out += [f"#### {h} ({py['cpu']}, {py['cpus']} CPUs)", "",
                "| run | wall s | CPU s | speed-up | peak RSS MiB | stage 1 | stage 2 | stage 3 | stage 4 | load before |",
                "|---|---|---|---|---|---|---|---|---|---|"]
        for key, label in RUNS:
            r = load(h, key)
            if not r:
                continue
            tier = f" ({r['tier']})" if r["tier"] else ""
            st = " | ".join(f"{x:.1f}" for x in stage_times(r))
            out.append(f"| {label}{tier} | {r['wall_s']:.1f} | {r['cpu_s']:.0f} | "
                       f"{'—' if key == 'py' else f'{py['wall_s'] / r['wall_s']:.0f}×'} | {r['peak_rss_mib']:.0f} | "
                       f"{st} | {r['load_before'][0]:.0f} |")
        out.append("")
    return "\n".join(out).strip()


def functions():
    out = ["| function (self time, s) | " + " | ".join(f"{h} {k}" for h in HOSTS for k, _ in RUNS) + " |",
           "|---|" + "---|" * (len(HOSTS) * len(RUNS))]
    runs = [load(h, k) for h in HOSTS for k, _ in RUNS]
    for f in FUNCS:
        out.append(f"| `{f}` | " + " | ".join("—" if not r else f"{r['self_s'].get(f, 0.0):.1f}" for r in runs) + " |")
    out.append("| everything else | " + " | ".join(
        "—" if not r else f"{r['wall_s'] - sum(r['self_s'].get(f, 0.0) for f in FUNCS):.1f}" for r in runs) + " |")
    out.append("")
    out.append("The Python's `slater_ie_covariant` row holds its nested calls' own entries separately "
               "(`batch_4center_mw`, `c3_full_svd`, `det_and_minors`), so for Python they are in 'everything else'.")
    return "\n".join(out)


def fidelity():
    files = [(h, k, HERE / "runs" / h / f"compare-{k}.json") for h in HOSTS for k in ("c", "c-1t")]
    files = [(h, k, json.loads(p.read_text())) for h, k, p in files if p.exists()]
    out = ["| block | solves | " + " | ".join(f"{h} {k}: matrices / energy" for h, k, _ in files) + " |",
           "|---|---|" + "---|" * len(files)]
    for block, w in files[0][2]["blocks"].items():
        cells = " | ".join(f"{d['blocks'][block]['matrix_rel']:.1e} / {d['blocks'][block]['energy_rel']:.1e}"
                           for _, _, d in files)
        out.append(f"| {block} | {w['solves']} | {cells} |")
    out.append("| B(E2) results | | " + " | ".join(f"{d['be2_max_rel']:.1e}" for _, _, d in files) + " |")
    return "\n".join(out)


def main():
    tables = {"speed": speed(), "functions": functions(), "fidelity": fidelity()}
    if sys.argv[1:] != ["--write"]:
        for name, body in tables.items():
            print(f"== {name}\n{body}\n")
        return
    text = DOC.read_text()
    for name, body in tables.items():
        text = re.sub(rf"(<!-- tables:{name} -->\n).*?(\n<!-- /tables -->)", lambda m: m[1] + "\n" + body + "\n" + m[2],
                      text, flags=re.S)
    DOC.write_text(text)


if __name__ == "__main__":
    main()
