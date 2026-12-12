import sys, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
hits = subprocess.run("find ~ /opt /srv /data -maxdepth 5 -type d -name 'ISA_A64_xml_A_profile*' 2>/dev/null", shell=True, capture_output=True, text=True).stdout.split()
print("DIRS", hits)
if not hits: sys.exit(0)
D = Path(hits[0])
for f in sys.argv[1:]:
    print("===", f)
    root = ET.parse(D / f"{f}.xml").getroot()
    for d in root.iter("regdiagram"):
        print("diagram", d.get("psname"), [(b.get("hibit"), b.get("name"), b.get("width"), "".join((c.text or "x") for c in b.findall("c"))) for b in d.findall("box")])
    for e in root.iter("encoding"):
        print("encoding", e.get("name"), e.get("label"), [(b.get("hibit"), b.get("name"), "".join((c.text or "x") for c in b.findall("c"))) for b in e.findall("box")])
    for ps in root.iter("pstext"):
        print("".join(ps.itertext()))
