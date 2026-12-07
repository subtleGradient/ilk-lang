"""AME2020 + NUBASE2020 + charge radii -> long-format measured table (stdlib only).

    python3 -B nuclear/cards/build/measured.py [RAW_DIR]

RAW_DIR defaults to nuclear/cards/build/raw/ (git-ignored; fill it with fetch.py).
Every input is checked against a pinned SHA-256. Writes into nuclear/cards/data/measured/:
ame-nubase-radii.csv (long format, schema.md section 3), sources.csv, nuclides.csv (wide).
build.py merges it with the other producers into properties.csv.

Parsing conventions (from the NUBASE2020 paper, "Explanation of Table I", and the AME
file headers):
  * '#' marks a non-experimental value (AME: '#' replaces the decimal point; NUBASE:
    '#' appended). Those rows are labelled `conventional` with flag `estimated`.
  * NUBASE half-life uncertainties are absolute, in the unit of the value.
    1 y = 31 556 926 s (NUBASE2020 convention, tropical year).
  * NUBASE decay-mode and IS uncertainties are ENSDF style: digits in units of the last
    digit of the value ("A=25.9 23" = 25.9 +- 2.3 %). Twelve entries print a decimal
    uncertainty ("B+p=83.4 13.2"); those are read as absolute and flagged
    `unc_as_printed`, since a decimal cannot be a last-digit count.
"""
import csv, hashlib, re, sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE.parent
OUT = CARDS / 'data' / 'measured'
RADII = CARDS.parent / 'atlas' / 'charge-radii' / 'charge_radii.csv'

PINS = {
    'nubase_4.mas20.txt': '1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859',
    'mass_1.mas20.txt':   'e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307',
    'rct1.mas20.txt':     'e6ba1d2256f90053464c48e24d44691828dc49820ce64054aa418d834cc18e90',
    'rct2_1.mas20.txt':   '78765c7b3f3c991ce2b6ff3b5c086a135aad1807d07819f806ab9a9150a4c2c7',
}
RADII_PIN = '683d028dae93235376ddf7a345f736561ee7c0dba070091912c034bdf740eee6'
URL = 'https://www-nds.iaea.org/amdc/ame2020/'

SOURCES = [
    ('nubase2020', 'F.G. Kondev, M. Wang, W.J. Huang, S. Naimi, G. Audi, "The NUBASE2020 evaluation of nuclear physics properties", Chin. Phys. C 45, 030001 (2021)', URL + 'nubase_4.mas20.txt', 'NUBASE2020', '2026-12-06', PINS['nubase_4.mas20.txt'], 'ground states, isomers, levels, IAS; half-life, J^pi, decay modes, IS, discovery year'),
    ('ame2020-mass', 'W.J. Huang et al., Chin. Phys. C 45, 030002 (2021); M. Wang et al., "The AME 2020 atomic mass evaluation (II)", Chin. Phys. C 45, 030003 (2021)', URL + 'mass_1.mas20.txt', 'AME2020', '2026-12-06', PINS['mass_1.mas20.txt'], 'mass excess, B/A, Q(beta-), atomic mass'),
    ('ame2020-rct1', 'M. Wang et al., Chin. Phys. C 45, 030003 (2021), file rct1.mas20', URL + 'rct1.mas20.txt', 'AME2020', '2026-12-06', PINS['rct1.mas20.txt'], 'S(2n), S(2p), Q(a), Q(2B-), Q(ep), Q(B-n)'),
    ('ame2020-rct2', 'M. Wang et al., Chin. Phys. C 45, 030003 (2021), file rct2.mas20', URL + 'rct2_1.mas20.txt', 'AME2020', '2026-12-06', PINS['rct2_1.mas20.txt'], 'S(n), S(p), Q(4B-), Q(d,a), Q(p,a), Q(n,a)'),
    ('radii-angeli-marinova-2013', 'I. Angeli and K.P. Marinova, "Table of experimental nuclear ground state charge radii: An update", At. Data Nucl. Data Tables 99, 69-95 (2013), doi:10.1016/j.adt.2011.12.006', 'https://www-nds.iaea.org/radii/charge_radii.csv', 'IAEA electronic table (frozen copy nuclear/atlas/charge-radii/charge_radii.csv)', '2026-12-06', RADII_PIN, 'published and preliminary columns kept separate'),
]

