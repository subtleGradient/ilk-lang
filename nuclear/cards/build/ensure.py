"""Regenerate the git-ignored generated files on demand. Stdlib only, offline.

A consumer calls ensure.tables() before it reads a build.py output. A file is rebuilt when it is missing or
older than one of its inputs, so a fresh clone and a tools/ilk-remote lane (which keeps ignored files between
runs) both work. The list of ignored files is in nuclear/decision-records/regenerable-files-2026-12-08.md.

    python3 -B nuclear/cards/build/ensure.py      # make sure they all exist and are current
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE.parent
DATA = CARDS / 'data'
MEAS = DATA / 'measured'
ATOMIC = DATA / 'atomic'
GEOMETRY = DATA / 'derived' / 'block-bond-geometry.json'
BLOCK_BOND = CARDS.parent / 'theory' / 'machines' / 'block_bond.py'

ATOMIC_OUT = [ATOMIC / f'{n}.csv' for n in ('properties_long', 'atomic_weights', 'ionization_energies',
                                            'isotopic_compositions', 'neutral_atom_levels', 'parse_errors')]
TABLES = [MEAS / n for n in ('properties.csv', 'properties-models.csv.gz', 'coverage.csv', 'coverage-summary.csv',
                             'comparison.csv', 'comparison-models.csv.gz', 'comparison-blind.csv',
                             'apples-summary.csv', 'aliases.csv', 'all-sources.csv')]


def stale(outputs, inputs):
    if not all(p.exists() for p in outputs):
        return True
    return max((p.stat().st_mtime for p in inputs if p.exists()), default=0) > min(p.stat().st_mtime for p in outputs)


def run(*args, **kw):
    # the generator's chatter goes to stderr: a consumer's stdout may be its result
    subprocess.run([sys.executable, '-B', *map(str, args)], check=True, stdout=sys.stderr, **kw)


def models():
    """data/models CSVs, from their sha256-checked raw/."""
    d = DATA / 'models'
    if not [p for p in d.glob('*.csv') if p.name not in ('sources.csv', 'rms.csv')]:
        run(d / 'scripts' / 'build.py', cwd=d)


def atomic():
    script = ATOMIC / 'scripts' / 'parse.py'
    if stale(ATOMIC_OUT, [script, ATOMIC / 'raw' / 'manifest.csv']):
        run(script)


def geometry():
    """block_bond.py writes all its outputs at once; keep only the untracked geometry file."""
    if not stale([GEOMETRY], [BLOCK_BOND]):
        return
    models()
    with tempfile.TemporaryDirectory() as tmp:
        run(BLOCK_BOND, '--outdir', tmp, '--resdir', tmp)
        shutil.copyfile(Path(tmp) / GEOMETRY.name, GEOMETRY)


def tables():
    """The build.py outputs in data/measured/. Leaves every tracked file alone (--on-demand)."""
    atomic()
    geometry()
    inputs = [HERE / 'build.py', MEAS / 'ame-nubase-radii.csv', CARDS / 'dossiers',
              DATA / 'models' / 'scripts' / 'build.py', *(DATA / 'models' / 'raw').glob('*'),
              *(DATA / 'derived').glob('*.json')]
    for d in ('ensdf', 'atomic', 'post2020'):
        inputs += (DATA / d).glob('*.csv')
    # ensdf/levels.csv and gammas.csv are not long format: build.py ignores them
    inputs = [p for p in inputs if p.name not in ('levels.csv', 'gammas.csv')]
    if stale(TABLES, inputs):
        run(HERE / 'build.py', '--on-demand')


if __name__ == '__main__':
    tables()
