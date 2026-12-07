"""Merge all card data, compute coverage, generate the static viewer. Stdlib only.

    python3 -B nuclear/cards/build/build.py            # rebuild everything
    python3 -B nuclear/cards/build/build.py --no-site  # data only

Steps
 1. If build/raw/ holds the pinned AME/NUBASE files, regenerate data/measured/ame-nubase-radii.csv
    (measured.py). Otherwise reuse the committed copy.
 2. Merge long-format CSVs: data/measured/ame-nubase-radii.csv, every data/<dir>/*.csv for dir in
    LONG_DIRS (other workers' outputs) whose header starts with the schema columns, and every
    data/derived/*.json flattened -> data/measured/properties.csv (+ origin column);
    duplicates flagged same_value_as= -> data/measured/aliases.csv.
 3. Coverage: data/measured/coverage.csv (card x property), coverage-summary.csv,
    comparison.csv (observed - derived, z).
 4. Site: site/index.html, site/grid.js, site/card/<id>.html, site/notes/<id>.html.
"""
import csv, hashlib, html, json, math, re, sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE.parent
DATA = CARDS / 'data'
MEAS = DATA / 'measured'
SITE = CARDS / 'site'
LONG = ['card_id', 'property', 'value', 'unc', 'unit', 'label', 'source_id', 'note_id', 'flags']
LONG_DIRS = ['ensdf', 'atomic']          # producer directories merged when they exist
LABELS = ('measured', 'conventional', 'derived', 'fitted')
LETTER = {'measured': 'M', 'conventional': 'C', 'derived': 'D', 'fitted': 'F'}

# properties every card of a scope should eventually have: absent ones are shown as GAP
CORE = {
    'gs': ['mass_excess', 'atomic_mass', 'binding_energy_per_nucleon', 's_n', 's_p', 's_2n', 's_2p',
           'q_alpha', 'q_beta_minus', 'q_ec', 'half_life', 'stability_class', 'spin_parity', 'decay_modes',
           'charge_radius', 'discovery_year', 'existence'],
    'state': ['excitation_energy', 'mass_excess', 'half_life', 'stability_class', 'spin_parity',
              'decay_modes', 'discovery_year'],
}
# numeric properties offered in the map selector (base names)
MAP_PROPS = ['mass_excess', 'binding_energy_per_nucleon', 's_n', 's_p', 's_2n', 's_2p', 'q_alpha',
             'q_beta_minus', 'q_ec', 'half_life', 'charge_radius', 'natural_abundance', 'discovery_year']
UNITS = {'eV': ('E', Decimal('1e-3')), 'keV': ('E', Decimal(1)), 'MeV': ('E', Decimal(1000)),
         'u': ('M', Decimal(10) ** 6), 'micro-u': ('M', Decimal(1)),
         'fm': ('L', Decimal(1)), 'm': ('L', Decimal('1e15')), 's': ('T', Decimal(1))}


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
        return Decimal(s)
    except (InvalidOperation, TypeError):
        return None


def to_unit(v, u, target):
    """Decimal v in unit u -> target unit, or None if incompatible."""
    if u == target:
        return v
    a, b = UNITS.get(u), UNITS.get(target)
    if a and b and a[0] == b[0]:
        return v * a[1] / b[1]
    return None


# ------------------------------------------------------------------ step 1
def regen_measured():
    sys.path.insert(0, str(HERE))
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
def read_long(path, origin):
    with path.open(newline='') as f:
        r = csv.reader(f)
        head = next(r, [])
        if head[:len(LONG)] != LONG:
            return None
        out = []
        for row in r:
            d = dict(zip(head, row))
            d = {k: d.get(k, '') for k in LONG + ['raw']}
            if not d['card_id'] or not d['property'] or d['value'] == '':
                continue
            if d['label'] not in LABELS:
                print(f'{origin}: bad label {d["label"]!r} for {d["card_id"]} {d["property"]}')
                continue
            d['origin'] = origin
            out.append(d)
        return out