ORDER_FLAGS = {}
COLS = ['card_id', 'property', 'value', 'unc', 'unit', 'label', 'source_id', 'note_id', 'flags', 'raw']

Y = Decimal(31556926)
TIME = {'ys': Decimal('1e-24'), 'zs': Decimal('1e-21'), 'as': Decimal('1e-18'), 'fs': Decimal('1e-15'),
        'ps': Decimal('1e-12'), 'ns': Decimal('1e-9'), 'us': Decimal('1e-6'), 'ms': Decimal('1e-3'),
        's': Decimal(1), 'm': Decimal(60), 'h': Decimal(3600), 'd': Decimal(86400), 'y': Y,
        'ky': Y * Decimal('1e3'), 'My': Y * Decimal('1e6'), 'Gy': Y * Decimal('1e9'), 'Ty': Y * Decimal('1e12'),
        'Py': Y * Decimal('1e15'), 'Ey': Y * Decimal('1e18'), 'Zy': Y * Decimal('1e21'), 'Yy': Y * Decimal('1e24')}


def lines(root, name, pin):
    raw = (root / name).read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    if got != pin:
        sys.exit(f'{name}: sha256 {got} != pinned {pin}; run build/fetch.py')
    return raw.decode('utf-8').splitlines()


def dec(s):
    d = Decimal(s)
    e = d.normalize().adjusted()
    if -5 <= e <= 15:
        t = format(d, 'f')
        if '.' in t:
            t = t.rstrip('0').rstrip('.')
        return t or '0'
    m, ex = format(d.normalize(), 'e').split('e')
    return f'{m}e{int(ex)}'


def cid(z, n, i=0):
    if i == 0:
        return f'nuc-{z}-{n}'
    return f'nuc-{z}-{n}-ias{i - 7}' if i >= 8 else f'nuc-{z}-{n}-m{i}'


class Rows:
    def __init__(self):
        self.rows = []

    def add(self, card, prop, value, unc='', unit='', label='measured', src='', note='', flags=(), raw=''):
        flags = [f for f in flags if f]
        if label == 'measured' and 'estimated' in flags:
            label = 'conventional'
        self.rows.append(dict(card_id=card, property=prop, value=value, unc=unc, unit=unit, label=label,
                              source_id=src, note_id=note, flags=';'.join(flags), raw=raw))


def ame_num(s):
    """AME field -> (value_str, estimated) or None for '*' / blank."""
    s = s.strip()
    if not s or s == '*':
        return None
    est = '#' in s
    s = s.replace('#', '.')
    if s.endswith('.'):
        s = s[:-1]
    Decimal(s)
    return dec(s), est


# ---------------------------------------------------------------- NUBASE
BR = re.compile(r'^(?P<mode>[0-9]*[A-Za-z][A-Za-z0-9+\-]*?)\s*(?P<op>=|~|<|>)?\s*'
                r'(?P<val>\?|[0-9.]+(?:e[-+]?[0-9]+)?#?)?\s*(?P<unc>[0-9.]+|\+[0-9]+-[0-9]+)?\s*(?P<note>\[.*\])?$')


def lastdigit(value, unc):
    """ENSDF-style uncertainty digits -> absolute, in the value's unit."""
    m = re.match(r'^([0-9.]+)(?:e([-+]?[0-9]+))?$', value)
    mant, ex = m.group(1), int(m.group(2) or 0)
    places = len(mant.split('.')[1]) if '.' in mant else 0
    return dec(Decimal(unc).scaleb(-places + ex))


