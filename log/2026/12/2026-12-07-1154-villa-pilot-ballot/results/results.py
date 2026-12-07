"""Validate the pilot result logs and print per-pilot rates at matched ages.

    python3 results.py            # uses snapshots.tsv and comments.tsv next to this file
    python3 results.py --dir DIR  # uses DIR/snapshots.tsv and DIR/comments.tsv

Blank cells mean "unavailable", never zero. A rate only uses posts that report
both its numerator and its denominator, and is printed with them.
"""

import argparse
import csv
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path

SNAPSHOT_COLUMNS = [
    "pilot", "version", "platform", "account", "url", "posted_at", "age",
    "reach", "starts", "completions", "avg_watch_s", "shares", "saves",
    "follows", "comments",
]
COUNTS = ["reach", "starts", "completions", "shares", "saves", "follows", "comments"]
AGES = ["24h", "7d"]

COMMENT_COLUMNS = ["pilot", "version", "url", "timecode", "type", "thread", "observation", "verdict", "evidence_action"]
TYPES = ["basic-question", "character-opinion", "factual-challenge", "quote-reuse", "confusion"]
VERDICTS = ["supported", "mistaken", "ambiguous", "unresolved"]

# (label, numerator, denominator, scale)
RATES = [
    ("completion", "completions", "starts", 100),
    ("shares/1k", "shares", "reach", 1000),
    ("saves/1k", "saves", "reach", 1000),
    ("follows/1k", "follows", "reach", 1000),
    ("comments/1k", "comments", "reach", 1000),
]


def read(path, columns, errors):
    if not path.exists():
        errors.append(f"{path.name}: missing")
        return []
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.reader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))
    if not rows or rows[0] != columns:
        errors.append(f"{path.name}:1: header must be: {' '.join(columns)}")
        return []
    out = []
    for number, fields in enumerate(rows[1:], start=2):
        if not any(field.strip() for field in fields):
            continue
        if len(fields) != len(columns):
            errors.append(f"{path.name}:{number}: {len(fields)} fields, expected {len(columns)}")
            continue
        out.append((number, dict(zip(columns, (field.strip() for field in fields)))))
    return out


def check_snapshots(rows, errors):
    seen, posts = set(), {}
    for number, row in rows:
        where = f"snapshots.tsv:{number}"
        for key in ("pilot", "version", "platform", "account", "url", "posted_at", "age"):
            if not row[key]:
                errors.append(f"{where}: {key} is required")
        if row["url"] and not row["url"].startswith(("https://", "http://")):
            errors.append(f"{where}: url must be the actual post URL")
        if row["posted_at"]:
            try:
                if datetime.fromisoformat(row["posted_at"]).tzinfo is None:
                    errors.append(f"{where}: posted_at needs a UTC offset, e.g. 2026-12-08T18:00-08:00")
            except ValueError:
                errors.append(f"{where}: posted_at is not ISO 8601")
        if row["age"] and row["age"] not in AGES:
            errors.append(f"{where}: age must be one of {', '.join(AGES)}")
        for key in COUNTS:
            if row[key] and not (row[key].isdigit()):
                errors.append(f"{where}: {key} must be a whole number or blank")
        if row["avg_watch_s"]:
            try:
                if float(row["avg_watch_s"]) < 0:
                    raise ValueError
            except ValueError:
                errors.append(f"{where}: avg_watch_s must be seconds >= 0 or blank")
        if row["starts"].isdigit() and row["completions"].isdigit() and int(row["completions"]) > int(row["starts"]):
            errors.append(f"{where}: completions exceed starts")
        key = (row["url"], row["age"])
        if key in seen:
            errors.append(f"{where}: duplicate snapshot for {row['url']} at {row['age']}")
        seen.add(key)
        identity = (row["pilot"], row["version"], row["platform"], row["account"], row["posted_at"])
        if row["url"] in posts and posts[row["url"]] != identity:
            errors.append(f"{where}: {row['url']} disagrees with an earlier row about pilot/version/platform/account/posted_at")
        posts.setdefault(row["url"], identity)
    return posts


