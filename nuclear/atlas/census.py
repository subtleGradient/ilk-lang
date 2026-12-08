"""Read fixed columns, keyed only by (Z,A), from pinned AME/NUBASE2020 files."""
import csv, hashlib, json, sys
from collections import Counter
from pathlib import Path


def lines(root, name, pin):
    raw=(root/name).read_bytes(); assert hashlib.sha256(raw).hexdigest()==pin, name
    return raw.decode('utf-8').splitlines()


def lifetime(v):
    if not v: return 'no_value'
    if '#' in v: return 'estimated_bound' if v[0] in '<>' else 'estimated'
    if v=='stbl': return 'stable'
    if v=='p-unst': return 'particle_unstable_no_lifetime'
    if v[0] in '<>': return 'bound'
    if v[0]=='~': return 'approximate'
    float(v); return 'evaluated_finite'


def main(src,out):
    n={}; m={}; extra=0
    for l in lines(src,'nubase_4.mas20.txt','1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859'):
        if l.startswith('#') or not l.strip(): continue
        if l[7]!='0': extra+=1; continue
        k=int(l[4:7]),int(l[:3]); assert k not in n
        v=l[69:78].strip(); n[k]=(l[11:16].strip(),lifetime(v),v,l[78:80].strip(),l[81:88].strip())
    for l in lines(src,'mass_1.mas20.txt','e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307')[36:]:
        k=int(l[9:14]),int(l[14:19]); assert k not in m and int(l[4:9])+k[0]==k[1]
        v=l[106:123].replace(' ',''); u=l[123:].strip(); kind='estimated' if '#' in v else 'evaluated_non_extrapolated'; float(v.replace('#','.')); m[k]=(kind,v,u)
    assert n.keys()==m.keys()
    with (out/'ground-states.csv').open('w') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow('Z A nuclide mass_kind atomic_mass_micro_u mass_unc_micro_u lifetime_kind lifetime_raw unit uncertainty_raw'.split())
        for k in sorted(n): w.writerow((*k,n[k][0],*m[k],*n[k][1:]))
    data=dict(ground_state_entries=len(n),non_ground_state_rows_separate=extra,mass=dict(Counter(v[0] for v in m.values())),lifetime=dict(Counter(v[1] for v in n.values())))
    (out/'counts.json').write_text(json.dumps(data,indent=2)+'\n'); print(data)


if __name__=='__main__': main(Path(sys.argv[1]),Path(sys.argv[2]))