def parse_jp(s):
    flags = []
    t = s.strip()
    iso = ''
    m = re.search(r'T=(\S+)', t)
    if m:
        iso = m.group(1)
        t = t[:m.start()].strip()
    if 'frg' in t:
        flags.append('fragmented')
        t = t.replace('frg', '').strip()
    if '*' in t:
        flags.append('jp_direct')
    if '#' in t:
        flags += ['jp_systematics', 'estimated']   # NUBASE '#': TNN/theory, not experimental
    if '(' in t:
        flags.append('tentative')
    for w in ('high', 'low', 'am', 'spmix', 'fsmix'):
        if re.search(rf'\b{w}\b', t):
            flags.append(f'jp_keyword={w}')
    return t.replace('*', '').replace('#', '').strip(), iso, flags


def stability_class(kind, secs, est):
    if kind == 'stable':
        return 'stable'
    if kind == 'p-unst':
        return 'particle_unstable'
    if kind == 'limit':
        return 'limit_only'
    if secs is None:
        return 'no_value'
    if est:
        return 'estimated'
    if secs >= Y:
        return 't_ge_1y'
    if secs >= 1:
        return 't_1s_1y'
    if secs >= Decimal('1e-3'):
        return 't_1ms_1s'
    return 't_lt_1ms'


