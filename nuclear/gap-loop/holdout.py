"""Frozen development/holdout split for the gap loop. Do not change RULE after commit.

    python3 nuclear/gap-loop/holdout.py CARD_ID ...    prints "dev" or "holdout" per card
    python3 nuclear/gap-loop/holdout.py --filter FILE   reads CSV with card_id, writes dev rows only

A card is holdout when int(sha256(RULE + card_id)[:8], 16) % 5 == 0 (about 20%). Keying on
card_id keeps every property of a nucleus, atom or ion on the same side.
"""
import csv
import hashlib
import sys

RULE = "gap-loop-holdout-v1:"


def side(card_id):
    h = hashlib.sha256((RULE + card_id).encode()).hexdigest()
    return "holdout" if int(h[:8], 16) % 5 == 0 else "dev"


def main(argv):
    if argv[:1] == ["--filter"]:
        with open(argv[1], newline="") as f:
            rows = csv.DictReader(f)
            out = csv.DictWriter(sys.stdout, fieldnames=rows.fieldnames)
            out.writeheader()
            for r in rows:
                if side(r["card_id"]) == "dev":
                    out.writerow(r)
        return
    for c in argv:
        print(c, side(c))


if __name__ == "__main__":
    main(sys.argv[1:])
