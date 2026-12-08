"""The First print: plates -> frozen judge -> one self-contained page.

    python3 proto/clebsch/print/print.py [--rebuild] [--plates DIR] [--out DIR]

Writes out/index.html (page.html with the data inlined; no network). A plate builder runs only when
one of its plates is missing, or with --rebuild: rerunning one rewrites tracked plate JSON (compute_s)
and so counts as new inputs, which are scored again. Scoring is score.py's, once per set of inputs.

Adding a plate is CSV + JSON in plates/. Nothing here or in page.html names a plate or a family.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import judge   # noqa: E402
import score   # noqa: E402

# builder -> the plates it owns
BUILDERS = {"plates_baselines.py": ["null", "semf"],
            "plates_models.py": ["bskg3", "frdm2012", "hfb24", "ws4", "unedf1"],
            "plates_amt.py": ["amt-z0.04-g0"],
            "plates_runs.py": ["t00-z0.04-g0-t1", "t00-z0.04-g0-t2", "linea-z0.04-g0-t5"]}
KILLS = HERE.parent / "kills"


def build_plates(rebuild):
    for script, ids in BUILDERS.items():
        if rebuild or any(not (score.PLATES / f"{i}{ext}").exists() for i in ids for ext in (".csv", ".json")):
            subprocess.run([sys.executable, "-B", str(HERE / script)], check=True)


def read_history(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def render(result, history, kills):
    data = {**result, "history": history, "kills": kills,
            "podium_rule": judge.CFG["podium"], "favourite": score.FAVOURITE}
    # "</" would end the script element early
    blob = json.dumps(data, separators=(",", ":"), allow_nan=False).replace("</", "<\\/")
    return (HERE / "page.html").read_text().replace("__DATA__", blob)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--rebuild", action="store_true", help="rerun every plate builder")
    ap.add_argument("--plates", default=score.PLATES, type=Path)
    ap.add_argument("--out", default=score.OUT, type=Path)
    a = ap.parse_args()
    if a.plates.resolve() == score.PLATES.resolve():
        build_plates(a.rebuild)
    result, scored = score.run(a.plates, a.out)
    kills = [json.loads(p.read_text()) for p in sorted(KILLS.glob("*.json"))]
    page = a.out / "index.html"
    page.write_text(render(result, read_history(a.out / "history.jsonl"), kills))
    print(f"{result['judge']}: {len(result['board'])} plates, "
          + ("scored now" if scored else f"scores from {result['scored_at']}"))
    print(page.resolve())


if __name__ == "__main__":
    main()
