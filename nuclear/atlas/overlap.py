"""Counts only; a finite lifetime excludes stable, estimated and bounded cases."""
import csv,itertools
from collections import Counter
from pathlib import Path
p=Path(__file__).resolve().parent
def indexed(name):
    with (p/name).open() as f:return {(int(r['Z']),int(r['A'])):r for r in csv.DictReader(f)}
m=indexed('ground-states.csv');r=indexed('charge-radii/coverage.csv');assert m.keys()==r.keys()
c=Counter((v['mass_kind']=='evaluated_non_extrapolated',v['lifetime_kind']=='evaluated_finite',bool(r[k]['rms_fm'])) for k,v in m.items())
with (p/'reference-overlap.csv').open('w') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['mass_non_extrapolated','lifetime_evaluated_finite','published_rms_radius','identities'])
    for flags in itertools.product((True,False),repeat=3):w.writerow([*flags,c[flags]])
assert sum(c.values())==3558
