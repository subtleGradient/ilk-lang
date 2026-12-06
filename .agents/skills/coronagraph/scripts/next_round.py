#!/usr/bin/env python3
"""Build the next round's sky: everything seen so far becomes a star.

Python 3.11+ standard library only.

Usage:
    python3 next_round.py IN_SKY OUT_SKY --prefix r1 [--decay 06-decay-r1.md --list 02b-round1-glimpses.md]

- Every glimpse in IN_SKY (decayed AND candidates) moves into OUT_SKY's stars
  as "<prefix> <glimpse name>", and OUT_SKY's glimpses are left empty. Later
  rounds should not spend their quota re-finding what earlier rounds saw.
  Candidates keep their darkness from the round they were measured in.
- --decay/--list: copy the Glimpse, Class, and Reason columns of the decay
  log's "Classification table" into a mask file observers can read. Residues
  are withheld, because they go to one lane as embers.
- IN_SKY and OUT_SKY may be .toml or .json. The output format follows OUT_SKY's
  extension.
"""
import json
import pathlib
import sys
import tomllib


def fail(msg):
    raise SystemExit(f"next_round.py: {msg}")


def load(path):
    with open(path, "rb") as f:
        return json.load(f) if str(path).endswith(".json") else tomllib.load(f)


def q(s):
    return json.dumps(str(s), ensure_ascii=False)  # a JSON string is a valid TOML basic string


def dump_toml(sky):
    out = [f"category = {q(sky.get('category', ''))}", ""]
    for s in sky["slices"]:
        out.append("[[slices]]")
        out += [f"{k} = {q(v)}" for k, v in s.items()]
        out.append("")
    for group in ("stars", "glimpses"):
        out.append(f"[{group}]")
        for name, place in (sky.get(group) or {}).items():
            inner = ", ".join(f"{k} = {q(v)}" for k, v in place.items())
            out.append(f"{q(name)} = {{ {inner} }}")
        out.append("")
    return "\n".join(out)


def decay_rows(path):
    text = pathlib.Path(path).read_text(encoding="utf-8")
    if "## Classification table" not in text:
        fail(f"{path}: no '## Classification table' section")
    section = text.split("## Classification table", 1)[1].split("\n## ", 1)[0]
    rows, header = [], None
    for line in section.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = [c.lower() for c in cells]
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        row = dict(zip(header, cells))
        rows.append((row.get("glimpse", ""), row.get("class", ""), row.get("reason", "")))
    return rows


def main(argv):
    args = argv[1:]
    opts = {}
    for flag in ("--prefix", "--decay", "--list"):
        if flag in args:
            i = args.index(flag)
            if i + 1 >= len(args):
                fail(f"{flag} needs a value")
            opts[flag] = args[i + 1]
            del args[i:i + 2]
    if len(args) != 2 or "--prefix" not in opts or ("--decay" in opts) != ("--list" in opts):
        fail("usage: next_round.py IN_SKY OUT_SKY --prefix rN [--decay DECAY.md --list LIST.md]")
    src, dst = args
    sky = load(src)
    out = {"category": sky.get("category", ""), "slices": sky["slices"],
           "stars": dict(sky.get("stars") or {}), "glimpses": {}}
    for name, place in (sky.get("glimpses") or {}).items():
        key = f"{opts['--prefix']} {name}"
        if key in out["stars"]:
            fail(f"duplicate star name {key!r}")
        out["stars"][key] = place
    text = json.dumps(out, indent=1, ensure_ascii=False) + "\n" if dst.endswith(".json") else dump_toml(out)
    pathlib.Path(dst).write_text(text, encoding="utf-8")
    print(f"{dst}: {len(out['stars'])} stars ({len(sky.get('glimpses') or {})} moved in), {len(out['slices'])} slices")
    if "--decay" in opts:
        rows = decay_rows(opts["--decay"])
        body = "\n".join(f"| {g} | {c} | {r} |" for g, c, r in rows)
        pathlib.Path(opts["--list"]).write_text(
            f"# Glimpses already seen ({opts['--prefix']}), now part of the mask\n\n"
            "Everything earlier rounds saw is bright now, candidates included. Don't rediscover these.\n\n"
            f"| Glimpse | Class | Reason |\n|---|---|---|\n{body}\n", encoding="utf-8")
        print(f"{opts['--list']}: {len(rows)} rows")


if __name__ == "__main__":
    main(sys.argv)