def nubase(src, R, wide):
    n_rows = 0
    for l in lines(src, 'nubase_4.mas20.txt', PINS['nubase_4.mas20.txt']):
        if l.startswith('#') or not l.strip():
            continue
        l = l.ljust(209)
        n_rows += 1
        A, Z, i = int(l[0:3]), int(l[4:7]), int(l[7])
        N = A - Z
        c = cid(Z, N, i)
        name = l[11:16].strip()
        letter = l[16].strip()
        el = re.sub(r'^\d+', '', name)
        W = dict(card_id=c, Z=Z, N=N, A=A, nuclide=name, element=el, nubase_state=i, nubase_letter=letter,
                 kind='ground' if i == 0 else ('ias' if i >= 8 else 'excited'))
        S = 'nubase2020'
        # mass excess
        me, dme = l[18:31].strip(), l[31:42].strip()
        origin = l[65:67].strip()
        oflags = []
        if l[67] == '*':
            oflags.append('order_uncertain')
        if l[68] == '&':
            oflags.append('order_reversed')
        ORDER_FLAGS[c] = oflags
        if origin in ('EU', 'RN'):
            oflags.append(f'existence_code={origin}')
            R.add(c, 'nubase_existence_code', origin, src=S, note='nubase-flags', raw=l[18:69].rstrip())
        if me and me != 'non-exist' and re.match(r'^-?[0-9.]+#?$', me):
            est = '#' in me
            R.add(c, 'mass_excess', dec(me.rstrip('#')), dec(dme.rstrip('#')) if dme else '', 'keV',
                  src=S if i else 'nubase2020', note='ame-mass-evaluation',
                  flags=['estimated' if est else ''] + oflags, raw=f'{me} {dme}')
            W['mass_excess_keV'], W['mass_excess_unc_keV'] = dec(me.rstrip('#')), dec(dme.rstrip('#')) if dme else ''
            W['mass_excess_label'] = 'conventional' if est else 'measured'
        elif me:
            R.add(c, 'mass_excess_status', me, src=S, note='nubase-flags', flags=oflags, raw=l[18:69].rstrip())
        if i:
            ex, dex = l[42:54].strip(), l[54:65].strip()
            if ex and re.match(r'^-?[0-9.]+#?$', ex):
                est = '#' in ex
                fl = ['estimated' if est else ''] + oflags + ([f'origin={origin}'] if origin else [])
                R.add(c, 'excitation_energy', dec(ex.rstrip('#')), dec(dex.rstrip('#')) if dex else '', 'keV',
                      src=S, note='isomers-and-states', flags=fl, raw=f'{ex} {dex} {origin}'.strip())
                W['excitation_energy_keV'], W['excitation_energy_unc_keV'] = dec(ex.rstrip('#')), dec(dex.rstrip('#')) if dex else ''
                W['excitation_energy_label'] = 'conventional' if est else 'measured'
            elif ex:
                R.add(c, 'excitation_energy_status', ex, src=S, note='nubase-flags', raw=l[42:69].rstrip())
            R.add(c, 'nubase_letter', letter, src=S, note='isomers-and-states')
        # half-life
        tv, tu, dt = l[69:78].strip(), l[78:80].strip(), l[81:88].strip()
        traw = ' '.join(x for x in (tv, tu, dt) if x)
        kind, secs, est = None, None, False
        if tv == 'stbl':
            kind = 'stable'
            R.add(c, 'stability', 'stable', src=S, note='half-life', raw=traw)
        elif tv == 'p-unst':
            kind = 'p-unst'
            R.add(c, 'stability', 'particle_unstable', src=S, note='half-life', raw=traw)
        elif tv:
            m = re.match(r'^([<>~]?)([0-9.]+)(#?)$', tv)
            op, num, est = m.group(1), m.group(2), bool(m.group(3))
            f = TIME[tu]
            secs = Decimal(num) * f
            fl = ['estimated' if est else '', f'raw_unit={tu}',
                  {'<': 'upper_limit', '>': 'lower_limit', '~': 'approx', '': ''}[op]]
            unc = ''
            if dt and re.match(r'^[0-9.]+#?$', dt):
                unc = dec(Decimal(dt.rstrip('#')) * f)
            elif dt and re.match(r'^\+[0-9.]+-[0-9.]+$', dt):
                p, q = re.match(r'^\+([0-9.]+)-([0-9.]+)$', dt).groups()
                fl += [f'unc_plus={dec(Decimal(p) * f)}', f'unc_minus={dec(Decimal(q) * f)}']
                unc = dec(max(Decimal(p), Decimal(q)) * f)
            if op in '<>' and op:
                kind = 'limit'
            R.add(c, 'half_life', dec(secs), unc, 's', src=S, note='half-life', flags=fl, raw=traw)
            W['half_life_s'], W['half_life_unc_s'] = dec(secs), unc
            W['half_life_label'] = 'conventional' if est else 'measured'
            W['half_life_op'] = op
        W['half_life_raw'] = traw
        # limit in the uncertainty field ("stbl >2.6Zy", "300# ms >300ns", "<30ns")
        if dt and dt[0] in '<>~' and re.search(r'[a-zA-Z]$', dt):
            m = re.match(r'^([<>~])([0-9.]+) ?([a-zA-Z]+)$', dt)
            op, num, u = m.groups()
            lim = dec(Decimal(num) * TIME[u])
            prop = 'half_life_bound_stable' if tv == 'stbl' else 'half_life_limit'
            R.add(c, prop, lim, '', 's', src=S, note='half-life',
                  flags=[{'<': 'upper_limit', '>': 'lower_limit', '~': 'approx'}[op], f'raw_unit={u}'], raw=traw)
            W['half_life_limit'] = f'{op}{lim}'
            if not tv:
                kind = 'limit'
        sc = stability_class(kind, secs, est)
        R.add(c, 'stability_class', sc, src=S, note='half-life', flags=['derived_from=half_life'])
        W['stability_class'] = sc
        # spin-parity
        jraw = l[88:102].strip()
        if jraw:
            jp, iso, fl = parse_jp(jraw)
            if jp:
                R.add(c, 'spin_parity', jp, src=S, note='spin-parity', flags=fl, raw=jraw)
                W['spin_parity'], W['spin_parity_flags'] = jp, ';'.join(fl)
            if iso:
                R.add(c, 'isospin', iso, '', '1', src=S, note='isomers-and-states', raw=jraw)
                W['isospin'] = iso
        ens = l[102:104].strip()
        if ens:
            yy = int(ens)
            R.add(c, 'ensdf_year', str(1900 + yy if yy >= 50 else 2000 + yy), unit='year', src=S, note='nubase-flags', raw=ens)
        disc = l[114:118].strip()
        if disc:
            R.add(c, 'discovery_year', disc, unit='year', src=S, note='discovery-year')
            W['discovery_year'] = disc
        if i == 0:
            ex_ = 'observed' if disc else 'estimated_only'
            R.add(c, 'existence', ex_, src=S, note='existence', flags=['derived_from=discovery_year'])
            W['existence'] = ex_
        # decay modes and abundance
        brraw = l[119:209].strip()
        if brraw:
            modes = []
            for part in (q for p_ in brraw.split(';') for q in re.split(r'(?<=\?)\s+(?=\S)', p_)):
                part = part.strip()
                if not part:
                    continue
                m = BR.match(part)
                if not m:
                    R.add(c, 'decay_unparsed', part, src=S, note='decay-modes', raw=part)
                    continue
                mode, op, val, unc, note = m.group('mode', 'op', 'val', 'unc', 'note')
                if mode == 'IS':
                    u = lastdigit(val, unc) if unc and '.' not in unc else (unc or '')
                    R.add(c, 'natural_abundance', dec(val), u, '%', src=S, note='natural-abundance',
                          flags=['unc_as_printed' if unc and '.' in unc else ''], raw=part)
                    W['natural_abundance_pct'], W['natural_abundance_unc_pct'] = dec(val), u
                    continue
                modes.append(mode)
                fl = []
                if val is None or val == '?':
                    # NUBASE2020 Table I: "A ?" = energetically allowed, not observed;
                    # "A=?" = observed, intensity not known.
                    fl.append('observed_intensity_unknown' if op else 'allowed_not_observed')
                    R.add(c, f'branch[{mode}]', '?', '', '', src=S, note='decay-modes', flags=fl, raw=part)
                    continue
                est = val.endswith('#')
                val = val.rstrip('#')
                fl += ['estimated' if est else '',
                       {'<': 'upper_limit', '>': 'lower_limit', '~': 'approx', '=': '', None: ''}[op]]
                u = ''
                if unc:
                    if unc.startswith('+'):
                        p, q = re.match(r'^\+([0-9]+)-([0-9]+)$', unc).groups()
                        pp, qq = lastdigit(val, p), lastdigit(val, q)
                        fl += [f'unc_plus={pp}', f'unc_minus={qq}']
                        u = max(pp, qq, key=Decimal)
                    elif '.' in unc:
                        u = dec(unc)
                        fl.append('unc_as_printed')
                    else:
                        u = lastdigit(val, unc)
                if note:
                    fl.append('bracket=' + note.strip('[]').replace(';', ','))
                R.add(c, f'branch[{mode}]', dec(val), u, '%', src=S, note='decay-modes', flags=fl, raw=part)
            R.add(c, 'decay_modes', brraw, src=S, note='decay-modes', raw=brraw)
            W['decay_modes_raw'] = brraw
            W['decay_modes'] = ' '.join(modes)
        wide[c] = W
    return n_rows


