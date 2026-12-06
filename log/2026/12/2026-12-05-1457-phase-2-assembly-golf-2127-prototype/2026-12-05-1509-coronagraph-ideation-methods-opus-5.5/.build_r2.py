"""Controller mechanics for round 2 (no new ideas are written here).

1. sky-r2.json: stars = all round-1 stars + every round-1 glimpse ("r1 <lane>: <name>"),
   glimpses = {}. Everything seen so far is bright now, candidates included.
2. 02b-round1-glimpses.md: Glimpse | Class | Reason, extracted verbatim from the
   06-decay-r1.md classification table (residue is withheld; it goes to one lane as embers).
"""
import json
import pathlib
import re
import sys

run = pathlib.Path(sys.argv[1])
sky = json.loads((run / "sky.json").read_text())
r2 = {"category": sky["category"], "slices": sky["slices"],
      "stars": dict(sky["stars"]), "glimpses": {}}
for g, place in sky["glimpses"].items():
    r2["stars"][f"r1 {g}"] = place
(run / "sky-r2.json").write_text(json.dumps(r2, indent=1, ensure_ascii=False) + "\n")

decay = (run / "06-decay-r1.md").read_text().split("## Classification table", 1)[1].split("\n## ", 1)[0]
rows = []
for line in decay.splitlines():
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) == 8 and cells[0].isdigit():
        _, glimpse, _, _, cls, _, reason, _ = cells
        rows.append(f"| {glimpse} | {cls} | {reason} |")
src = ("Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/"
       "2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/"
       "2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]")
(run / "02b-round1-glimpses.md").write_text(
    f"{src}\n\n# Round 1 glimpses (now part of the mask)\n\n"
    "Everything round 1 saw is bright now, including its candidates. Don't rediscover these.\n"
    "Extracted from the 06-decay-r1.md classification table (glimpse, class, one-line reason).\n\n"
    "| Glimpse | Class | Reason |\n|---|---|---|\n" + "\n".join(rows) + "\n")
print(f"sky-r2.json: {len(r2['stars'])} stars, {len(r2['slices'])} slices; 02b: {len(rows)} rows")
