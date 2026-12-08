"""Generate a no-dependency reference-coverage map (not a residual plot)."""
import csv,html,runpy
from pathlib import Path
from collections import Counter
p=Path(__file__).resolve().parent
runpy.run_path(str(p/'join.py'))  # coverage.csv is git-ignored; rebuild it from the committed inputs
with (p/'coverage.csv').open() as f: rows=list(csv.DictReader(f))
with (p/'charge-radii/coverage.csv').open() as f: radii={(int(r['Z']),int(r['A'])):bool(r['rms_fm']) for r in csv.DictReader(f)}
parts=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1010 705" role="img" aria-labelledby="title desc"><title id="title">Ground-state reference coverage</title><desc id="desc">Nuclide chart with neutron number across and proton number up. Evaluated reference types determine fill; red outlines indicate indexed upstream output of any type, not a successful prediction.</desc><rect width="1010" height="705" fill="white"/><g font-family="sans-serif" fill="#152334"><text x="55" y="35" font-size="24">Ground-state reference coverage · 3,558 entries</text>']
palette=['#093d57','#178570','#ebac48','#d5dbe2'];counts=Counter(); sx=lambda n:55+4.8*n; sy=lambda z:632-4.48*z
for r in rows:
 z,a=int(r['Z']),int(r['A']); n=a-z; category=0 if radii[z,a] else 1 if r['mass_reference']=='evaluated_non_extrapolated' else 2 if r['half_life_reference']=='evaluated_finite' else 3;counts[category]+=1
 label=html.escape(r['nuclide']+'; '+r['mass_reference']+' mass; '+r['half_life_reference']+' lifetime; '+r['printed_variant_rows']+' indexed rows')
 stroke=' stroke="#cd1641" stroke-width="1.6"' if int(r['printed_variant_rows']) else '';parts.append(f'<rect x="{sx(n):.1f}" y="{sy(z):.1f}" width="4.5" height="4.2" fill="{palette[category]}"{stroke}><title>{label}</title></rect>')
for i,(lab,x) in enumerate(zip(['Published rms radius','Other non-extrap. mass','Other finite half-life','Other entries'],[55,305,580,800])):
 parts.append(f'<rect x="{x}" y="55" width="12" height="12" fill="{palette[i]}"/><text x="{x+16}" y="66" font-size="13">{lab} ({counts[i]})</text>')
parts+=['<text x="55" y="91" font-size="14" fill="#b80e36">Red outline: upstream replay has an output for this identity (any observable); not an accuracy score.</text>']
for n in range(0,181,20):parts.append(f'<text x="{sx(n)}" y="660" text-anchor="middle" font-size="13">{n}</text>')
for z in range(0,121,20):parts.append(f'<text x="40" y="{sy(z)+4}" text-anchor="end" font-size="13">{z}</text>')
parts.append('<text x="500" y="688">Neutron number N</text><text transform="translate(15 430) rotate(-90)">Proton number Z</text></g></svg>'); (p/'coverage.svg').write_text('\n'.join(parts)+'\n');print(dict(counts))
