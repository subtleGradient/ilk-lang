"""Merge all card data with explicit provenance, compute coverage, generate the viewer. Stdlib only.

    python3 -B nuclear/cards/build/build.py            # rebuild everything
    python3 -B nuclear/cards/build/build.py --no-site  # data only

Steps
 1. If build/raw/ holds the pinned AME/NUBASE files, regenerate data/measured/ame-nubase-radii.csv
    (measured.py). Otherwise reuse the committed copy.
 2. Merge long-format producers (schema.md section 3): data/measured/ame-nubase-radii.csv,
    data/{ensdf,atomic}/*.csv, data/derived/*.json  -> data/measured/properties.csv
    data/models/*.csv (conventional models, ~1M rows)  -> data/measured/properties-models.csv.gz
    Every row gets kind + fruit (schema.md section 2), ref/ref_url/ref_year, discovery_year,
    rel_unc and sureness (section 4b). Duplicates flagged same_value_as= -> aliases.csv.
 3. Coverage: coverage.csv (card x property, one letter per kind), coverage-summary.csv,
    comparison.csv (observed vs Binyamin machines), comparison-models.csv.gz (observed vs models).
 4. Site: site/index.html, site/grid.js, site/card/<id>.html, site/notes/<id>.html.
"""
import csv, gzip, hashlib, html, io, json, math, re, sys
from collections import defaultdict, Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from mdlite import md  # noqa: E402

CARDS = HERE.parent
DATA = CARDS / 'data'
MEAS = DATA / 'measured'
SITE = CARDS / 'site'
LONG = ['card_id', 'property', 'value', 'unc', 'unit', 'label', 'source_id', 'note_id', 'flags']
EXTRA_IN = ['raw', 'ref', 'ref_url', 'ref_year']                     # optional producer columns kept by the merge
OUT = LONG + ['raw', 'kind', 'fruit', 'model', 'warning', 'ref', 'ref_url', 'ref_year', 'discovery_year',
              'rel_unc', 'sureness', 'origin']
LONG_DIRS = ['ensdf', 'atomic', 'post2020', 'models']   # 'models' rows go to properties-models.csv.gz (size)
MODEL_DIR = 'models'
LABELS = ('measured', 'conventional', 'derived', 'fitted')

# kind, fruit, coverage letter, chart shape. Order = precedence for "best available".
KINDS = [
    ('measured', '🍌', 'M', 'square'),
    ('systematics', '🥝', 'S', 'diamond'),
    ('semi-empirical', '🍋', 'E', 'triangle'),
    ('theory-calc', '🍊', 'T', 'circle'),
    ('binyamin-derived', '🍏', 'D', 'hollow-square'),
    ('fitted', '🍍', 'F', 'cross'),
    ('conventional-model', '🍎', 'C', 'ring'),
    ('unclassified', '❓', 'U', 'dot'),
]
FRUIT = {k: f for k, f, _, _ in KINDS}
LETTER = {k: l for k, _, l, _ in KINDS}
SHAPE = {k: s for k, _, _, s in KINDS}
KIND_DESC = {
    'measured': 'experiment or evaluation of experiments (AME/NUBASE without #, ENSDF evaluated, ASD plain, radii table)',
    'systematics': 'evaluator estimate from trends of neighbours (AME/NUBASE #, NUBASE # J^pi, ENSDF values flagged as NUBASE systematics or unobserved)',
    'semi-empirical': 'semi-empirical value quoted by a data source (ASD [ ])',
    'theory-calc': 'first-principles calculation quoted by a data source (ASD ( ), including QED-grade values; ASD level names)',
    'binyamin-derived': "computed by a property machine from Binyamin's theory, without this card's measured value",
    'fitted': "theory value that used this card's measured value of the same property, or whose fit set contained it",
    'conventional-model': 'published conventional model (FRDM2012, HFB-24, WS4, ...); the model name is always shown',
    'unclassified': 'no rule matched: a bug in the mapping, reported by the build',
}
OBS_KINDS = ('measured', 'systematics', 'semi-empirical', 'theory-calc')
THEORY_KINDS = ('binyamin-derived', 'fitted', 'conventional-model')
FIT_FLAGS = {'exp_in_fit_base', 'in_fit', 'fitted', 'in_fit_set'}

CORE = {
    'gs': ['mass_excess', 'atomic_mass', 'binding_energy_per_nucleon', 's_n', 's_p', 's_2n', 's_2p',
           'q_alpha', 'q_beta_minus', 'q_ec', 'half_life', 'stability_class', 'spin_parity', 'decay_modes',
           'charge_radius', 'discovery_year', 'existence'],
    'state': ['excitation_energy', 'mass_excess', 'half_life', 'stability_class', 'spin_parity',
              'decay_modes', 'discovery_year'],
}
MAP_PROPS = ['binding_energy_per_nucleon', 'mass_excess', 's_n', 's_p', 's_2n', 's_2p', 'q_alpha',
             'q_beta_minus', 'q_ec', 'half_life', 'charge_radius', 'natural_abundance', 'discovery_year']
UNITS = {'eV': ('E', Decimal('1e-3')), 'keV': ('E', Decimal(1)), 'MeV': ('E', Decimal(1000)),
         'u': ('M', Decimal(10) ** 6), 'micro-u': ('M', Decimal(1)),
         'fm': ('L', Decimal(1)), 'm': ('L', Decimal('1e15')), 's': ('T', Decimal(1))}
U_KEV = Decimal('931494.10372')        # CODATA 2022 atomic mass constant (nuclear/data/refs.toml codata22.u_MeV)
NSR = re.compile(r'^(\d{4})[A-Z][a-zA-Z][A-Z0-9.]{1,3}$')
SURENESS_BANDS = [(Decimal('1e-6'), 'A'), (Decimal('1e-4'), 'B'), (Decimal('1e-2'), 'C'), (Decimal('1e-1'), 'D')]


def base(p):
    return p.split('[', 1)[0]


def scope(cid):
    if re.fullmatch(r'nuc-\d+-\d+', cid):
        return 'gs'
    if re.fullmatch(r'nuc-\d+-\d+-(m\d+|ias\d+|L\d+)', cid):
        return 'state'
    return 'other'


def num(s):
    try:
        d = Decimal(s)
        return d if d.is_finite() else None
    except (InvalidOperation, TypeError, ValueError):
        return None


def to_unit(v, u, target):
    if u == target:
        return v
    a, b = UNITS.get(u), UNITS.get(target)
    if a and b and a[0] == b[0]:
        return v * a[1] / b[1]
    return None


def flagset(f):
    return {t.split('=', 1)[0] for t in f.split(';') if t}


# ------------------------------------------------------------------ provenance
def kind_of(r):
    src, lab, fl = r['source_id'], r['label'], flagset(r['flags'])
    if src.startswith('derived:'):
        return 'fitted' if lab == 'fitted' or fl & FIT_FLAGS else 'binyamin-derived'
    if src.startswith('model:'):
        return 'fitted' if lab == 'fitted' or fl & FIT_FLAGS else 'conventional-model'
    if lab == 'fitted':
        return 'fitted'
    if lab == 'derived':
        return 'binyamin-derived'
    if lab == 'measured':
        return 'systematics' if 'estimated' in fl else 'measured'
    # conventional from a data source
    if 'semiempirical' in fl:
        return 'semi-empirical'
    if 'theoretical' in fl or 'asd_largest_eigenvector_component' in fl:
        return 'theory-calc'
    if fl & {'estimated', 'jp_systematics', 'systematics', 'nubase_jp_systematics',
             'not_in_nubase', 'not_observed_nubase2020'}:
        return 'systematics'
    return 'unclassified'


def card_A(cid):
    m = re.match(r'(?:nuc|atom|ion)-(\d+)-(\d+)', cid)
    return int(m.group(1)) + int(m.group(2)) if m else None


def rel_unc(r):
    v, u = num(r['value']), num(r['unc'])
    if v is None or u is None:
        return None
    if r['property'] == 'mass_excess' and r['unit'] == 'keV' and card_A(r['card_id']):
        den = card_A(r['card_id']) * U_KEV + v        # relative to the whole atomic mass
    else:
        den = abs(v)
    return (u / abs(den)) if den else None