def merge():
    rows = read_long(MEAS / 'ame-nubase-radii.csv', 'data/measured/ame-nubase-radii.csv')
    skipped = []
    sources = {}

    def add_sources(p):
        if not p.exists():
            return
        with p.open(newline='') as f:
            for s in csv.DictReader(f):
                k = s.get('source_id', '')
                if k in sources and sources[k] != s:
                    sys.exit(f'source_id {k} defined twice with different content ({p})')
                sources[k] = s
    add_sources(MEAS / 'sources.csv')
    for d in LONG_DIRS:
        dd = DATA / d
        if not dd.is_dir():
            continue
        add_sources(dd / 'sources.csv')
        skipped = []
        for p in sorted(dd.glob('*.csv')):
            if p.name == 'sources.csv':
                continue
            got = read_long(p, str(p.relative_to(CARDS)))
            if got is None:
                skipped.append(p.name)
                continue
            print(f'merged {len(got)} rows from {p.relative_to(CARDS)}')
            rows += got
        if skipped:
            print(f'  {d}/: not long format, ignored: {" ".join(skipped)}')
    machines = {}
    ddir = DATA / 'derived'
    for p in sorted(ddir.glob('*.json')) if ddir.is_dir() else []:
        try:
            j = json.loads(p.read_text())
            machine, prop, label = j['machine'], j['property'], j.get('label', 'derived')
            assert label in ('derived', 'fitted')
        except Exception as e:  # noqa: BLE001
            print(f'skip {p.name}: {e}')
            continue
        machines[machine] = dict(file=p.name, property=prop, upstream_rev=j.get('upstream_rev', ''),
                                 assumptions=j.get('assumptions', []), label=label, n=len(j.get('values', {})))
        sources[f'derived:{machine}'] = dict(source_id=f'derived:{machine}', citation=f'property machine {machine}',
                                             url=f'data/derived/{p.name}', edition=j.get('upstream_rev', ''),
                                             retrieved='', sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                                             notes='assumptions: ' + ' '.join(j.get('assumptions', [])))
        fl = [f'upstream_rev={j.get("upstream_rev", "")}'] + [f'assumption={a}' for a in j.get('assumptions', [])]
        for cid, v in j.get('values', {}).items():
            if not isinstance(v, dict) or v.get('value') is None:
                continue
            rows.append(dict(card_id=cid, property=prop, value=str(v['value']),
                             unc='' if v.get('unc') is None else str(v['unc']), unit=v.get('unit', ''),
                             label=label, source_id=f'derived:{machine}', note_id='', flags=';'.join(fl),
                             raw='', origin=f'data/derived/{p.name}'))
        print(f'derived {machine}: {prop}, {machines[machine]["n"]} values')
    # dedupe: a row flagged same_value_as=<card>:<property> whose target row exists with the same
    # value/unc/unit is stored once (the target); the duplicate becomes an alias record.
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
    rows = kept
    with (MEAS / 'properties.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, LONG + ['raw', 'origin'], lineterminator='\n'); w.writeheader(); w.writerows(rows)
    with (MEAS / 'all-sources.csv').open('w', newline='') as f:
        cols = 'source_id citation url edition retrieved sha256 notes'.split()
        w = csv.DictWriter(f, cols, lineterminator='\n', extrasaction='ignore'); w.writeheader()
        w.writerows(sources[k] for k in sorted(sources))
    with (MEAS / 'aliases.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, ['card_id', 'property', 'same_as_card', 'same_as_property', 'origin'], lineterminator='\n')
        w.writeheader(); w.writerows(aliases)
    print(f'properties.csv: {len(rows)} rows; {len(aliases)} duplicate rows stored as aliases (aliases.csv)')
    return rows, sources, machines, aliases, idx


# ------------------------------------------------------------------ step 3
def card_sort(c):
    m = re.match(r'nuc-(\d+)-(\d+)(?:-(m|ias|L)(\d+))?$', c)
    if m:
        return (0, int(m.group(1)), int(m.group(2)), m.group(3) or '', int(m.group(4) or 0), c)
    return (1, 0, 0, '', 0, c)


def coverage(rows, dossiers, aliases=(), idx=None):
    by = defaultdict(lambda: defaultdict(list))
    for r in rows:
        by[r['card_id']][r['property']].append(r)
    for a in aliases:   # show the stored value on the alias card too, marked as such
        t = dict(idx[(a['same_as_card'], a['same_as_property'])])
        t['flags'] = ';'.join(x for x in (t['flags'], f"alias_of={a['same_as_card']}:{a['same_as_property']}") if x)
        by[a['card_id']][a['property']].append(t)
    cards = sorted(set(by) | set(dossiers), key=card_sort)
    props = sorted({base(r['property']) for r in rows} | set(CORE['gs']) | set(CORE['state']))
    cov = {}
    for c in cards:
        cell = {}
        for p in props:
            labs = {r['label'] for q, rs in by[c].items() if base(q) == p for r in rs}
            cell[p] = '+'.join(LETTER[l] for l in LABELS if l in labs)
        cov[c] = cell
    with (MEAS / 'coverage.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['card_id', 'scope'] + props)
        for c in cards:
            w.writerow([c, scope(c)] + [cov[c][p] for p in props])
    summ = []
    for sc in ('gs', 'state', 'other'):
        cs = [c for c in cards if scope(c) == sc]
        if not cs:
            continue
        for p in props:
            cells = [cov[c][p] for c in cs]
            obs = [('M' in x or 'C' in x) for x in cells]
            der = [('D' in x or 'F' in x) for x in cells]
            if not any(obs) and not any(der) and p not in CORE.get(sc, []):
                continue
            summ.append(dict(scope=sc, property=p, cards=len(cs),
                             measured=sum('M' in x for x in cells), conventional_only=sum(x == 'C' for x in cells),
                             derived=sum('D' in x for x in cells), fitted=sum('F' in x for x in cells),
                             observed_and_derived=sum(a and b for a, b in zip(obs, der)),
                             observed_only=sum(a and not b for a, b in zip(obs, der)),
                             derived_only=sum(b and not a for a, b in zip(obs, der)),
                             neither=sum(not a and not b for a, b in zip(obs, der))))
    with (MEAS / 'coverage-summary.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, list(summ[0]), lineterminator='\n'); w.writeheader(); w.writerows(summ)
    # comparisons
    comp = []
    for c in cards:
        for q, rs in by[c].items():
            obs = [r for r in rs if r['label'] in ('measured', 'conventional')]
            ders = [r for r in rs if r['label'] in ('derived', 'fitted')]
            if not obs or not ders:
                continue
            o = obs[0]
            for d in ders:
                ov, dv = num(o['value']), num(d['value'])
                row = dict(card_id=c, property=q, observed=o['value'], observed_unc=o['unc'], observed_label=o['label'],
                           observed_source=o['source_id'], derived=d['value'], derived_unc=d['unc'],
                           derived_label=d['label'], machine=d['source_id'], unit=o['unit'], diff='', z='', note='')
                if ov is not None and dv is not None:
                    dvc = to_unit(dv, d['unit'], o['unit'])
                    if dvc is None:
                        row['note'] = f'units differ: {o["unit"]} vs {d["unit"]}'
                    else:
                        diff = ov - dvc
                        uo = num(o['unc']) or Decimal(0)
                        ud = to_unit(num(d['unc']) or Decimal(0), d['unit'], o['unit'])
                        den = (uo * uo + ud * ud).sqrt()
                        row['diff'] = f'{float(diff):.6g}'
                        row['z'] = f'{float(diff / den):.3f}' if den > 0 else ''
                        if 'upper_limit' in o['flags'] or 'lower_limit' in o['flags']:
                            row['note'] = 'observed value is a limit'
                elif o['value'] != d['value']:
                    row['note'] = 'text values differ'
                else:
                    row['note'] = 'text values equal'
                comp.append(row)
    cols = 'card_id property observed observed_unc observed_label observed_source derived derived_unc derived_label machine unit diff z note'.split()
    with (MEAS / 'comparison.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n'); w.writeheader(); w.writerows(comp)
    return by, cards, props, summ, comp


# ------------------------------------------------------------------ markdown
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'`([^`]+)`', r'<code>\1</code>', s)
    s = re.sub(r'\*\*([^*]+)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![*\w])\*([^*\s][^*]*)\*(?!\w)', r'<i>\1</i>', s)

    def link(m):
        # sources live in cards/notes/ or cards/dossiers/, pages in cards/site/notes/ or site/card/:
        # one directory deeper, so relative links into the repo gain a '../'.
        t, u = m.group(1), m.group(2)
        if u.startswith(('http:', 'https:', 'mailto:', '#', '/')):
            pass
        elif re.match(r'^\.\./notes/[\w.-]+\.md', u):
            u = re.sub(r'^\.\./notes/([\w.-]+)\.md', r'../notes/\1.html', u)
        elif re.match(r'^[\w.-]+\.md(#.*)?$', u) and not u.startswith('..'):
            u = re.sub(r'\.md(#.*)?$', r'.html\1', u)
        else:
            u = '../' + u
        return f'<a href="{html.escape(u)}">{t}</a>'
    return re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, s)


def md(text):
    out, para, lst, tbl, code = [], [], None, [], None

    def flush():
        nonlocal para, lst, tbl
        if para:
            out.append('<p>' + inline(' '.join(para)) + '</p>'); para = []
        if lst:
            out.append(f'<{lst[0]}>' + ''.join(f'<li>{inline(x)}</li>' for x in lst[1]) + f'</{lst[0]}>'); lst = None
        if tbl:
            rows = [[c.strip() for c in t.strip().strip('|').split('|')] for t in tbl if not re.fullmatch(r'\|?[\s:|-]+\|?', t.strip())]
            h = ''.join(f'<th>{inline(c)}</th>' for c in rows[0])
            b = ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows[1:])
            out.append(f'<table><tr>{h}</tr>{b}</table>'); tbl = []
    for line in text.splitlines():
        if code is not None:
            if line.startswith('```'):
                out.append('<pre>' + html.escape('\n'.join(code)) + '</pre>'); code = None
            else:
                code.append(line)
            continue
        if line.startswith('```'):
            flush(); code = []; continue
        if not line.strip():
            flush(); continue
        m = re.match(r'^(#{1,6})\s+(.*)', line)
        if m:
            flush(); n = len(m.group(1)); out.append(f'<h{n}>{inline(m.group(2))}</h{n}>'); continue
        if line.lstrip().startswith('|'):
            if para or lst:
                flush()
            tbl.append(line); continue
        m = re.match(r'^\s*([-*]|\d+\.)\s+(.*)', line)
        if m:
            kind = 'ol' if m.group(1)[0].isdigit() else 'ul'
            if para or tbl:
                flush()
            if lst is None or lst[0] != kind:
                flush(); lst = (kind, [])
            lst[1].append(m.group(2)); continue
        if lst and line.startswith('  '):
            lst[1][-1] += ' ' + line.strip(); continue
        if tbl:
            flush()
        para.append(line.strip())
    if code is not None:
        out.append('<pre>' + html.escape('\n'.join(code)) + '</pre>')
    flush()
    return '\n'.join(out)


# ------------------------------------------------------------------ site
CSS = """body{background:#111;color:#ddd;font:14px/1.45 system-ui,sans-serif;margin:1.2em auto;max-width:1100px;padding:0 1em}
a{color:#8cf}table{border-collapse:collapse;margin:.6em 0}td,th{border:1px solid #333;padding:2px 6px;vertical-align:top;text-align:left}
th{background:#1c1c1c}code,pre{background:#1a1a1a;font-size:12px}pre{padding:.5em;overflow:auto}
.gap{color:#f0f;font-weight:bold}.conv{color:#fb5}.meas{color:#7e7}.der{color:#7cf}.small{color:#888;font-size:12px}
.z{font-weight:bold}"""


def page(title, body, depth=1):
    up = '../' * depth
    return (f'<!doctype html><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<style>{CSS}</style><p class="small"><a href="{up}index.html">deck index</a></p>{body}')


def fmt(r):
    if r is None:
        return '<span class="gap">GAP</span>'
    v = html.escape(r['value'])
    fl = r['flags']
    pre = '&lt; ' if 'upper_limit' in fl else '&gt; ' if 'lower_limit' in fl else '~ ' if 'approx' in fl else ''
    unc = f' ± {html.escape(r["unc"])}' if r['unc'] else ''
    cls = {'measured': 'meas', 'conventional': 'conv'}.get(r['label'], 'der')
    s = f'<span class="{cls}">{pre}{v}{unc} {html.escape(r["unit"])}</span>'
    s += f'<br><span class="small">{r["label"]} · {html.escape(r["source_id"])}'
    if r['note_id']:
        s += f' · <a href="../notes/{r["note_id"]}.html">how</a>'
    if fl:
        s += f' · {html.escape(fl)}'
    if r.get('raw'):
        s += f' · raw <code>{html.escape(r["raw"])}</code>'
    return s + '</span>'


def card_pages(by, cards, comp, dossiers, sources):
    (SITE / 'card').mkdir(parents=True, exist_ok=True)
    cmap = {(c['card_id'], c['property'], c['machine']): c for c in comp}
    states = defaultdict(list)
    for c in cards:
        m = re.match(r'(nuc-\d+-\d+)-', c)
        if m:
            states[m.group(1)].append(c)
    keep = set()
    for c in cards:
        props = by.get(c, {})
        sc = scope(c)
        names = sorted(props, key=lambda p: (base(p) not in CORE.get(sc, []), CORE.get(sc, []).index(base(p)) if base(p) in CORE.get(sc, []) else 0, p))
        names += [p for p in CORE.get(sc, []) if not any(base(q) == p for q in props)]
        m = re.match(r'nuc-(\d+)-(\d+)', c)
        title = c
        if m:
            z, n = int(m.group(1)), int(m.group(2))
            title = f'{c}  (Z={z}, N={n}, A={z + n})'
        rows = []
        for p in names:
            rs = props.get(p, [])
            obs = [r for r in rs if r['label'] in ('measured', 'conventional')]
            der = [r for r in rs if r['label'] in ('derived', 'fitted')]
            for i in range(max(1, len(obs), len(der))):
                o = obs[i] if i < len(obs) else None
                d = der[i] if i < len(der) else None
                dz = ''
                if o and d:
                    cc = cmap.get((c, p, d['source_id']))
                    if cc and cc['diff']:
                        dz = f'{cc["diff"]} {html.escape(o["unit"])}' + (f'<br><span class="z">z = {cc["z"]}</span>' if cc['z'] else '')
                    elif cc:
                        dz = html.escape(cc['note'])
                else:
                    dz = '<span class="gap">—</span>'
                if o is None and d is None and i:
                    continue
                rows.append(f'<tr><th>{html.escape(p)}</th><td>{fmt(o)}</td><td>{fmt(d)}</td><td>{dz}</td></tr>')
        body = f'<h1>{html.escape(title)}</h1>'
        sib = states.get(re.sub(r'^(nuc-\d+-\d+).*', r'\1', c), [])
        if sib or scope(c) == 'state':
            g = re.sub(r'^(nuc-\d+-\d+).*', r'\1', c)
            links = [g] + sib
            body += '<p>States of this nuclide: ' + ' · '.join(
                f'<a href="{x}.html">{x}</a>' if x != c else f'<b>{x}</b>' for x in links) + '</p>'
        if c in dossiers:
            body += f'<p>Dossier: <a href="#dossier">below</a> (from <code>dossiers/{c}.md</code>)</p>'
        body += ('<table><tr><th>property</th><th>measured / conventional</th><th>derived / fitted</th>'
                 '<th>observed − derived</th></tr>' + ''.join(rows) + '</table>')
        body += '<p class="small">Labels and gap rules: <a href="../notes/labels.html">labels</a> · ids: <a href="../notes/card-ids.html">card ids</a></p>'
        if c in dossiers:
            body += f'<hr id="dossier">{md(dossiers[c])}'
        (SITE / 'card' / f'{c}.html').write_text(page(c, body))
        keep.add(f'{c}.html')
    for p in (SITE / 'card').glob('*.html'):
        if p.name not in keep:
            p.unlink()
    return len(keep)


def grid_js(by, cards):
    gs = {}
    for c in cards:
        m = re.fullmatch(r'nuc-(\d+)-(\d+)', c)
        if not m:
            continue
        props = by.get(c, {})
        rec = {'z': int(m.group(1)), 'n': int(m.group(2))}
        st = props.get('stability_class', [])
        rec['s'] = st[0]['value'] if st else 'no_value'
        ex = props.get('existence', [])
        rec['e'] = ex[0]['value'] if ex else ''
        rec['k'] = 0
        vals = {}
        for p in MAP_PROPS:
            rs = props.get(p, [])
            o = next((r for r in rs if r['label'] in ('measured', 'conventional')), None)
            d = next((r for r in rs if r['label'] in ('derived', 'fitted')), None)
            e = []
            if o and num(o['value']) is not None:
                e = [float(o['value']), 'M' if o['label'] == 'measured' else 'C']
            else:
                e = [None, '']
            if d and num(d['value']) is not None:
                dv = to_unit(num(d['value']), d['unit'], o['unit'] if o else d['unit'])
                e += [float(dv) if dv is not None else None]
                if o and dv is not None:
                    uo = num(o['unc']) or Decimal(0)
                    ud = to_unit(num(d['unc']) or Decimal(0), d['unit'], o['unit']) or Decimal(0)
                    den = math.hypot(float(uo), float(ud))
                    e += [(float(o['value']) - float(dv)) / den if den else None]
            if e != [None, '']:
                vals[p] = e
        rec['v'] = vals
        gs[c] = rec
    for c in cards:
        m = re.match(r'(nuc-\d+-\d+)-', c)
        if m and m.group(1) in gs:
            gs[m.group(1)]['k'] += 1
    (SITE / 'grid.js').write_text('const PROPS=' + json.dumps(MAP_PROPS) + ';\nconst CELLS=' +
                                  json.dumps(list(gs.values()), separators=(',', ':')) + ';\n')
    return gs


INDEX_JS = r"""
const S=7, pad=30, maxN=Math.max(...CELLS.map(c=>c.n))+4, maxZ=Math.max(...CELLS.map(c=>c.z))+2;
const svg=document.getElementById('chart'); svg.setAttribute('viewBox',`0 0 ${pad+maxN*S+10} ${pad+maxZ*S+10}`);
const SC={stable:'#000',t_ge_1y:'#3a3a8c',t_1s_1y:'#2c7fb8',t_1ms_1s:'#41b6c4',t_lt_1ms:'#a1dab4',particle_unstable:'#ffe08a',limit_only:'#888',estimated:'#555',no_value:'#333'};
const have=new Set(CELLS.map(c=>c.z+','+c.n));
const ns='http://www.w3.org/2000/svg';
function rect(x,y,fill,stroke,title,href){const r=document.createElementNS(ns,'rect');r.setAttribute('x',pad+x*S);r.setAttribute('y',pad+(maxZ-y)*S);r.setAttribute('width',S-.6);r.setAttribute('height',S-.6);r.setAttribute('fill',fill);if(stroke){r.setAttribute('stroke',stroke);r.setAttribute('stroke-width',.8)}const t=document.createElementNS(ns,'title');t.textContent=title;r.appendChild(t);if(href){const a=document.createElementNS(ns,'a');a.setAttribute('href',href);a.appendChild(r);return a}return r}
// unknown frontier: cells absent from AME/NUBASE2020 within 3 neutrons of a tabulated cell
const unknown=[];for(const c of CELLS)for(let d=-3;d<=3;d++){const n=c.n+d;if(n>=0&&!have.has(c.z+','+n)){have.add(c.z+','+n);unknown.push([c.z,n])}}
function color(v,lo,hi){if(v==null)return null;let t=(v-lo)/(hi-lo);t=Math.max(0,Math.min(1,t));return `hsl(${240-240*t},70%,${30+30*t}%)`}
function zcol(z){if(z==null)return '#fff';const a=Math.min(1,Math.abs(z)/5);return z>0?`rgba(255,80,60,${.25+.75*a})`:`rgba(60,140,255,${.25+.75*a})`}
function draw(){
 const p=document.getElementById('prop').value, mode=document.getElementById('mode').value;
 while(svg.firstChild)svg.removeChild(svg.firstChild);
 let lo=Infinity,hi=-Infinity;const tf=x=>p==='half_life'&&x!=null?Math.log10(Math.max(x,1e-30)):x;
 if(p!=='stability'){for(const c of CELLS){const e=c.v[p];if(!e)continue;const x=tf(mode==='derived'?e[2]:e[0]);if(x!=null){lo=Math.min(lo,x);hi=Math.max(hi,x)}}}
 let counts={};const inc=k=>counts[k]=(counts[k]||0)+1;
 for(const [z,n] of unknown)svg.appendChild(rect(n,z,'url(#hatch)',null,`Z=${z} N=${n}: not in AME2020/NUBASE2020 — unknown`));
 for(const c of CELLS){
  const e=c.v[p]; let fill, stroke=null, tip=`Z=${c.z} N=${c.n} A=${c.z+c.n} ${c.e}`;
  if(p==='stability'){fill=SC[c.s]||'#333';tip+=' '+c.s;inc(c.s)}
  else if(mode==='measured'){if(e&&e[0]!=null){fill=color(tf(e[0]),lo,hi);if(e[1]==='C'){stroke='#fb5';inc('conventional')}else inc('measured');tip+=` ${p}=${e[0]} (${e[1]==='C'?'conventional':'measured'})`}else{fill='#f0f';inc('gap');tip+=` ${p}: GAP`}}
  else if(mode==='derived'){if(e&&e[2]!=null){fill=color(tf(e[2]),lo,hi);inc('derived');tip+=` derived ${p}=${e[2]}`}else{fill='#f0f';inc('gap');tip+=` ${p}: not derived (GAP)`}}
  else if(mode==='gap'){const o=e&&e[0]!=null,d=e&&e.length>2&&e[2]!=null;const k=o&&d?'both':o?'observed only':d?'derived only':'neither';fill={both:'#3c3','observed only':'#357','derived only':'#7cf',neither:'#f0f'}[k];inc(k);tip+=' '+k}
  else {if(e&&e.length>3&&e[3]!=null){fill=zcol(e[3]);inc('z');tip+=` z=${e[3].toFixed(2)}`}else if(e&&e.length>2){fill='#ccc';inc('diff, no z');tip+=' diff without uncertainty'}else{fill='#222';stroke='#f0f';inc('no comparison');tip+=' no comparison possible'}}
  svg.appendChild(rect(c.n,c.z,fill,stroke,tip+(c.k?` · ${c.k} other state(s)`:''),`card/nuc-${c.z}-${c.n}.html`));
 }
 for(let z=0;z<=maxZ;z+=10){const t=document.createElementNS(ns,'text');t.setAttribute('x',4);t.setAttribute('y',pad+(maxZ-z)*S+S);t.textContent=z;t.setAttribute('fill','#888');t.setAttribute('font-size',8);svg.appendChild(t)}
 for(let n=0;n<=maxN;n+=10){const t=document.createElementNS(ns,'text');t.setAttribute('x',pad+n*S);t.setAttribute('y',pad+maxZ*S+S+9);t.textContent=n;t.setAttribute('fill','#888');t.setAttribute('font-size',8);svg.appendChild(t)}
 const defs=document.createElementNS(ns,'defs');defs.innerHTML='<pattern id="hatch" width="3" height="3" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="3" height="3" fill="#200020"/><line x1="0" y1="0" x2="0" y2="3" stroke="#f0f" stroke-width="1.2"/></pattern>';svg.appendChild(defs);
 document.getElementById('legend').textContent=(p==='stability'?'':(isFinite(lo)?`range ${p==='half_life'?'log10 s ':''}${lo.toPrecision(4)} … ${hi.toPrecision(4)} (blue→red). `:''))+Object.entries(counts).map(([k,v])=>`${k}: ${v}`).join(' · ')+` · unknown frontier cells: ${unknown.length}`;
}
const sel=document.getElementById('prop');for(const p of ['stability',...PROPS]){const o=document.createElement('option');o.value=o.textContent=p;sel.appendChild(o)}
sel.onchange=draw;document.getElementById('mode').onchange=draw;draw();
"""


def index(cards, summ, machines, sources, gs, by):
    others = [c for c in cards if scope(c) == 'other']
    rows = ''.join(f'<tr><td>{s["scope"]}</td><td>{s["property"]}</td><td>{s["cards"]}</td><td>{s["measured"]}</td>'
                   f'<td>{s["conventional_only"]}</td><td>{s["derived"]}</td><td>{s["fitted"]}</td><td>{s["observed_and_derived"]}</td>'
                   f'<td class="{"gap" if s["neither"] else ""}">{s["neither"]}</td></tr>' for s in summ)
    mach = ''.join(f'<li><code>{html.escape(k)}</code>: {html.escape(v["property"])}, {v["n"]} values, {v["label"]}, rev {html.escape(v["upstream_rev"])}</li>'
                   for k, v in machines.items()) or '<li class="gap">no property machine output yet (data/derived/ is empty)</li>'
    exo = [c for c in others if not re.fullmatch(r'(atom-\d+(-\d+)?|ion-\d+(-\d+)?-qm?\d+)', c)]
    ai = [c for c in others if c not in exo]
    oth = ''.join(f'<li><a href="card/{c}.html">{c}</a></li>' for c in exo) or '<li class="gap">none yet</li>'
    oth += (f'<li><details><summary>{len(ai)} atom and ion cards (NIST/CIAAW data)</summary>'
            + ' '.join(f'<a href="card/{c}.html">{c}</a>' for c in ai) + '</details></li>')
    srcs = ''.join(f'<li><code>{html.escape(k)}</code>: {html.escape(v.get("citation", ""))}</li>' for k, v in sources.items())
    notes = ''.join(f'<li><a href="notes/{p.stem}.html">{p.stem}</a></li>' for p in sorted((CARDS / 'notes').glob('*.md')))
    n_states = sum(1 for c in cards if scope(c) == 'state')
    body = f"""<h1>Card deck: every pattern of nuclear and atomic stuff</h1>
<p>{len(gs)} nuclide ground states · {n_states} other nuclear states · {len(others)} non-nuclide cards.
Data: <code>nuclear/cards/data/measured/</code> (<a href="../schema.md">schema</a>). This page is a viewer only.</p>
<p>Colour by <select id="prop"></select> showing <select id="mode">
<option value="measured">measured / conventional</option><option value="derived">derived</option>
<option value="gap">gap: what is known</option><option value="diff">observed − derived (z)</option></select>
<span class="small">Magenta = GAP. Orange outline = conventional (AME/NUBASE '#', systematics, not measured). Hatched = not in the tables at all.</span></p>
<svg id="chart" style="width:100%;background:#0a0a0a"></svg><p id="legend" class="small"></p>
<h2>Coverage per property</h2><table><tr><th>scope</th><th>property</th><th>cards</th><th>measured</th><th>conventional only</th><th>derived</th><th>fitted</th><th>observed &amp; derived</th><th>neither (gap)</th></tr>{rows}</table>
<h2>Property machines</h2><ul>{mach}</ul>
<h2>Exotic &amp; non-nuclide cards</h2><ul>{oth}</ul>
<h2>Notes</h2><ul>{notes}</ul><h2>Sources</h2><ul>{srcs}</ul>
<script src="grid.js"></script><script>{INDEX_JS}</script>"""
    (SITE / 'index.html').write_text(page('Card deck', body, depth=0))


def notes_pages():
    (SITE / 'notes').mkdir(parents=True, exist_ok=True)
    for p in sorted((CARDS / 'notes').glob('*.md')):
        (SITE / 'notes' / f'{p.stem}.html').write_text(page(p.stem, md(p.read_text())))


def main(argv):
    regen_measured()
    rows, sources, machines, aliases, idx = merge()
    dd = CARDS / 'dossiers'
    dossiers = {p.stem: p.read_text() for p in sorted(dd.glob('*.md'))} if dd.is_dir() else {}
    by, cards, props, summ, comp = coverage(rows, dossiers, aliases, idx)
    print(f'cards {len(cards)} (gs {sum(scope(c) == "gs" for c in cards)}, states {sum(scope(c) == "state" for c in cards)}, '
          f'other {sum(scope(c) == "other" for c in cards)}); merged rows {len(rows)}; dossiers {len(dossiers)}; comparisons {len(comp)}')
    if '--no-site' in argv:
        return
    SITE.mkdir(exist_ok=True)
    gs = grid_js(by, cards)
    n = card_pages(by, cards, comp, dossiers, sources)
    notes_pages()
    index(cards, summ, machines, sources, gs, by)
    print(f'site: {n} card pages -> {SITE.relative_to(CARDS.parent.parent)}/index.html')


if __name__ == '__main__':
    main(sys.argv[1:])
