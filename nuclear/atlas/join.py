"""Identity coverage, deliberately not a residual or a claim of model support."""
from collections import defaultdict
from pathlib import Path
import csv

root=Path(__file__).resolve().parent
read=lambda name:list(csv.DictReader((root/name).open()))
rows=read('ground-states.csv'); obs=read('upstream/observations.csv'); seen=defaultdict(list); key=lambda r:(int(r['Z']),int(r['A']))
assert len({key(r) for r in rows})==len(rows)
for o in obs:
    line=(root.parents[1]/o['stdout_path']).read_text().splitlines()[int(o['stdout_line'])-1];assert line.strip();seen[key(o)].append(o)
assert seen.keys()<={key(r) for r in rows}
with (root/'coverage.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['Z','A','nuclide','mass_reference','half_life_reference','printed_variant_rows','printed_observable_types','upstream_identity_status'])
    for r in rows:
        v=seen.get(key(r),[]);w.writerow([*key(r),r['nuclide'],r['mass_kind'],r['lifetime_kind'],len(v),'|'.join(sorted({o['observable'] for o in v})), 'indexed_output' if v else 'no_indexed_output'])
print(len(rows),len(obs),len(seen),len(rows)-len(seen));print({o:len({key(r) for r in obs if r['observable']==o}) for o in sorted({r['observable'] for r in obs})})