def sureness(r, kind, ru):
    fl = flagset(r['flags'])
    if r['value'] == '?':
        return 'unknown'
    if fl & {'upper_limit', 'lower_limit', 'interval_bound'}:
        return 'limit'
    if kind == 'systematics':
        return 'systematics'
    if fl & {'tentative', 'jp_bracketed'}:
        return 'tentative'
    v = num(r['value'])
    if v is None:
        return 'stated'
    u = num(r['unc'])
    if u is None:
        return 'no-unc'
    if u == 0:
        return 'exact'
    if ru is None:
        return 'no-unc'
    for lim, g in SURENESS_BANDS:
        if ru <= lim:
            return g
    return 'E'


def enrich(r, discovery):
    kind = kind_of(r)
    r['kind'], r['fruit'] = kind, FRUIT[kind]
    r['model'] = r['source_id'][6:] if r['source_id'].startswith('model:') else (
        r['source_id'][8:] if r['source_id'].startswith('derived:') else '')
    ref = r.get('ref', '') or ''
    if not ref:
        m = re.search(r'(?:^|;)nsr=([^;]+)', r['flags'])
        ref = m.group(1) if m else ''
    if not ref:
        m = re.search(r'(?:^|;)asd_ref=([^;]+)', r['flags'])
        ref = f'ASD-bib:{m.group(1)}' if m else ''
    r['ref'] = ref
    m = NSR.match(ref)
    r['ref_url'] = r.get('ref_url', '') or (f'https://www.nndc.bnl.gov/nsr/nsrlink.jsp?{ref}' if m else '')
    r['ref_year'] = r.get('ref_year', '') or (m.group(1) if m else '')
    r['discovery_year'] = discovery.get(r['card_id'], '')
    warn = []
    if 'meanfield' in r['source_id']:
        warn.append('mean-field HFB energies, NOT the published mass model (data/models/README.md section 4)')
    if 'odd_entry_provenance_unverified' in r['flags']:
        warn.append('odd-A/odd-odd entry whose source paper could not be identified')
    if r['source_id'].endswith('+RBF'):
        warn.append('local correction trained on measured masses: near data this is an interpolation')
    if 'unc_calibrated_on_card' in r['flags']:
        warn.append("uncertainty calibrated on this card's measured value")
    r['warning'] = '; '.join(warn)
    ru = rel_unc(r)
    r['rel_unc'] = f'{float(ru):.3g}' if ru is not None else ''
    r['sureness'] = sureness(r, kind, ru)
    return r


# ------------------------------------------------------------------ step 1
def regen_measured():
    import measured
    raw = HERE / 'raw'
    ok = all((raw / n).exists() and hashlib.sha256((raw / n).read_bytes()).hexdigest() == p
             for n, p in measured.PINS.items())
    if ok:
        measured.main(raw)
    else:
        print('build/raw/ incomplete: reusing committed data/measured/ame-nubase-radii.csv '
              '(run build/fetch.py to regenerate from the pinned files)')


# ------------------------------------------------------------------ step 2
def iter_long(path, origin):
    """Yield row dicts from a long-format CSV, or return None if the header does not match."""
    f = path.open(newline='')
    r = csv.reader(f)
    head = next(r, [])
    if head[:len(LONG)] != LONG:
        f.close()
        return None

    def gen():
        with f:
            for row in r:
                d = dict(zip(head, row))
                d = {k: d.get(k, '') for k in LONG + EXTRA_IN}
                if not d['card_id'] or not d['property'] or d['value'] == '':
                    continue
                if d['label'] not in LABELS:
                    print(f'{origin}: bad label {d["label"]!r} for {d["card_id"]} {d["property"]}')
                    continue
                d['origin'] = origin
                yield d
    return gen()


def derived_rows(sources, machines, measured_by_prop):
    rows = []
    ddir = DATA / 'derived'
    for p in sorted(ddir.glob('*.json')) if ddir.is_dir() else []:
        try:
            j = json.loads(p.read_text())
            machine, prop, label = j['machine'], j['property'], j.get('label', 'derived')
            assert label in ('derived', 'fitted')
        except Exception as e:  # noqa: BLE001
            print(f'skip {p.name}: {e}')
            continue
        audit = j.get('audit') or {}
        calib, note = unc_calibration_set(audit, j.get('values', {}), measured_by_prop.get(prop, set()))
        machines[machine] = dict(file=p.name, property=prop, upstream_rev=j.get('upstream_rev', ''),
                                 assumptions=j.get('assumptions', []), label=label,
                                 n=len(j.get('values', {})), calibration=note)
        sources[f'derived:{machine}'] = dict(source_id=f'derived:{machine}', citation=f'property machine {machine}',
                                             url=f'data/derived/{p.name}', edition=j.get('upstream_rev', ''),
                                             retrieved='', sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                                             notes='assumptions: ' + ' '.join(j.get('assumptions', [])))
        fl0 = [f'upstream_rev={j.get("upstream_rev", "")}'] + [f'assumption={a}' for a in j.get('assumptions', [])]
        for cid, v in j.get('values', {}).items():
            if not isinstance(v, dict) or v.get('value') is None:
                continue
            fl = list(fl0)
            if v.get('in_fit') or v.get('fitted'):
                fl.append('in_fit')
            if cid in calib:
                fl.append('unc_calibrated_on_card')
            rows.append(dict(card_id=cid, property=prop, value=str(v['value']),
                             unc='' if v.get('unc') is None else str(v['unc']), unit=v.get('unit', ''),
                             label=label, source_id=f'derived:{machine}', note_id='', flags=';'.join(fl),
                             raw='', ref='', ref_year='', origin=f'data/derived/{p.name}'))
        print(f'derived {machine}: {prop}, {machines[machine]["n"]} values; {note}')
    return rows


def unc_calibration_set(audit, values, measured_cards):
    """Cards whose own measured value set the machine's *uncertainty* (not its value).

    Recognised: audit.split == 'calibration A <= K, ...' with rel_unc_q68 present; checked against
    n_calibration when audit.residuals lists the scored cards. Anything else: empty set + a note."""
    if not isinstance(audit, dict):
        return set(), 'no audit block'
    if isinstance(audit.get('unc'), str) and re.search(r'over all measured', audit['unc']):
        cal = set(values) & measured_cards
        return cal, f'unc calibrated on all {len(cal)} cards with a measured value ("{audit["unc"][:60]}..."); fitted_parameters={audit.get("fitted_parameters")}'
    if any(k.startswith('unc_q68') for k in audit) and not audit.get('split'):
        cal = set(values) & measured_cards
        return cal, (f'unc from q68 bands of measured residuals, calibration set not stated: flagged on all {len(cal)} '
                     f'cards with a measured value; fitted_parameters={audit.get("fitted_parameters")}')
    if 'fitted_parameters' in audit and not audit.get('split'):
        return set(), f'fitted_parameters={audit["fitted_parameters"]}; no per-card calibration split given'
    split = audit.get('split', '')
    m = re.match(r'calibration A <= (\d+)', split)
    if m and audit.get('rel_unc_q68') is not None:
        k = int(m.group(1))
        cal = {c for c in values if (card_A(c) or 10 ** 9) <= k}
        res = audit.get('residuals') or {}
        scored = {c for c in res if (card_A(c) or 10 ** 9) <= k}
        if res and len(scored) != audit.get('n_calibration'):
            return cal, f'unc calibration split NOT verified ({len(scored)} vs n_calibration={audit.get("n_calibration")})'
        return scored or cal, f'unc calibrated on {len(scored or cal)} cards (A <= {k}); values use no measured input'
    bands = audit.get('bands')
    if isinstance(bands, dict) and not any((b or {}).get('rel_unc_q68') is not None for b in bands.values()):
        return set(), 'no uncertainty calibration in this run (audit bands empty)'
    return set(), f'audit split not machine-readable here: {split!r}'


