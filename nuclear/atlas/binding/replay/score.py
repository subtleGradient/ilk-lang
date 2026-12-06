"""Reconcile frozen sparse replay evidence and emit only ground-state binding results."""
import argparse
import csv
import hashlib
import json
import math
import os
import statistics
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
INDEX = 'nuclear/atlas/upstream/observations.csv'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_pinned(path, digest):
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == digest, path)
    return data.decode().splitlines()


def audit(contract):
    source = {name: read_pinned(ROOT/name, digest)
              for name, digest in contract['source_sha256'].items()}
    index = {i: r for i, r in enumerate(csv.DictReader(source[INDEX]), 1)
             if r['observable'] == 'ground_energy_relative_to_free_nucleons'}
    candidates = contract['candidates']
    require(sorted(r['record'] for r in candidates) == sorted(index), 'candidate identity mismatch')
    for r in candidates:
        entry = index[r['record']]
        line = source[r['stdout']][r['line']-1]
        start, token = r['start'], r['token']
        require(line[start:start+len(token)] == entry['value'] == token, r)
        require((r['stdout'], r['line'], r['Z'], r['A'], r['state'], r['variant']) ==
                (entry['stdout_path'], int(entry['stdout_line']), int(entry['Z']), int(entry['A']),
                 entry['state'], entry['variant']), r)
        require(entry['unit'] == 'MeV' and entry['state'] in ('gs', 'ground_resonance'), r)
        for field in ('expression', 'emit'):
            require(source[r['script']][r[field+'_line']-1].strip() == r[field], r)
        require(contract['runs'][Path(r['stdout']).stem]['exit_code'] == '0', r)
        require(r['disposition'] in ('admitted', 'duplicate', 'internal comparator', 'calibration-only'), r)
    return candidates


def reference(cache, pins):
    inputs = {k: read_pinned(cache/k, v) for k, v in pins.items()}
    ground = [(int(s[4:7]), int(s[:3])) for s in inputs['nubase_4.mas20.txt']
              if s.strip() and not s.startswith('#') and s[7] == '0']
    rows = {}
    for s in inputs['mass_1.mas20.txt'][36:]:
        z, a = key = int(s[9:14]), int(s[14:19])
        require(key not in rows and int(s[4:9])+z == a, key)
        rows[key] = s[54:67], s[68:78]
    require(len(set(ground)) == len(ground) == 3558 and set(ground) == rows.keys(), 'key mismatch')
    return rows


def band(a):
    for limit, label in [(19, '1-19'), (59, '20-59'), (119, '60-119'), (199, '120-199')]:
        if a <= limit:
            return label
    return '200+'


def electronic(z):
    return 14.4381*z**2.39 + 1.55468e-6*z**5.35


def control(z, a):
    pair = 0 if a % 2 else (-1 if z % 2 else 1)*12/math.sqrt(a)
    return (15.67*a - 17.23*a**(2/3) - 93.15*(a/2-z)**2/a
            - 0.6984523*z*z*a**(-1/3) + pair)/a


def stats(values):
    if not values:
        return ('NA',)*3
    absolute = sorted(map(abs, values))
    return (statistics.mean(values), statistics.median(absolute), absolute[math.ceil(.9*len(values))-1])


