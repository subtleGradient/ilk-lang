"""Write coronagraph observer request files from a JSON spec.

usage: make_observers.py RUN_DIR ROUND SPEC.json
SPEC: [{"lane": "r1-fish-water-flip", "name": "...", "what": "...", "aim": "...",
        "seed": "...", "embers": null}]
"""
import json
import pathlib
import re
import sys

SKILL = pathlib.Path("/home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph")
SRC = ("[[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/"
       "2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/"
       "2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]")
QUOTA = 12

run, rnd, spec = pathlib.Path(sys.argv[1]), sys.argv[2], json.load(open(sys.argv[3]))
skill = (SKILL / "SKILL.md").read_text()
m = re.search(r"## Whimsy Contract\n\nPaste this verbatim into every observer request:\n\n((?:>.*\n)+)", skill)
contract = "\n".join(line[2:] if line.startswith("> ") else line[1:]
                     for line in m.group(1).rstrip("\n").splitlines())
contract = contract.replace("{quota}", str(QUOTA))

extra_mask = ""
if rnd != "1":
    extra_mask = (f"\n  {run}/02a-spot-survey.md   more bright stars (a region round 1 missed)"
                  f"\n  {run}/02b-round1-glimpses.md everything round 1 already saw, candidates included")

for lane in spec:
    embers = f"\nEmbers to relight (this lane only): {lane['embers']}\n" if lane.get("embers") else ""
    text = f"""You are an observer. Category: methods for generating genuinely novel ideas
within a category (ideation instruments). Unit: one ideation method, meaning a
repeatable procedure that a person, a group, or a set of agent lanes can follow
to take a category and return candidate ideas inside it. Boundary: a method
leaves the category when it stops producing candidate ideas (it only ranks,
stores, retrieves, or maps a known space).
THE MASK (read all three; these are known, so avoid them and their near
neighbors):
  {run}/02-catalog.md   bright stars and "of course" assumptions
  {run}/03-slices.md    slices (heads = lit, tails = dark)
  {run}/04-mask-r{rnd}.md fish-water edges and surprising empty cells{extra_mask}
Your filter: {lane['name']}
  What: {lane['what']}
  Aim:  {lane['aim']}
  Seed: {lane['seed']}
{embers}
{contract}

Format: a "## <glimpse name>" heading for each glimpse, then Sketch,
Specimen (a fenced block), and Aimed at.
Start the file with: Source: {SRC}
Write your full Markdown response to {run}/lanes/{lane['lane']}.response.md
Return only that file path and a one-line status.
"""
    (run / "lanes" / f"{lane['lane']}.request.md").write_text(text)
    print("wrote", lane["lane"])