def merge():
    sources, machines = {}, {}

    def add_sources(p):
        if not p.exists():
            return
        with p.open(newline='') as f:
            for s in csv.DictReader(f):
                k = s.get('source_id', '')
                if k in sources and sources[k] != s:
                    sys.exit(f'source_id {k} defined twice with different content ({p})')
                sources[k] = s
    rows = list(iter_long(MEAS / 'ame-nubase-radii.csv', 'data/measured/ame-nubase-radii.csv'))
    add_sources(MEAS / 'sources.csv')
    for d in LONG_DIRS:
        if d == MODEL_DIR:
            continue
        dd = DATA / d
        if not dd.is_dir():
            continue
        add_sources(dd / 'sources.csv')
        skipped = []
        for p in sorted(dd.glob('*.csv')):
            if p.name == 'sources.csv':
                continue
            it = iter_long(p, str(p.relative_to(CARDS)))
            if it is None:
                skipped.append(p.name)
                continue
            got = list(it)
            print(f'merged {len(got)} rows from {p.relative_to(CARDS)}')
            rows += got
        if skipped:
            print(f'  {d}/: not long format, ignored: {" ".join(skipped)}')
    meas = defaultdict(set)
    for r in rows:
        if r['label'] == 'measured' and not flagset(r['flags']) & {'estimated', 'post_ame2020'}:
            meas[r['property']].add(r['card_id'])
    rows += derived_rows(sources, machines, meas)
    discovery = {r['card_id']: r['value'] for r in rows if r['property'] == 'discovery_year'}

    # dedupe same_value_as
    idx = {(r['card_id'], r['property']): r for r in rows}
    kept, aliases = [], []
    for r in rows:
        m = re.search(r'(?:^|;)same_value_as=([^;:]+):([^;]+)', r['flags'])
        t = idx.get((m.group(1), m.group(2))) if m else None
        if t is not None and (t['value'], t['unc'], t['unit']) == (r['value'], r['unc'], r['unit']):
            aliases.append(dict(card_id=r['card_id'], property=r['property'], same_as_card=t['card_id'],
                                same_as_property=t['property'], origin=r['origin']))
        else:
            kept.append(r)
    rows = [enrich(r, discovery) for r in kept]
    unc = Counter(r['origin'] for r in rows if r['kind'] == 'unclassified')
    if unc:
        print('WARNING unclassified rows (fix kind_of):', dict(unc))
    with (MEAS / 'properties.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, OUT, lineterminator='\n', extrasaction='ignore'); w.writeheader(); w.writerows(rows)
    size_policy(MEAS / 'properties.csv')
    with (MEAS / 'aliases.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, ['card_id', 'property', 'same_as_card', 'same_as_property', 'origin'], lineterminator='\n')
        w.writeheader(); w.writerows(aliases)
    print(f'properties.csv: {len(rows)} rows by kind {dict(Counter(r["fruit"] + r["kind"] for r in rows))}; '
          f'{len(aliases)} duplicates -> aliases.csv')

    # models: streamed, compact in memory
    models = defaultdict(lambda: defaultdict(list))   # card -> prop -> [row dict (small)]
    md_dir = DATA / MODEL_DIR
    n_models = Counter()
    ensure_models(md_dir)
    if md_dir.is_dir():
        add_sources(md_dir / 'sources.csv')
        with gz_text(MEAS / 'properties-models.csv.gz') as gz:
            w = csv.DictWriter(gz, OUT, lineterminator='\n', extrasaction='ignore'); w.writeheader()
            for p in sorted(md_dir.glob('*.csv')):
                if p.name == 'sources.csv':
                    continue
                it = iter_long(p, str(p.relative_to(CARDS)))
                if it is None:
                    continue
                for r in it:
                    enrich(r, discovery)
                    w.writerow(r)
                    n_models[r['fruit'] + r['kind']] += 1
                    models[r['card_id']][r['property']].append(
                        {k: r[k] for k in ('card_id', 'property', 'value', 'unc', 'unit', 'source_id', 'flags',
                                           'kind', 'fruit', 'model', 'warning', 'sureness', 'rel_unc', 'note_id',
                                           'ref', 'ref_url')})
        print(f'properties-models.csv.gz: {sum(n_models.values())} rows by kind {dict(n_models)}')
    with (MEAS / 'all-sources.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, 'source_id citation url edition retrieved sha256 notes'.split(), lineterminator='\n',
                           extrasaction='ignore'); w.writeheader()
        w.writerows(sources[k] for k in sorted(sources))
    return rows, models, sources, machines, aliases, idx


def gz_text(path):
    """Reproducible gzip text writer (header mtime 0), so unchanged data gives unchanged bytes."""
    return io.TextIOWrapper(gzip.GzipFile(filename='', fileobj=open(path, 'wb'), mode='wb', mtime=0, compresslevel=6),
                            encoding='utf-8', newline='')


def size_policy(path, limit=50 * 2 ** 20):
    """Over ~50 MB: git-ignore the CSV and keep a gzipped copy (deterministic: mtime 0) for the repo."""
    gi = path.parent / '.gitignore'
    lines = [l for l in (gi.read_text().splitlines() if gi.exists() else []) if l.strip() != path.name]
    gz = path.with_name(path.name + '.gz')
    if path.stat().st_size > limit:
        with path.open('rb') as src, open(gz, 'wb') as raw, gzip.GzipFile(fileobj=raw, mode='wb', mtime=0) as dst:
            dst.write(src.read())
        lines.append(path.name)
        print(f'{path.name} > 50 MB: git-ignored, committed copy is {gz.name}')
    elif gz.exists():
        gz.unlink()
    if lines:
        gi.write_text('\n'.join(lines) + '\n')
    elif gi.exists():
        gi.unlink()


def ensure_models(md_dir):
    """data/models CSVs are git-ignored; regenerate them from their sha256-checked raw/ when missing."""
    script = md_dir / 'scripts' / 'build.py'
    if not script.exists():
        return
    have = [p for p in md_dir.glob('*.csv') if p.name not in ('sources.csv', 'rms.csv')]
    if have:
        return
    import subprocess
    print('data/models CSVs missing: running data/models/scripts/build.py')
    subprocess.run([sys.executable, '-I', 'scripts/build.py'], cwd=md_dir, check=True)


def apples_summary(sets):
    """Per (mode, subset) x theory source x property, residuals vs MEASURED (banana) values only.
    Never pooled across sources. sets = [(mode, subset, comparisons)]."""
    out = []
    for mode, subset, comps in sets:
        groups = defaultdict(list)
        for x in comps:
            if x['observed_kind'] != 'measured':
                continue
            groups[(x['theory_source'], base(x['property']), x['unit'])].append(x)
        out += _apples_rows(mode, subset, groups)
    with (MEAS / 'apples-summary.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, list(out[0]) if out else ['theory_source'], lineterminator='\n')
        w.writeheader(); w.writerows(out)
    print(f'apples-summary.csv: {len(out)} (mode x subset x source x property) rows')
    return out


def _apples_rows(mode, subset, groups):
    out = []

    def stats(xs):
        d = [float(x['diff']) for x in xs if x['diff'] != '']
        if not d:
            return '', '', ''
        a = sorted(abs(v) for v in d)
        med = a[len(a) // 2] if len(a) % 2 else (a[len(a) // 2 - 1] + a[len(a) // 2]) / 2
        return len(d), f'{math.sqrt(sum(v * v for v in d) / len(d)):.6g}', f'{med:.6g}'
    for (src, prop, unit), xs in sorted(groups.items()):
        kinds = Counter(x['theory_kind'] for x in xs)
        inf = [x for x in xs if x['theory_kind'] == 'fitted']
        oof = [x for x in xs if x['theory_kind'] != 'fitted']
        n, rms, med = stats(xs)
        text = [x for x in xs if x['diff'] == '' and x['note'].startswith('text values')]
        d = [float(x['diff']) for x in xs if x['diff'] != '']
        zs = [float(x['z']) for x in xs if x['z'] != '']
        out.append(dict(
            mode=mode, subset=subset,
            theory_fruit=''.join(FRUIT[k] for k in kinds), theory_source=src, property=prop, unit=unit,
            n_compared=len(xs), n_numeric=n, rms=rms, median_abs=med,
            mean=f'{sum(d) / len(d):.6g}' if d else '',
            n_in_fit=stats(inf)[0], rms_in_fit=stats(inf)[1], median_abs_in_fit=stats(inf)[2],
            n_out_of_fit=stats(oof)[0], rms_out_of_fit=stats(oof)[1], median_abs_out_of_fit=stats(oof)[2],
            n_z=len(zs), rms_z=f'{math.sqrt(sum(z * z for z in zs) / len(zs)):.4g}' if zs else '',
            text_agree=f'{sum(x["note"] == "text values equal" for x in text)}/{len(text)}' if text else '',
            n_element_level=sum('element-level' in x['note'] for x in xs),
            warning='; '.join(sorted({x['theory_warning'] for x in xs if x['theory_warning']}))[:300]))
    return out


# ------------------------------------------------------------------ step 3
def card_sort(c):
    m = re.match(r'nuc-(\d+)-(\d+)(?:-(m|ias|L)(\d+))?$', c)
    if m:
        return (0, int(m.group(1)), int(m.group(2)), m.group(3) or '', int(m.group(4) or 0), c)
    return (1, 0, 0, '', 0, c)


def element_card(cid):
    """atom-Z-N -> atom-Z, ion-Z-N-qc -> ion-Z-qc (element-level observed values, isotope unspecified)."""
    m = re.fullmatch(r'atom-(\d+)-\d+', cid)
    if m:
        return f'atom-{m.group(1)}'
    m = re.fullmatch(r'ion-(\d+)-\d+-(qm?\d+)', cid)
    if m:
        return f'ion-{m.group(1)}-{m.group(2)}'
    return None


def is_post(r):
    return 'post_ame2020' in flagset(r['flags'])


def best_obs(rows):
    """Default comparison target: the evaluation (AME2020/NUBASE2020, radii table, ENSDF, ASD), never a post-2020 row."""
    for k in OBS_KINDS:
        for r in rows:
            if r['kind'] == k and not is_post(r):
                return r
    return None


BLIND_EXCLUDE = {'likely_in_ame2020', 'superseded', 'gs_isomer_mixture', 'isomer_misassigned'}
NOT_CLEAN = {'gs_reassigned', 'derived_via_alpha_decay', 'derived_via_q2p'}
D_H, D_N = Decimal('7288.971064'), Decimal('8071.31806')   # AME2020 mass excesses of 1H, n (keV)


def blind_picks(by):
    """One post-2020 measurement per (card, property): eligible rows only; blind_scoring_pick, else smallest unc."""
    picks = {}
    for c, props in by.items():
        for q, rs in props.items():
            el = [r for r in rs if is_post(r) and not flagset(r['flags']) & BLIND_EXCLUDE and r['kind'] == 'measured']
            if not el:
                continue
            el.sort(key=lambda r: ('blind_scoring_pick' not in flagset(r['flags']), num(r['unc']) or Decimal(10) ** 9))
            picks[(c, q)] = el[0]
            if q == 'mass_excess':          # also score B/A theories: AME convention, exact bookkeeping
                m = re.fullmatch(r'nuc-(\d+)-(\d+)', c)
                v, u = num(el[0]['value']), num(el[0]['unc'])
                if m and v is not None:
                    z, n = int(m.group(1)), int(m.group(2))
                    a = z + n
                    b = dict(el[0]); b['property'] = 'binding_energy_per_nucleon'
                    b['value'] = f'{float((z * D_H + n * D_N - v) / a):.6f}'
                    b['unc'] = f'{float(u / a):.4g}' if u is not None else ''
                    b['flags'] = el[0]['flags'] + ';converted_from=mass_excess'
                    picks[(c, 'binding_energy_per_nucleon')] = b
    return picks


def blind_comparisons(by, models):
    out = []
    for (c, q), o in sorted(blind_picks(by).items()):
        fl = flagset(o['flags'])
        tags = dict(was_est='ame2020_estimated' in fl, clean=not fl & NOT_CLEAN)
        theo = [r for r in by.get(c, {}).get(q, []) if r['kind'] in THEORY_KINDS] + list(models.get(c, {}).get(q, []))
        base_row = best_obs(by.get(c, {}).get(q, []))       # AME2020 / NUBASE / radii-table baseline
        if base_row is not None:
            theo.append(base_row)
        for t in theo:
            x = compare(o, t, c, q, False)
            x['was_estimate_in_ame2020'] = int(tags['was_est'])
            x['clean'] = int(tags['clean'])
            x['observed_ref'] = o.get('ref', '')
            out.append(x)
    return out


def compare(o, t, card, prop, cross):
    row = dict(card_id=card, property=prop, observed_fruit=o['fruit'], observed_kind=o['kind'], observed=o['value'],
               observed_unc=o['unc'], observed_sureness=o['sureness'], observed_source=o['source_id'],
               observed_card=o['card_id'], theory_fruit=t['fruit'], theory_kind=t['kind'], theory=t['value'],
               theory_unc=t['unc'], theory_source=t['source_id'], theory_warning=t.get('warning', ''),
               unit=o['unit'], diff='', z='', note='')
    notes = []
    if cross:
        notes.append('observed value is element-level (isotope unspecified)')
    if 'unc_calibrated_on_card' in t['flags']:
        notes.append("theory uncertainty was calibrated on this card's measured value: z not independent")
    ov, tv = num(o['value']), num(t['value'])
    if ov is not None and tv is not None:
        tvc = to_unit(tv, t['unit'], o['unit'])
        if tvc is None:
            notes.append(f'units differ: {o["unit"]} vs {t["unit"]}')
        else:
            diff = ov - tvc
            uo = num(o['unc']) or Decimal(0)
            ut = to_unit(num(t['unc']) or Decimal(0), t['unit'], o['unit']) or Decimal(0)
            den = (uo * uo + ut * ut).sqrt()
            row['diff'] = f'{float(diff):.6g}'
            if num(t['unc']) is None:
                notes.append('theory states no uncertainty: no z')
            elif den > 0:
                row['z'] = f'{float(diff / den):.3f}'
            if flagset(o['flags']) & {'upper_limit', 'lower_limit'}:
                notes.append('observed value is a limit')
    else:
        notes.append('text values ' + ('equal' if o['value'] == t['value'] else 'differ'))
    row['note'] = '; '.join(notes)
    return row


COMP_COLS = ('card_id property observed_fruit observed_kind observed observed_unc observed_sureness observed_source '
             'observed_card theory_fruit theory_kind theory theory_unc theory_source theory_warning unit diff z note').split()


def coverage(rows, models, dossiers, aliases, idx):
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r['card_id']][r['property']].append(r)
    for a in aliases:
        t = dict(idx[(a['same_as_card'], a['same_as_property'])])
        t['flags'] = ';'.join(x for x in (t['flags'], f"alias_of={a['same_as_card']}:{a['same_as_property']}") if x)
        by[a['card_id']][a['property']].append(t)
    cards = sorted(set(by) | set(models) | set(dossiers), key=card_sort)
    props = sorted({base(p) for c in by for p in by[c]} | {base(p) for c in models for p in models[c]}
                   | set(CORE['gs']) | set(CORE['state']))
    cov = {}
    for c in cards:
        cell = defaultdict(set)
        for src in (by.get(c, {}), models.get(c, {})):
            for q, rs in src.items():
                for r in rs:
                    cell[base(q)].add(r['kind'])
        cov[c] = cell
    order = [k for k, *_ in KINDS]
    post, resolved = defaultdict(set), defaultdict(set)
    for c, pr in by.items():
        for q, rs in pr.items():
            if any(is_post(r) for r in rs):
                post[c].add(base(q))
                b = best_obs(rs)
                if b is not None and b['kind'] == 'systematics' and any(is_post(r) and r['kind'] == 'measured' for r in rs):
                    resolved[c].add(base(q))
    with (MEAS / 'coverage.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['card_id', 'scope', 'post2020_measured', 'ame2020_estimate_now_measured'] + props)
        for c in cards:
            w.writerow([c, scope(c), ';'.join(sorted(post[c])), ';'.join(sorted(resolved[c]))]
                       + ['+'.join(LETTER[k] for k in order if k in cov[c][p]) for p in props])
    summ = []
    for sc in ('gs', 'state', 'other'):
        cs = [c for c in cards if scope(c) == sc]
        for p in props:
            cells = [cov[c][p] for c in cs]
            if not any(cells) and p not in CORE.get(sc, []):
                continue
            d = dict(scope=sc, property=p, cards=len(cs))
            for k in order:
                d[f'{FRUIT[k]} {k}'] = sum(k in x for x in cells)
            d['measured_and_binyamin'] = sum('measured' in x and bool(x & {'binyamin-derived', 'fitted'}) for x in cells)
            d['no_measured'] = sum('measured' not in x for x in cells)
            d['no_value_of_any_kind'] = sum(not x for x in cells)
            d['post2020_measured'] = sum(p in post[c] for c in cs)
            d['ame2020_estimate_now_measured'] = sum(p in resolved[c] for c in cs)
            summ.append(d)
    with (MEAS / 'coverage-summary.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, list(summ[0]), lineterminator='\n'); w.writeheader(); w.writerows(summ)

    comp, compm = [], []
    for c in cards:
        theo = defaultdict(list)
        for q, rs in by.get(c, {}).items():
            theo[q] += [r for r in rs if r['kind'] in THEORY_KINDS]
        for q, rs in models.get(c, {}).items():
            theo[q] += rs
        for q, ts in theo.items():
            if not ts:
                continue
            o = best_obs(by.get(c, {}).get(q, []))
            cross = False
            if o is None and element_card(c):
                o = best_obs(by.get(element_card(c), {}).get(q, []))
                cross = o is not None
            if o is None:
                continue
            for t in ts:
                (comp if t['source_id'].startswith('derived:') else compm).append(compare(o, t, c, q, cross))
    with (MEAS / 'comparison.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, COMP_COLS, lineterminator='\n'); w.writeheader(); w.writerows(comp)
    with gz_text(MEAS / 'comparison-models.csv.gz') as f:
        w = csv.DictWriter(f, COMP_COLS, lineterminator='\n'); w.writeheader(); w.writerows(compm)
    print(f'comparisons: {len(comp)} vs Binyamin machines, {len(compm)} vs models')
    blind = blind_comparisons(by, models)
    with (MEAS / 'comparison-blind.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, COMP_COLS + ['was_estimate_in_ame2020', 'clean', 'observed_ref'], lineterminator='\n')
        w.writeheader(); w.writerows(blind)
    print(f'comparison-blind.csv: {len(blind)} rows vs post-2020 measurements '
          f'({len({(x["card_id"], x["property"]) for x in blind})} card-properties)')
    apples_summary([('vs_ame2020_nubase2020', 'all', comp + compm),
                    ('blind_post2020', 'blind', blind),
                    ('blind_post2020', 'blind_clean', [x for x in blind if x['clean']]),
                    ('blind_post2020', 'was_estimate_in_ame2020', [x for x in blind if x['was_estimate_in_ame2020']])])
    newest_columns(by)
    return by, cards, props, summ, comp, compm


def newest_columns(by):
    """nuclides.csv gains newest_<prop> columns: the most recent measurement (post-2020 if any, else the evaluation)."""
    path = MEAS / 'nuclides.csv'
    if not path.exists():
        return
    with path.open(newline='') as f:
        rd = csv.DictReader(f)
        rows = list(rd)
        head = [h for h in rd.fieldnames if not h.startswith('newest_')]
    add = []
    for p in ('mass_excess', 'charge_radius', 'half_life'):
        add += [f'newest_{p}', f'newest_{p}_unc', f'newest_{p}_unit', f'newest_{p}_source', f'newest_{p}_ref',
                f'newest_{p}_year']
    for row in rows:
        for p in ('mass_excess', 'charge_radius', 'half_life'):
            rs = [r for r in by.get(row['card_id'], {}).get(p, []) if r['kind'] == 'measured']
            posts = [r for r in rs if is_post(r) and not flagset(r['flags']) & {'superseded', 'gs_isomer_mixture'}]
            if posts:
                r = max(posts, key=lambda r: (r.get('ref_year', ''), -(num(r['unc']) or 0)))
                yr = r.get('ref_year', '')
            elif rs:
                r = rs[0]
                yr = {'ame2020-mass': '2020', 'nubase2020': '2020', 'radii-angeli-marinova-2013': '2013'}.get(r['source_id'], '')
            else:
                continue
            row.update({f'newest_{p}': r['value'], f'newest_{p}_unc': r['unc'], f'newest_{p}_unit': r['unit'],
                        f'newest_{p}_source': r['source_id'], f'newest_{p}_ref': r.get('ref', ''), f'newest_{p}_year': yr})
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, head + add, lineterminator='\n', extrasaction='ignore'); w.writeheader(); w.writerows(rows)


# ------------------------------------------------------------------ site
CSS = """body{background:#111;color:#ddd;font:14px/1.45 system-ui,sans-serif;margin:1.2em auto;max-width:1200px;padding:0 1em}
a{color:#8cf}table{border-collapse:collapse;margin:.6em 0}td,th{border:1px solid #333;padding:2px 6px;vertical-align:top;text-align:left}
th{background:#1c1c1c}code,pre{background:#1a1a1a;font-size:12px}pre{padding:.5em;overflow:auto}
.gap{color:#f0f;font-weight:bold}.small{color:#999;font-size:12px}.v{color:#fff}.z{font-weight:bold}
.legend td{border:none;padding:1px 8px}"""


def legend_html():
    rows = ''.join(f'<tr><td>{f}</td><td><b>{k}</b></td><td class="small">chart mark: {s}</td>'
                   f'<td class="small">{html.escape(KIND_DESC[k])}</td></tr>' for k, f, _, s in KINDS[:-1])
    return (f'<table class="legend">{rows}<tr><td class="gap">■</td><td class="gap">GAP</td><td></td>'
            f'<td class="small">no value of that kind; nobody has measured or derived it</td></tr></table>')


def page(title, body, depth=1):
    up = '../' * depth
    return (f'<!doctype html><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<style>{CSS}</style><p class="small"><a href="{up}index.html">deck index</a> · '
            f'<a href="{up}notes/provenance.html">provenance legend</a></p>{body}')


def fmt_model(r):
    v = html.escape(r['value'])
    unc = f' ± {html.escape(r["unc"])}' if r['unc'] else ''
    warn = f' <span class="gap" title="{html.escape(r["warning"])}">⚠</span>' if r.get('warning') else ''
    fit = ' <span class="small">in fit</span>' if r['kind'] == 'fitted' else ''
    return (f'<span title="{html.escape(r["kind"] + " · " + r["source_id"] + " · " + r["flags"])}">{r["fruit"]} '
            f'<b>{html.escape(r.get("model") or r["source_id"])}</b> {v}{unc} {html.escape(r["unit"])}{fit}{warn}</span>')


def fmt(r):
    v = html.escape(r['value'])
    fl = r['flags']
    pre = '&lt; ' if 'upper_limit' in fl else '&gt; ' if 'lower_limit' in fl else '~ ' if 'approx' in fl else ''
    unc = f' ± {html.escape(r["unc"])}' if r['unc'] else ''
    who = r.get('model') or r['source_id']
    post = ' <b class="gap">post-2020</b>' if is_post(r) else (' <b>primary</b>' if r['kind'] in OBS_KINDS else '')
    s = f'{r["fruit"]}{post} <span class="v">{pre}{v}{unc} {html.escape(r["unit"])}</span> <span class="small">{r["kind"]}'
    s += f' · <b>{html.escape(who)}</b> · sureness {r["sureness"]}'
    if r.get('rel_unc'):
        s += f' (rel {r["rel_unc"]})'
    if r.get('warning'):
        s += f' · <span class="gap">⚠ {html.escape(r["warning"])}</span>'
    if r.get('ref'):
        s += ' · ref ' + (f'<a href="{r["ref_url"]}">{html.escape(r["ref"])}</a>' if r.get('ref_url') else html.escape(r['ref']))
    if r.get('note_id'):
        s += f' · <a href="../notes/{r["note_id"]}.html">how</a>'
    shown = ';'.join(t for t in fl.split(';') if t and not t.startswith(('upstream_rev=', 'assumption=')))
    hidden = ';'.join(t for t in fl.split(';') if t.startswith(('upstream_rev=', 'assumption=')))
    if shown:
        s += f' · {html.escape(shown)}'
    if hidden:
        s += f' · <span title="{html.escape(hidden)}">[rev/assumptions]</span>'
    if r.get('raw'):
        s += f' · raw <code>{html.escape(r["raw"])}</code>'
    return s + '</span>'


def card_pages(by, models, cards, comp, compm, dossiers):
    (SITE / 'card').mkdir(parents=True, exist_ok=True)
    cm = defaultdict(list)
    for x in comp + compm:
        cm[(x['card_id'], x['property'])].append(x)
    states = defaultdict(list)
    for c in cards:
        m = re.match(r'(nuc-\d+-\d+)-', c)
        if m:
            states[m.group(1)].append(c)
    keep = set()
    gap = '<span class="gap">GAP</span>'
    for c in cards:
        props = by.get(c, {})
        mprops = models.get(c, {})
        sc = scope(c)
        core = CORE.get(sc, [])
        names = sorted(set(props) | set(mprops),
                       key=lambda p: (base(p) not in core, core.index(base(p)) if base(p) in core else 0, p))
        names += [p for p in core if not any(base(q) == p for q in names)]
        rows = []
        for p in names:
            rs = props.get(p, [])
            obs = [r for r in rs if r['kind'] in OBS_KINDS]
            bin_ = [r for r in rs if r['kind'] in ('binyamin-derived', 'fitted')]
            mods = mprops.get(p, []) + [r for r in rs if r['kind'] == 'conventional-model']
            cmp_ = cm.get((c, p), [])
            dz = '<br>'.join(f'{x["observed_fruit"]}−{x["theory_fruit"]} {html.escape(x["theory_source"].split(":", 1)[-1])}: '
                             f'{x["diff"] or "—"}' + (f' <span class="z">z={x["z"]}</span>' if x['z'] else '')
                             + (f' <span class="small">{html.escape(x["note"])}</span>' if x['note'] else '')
                             for x in cmp_ if x['theory_source'].startswith('derived:'))
            nm = [x for x in cmp_ if not x['theory_source'].startswith('derived:') and x['diff']]
            if nm:
                dz += ('<br>' if dz else '') + f'<span class="small">{len(nm)} model residuals: data/measured/comparison-models.csv.gz</span>'
            rows.append(f'<tr><th>{html.escape(p)}</th><td>{"<br>".join(fmt(r) for r in obs) or gap}</td>'
                        f'<td>{"<br>".join(fmt(r) for r in bin_) or gap}</td>'
                        f'<td>{"<br>".join(fmt_model(r) for r in sorted(mods, key=lambda r: (r.get("model") or "").lower())) or "<span class=small>none</span>"}</td>'
                        f'<td>{dz or "<span class=small>—</span>"}</td></tr>')
        m = re.match(r'nuc-(\d+)-(\d+)', c)
        title = f'{c}  (Z={int(m.group(1))}, N={int(m.group(2))}, A={card_A(c)})' if m else c
        body = f'<h1>{html.escape(title)}</h1>'
        g = re.sub(r'^(nuc-\d+-\d+).*', r'\1', c)
        sib = states.get(g, [])
        if sib:
            body += '<p>States: ' + ' · '.join(f'<a href="{x}.html">{x}</a>' if x != c else f'<b>{x}</b>'
                                               for x in [g] + sib) + '</p>'
        if not props and mprops:
            body += '<p class="gap">Only conventional models have values for this card: nothing measured, nothing derived.</p>'
        if c in dossiers:
            body += '<p>Dossier: <a href="#dossier">below</a></p>'
        body += ('<table><tr><th>property</th><th>observed / quoted (🍌🥝🍋🍊)</th><th>Binyamin (🍏🍍)</th>'
                 '<th>conventional models (🍎🍍)</th><th>observed − theory</th></tr>' + ''.join(rows) + '</table>')
        if c in dossiers:
            body += f'<hr id="dossier">{md(dossiers[c])}'
        (SITE / 'card' / f'{c}.html').write_text(page(c, body))
        keep.add(f'{c}.html')
    for p in (SITE / 'card').glob('*.html'):
        if p.name not in keep:
            p.unlink()
    return len(keep)


def grid_js(by, models, cards):
    gs = [c for c in cards if scope(c) == 'gs']
    pos = {c: i for i, c in enumerate(gs)}
    cells = []
    for c in gs:
        z, n = map(int, c.split('-')[1:3])
        p = by.get(c, {})
        st = p.get('stability_class', [])
        ex = p.get('existence', [])
        cells.append([z, n, st[0]['value'] if st else ('model_only' if c not in by else 'no_value'),
                      ex[0]['value'] if ex else ('model_only' if c not in by else '')])
    layers, li, vals = [], {}, {p: {} for p in MAP_PROPS}

    def layer(key, kind, label):
        if key not in li:
            li[key] = len(layers)
            layers.append(dict(key=key, kind=kind, fruit=FRUIT[kind], shape=SHAPE[kind], label=label))
        return li[key]
    for c in gs:
        i = pos[c]
        for src in (by.get(c, {}), models.get(c, {})):
            for p in MAP_PROPS:
                for r in src.get(p, []):
                    v = num(r['value'])
                    if v is None:
                        continue
                    k = r['kind']
                    key = k if k in OBS_KINDS else f"{r['source_id']}|{k}"
                    lab = k if k in OBS_KINDS else (r.get('model') or r['source_id']) + (' (in fit)' if k == 'fitted' else '')
                    if k not in OBS_KINDS and re.search(r'meanfield|\+RBF$', r['source_id']):
                        lab += ' ⚠'   # source-level warning; row-level warnings travel per cell
                    L = layer(key, k, lab)
                    u = num(r['unc'])
                    target = 'keV' if r['unit'] in ('eV', 'MeV', 'keV') else r['unit']
                    vv, uu = to_unit(v, r['unit'], target), (to_unit(u, r['unit'], target) if u is not None else None)
                    if vv is None:
                        continue
                    lim = 1 if flagset(r['flags']) & {'upper_limit', 'lower_limit'} else 0
                    vals[p].setdefault(L, {})[i] = [float(f'{float(vv):.7g}'),
                                                    float(f'{float(uu):.3g}') if uu is not None else None, lim,
                                                    1 if r['kind'] == 'fitted' else 0, 1 if r.get('warning') else 0]
    vals = {p: {str(L): d for L, d in v.items()} for p, v in vals.items() if v}
    (SITE / 'grid.js').write_text(
        'const PROPS=' + json.dumps(list(vals)) + ';\nconst LAYERS=' + json.dumps(layers, ensure_ascii=False) +
        ';\nconst CELLS=' + json.dumps(cells, separators=(',', ':')) +
        ';\nconst VALS=' + json.dumps(vals, separators=(',', ':')) + ';\n', encoding='utf-8')


INDEX_JS = r"""
const S=7,pad=30,maxN=Math.max(...CELLS.map(c=>c[1]))+4,maxZ=Math.max(...CELLS.map(c=>c[0]))+2,ns='http://www.w3.org/2000/svg';
const svg=document.getElementById('chart');svg.setAttribute('viewBox',`0 0 ${pad+maxN*S+10} ${pad+maxZ*S+20}`);
const SC={stable:'#000',t_ge_1y:'#3a3a8c',t_1s_1y:'#2c7fb8',t_1ms_1s:'#41b6c4',t_lt_1ms:'#a1dab4',particle_unstable:'#ffe08a',limit_only:'#888',estimated:'#555',no_value:'#333',model_only:'#151515'};
const have=new Set(CELLS.map(c=>c[0]+','+c[1]));const unknown=[];
for(const c of CELLS)for(let d=-3;d<=3;d++){const n=c[1]+d;if(n>=0&&!have.has(c[0]+','+n)){have.add(c[0]+','+n);unknown.push([c[0],n])}}
function el(t,a){const e=document.createElementNS(ns,t);for(const k in a)e.setAttribute(k,a[k]);return e}
// one mark per kind: shape carries provenance, colour carries only the value of ONE layer
function mark(shape,x,y,fill,s){s=s||S-.8;const cx=x+S/2,cy=y+S/2,h=s/2;
 switch(shape){
  case 'square':return el('rect',{x:cx-h,y:cy-h,width:s,height:s,fill});
  case 'diamond':return el('polygon',{points:`${cx},${cy-h} ${cx+h},${cy} ${cx},${cy+h} ${cx-h},${cy}`,fill});
  case 'triangle':return el('polygon',{points:`${cx},${cy-h} ${cx+h},${cy+h} ${cx-h},${cy+h}`,fill});
  case 'circle':return el('circle',{cx,cy,r:h,fill});
  case 'ring':return el('circle',{cx,cy,r:h-.8,fill:'none',stroke:fill,'stroke-width':1.6});
  case 'hollow-square':return el('rect',{x:cx-h+.8,y:cy-h+.8,width:s-1.6,height:s-1.6,fill:'none',stroke:fill,'stroke-width':1.6});
  case 'cross':{const g=el('g',{});g.appendChild(el('line',{x1:cx-h,y1:cy-h,x2:cx+h,y2:cy+h,stroke:fill,'stroke-width':1.6}));g.appendChild(el('line',{x1:cx-h,y1:cy+h,x2:cx+h,y2:cy-h,stroke:fill,'stroke-width':1.6}));return g}
  default:return el('circle',{cx,cy,r:1.2,fill})}}
function color(v,lo,hi){let t=(v-lo)/(hi-lo||1);t=Math.max(0,Math.min(1,t));return `hsl(${240-240*t},75%,${35+25*t}%)`}
function zcol(z){const a=Math.min(1,Math.abs(z)/5);return z>0?`rgba(255,90,60,${.3+.7*a})`:`rgba(70,150,255,${.3+.7*a})`}
const KORD=['measured','systematics','semi-empirical','theory-calc','binyamin-derived','fitted','conventional-model'];
const SHP={};for(const L of LAYERS)SHP[L.kind]=L.shape;
const prop=document.getElementById('prop'),view=document.getElementById('view'),lay=document.getElementById('layer'),vs=document.getElementById('vs');
function layersFor(p){return Object.keys(VALS[p]||{}).map(Number).sort((a,b)=>KORD.indexOf(LAYERS[a].kind)-KORD.indexOf(LAYERS[b].kind)||LAYERS[a].label.localeCompare(LAYERS[b].label))}
function fillSel(sel,ids,keep){const old=sel.value;sel.innerHTML='';for(const i of ids){const o=document.createElement('option');o.value=i;o.textContent=LAYERS[i].fruit+' '+LAYERS[i].label;sel.appendChild(o)}if(keep&&ids.map(String).includes(old))sel.value=old}
function refreshSel(){const p=prop.value;if(p==='stability')return;const ids=layersFor(p);fillSel(lay,ids,true);fillSel(vs,ids.filter(i=>!['measured','systematics','semi-empirical','theory-calc'].includes(LAYERS[i].kind)),true)}
function tip(e,t){const ti=el('title',{});ti.textContent=t;e.appendChild(ti);return e}
function link(e,c){const a=el('a',{href:`card/nuc-${c[0]}-${c[1]}.html`});a.appendChild(e);return a}
function draw(){
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 const defs=el('defs',{});defs.innerHTML='<pattern id="hatch" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="3" height="3" fill="#200020"/><line x1="0" y1="0" x2="0" y2="3" stroke="#f0f" stroke-width="1.2"/></pattern>';svg.appendChild(defs);
 const p=prop.value,v=view.value,X=n=>pad+n*S,Y=z=>pad+(maxZ-z)*S;const counts={};const inc=k=>counts[k]=(counts[k]||0)+1;let legend='';
 for(const [z,n] of unknown)svg.appendChild(tip(el('rect',{x:X(n),y:Y(z),width:S-.6,height:S-.6,fill:'url(#hatch)'}),`Z=${z} N=${n}: not in AME2020/NUBASE2020, no card`));
 document.getElementById('layerbox').style.display=(p==='stability'||v!=='value')?'none':'';
 document.getElementById('vsbox').style.display=(v==='diff'&&p!=='stability')?'':'none';
 const P=VALS[p]||{};
 if(p==='stability'){CELLS.forEach(c=>{svg.appendChild(link(tip(el('rect',{x:X(c[1]),y:Y(c[0]),width:S-.6,height:S-.6,fill:SC[c[2]]||'#333'}),`Z=${c[0]} N=${c[1]} ${c[2]}`),c));inc(c[2])});legend='NUBASE2020 half-life class (🍌/🥝 mixed: this view shows classes, not values). ';}
 else if(v==='provenance'){CELLS.forEach((c,i)=>{let best=null;for(const L of layersFor(p)){if(P[L][i]&&(best===null||KORD.indexOf(LAYERS[L].kind)<KORD.indexOf(LAYERS[best].kind)))best=L}
   const t=`Z=${c[0]} N=${c[1]} ${p}: `;
   if(best===null){svg.appendChild(link(tip(el('rect',{x:X(c[1]),y:Y(c[0]),width:S-.6,height:S-.6,fill:'#f0f'}),t+'GAP: no value of any kind'),c));inc('GAP');return}
   const k=LAYERS[best].kind;svg.appendChild(link(tip(mark(LAYERS[best].shape,X(c[1]),Y(c[0]),'#ddd'),t+'best available: '+LAYERS[best].fruit+' '+k),c));inc(LAYERS[best].fruit+' '+k)});
   legend='Mark = best available kind for this property (shape only, no colour scale). ';}
 else if(v==='value'){const L=+lay.value,D=P[L]||{},Lk=LAYERS[L];let lo=Infinity,hi=-Infinity;const tf=x=>p==='half_life'?Math.log10(Math.max(x,1e-30)):x;
   for(const i in D){const x=tf(D[i][0]);lo=Math.min(lo,x);hi=Math.max(hi,x)}
   CELLS.forEach((c,i)=>{const d=D[i],t=`Z=${c[0]} N=${c[1]} ${p} `;
    if(d){svg.appendChild(link(tip(mark(Lk.shape,X(c[1]),Y(c[0]),color(tf(d[0]),lo,hi)),t+`${Lk.fruit} ${Lk.label}: ${d[0]}${d[1]!=null?' ± '+d[1]:''}${d[2]?' (limit)':''}${d[4]?' ⚠ warning on card':''}`),c));inc(Lk.fruit+' '+Lk.label)}
    else{const g=el('g',{});g.appendChild(el('rect',{x:X(c[1]),y:Y(c[0]),width:S-.6,height:S-.6,fill:'#f0f'}));let other=null;for(const L2 of layersFor(p))if(P[L2][i]&&(other===null||KORD.indexOf(LAYERS[L2].kind)<KORD.indexOf(LAYERS[other].kind)))other=L2;
     if(other!==null)g.appendChild(mark(LAYERS[other].shape,X(c[1]),Y(c[0]),'#222',S-2.6));
     svg.appendChild(link(tip(g,t+`GAP for ${Lk.fruit} ${Lk.label}`+(other!==null?`; has ${LAYERS[other].fruit} ${LAYERS[other].label}`:'; nothing of any kind')),c));inc('GAP for this layer')}});
   legend=`Colour scale for ${Lk.fruit} ${Lk.label} ONLY: ${isFinite(lo)?lo.toPrecision(4)+' … '+hi.toPrecision(4)+(p==='half_life'?' (log10 s)':''):''} blue→red. Magenta = gap for this layer (small dark mark inside = another kind exists). `;}
 else{const T=+vs.value,DT=P[T]||{};const obsL=layersFor(p).filter(L=>['measured','systematics','semi-empirical','theory-calc'].includes(LAYERS[L].kind));
   const useZ=Object.values(DT).some(d=>d[1]!=null);const ds=[];CELLS.forEach((c,i)=>{if(!DT[i])return;for(const L of obsL)if(P[L][i]){ds.push(Math.abs(P[L][i][0]-DT[i][0]));break}});ds.sort((a,b)=>a-b);const dmax=ds.length?(ds[Math.floor(.95*(ds.length-1))]||1):1;
   CELLS.forEach((c,i)=>{const t=`Z=${c[0]} N=${c[1]} ${p} `;let o=null;for(const L of obsL)if(P[L][i]){o=L;break}
    const d=DT[i];if(!d||o===null){svg.appendChild(link(tip(el('rect',{x:X(c[1]),y:Y(c[0]),width:S-.6,height:S-.6,fill:d?'#333':'#f0f'}),t+(d?'no observed value to compare':'GAP: no '+LAYERS[T].label+' value')),c));inc(d?'theory only':'gap');return}
    const ov=P[o][i],den=Math.hypot(ov[1]||0,d[1]||0),z=(useZ&&den)?(ov[0]-d[0])/den:null;
    const fill=useZ?(z===null?'#ccc':zcol(z)):zcol(5*(ov[0]-d[0])/dmax);const g=el('g',{});g.appendChild(mark(LAYERS[o].shape,X(c[1]),Y(c[0]),fill));if(d[3])g.appendChild(mark('cross',X(c[1]),Y(c[0]),'#fff',S-2));
    svg.appendChild(link(tip(g,t+`${LAYERS[o].fruit}−${LAYERS[T].fruit}: diff ${(ov[0]-d[0]).toPrecision(4)}${z!==null?' z='+z.toFixed(2):' (no z)'}${d[4]?' ⚠ warning on card':''}`),c));inc(`vs ${LAYERS[o].fruit} ${LAYERS[o].kind}`)});
   legend=`Shape = kind of the OBSERVED side (square 🍌 measured, diamond 🥝 systematics, ...). `+(useZ?`Colour = z = Δ/σ (red: observed above theory, blue: below; grey: no uncertainty). `:`This theory gives no uncertainty, so no z: colour = Δ = observed − theory, saturating at ±${dmax.toPrecision(3)} (95th percentile |Δ|); red above, blue below. `)+`White X = theory value was fitted to this card. `;}
 for(let z=0;z<=maxZ;z+=10){const t=el('text',{x:4,y:Y(z)+S,fill:'#888','font-size':8});t.textContent=z;svg.appendChild(t)}
 for(let n=0;n<=maxN;n+=10){const t=el('text',{x:X(n),y:Y(0)+S+12,fill:'#888','font-size':8});t.textContent=n;svg.appendChild(t)}
 document.getElementById('legend').textContent=legend+Object.entries(counts).map(([k,v])=>`${k}: ${v}`).join(' · ')+` · hatched (not in tables): ${unknown.length}`;
}
for(const p of ['stability',...PROPS]){const o=document.createElement('option');o.value=o.textContent=p;prop.appendChild(o)}
function save(){location.hash=new URLSearchParams({prop:prop.value,view:view.value,layer:lay.value,vs:vs.value}).toString()}
function load(){const h=new URLSearchParams(location.hash.slice(1));if(h.get('prop'))prop.value=h.get('prop');if(h.get('view'))view.value=h.get('view');refreshSel();
 const byLabel=(sel,v)=>{if(v==null)return;for(const o of sel.options)if(o.value===v||LAYERS[+o.value].label===v)sel.value=o.value};byLabel(lay,h.get('layer'));byLabel(vs,h.get('vs'))}
prop.onchange=()=>{refreshSel();draw();save()};for(const e of [view,lay,vs])e.onchange=()=>{draw();save()};load();draw();
"""


def index(cards, summ, machines, sources):
    others = [c for c in cards if scope(c) == 'other']
    exo = [c for c in others if not re.fullmatch(r'(atom-\d+(-\d+)?|ion-\d+(-\d+)?-qm?\d+)', c)]
    ai = [c for c in others if c not in exo]
    cols = list(summ[0])
    head = ''.join(f'<th>{html.escape(k)}</th>' for k in cols)
    body_rows = ''.join('<tr>' + ''.join(f'<td>{html.escape(str(s[k]))}</td>' for k in cols) + '</tr>' for s in summ
                        if s['scope'] != 'other' or s['property'] in ('ionization_energy', 'atomic_weight', 'isotopic_abundance'))
    mach = ''.join(f'<li>🍏 <code>{html.escape(k)}</code>: {html.escape(v["property"])}, {v["n"]} values, label {v["label"]}, '
                   f'rev {html.escape(v["upstream_rev"][:10])}. <span class="small">{html.escape(v["calibration"])}</span></li>'
                   for k, v in machines.items()) or '<li class="gap">no property machine output yet</li>'
    oth = ''.join(f'<li><a href="card/{c}.html">{c}</a></li>' for c in exo) or '<li class="gap">none yet</li>'
    oth += (f'<li><details><summary>{len(ai)} atom and ion cards</summary>'
            + ' '.join(f'<a href="card/{c}.html">{c}</a>' for c in ai) + '</details></li>')
    srcs = ''.join(f'<li><code>{html.escape(k)}</code>: {html.escape(v.get("citation", ""))}</li>' for k, v in sorted(sources.items()))
    notes = ''.join(f'<li><a href="notes/{p.stem}.html">{p.stem}</a></li>' for p in sorted((CARDS / 'notes').glob('*.md')))
    n_gs = sum(scope(c) == 'gs' for c in cards)
    body = f"""<h1>Card deck: every pattern of nuclear and atomic stuff</h1>
<p><b>Provenance first.</b> Every value carries one kind; charts never put two kinds on one colour scale.</p>{legend_html()}
<p>{n_gs} nuclide ground-state cards (including model-only cells) · {sum(scope(c) == 'state' for c in cards)} other nuclear states ·
{len(others)} non-nuclide cards. Data: <code>nuclear/cards/data/measured/</code> (<a href="../schema.md">schema</a>). This page is a viewer only.</p>
<p>Property <select id="prop"></select> view <select id="view"><option value="value">values of one layer</option>
<option value="provenance">provenance (best kind, shapes)</option><option value="diff">observed − theory (z)</option></select>
<span id="layerbox">layer <select id="layer"></select></span> <span id="vsbox">theory <select id="vs"></select></span></p>
<svg id="chart" style="width:100%;background:#0a0a0a"></svg><p id="legend" class="small"></p>
<h2>Coverage per property (cards with a value of each kind)</h2><div style="overflow:auto"><table><tr>{head}</tr>{body_rows}</table></div>
<p class="small">Full table incl. atomic properties: data/measured/coverage-summary.csv</p>
<h2>Binyamin property machines</h2><ul>{mach}</ul>
<h2>Exotic &amp; non-nuclide cards</h2><ul>{oth}</ul><h2>Notes</h2><ul>{notes}</ul><h2>Sources</h2><ul>{srcs}</ul>
<script src="grid.js" charset="utf-8"></script><script>{INDEX_JS}</script>"""
    (SITE / 'index.html').write_text(page('Card deck', body, depth=0), encoding='utf-8')


def notes_pages():
    (SITE / 'notes').mkdir(parents=True, exist_ok=True)
    for p in sorted((CARDS / 'notes').glob('*.md')):
        (SITE / 'notes' / f'{p.stem}.html').write_text(page(p.stem, md(p.read_text())))


def main(argv):
    regen_measured()
    rows, models, sources, machines, aliases, idx = merge()
    dd = CARDS / 'dossiers'
    dossiers = {p.stem: p.read_text() for p in sorted(dd.glob('*.md'))} if dd.is_dir() else {}
    by, cards, props, summ, comp, compm = coverage(rows, models, dossiers, aliases, idx)
    print(f'cards {len(cards)} (gs {sum(scope(c) == "gs" for c in cards)}, states {sum(scope(c) == "state" for c in cards)}, '
          f'other {sum(scope(c) == "other" for c in cards)}); dossiers {len(dossiers)}')
    if '--no-site' in argv:
        return
    SITE.mkdir(exist_ok=True)
    grid_js(by, models, cards)
    n = card_pages(by, models, cards, comp, compm, dossiers)
    notes_pages()
    index(cards, summ, machines, sources)
    print(f'site: {n} card pages -> {SITE.relative_to(CARDS.parent.parent)}/index.html')


if __name__ == '__main__':
    main(sys.argv[1:])
