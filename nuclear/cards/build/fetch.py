"""Download the pinned AME2020/NUBASE2020 files into build/raw/ and check their SHA-256.

    python3 -B nuclear/cards/build/fetch.py [RAW_DIR]

Files already present with the right hash are not downloaded again. A hash mismatch is
fatal: the edition changed or the download is corrupt. URLs: IAEA AMDC mirror,
https://www-nds.iaea.org/amdc/ame2020/ (retrieved 2026-12-06; rct1.mas20.txt fetched by
this worker that day, the other three were byte-identical to copies fetched earlier the
same day by the atlas worker).
"""
import hashlib, sys, urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from measured import PINS, URL  # noqa: E402


def main(raw):
    raw.mkdir(parents=True, exist_ok=True)
    for name, pin in PINS.items():
        p = raw / name
        if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest() == pin:
            print('ok  ', name); continue
        req = urllib.request.Request(URL + name, headers={'User-Agent': 'cards-build/1'})
        data = urllib.request.urlopen(req, timeout=120).read()
        got = hashlib.sha256(data).hexdigest()
        if got != pin:
            sys.exit(f'{name}: downloaded sha256 {got} != pinned {pin}')
        p.write_bytes(data); print('got ', name)


if __name__ == '__main__':
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / 'raw')