# ---------------------------------------------------------------- AME
def ame(src, R, wide):
    S = 'ame2020-mass'
    qbm = {}
    replaced = set()
    first_ame = len(R.rows)
    for l in lines(src, 'mass_1.mas20.txt', PINS['mass_1.mas20.txt'])[36:]:
        N, Z, A = int(l[4:9]), int(l[9:14]), int(l[14:19])
        assert N + Z == A
        c = cid(Z, N)
        assert c in wide, c
        W = wide[c]
        me = ame_num(l[28:42]); dme = ame_num(l[42:54])
        if me:
            # replaces the NUBASE copy: AME prints more digits for the same evaluation
            replaced.add(c)
            R.add(c, 'mass_excess', me[0], dme[0] if dme else '', 'keV', src=S, note='ame-mass-evaluation',
                  flags=['estimated' if me[1] else ''] + ORDER_FLAGS.get(c, []), raw=l[28:54].strip())
            W['mass_excess_keV'], W['mass_excess_unc_keV'] = me[0], dme[0] if dme else ''
            W['mass_excess_label'] = 'conventional' if me[1] else 'measured'
        ba = ame_num(l[54:67]); dba = ame_num(l[68:78])
        if ba and A >= 2:
            R.add(c, 'binding_energy_per_nucleon', ba[0], dba[0] if dba else '', 'keV', src=S,
                  note='binding-energy', flags=['estimated' if ba[1] else ''], raw=l[54:78].strip())
            W['binding_energy_per_nucleon_keV'], W['binding_energy_per_nucleon_unc_keV'] = ba[0], dba[0] if dba else ''
            W['binding_energy_per_nucleon_label'] = 'conventional' if ba[1] else 'measured'
        qb = ame_num(l[81:94]); dqb = ame_num(l[94:105])
        if qb:
            R.add(c, 'q_beta_minus', qb[0], dqb[0] if dqb else '', 'keV', src=S, note='q-values',
                  flags=['estimated' if qb[1] else ''], raw=l[81:105].strip())
            W['q_beta_minus_keV'], W['q_beta_minus_unc_keV'] = qb[0], dqb[0] if dqb else ''
            qbm[(Z, A)] = (qb, dqb, l[81:105].strip())
        am = l[106:123].replace(' ', ''); dam = l[123:135].strip()
        x = ame_num(am); dx = ame_num(dam)
        if x:
            R.add(c, 'atomic_mass', x[0], dx[0] if dx else '', 'micro-u', src=S, note='ame-mass-evaluation',
                  flags=['estimated' if x[1] else ''], raw=f'{l[106:123].strip()} {dam}')
            W['atomic_mass_micro_u'], W['atomic_mass_unc_micro_u'] = x[0], dx[0] if dx else ''
    R.rows[:first_ame] = [r for r in R.rows[:first_ame]
                          if not (r['property'] == 'mass_excess' and r['card_id'] in replaced)]
    # Q_EC(Z,A) = M(Z,A) - M(Z-1,A) = -Q_beta-(Z-1,A); same AME uncertainty
    for (z, a), (qb, dqb, raw) in qbm.items():
        c = cid(z + 1, a - z - 1)
        if c in wide:
            v = qb[0][1:] if qb[0].startswith('-') else ('-' + qb[0] if qb[0] != '0' else '0')
            R.add(c, 'q_ec', v, dqb[0] if dqb else '', 'keV', src=S, note='q-values',
                  flags=['estimated' if qb[1] else '', f'sign_flipped=q_beta_minus:{cid(z, a - z)}'], raw=raw)
            wide[c]['q_ec_keV'], wide[c]['q_ec_unc_keV'] = v, dqb[0] if dqb else ''

    def rct(name, src_id, props):
        for l in lines(src, name, PINS[name]):
            if len(l) < 12:
                continue
            try:
                A, Z = int(l[1:4]), int(l[8:11])
            except ValueError:
                continue
            c = cid(Z, A - Z)
            if c not in wide:
                continue
            for k, p in enumerate(props):
                if not p:
                    continue
                s = 12 + 22 * k
                v = ame_num(l[s:s + 12]); u = ame_num(l[s + 12:s + 22])
                if v:
                    R.add(c, p, v[0], u[0] if u else '', 'keV', src=src_id, note='separation-energies' if p.startswith('s_') else 'q-values',
                          flags=['estimated' if v[1] else ''], raw=l[s:s + 22].strip())
                    wide[c][p + '_keV'], wide[c][p + '_unc_keV'] = v[0], u[0] if u else ''
    rct('rct1.mas20.txt', 'ame2020-rct1', ['s_2n', 's_2p', 'q_alpha', 'q_2beta_minus', 'q_ec_p', 'q_beta_minus_n'])
    rct('rct2_1.mas20.txt', 'ame2020-rct2', ['s_n', 's_p', 'q_4beta_minus', 'q_d_alpha', 'q_p_alpha', 'q_n_alpha'])