def check_comments(rows, posts, errors, warnings):
    for number, row in rows:
        where = f"comments.tsv:{number}"
        for key in ("pilot", "version", "url", "type", "observation"):
            if not row[key]:
                errors.append(f"{where}: {key} is required")
        if row["type"] and row["type"] not in TYPES:
            errors.append(f"{where}: type must be one of {', '.join(TYPES)}")
        if row["timecode"]:
            minutes, _, seconds = row["timecode"].partition(":")
            if not (minutes.isdigit() and len(seconds) == 2 and seconds.isdigit() and int(seconds) < 60):
                errors.append(f"{where}: timecode must be M:SS or blank")
        if row["type"] == "factual-challenge":
            if row["verdict"] not in VERDICTS:
                errors.append(f"{where}: factual challenge needs verdict {'/'.join(VERDICTS)} (unresolved until checked)")
        elif row["verdict"]:
            errors.append(f"{where}: verdict only applies to factual-challenge")
        if "@" in row["observation"]:
            warnings.append(f"{where}: observation contains '@'; paraphrase without handles")
        if row["url"] and posts and row["url"] not in posts:
            warnings.append(f"{where}: url has no snapshot row")
        elif row["url"] in posts and posts[row["url"]][:2] != (row["pilot"], row["version"]):
            errors.append(f"{where}: pilot/version disagree with snapshots.tsv for this url")


def fmt_rate(num, den, scale):
    if den == 0:
        return "n/a"
    digits = 1 if scale == 100 else 2
    suffix = "%" if scale == 100 else ""
    return f"{num * scale / den:.{digits}f}{suffix} ({num}/{den})"


def report(rows):
    groups = defaultdict(list)
    for _, row in rows:
        groups[(row["age"], row["platform"], row["account"])].append(row)
    if not groups:
        print("No snapshots yet.")
        return
    for age, platform, account in sorted(groups, key=lambda k: (AGES.index(k[0]), k[1], k[2])):
        print(f"\n== age {age} · feed {platform}/{account} ==")
        by_pilot = defaultdict(list)
        for row in groups[(age, platform, account)]:
            by_pilot[(row["pilot"], row["version"])].append(row)
        for (pilot, version), posts in sorted(by_pilot.items()):
            parts = [f"posts={len(posts)}"]
            reach = [int(r["reach"]) for r in posts if r["reach"]]
            parts.append(f"reach={sum(reach)}" + ("" if len(reach) == len(posts) else f" ({len(posts) - len(reach)} unavailable)"))
            for label, num_key, den_key, scale in RATES:
                both = [r for r in posts if r[num_key] and r[den_key]]
                if not both:
                    parts.append(f"{label}=unavailable")
                    continue
                num = sum(int(r[num_key]) for r in both)
                den = sum(int(r[den_key]) for r in both)
                note = "" if len(both) == len(posts) else f"[{len(both)}/{len(posts)} posts]"
                parts.append(f"{label}={fmt_rate(num, den, scale)}{note}")
            watch = [(float(r["avg_watch_s"]), int(r["starts"])) for r in posts if r["avg_watch_s"] and r["starts"]]
            if watch and sum(s for _, s in watch):
                total = sum(s for _, s in watch)
                parts.append(f"avg_watch={sum(w * s for w, s in watch) / total:.1f}s (start-weighted, {total} starts)")
            else:
                parts.append("avg_watch=unavailable")
            print(f"  {pilot} v{version}: " + "  ".join(parts))
        print("  Small denominators: report counts, rerun before crowning a winner.")
    present = defaultdict(set)
    for _, row in rows:
        present[row["pilot"]].add(row["age"])
    unmatched = sorted(p for p, ages in present.items() if ages != set(AGES))
    if unmatched:
        print(f"\nMissing an age snapshot (compare only matched ages): {', '.join(unmatched)}")


def comment_summary(rows):
    if not rows:
        print("\nNo comment observations yet.")
        return
    print("\n== comment observations (count; independent threads) ==")
    tally = defaultdict(lambda: defaultdict(list))
    for number, row in rows:
        tally[(row["pilot"], row["version"])][row["type"]].append(row["thread"] or f"row{number}")
    for (pilot, version), types in sorted(tally.items()):
        parts = [f"{t}={len(types[t])}/{len(set(types[t]))}" for t in TYPES if types[t]]
        print(f"  {pilot} v{version}: " + "  ".join(parts))
    open_checks = [row for _, row in rows if row["type"] == "factual-challenge" and row["verdict"] == "unresolved"]
    if open_checks:
        print(f"  Unresolved factual challenges: {len(open_checks)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dir", type=Path, default=Path(__file__).parent)
    args = parser.parse_args()
    errors, warnings = [], []
    snapshots = read(args.dir / "snapshots.tsv", SNAPSHOT_COLUMNS, errors)
    comments = read(args.dir / "comments.tsv", COMMENT_COLUMNS, errors)
    posts = check_snapshots(snapshots, errors)
    check_comments(comments, posts, errors, warnings)
    for message in warnings:
        print(f"warning: {message}", file=sys.stderr)
    if errors:
        for message in errors:
            print(f"error: {message}", file=sys.stderr)
        sys.exit(1)
    print(f"ok: {len(snapshots)} snapshot rows, {len(comments)} comment rows")
    report(snapshots)
    comment_summary(comments)


if __name__ == "__main__":
    main()
