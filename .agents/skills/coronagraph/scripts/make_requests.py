#!/usr/bin/env python3
"""Write coronagraph observer request files. Python 3 standard library only.

Usage:
    python3 make_requests.py RUN_DIR SPEC.json

SPEC.json:
    {
      "frame":  {"category": "...", "unit": "...", "boundary": "..."},
      "source": "[[path/to/run/index|run name]]",
      "quota":  12,
      "mask":   ["02-catalog.md", "03-slices.md", "04-mask-r1.md"],
      "lanes":  [
        {"lane": "r1-fish-water-flip", "filter": "Fish-water Flip",
         "aim": "the specific sides, cells, stars, or assumptions to use",
         "testbed": null, "embers": null}
      ]
    }

"mask" lists paths relative to RUN_DIR. Later rounds add the spot survey and
the list of everything earlier rounds saw. Each lane's "what" and "seed" come
from references/01-filters.md, looked up by the filter's name; a lane can
override them with "what" and "seed" keys. "aim" is required: it names the
specific targets (Step 6). "testbed" (optional) names the example category the
lane's specimens should run on, for when the unit is itself a procedure.
"embers" (optional, one lane per round) is a list of residues to relight.

The whimsy contract is copied verbatim from SKILL.md. Nothing about the ranker
is written into any request.
"""
import json
import pathlib
import re
import sys

SKILL = pathlib.Path(__file__).resolve().parent.parent


def fail(msg):
    raise SystemExit(f"make_requests.py: {msg}")


def contract(quota):
    text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    m = re.search(r"## Whimsy Contract\n\nPaste this verbatim into every observer request:\n\n((?:>.*\n)+)", text)
    if not m:
        fail("whimsy contract not found in SKILL.md")
    lines = [ln[2:] if ln.startswith("> ") else ln[1:] for ln in m.group(1).rstrip("\n").splitlines()]
    return "\n".join(lines).replace("{quota}", str(quota))


def filters():
    text = (SKILL / "references" / "01-filters.md").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^### \d+\. (.+?)\n(.*?)(?=^### |^## |\Z)", text, re.S | re.M):
        body = m.group(2)
        get = lambda key: re.search(rf"\*\*{key}:\*\* (.+?)(?=\n- \*\*|\n\n|\Z)", body, re.S)
        what, seed = get("What"), get("Seed")
        out[m.group(1).strip()] = {
            "what": " ".join(what.group(1).split()) if what else "",
            "seed": " ".join(seed.group(1).split()) if seed else "",
        }
    return out


def main(argv):
    if len(argv) != 3:
        fail("usage: make_requests.py RUN_DIR SPEC.json")
    run = pathlib.Path(argv[1]).resolve()
    spec = json.loads(pathlib.Path(argv[2]).read_text(encoding="utf-8"))
    frame = spec.get("frame") or fail("spec needs a frame")
    if "ranker" in json.dumps(spec).lower():
        fail("the spec mentions a ranker; observers must never see ranking criteria")
    for p in spec.get("mask", []):
        if not (run / p).exists():
            fail(f"mask file missing: {run / p}")
    known = filters()
    body = contract(spec.get("quota", 12))
    (run / "lanes").mkdir(exist_ok=True)
    for lane in spec.get("lanes") or fail("spec needs lanes"):
        f = known.get(lane.get("filter", ""), {})
        if not f and not (lane.get("what") and lane.get("seed")):
            fail(f"{lane.get('lane')}: unknown filter {lane.get('filter')!r}; give what and seed")
        if not lane.get("aim"):
            fail(f"{lane.get('lane')}: every lane needs a specific aim")
        mask = "\n".join(f"  {run / p}" for p in spec.get("mask", []))
        extra = ""
        if lane.get("testbed"):
            extra += f"\nRun your specimens on this test-bed: {lane['testbed']}\n"
        if lane.get("embers"):
            extra += "\nEmbers to relight (this lane only):\n" + "\n".join(f"  - {e}" for e in lane["embers"]) + "\n"
        text = f"""You are an observer. Category: {frame['category']}. Unit: {frame['unit']}.
Boundary: {frame['boundary']}.
THE MASK (read all of it; these are known, so avoid them and their near
neighbors):
{mask}
Don't read any other lane's files or any decay log.
Your filter: {lane['filter']}
  What: {lane.get('what') or f['what']}
  Aim:  {lane['aim']}
  Seed: {lane.get('seed') or f['seed']}
{extra}
{body}

Format: a "## <glimpse name>" heading for each glimpse, then Sketch,
Specimen, and Aimed at.
Start the file with: Source: {spec.get('source', 'inline context')}
Write your full Markdown response to {run / 'lanes' / (lane['lane'] + '.response.md')}
Return only that file path and a one-line status.
"""
        path = run / "lanes" / f"{lane['lane']}.request.md"
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")


if __name__ == "__main__":
    main(sys.argv)
