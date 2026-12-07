"""Show the next pair, or record Tom's funding vote: ballot.py vote Q1 B."""

import argparse
import fcntl
from pathlib import Path


VOTES = Path(__file__).with_name("votes.tsv")
BRACKET = [
    ("Q1", "A", "B"), ("Q2", "C", "D"), ("Q3", "E", "F"), ("Q4", "G", "H"),
    ("S1", "+Q1", "+Q2"), ("S2", "+Q3", "+Q4"),
    ("FINAL", "+S1", "+S2"), ("THIRD", "-S1", "-S2"),
]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action")
    vote = sub.add_parser("vote")
    vote.add_argument("match", choices=[match for match, _, _ in BRACKET])
    vote.add_argument("pick", choices=list("ABCDEFGH"))
    args = parser.parse_args()
    with VOTES.open("a+", encoding="utf-8") as votes:
        fcntl.flock(votes, fcntl.LOCK_EX)
        votes.seek(0)
        lines = votes.read().splitlines()
        results = {}
        for index, (match, a, b) in enumerate(BRACKET):
            a, b = results.get(a, a), results.get(b, b)
            if index < len(lines):
                fields = lines[index].split("\t")
                if len(fields) != 2 or fields[0] != match or fields[1] not in (a, b):
                    parser.error(f"invalid recorded vote at line {index + 1}")
                pick = fields[1]
                if args.action == "vote" and args.match == match and args.pick != pick:
                    parser.error(f"{match} already recorded as {pick}")
            elif args.action == "vote" and args.match == match:
                if args.pick not in (a, b):
                    parser.error(f"{match} is {a} vs {b}")
                pick = args.pick
                votes.write(f"{match}\t{pick}\n")
            else:
                if args.action == "vote" and args.match not in [m for m, _, _ in BRACKET[:index]]:
                    parser.error(f"vote on {match} first")
                print(f"{match}: {a} vs {b}")
                return
            results["+" + match] = pick
            results["-" + match] = b if pick == a else a
        print("Funding order:", results["+FINAL"], results["-FINAL"], results["+THIRD"])


if __name__ == "__main__":
    main()