def radii(R, wide):
    raw = RADII.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == RADII_PIN, RADII
    S = 'radii-angeli-marinova-2013'
    for row in csv.DictReader(raw.decode().splitlines()):
        z, n = int(row['z']), int(row['n'])
        c = cid(z, n)
        if c not in wide:
            print('radius for card not in NUBASE:', c)
        line = ','.join(row.values())
        if z == 0:
            R.add(c, 'charge_ms_radius', row['radius_val'], row['radius_unc'], 'fm2', src=S, note='charge-radius', raw=line)
            continue
        if row['radius_val']:
            R.add(c, 'charge_radius', row['radius_val'], row['radius_unc'], 'fm', src=S, note='charge-radius', raw=line)
            wide[c]['charge_radius_fm'], wide[c]['charge_radius_unc_fm'] = row['radius_val'], row['radius_unc']
        if row['radius_preliminary_val']:
            R.add(c, 'charge_radius_preliminary', row['radius_preliminary_val'], row['radius_preliminary_unc'], 'fm',
                  src=S, note='charge-radius', flags=['preliminary'], raw=line)


WIDE = ('card_id Z N A nuclide element kind nubase_state nubase_letter existence discovery_year '
        'mass_excess_keV mass_excess_unc_keV mass_excess_label atomic_mass_micro_u atomic_mass_unc_micro_u '
        'binding_energy_per_nucleon_keV binding_energy_per_nucleon_unc_keV binding_energy_per_nucleon_label '
        'excitation_energy_keV excitation_energy_unc_keV excitation_energy_label '
        's_n_keV s_n_unc_keV s_p_keV s_p_unc_keV s_2n_keV s_2n_unc_keV s_2p_keV s_2p_unc_keV '
        'q_alpha_keV q_alpha_unc_keV q_beta_minus_keV q_beta_minus_unc_keV q_ec_keV q_ec_unc_keV '
        'q_2beta_minus_keV q_2beta_minus_unc_keV q_ec_p_keV q_ec_p_unc_keV q_beta_minus_n_keV q_beta_minus_n_unc_keV '
        'q_4beta_minus_keV q_4beta_minus_unc_keV q_d_alpha_keV q_d_alpha_unc_keV q_p_alpha_keV q_p_alpha_unc_keV '
        'q_n_alpha_keV q_n_alpha_unc_keV '
        'half_life_s half_life_unc_s half_life_op half_life_label half_life_limit half_life_raw stability_class '
        'spin_parity spin_parity_flags isospin decay_modes decay_modes_raw natural_abundance_pct natural_abundance_unc_pct '
        'charge_radius_fm charge_radius_unc_fm').split()


def main(src):
    R, wide = Rows(), {}
    n = nubase(src, R, wide)
    ame(src, R, wide)
    radii(R, wide)
    OUT.mkdir(parents=True, exist_ok=True)

    def key(r):
        p = r['card_id'].split('-')
        return (int(p[1]), int(p[2]), r['card_id'], r['property'])
    R.rows.sort(key=key)
    with (OUT / 'ame-nubase-radii.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, COLS, lineterminator='\n'); w.writeheader(); w.writerows(R.rows)
    with (OUT / 'sources.csv').open('w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow('source_id citation url edition retrieved sha256 notes'.split()); w.writerows(SOURCES)
    with (OUT / 'nuclides.csv').open('w', newline='') as f:
        w = csv.DictWriter(f, WIDE, lineterminator='\n', extrasaction='raise'); w.writeheader()
        for c in sorted(wide, key=lambda c: (wide[c]['Z'], wide[c]['N'], wide[c]['nubase_state'])):
            w.writerow(wide[c])
    gs = sum(1 for W in wide.values() if W['kind'] == 'ground')
    print(f'NUBASE rows {n}: ground {gs}, non-ground {n - gs}; long rows {len(R.rows)}')


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'raw')
