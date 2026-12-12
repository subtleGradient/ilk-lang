#!/usr/bin/env python3
"""Score raw model answers mechanically and write the tables.

    python3 score.py RUNDIR [--rules REV] [--out NAME]   # reads RUNDIR/raw/*.jsonl, writes RUNDIR/NAME.{jsonl,md}

Each answer is scored under the checker rules of its own run (`rev` in the record, vocab.toml [rules]) unless
--rules overrides it: that is how r1's answers are re-scored under r2's rules, to separate what the rule change
bought from what the prompt change bought. NAME defaults to `scores` (or `scores-rules-REV` with --rules).

Each answer gets the highest rung it reached on ui.py's ladder (none < parsed < vocab < wired < accepted < task)
and the reason it stopped. The headline number is `task`: the scripted transcript passed in the headless host.
`ok` in the tables = reached `task`; the cell shows ok/total. Laws (L1-L3) are counted separately, never gates.
"""
import collections, json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tasks, ui  # noqa: E402

RUNGS = ["none", "parsed", "vocab", "wired", "accepted", "task"]


def main(argv):
    run = Path(argv[0])
    opts = dict(zip(argv[1::2], argv[2::2]))
    rules = opts.get("--rules")
    name = opts.get("--out", f"scores-rules-{rules}" if rules else "scores")
    rows = []
    for f in sorted((run / "raw").glob("*.jsonl")):
        for line in f.open():
            d = json.loads(line)
            ui.set_rev(rules or d["rev"])
            s = tasks.score(d["notation"], d["task"], d["answer"])
            rows.append({k: d[k] for k in ("model", "params", "notation", "task", "temp", "seed")} | s)
    with open(run / f"{name}.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r) + "\n")

    models = list(dict.fromkeys(r["model"] for r in rows))
    notations = list(dict.fromkeys(r["notation"] for r in rows))
    params = {r["model"]: r["params"] for r in rows}
    cell = collections.defaultdict(lambda: [0, 0])
    for r in rows:
        for key in [(r["model"], r["notation"]), ("ALL", r["notation"]), (r["model"], "ALL"), ("ALL", "ALL")]:
            cell[key][1] += 1
            cell[key][0] += r["label"] == "task"
    out = [f"# Scores: {run.name}" + (f", checker rules {rules}" if rules else ", each answer under its own run's rules"), "", "Cell = answers that passed the scripted transcript (`task`) / answers. "
           "4 tasks x 3 samples per model and notation.", "",
           "| model | params | " + " | ".join(notations) + " | all |", "|---|---|" + "---|" * (len(notations) + 1)]
    for m in models + ["ALL"]:
        out.append(f"| {m} | {params.get(m, '')} | " + " | ".join(f"{cell[(m, n)][0]}/{cell[(m, n)][1]}" for n in notations + ["ALL"]) + " |")
    out += ["", "## Highest rung reached, per notation (all models)", "",
            "| notation | " + " | ".join(RUNGS) + " |", "|---|" + "---|" * len(RUNGS)]
    for n in notations:
        c = collections.Counter(r["label"] for r in rows if r["notation"] == n)
        out.append(f"| {n} | " + " | ".join(str(c[x]) for x in RUNGS) + " |")
    out += ["", "## Per task (all models)", "", "| task | " + " | ".join(notations) + " |", "|---|" + "---|" * len(notations)]
    for t in tasks.TASKS:
        c = [(sum(r["label"] == "task" for r in rows if r["notation"] == n and r["task"] == t),
              sum(1 for r in rows if r["notation"] == n and r["task"] == t)) for n in notations]
        out.append(f"| {t} | " + " | ".join(f"{a}/{b}" for a, b in c) + " |")
    out += ["", "## Why answers stopped (first 60 chars of the reason, most common)", ""]
    for n in notations:
        c = collections.Counter(r["why"][:60] for r in rows if r["notation"] == n and r["label"] != "task")
        out.append(f"- **{n}**: " + "; ".join(f"`{w}` x{k}" for w, k in c.most_common(6)))
    lw = collections.Counter(l.split(":")[0] for r in rows if r["label"] in ("accepted", "task") for l in r["laws"])
    out += ["", f"Broken laws among accepted answers: {dict(lw) or 'none'}", ""]
    (run / f"{name}.md").write_text("\n".join(out))
    print("\n".join(out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