def write_csv(path, records):
    with path.open('w', newline='') as f:
        writer = csv.DictWriter(f, records[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)


def generate(cache, out):
    c = json.loads((HERE/'binding-v1.json').read_text())
    items = audit(c)
    ame = reference(cache, c['reference_sha256'])
    ledger, seen = [], set()
    for r in items:
        z, a = r['Z'], r['A']
        raw, unc = ame[z, a]
        row = {k: r[k] for k in ('record', 'nuclide', 'Z', 'A', 'state', 'Jpi', 'method', 'variant',
                                 'disposition', 'reason', 'token', 'start')}
        rel = os.path.relpath(ROOT/r['stdout'], HERE)
        row.update(index_sha256=c['source_sha256'][INDEX], stdout=f"{rel}#L{r['line']}",
                   receipt=rel[:-4]+'.receipt.txt', script=os.path.relpath(ROOT/r['script'], HERE)
                   +f"#L{r['expression_line']}", exceptions='../../upstream/exceptions.csv',
                   binding_keV_per_A_raw=raw, uncertainty_raw=unc, electron_correction_MeV='',
                   model_per_A='', AME_per_A='', Geant4_per_A='', r='', control_r='')
        if r['disposition'] == 'admitted':
            key = r['method'], z, a
            require(key not in seen and 0 < z < a and math.isfinite(float(raw)), key)
            seen.add(key)
            correction = 1e-6*(electronic(z)-z*electronic(1))
            model = (-float(r['token'])+correction)/a
            target, baseline = float(raw)/1000, control(z, a)
            row.update(electron_correction_MeV=correction, model_per_A=model, AME_per_A=target,
                       Geant4_per_A=baseline, r=model-target, control_r=baseline-target)
        ledger.append(row)
    summaries = []
    for label in ['overall', *c['bands']]:
        keys = [k for k in ame if label == 'overall' or band(k[1]) == label]
        usable = sum(bool(ame[k][0].strip()) and not any(t in ame[k][0] for t in '#*') for k in keys)
        for method in sorted({r['method'] for r in ledger}):
            attempts = [r for r in ledger if r['method'] == method and
                        (label == 'overall' or band(r['A']) == label)]
            scored = [r for r in attempts if r['disposition'] == 'admitted']
            summary = dict(method=method, band=label, census=len(keys), usable_reference=usable,
                           applicable_domain='unknown', documented_keys=len(attempts), assigned_failures=0,
                           scored=len(scored), calibration_only=0, internal_comparator=0, duplicate=0,
                           no_output_on_usable=usable-len(attempts), no_usable_reference=len(keys)-usable)
            for r in attempts:
                if r['disposition'] != 'admitted':
                    summary[r['disposition'].replace('-', '_').replace(' ', '_')] += 1
            for field in ['r', 'control_r']:
                for stat, value in zip(['bias','median_abs','p90_abs'], stats([r[field] for r in scored])):
                    summary[field+'_'+stat] = value
            summaries.append(summary)
    out.mkdir(parents=True, exist_ok=True)
    write_csv(out/'variants.csv', ledger)
    write_csv(out/'bands.csv', summaries)
    table = ['# Light-nuclide binding results', '',
             'Signed residuals in MeV/nucleon. Positive means overbinding. '
             'Each row is a frozen variant and identity; the control uses the same AME field.', '',
             '| Nuclide | Calculation | Printed E₀ (MeV) | Model B/A | AME B/A | Replay r | Geant4 r |',
             '|---|---|---:|---:|---:|---:|---:|']
    for r in sorted(ledger, key=lambda r: (r['A'], r['Z'], r['record'])):
        if r['disposition'] == 'admitted':
            table.append('| {nuclide} | {method} | {token} | {model_per_A:.5f} | {AME_per_A:.5f} | '
                         '{r:+.5f} | {control_r:+.5f} |'.format(**r))
    table += ['', '## Overall distributions', '',
              '| Variant | Scored | Bias | Median abs. | P90 abs. | Control bias | Control median abs. | Control P90 abs. |',
              '|---|---:|---:|---:|---:|---:|---:|---:|']
    for s in summaries:
        if s['band'] == 'overall' and s['scored']:
            table.append('| {method} | {scored} | {r_bias:+.5f} | {r_median_abs:.5f} | {r_p90_abs:.5f} | '
                         '{control_r_bias:+.5f} | {control_r_median_abs:.5f} | {control_r_p90_abs:.5f} |'.format(**s))
    (out/'results.md').write_text('\n'.join(table)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('cache', type=Path)
    parser.add_argument('--out', type=Path, default=HERE)
    args = parser.parse_args()
    start = time.perf_counter()
    generate(args.cache, args.out)
    print(f'cached generation: {time.perf_counter()-start:.3f} s')
