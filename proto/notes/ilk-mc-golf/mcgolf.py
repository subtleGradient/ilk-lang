"""mcgolf: variants x tasks x trials -> packets -> scores -> a table. Run it through the `mcgolf` shell wrapper.

  mcgolf setup                                   once per host: the venv (unicorn, tiktoken, tokenizers)
  mcgolf list                                    variants and tasks
  mcgolf selftest [--packets]                    every variant round-trips the corpus and fuzz words; every task's
                                                 reference passes and its untouched start fails, in every variant
                                                 (--packets: also through real packets' ./check, about 30 s)
  mcgolf tok                                     tokens per concept on the corpus, by tokenizer
  mcgolf pack VARIANT TASK TRIAL DIR [--model M] one packet
  mcgolf wave ROOT [--variants a,b] [--tasks a,b] [--trials K] [--models m1,m2] [--prompt]
                                                 all packets under ROOT/<model>/; prints one line per packet
  mcgolf usage PACKET TOKENS [SECONDS]           optional: the agent's own total token use, from its harness
  mcgolf score ROOT...                           regrade every packet with the lab's code; writes ROOT/results.jsonl
  mcgolf table ROOT_OR_RESULTS.jsonl... [--by-task]
"""
import argparse, difflib, hashlib, importlib.util, io, json, os, random, re, sys, tempfile, time, tomllib, zipfile, zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import checker  # noqa: E402
import engine as E  # noqa: E402
import graders as G  # noqa: E402
import real  # noqa: E402
import table as T  # noqa: E402

VENV = Path(sys.prefix)
GENERATED = ("greet", "exitcode", "retval", "twowrites")      # tasks about generator blocks, which `ilk fmt` does not run: not for `arm`
TASKS = sorted(p.stem for p in (HERE / "tasks").glob("*.toml"))
PROMPT = "Work only in the directory {0} and read nothing outside it. Read TASK.md there and do what it says: edit the listing, run ./check, repeat until it says ALL TESTS PASSED (give up after 15 runs). Reply with one line: the last line ./check printed."


# ------------------------------------------------------------------------------------------------- corpus, tasks

def cells():
    d = json.loads((HERE.parent / "ilk-mc-listing" / "cells.json").read_text())["cells"]
    return {n: dict(cell=n, words=c["words"], kinds="".join(c["kinds"]), notes={}, gens=[]) for n, c in d.items()}


def corpus():
    """The eight non-AMX aarch64 cells plus the two hello.ilk listings (with their notes and generators)."""
    out = cells()
    for n, p in (("hello_cell", "impl/aarch64/hello.ilk.a64.htm"), ("hello_prog", "demo/hello.linux.ilk.a64.htm")):
        l = T.mc.read_file(HERE.parents[1] / "hello.ilk" / p)
        out[n] = dict(cell=l.cell, words=l.words, kinds="".join(l.kinds), notes={i: [t for tag, _, t in its if tag == "ilk-note"] for i, its in l.items.items()},
                      gens=[dict(start=a, end=b, use=(at := re.findall(r' ([a-z]+)="([^"]*)"', g))[0][1], attrs=at[1:]) for a, b, g in l.gens])
    return out


def task(name):
    t = tomllib.loads((HERE / "tasks" / f"{name}.toml").read_text())
    for k in ("start", "ref"):
        s = t[k].strip("\n")
        if s.startswith("@bias"):
            d = cells()["bias"]
            if s != "@bias":                    # the window: movi v30.4s, #64 -> #N
                old, ctx = "movi v30.4s, #64", {"i": 0, "labels": {}, "labaddr": {}}
                w = E.variant("h2").parse_insn(old, ctx)
                new = E.variant("h2").parse_insn(old.replace("64", s.split("=")[1]), ctx)
                assert d["words"].count(w) == 1
                d["words"] = [new if x == w else x for x in d["words"]]
        else:
            _, d, errs, _ = E.regen(E.variant("h2"), s + "\n")
            assert not errs, (name, k, [(e.line, e.msg) for e in errs])
        d["cell"] = t["cell"]
        t[k] = d
    return t


# ------------------------------------------------------------------------------------------------------ packets

def pyz(_cache=[]):
    """The checker as one opaque file, so that a packet holds no readable repository context."""
    if _cache:
        return _cache[0]
    buf = io.BytesIO()
    files = {p.name: p for p in (HERE / n for n in ("engine.py", "table.py", "graders.py", "checker.py", "real.py"))}
    files["mclist.py"] = HERE.parents[2] / "ilk/mc/mclist.py"
    files |= {f"variants/{p.name}": p for p in (HERE / "variants").glob("*.py")}
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        def put(name, data):
            z.writestr(zipfile.ZipInfo(name, (2026, 1, 1, 0, 0, 0)), data, zipfile.ZIP_DEFLATED)
        for name, p in files.items():
            src = p.read_text()
            if name == "mclist.py":         # its docstrings and the viewer's address name the repository
                src = src.replace("subtleGradient/ilk-lang", "example/example")
            code = compile(src, name, "exec", dont_inherit=True, optimize=2 if name == "mclist.py" else 0)
            put(name + "c", importlib._bootstrap_external._code_to_hash_pyc(code, b"\0" * 8, False))
        put("__main__.pyc", importlib._bootstrap_external._code_to_hash_pyc(
            compile("import sys, checker; sys.exit(checker.main(*sys.argv[1:]))", "main", "exec"), b"\0" * 8, False))
        put("a64.toml", (HERE.parents[2] / "ilk/mc/a64.toml").read_bytes())          # the real tool's table, for `arm`
        put("table-2026-12-11.toml", (HERE / "table-2026-12-11.toml").read_bytes())
        put("gen.js", (HERE.parent / "ilk-mc-listing/gen.js").read_bytes())
    _cache.append(buf.getvalue())
    return _cache[0]


def extra_card(V, t):
    """The task's own card lines, rendered into the variant's spelling (and beside Arm for the hybrid)."""
    if not t.get("extra"):
        return ""
    ctx, out = {"i": 0, "labels": {}, "labaddr": {}}, []
    for arm, meaning in t["extra"]:
        s = V.render_word(E.variant("h2").parse_insn(arm, ctx), "x", ctx)
        out.append(f"    {f'{arm:26} {s:15}' if V.rewrite else f'{s:26}'} {meaning}")
    return "\nAlso useful for this task:\n\n" + "\n".join(out) + "\n"


RUN = """#!/bin/sh
# ./check in a packet calls this: run ID, from the packet's directory.
S="$(cd "$(dirname "$0")" && pwd)"
exec "${{GOLF_PYTHON:-{python}}}" "$S/check.pyz" . "$S/$1"
"""


def state_home(wave):
    """WAVE/.state: the checker (one opaque file), its launcher and one directory per packet. Packets only hold an ID."""
    h = wave / ".state"
    if not (h / "run").exists():
        h.mkdir(parents=True, exist_ok=True)
        (h / "check.pyz").write_bytes(pyz())
        (h / "run").write_text(RUN.format(python=VENV / "bin/python"))
        (h / "run").chmod(0o755)
    return h


def pack(vn, tn, trial, d, model="", wave=None):
    """One packet at d. wave: the directory that gets .state (default: d's parent)."""
    arm = vn == real.NAME
    V, t, d = None if arm else E.variant(vn), task(tn), Path(d).resolve()
    wave = Path(wave).resolve() if wave else d.parent
    if d.exists():
        sys.exit(f"{d} exists already; packets are never overwritten")
    d.mkdir(parents=True)
    f = real.FILE if arm else "listing" + V.ext
    start = real.start(t["start"]) if arm else E.render(V, t["start"])
    card = (HERE.parents[2] / "ilk/mc/AUTHORING.md" if arm else HERE / "cards" / f"{vn}.md").read_text().strip()
    extra = "".join(f"    {a:27} {b}\n" for a, b in t.get("extra", ())) if arm else extra_card(V, t)
    if arm and extra:
        extra = "\nAlso useful for this task:\n\n" + extra
    (d / f).write_text(start)
    (d / "TASK.md").write_text(
        f"# Task\n\n{t['text'].strip()}\n\n# What to do\n\n1. Edit `{f}` in this directory. Nothing else needs to change.\n"
        f"2. Run `./check` here. It points at the first mistakes, then runs tests.\n"
        f"3. Repeat until it prints `ALL ... TESTS PASSED`. Then stop.\n\n"
        f"# The language of `{f}`\n\n{card}\n{extra}")
    home, key = state_home(wave), os.urandom(5).hex()
    st = home / key
    st.mkdir()
    (st / "start").write_text(start)
    (st / "meta").write_bytes(zlib.compress(json.dumps(dict(
        variant=vn, task=tn, trial=trial, model=model, file=f, grade=t["grade"], made=round(time.time()))).encode()))
    up = os.path.relpath(home, d)
    (d / "check").write_text(f'#!/bin/sh\ncd "$(dirname "$0")" && exec {up}/run {key}\n')
    (d / "check").chmod(0o755)
    return d


def state_of(d):
    """A packet's (state directory, meta). Packets of waves 1 and 2 kept theirs inside, in .mc/."""
    if (d / ".mc/meta.json").exists():
        return d / ".mc", json.loads((d / ".mc/meta.json").read_text())
    run, key = (d / "check").read_text().split()[-2:]
    st = (d / run).resolve().parent / key
    return st, checker.read_meta(st)


# ------------------------------------------------------------------------------------------------------ scoring

def tokenizers(which=("o200k",)):
    import tiktoken
    out = {}
    for w in which:
        if w in ("o200k", "cl100k"):
            enc = tiktoken.get_encoding(w + "_base")
            out[w] = lambda s, enc=enc: len(enc.encode(s, disallowed_special=()))
        else:
            from tokenizers import Tokenizer
            tk = Tokenizer.from_pretrained({"qwen3": "Qwen/Qwen3-0.6B", "dsv3": "deepseek-ai/DeepSeek-V3"}[w])
            out[w] = lambda s, tk=tk: len(tk.encode(s, add_special_tokens=False).ids)
    return out


def score_packet(d, count):
    st, m = state_of(d)
    arm = m["variant"] == real.NAME
    V = None if arm else E.variant(m["variant"])
    start, p = (st / "start").read_text(), d / m["file"]
    text = p.read_text(errors="replace") if p.exists() else ""
    log = [json.loads(l) for l in (st / "log.jsonl").read_text().splitlines()] if (st / "log.jsonl").exists() else []
    r = dict(variant=m["variant"], task=m["task"], trial=m["trial"], model=m["model"], packet=d.name)
    if not log and text == start:
        return dict(r, status="untouched")
    base = hashlib.sha256(start.encode()).hexdigest()[:12]           # a look at the tests before editing is not a try
    tries = [l for l in log if l["sha"] != base]
    spec = tomllib.loads((HERE / "tasks" / f"{m['task']}.toml").read_text())["grade"]      # the lab's, not the packet's
    if arm:                                   # on a copy: `ilk fmt` rewrites the file
        with tempfile.TemporaryDirectory() as td:
            q = Path(td) / real.FILE
            q.write_text(text)
            e = real.evaluate(q, spec)
            text = q.read_text()
    else:
        e = checker.evaluate(V, text, spec)
    ok = e["stage"] == "pass"
    if ok and not arm:
        text = E.render(V, e["doc"])
    dl = [l for l in difflib.unified_diff(start.split("\n"), text.split("\n"), n=0, lineterm="")][2:]
    ch = [l for l in dl if l[:1] in "+-"]
    u = st / "usage.json"
    usage = json.loads(u.read_text()) if u.exists() else {}
    return dict(r, status="pass" if ok else "fail", stage=e["stage"], msg=e["msgs"][:1], checks=len(tries), looks=len(log) - len(tries),
                parse_errors=sum(l["stage"] == "parse" for l in log), first_try=bool(tries and tries[0]["stage"] == "pass"),
                tokens=count(text), concepts=E.concepts(e["doc"]) if e["stage"] != "parse" and not arm else None, words=len(e["words"]) if arm and e["words"] else None,
                diff_lines=len(ch), diff_tokens=count("\n".join(l[1:] for l in ch if l[0] == "+")),
                seconds=round(log[-1]["t"] - m["made"]) if log else None,
                agent_tokens=usage.get("tokens"), agent_seconds=usage.get("seconds"))


def load(paths):
    rows = []
    for p in map(Path, paths):
        p = p / "results.jsonl" if p.is_dir() else p
        rows += [json.loads(l) for l in p.read_text().splitlines()]
    return rows


def mean(xs, f="{:.1f}"):
    xs = [x for x in xs if x is not None]
    return f.format(sum(xs) / len(xs)) if xs else "-"


def wilson(k, n):
    """95% Wilson interval: small waves must not look more certain than they are."""
    z, p = 1.96, k / n
    c, h = p + z * z / (2 * n), z * ((p * (1 - p) + z * z / (4 * n)) / n) ** .5
    return f"{100 * max(0, c - h) / (1 + z * z / n):.0f}-{100 * min(1, (c + h) / (1 + z * z / n)):.0f}%"


def print_table(rows, by_task):
    left = sum(r["status"] == "untouched" for r in rows)
    rows = [r for r in rows if r["status"] != "untouched"]
    key = (lambda r: (r["model"], r["task"], r["variant"])) if by_task else (lambda r: (r["model"], r["variant"]))
    groups = {}
    for r in rows:
        groups.setdefault(key(r), []).append(r)
    print("| " + " | ".join((["model", "task", "variant"] if by_task else ["model", "variant"]) +
          ["solved", "95%", "first try", "checks", "parse errors", "tokens/concept", "diff lines", "diff tokens", "agent tokens",
           "solved per 1M agent tokens"]) + " |")
    print("|" + "---|" * (12 if by_task else 11))
    for k in sorted(groups):
        g = groups[k]
        s = [r for r in g if r["status"] == "pass"]
        at = [r["agent_tokens"] for r in g]
        per = f"{1e6 * len(s) / sum(at):.1f}" if at and None not in at and sum(at) else "-"
        tc = sum(r["tokens"] for r in s) / sum(r["concepts"] for r in s) if s and all(r["concepts"] for r in s) else None
        print("| " + " | ".join([*(x or "?" for x in k), f"{len(s)}/{len(g)}", wilson(len(s), len(g)),
              str(sum(r["first_try"] for r in g)), mean([r["checks"] for r in g]), mean([r["parse_errors"] for r in g]),
              mean([tc], "{:.2f}"), mean([r["diff_lines"] for r in s]), mean([r["diff_tokens"] for r in s]),
              mean(at, "{:.0f}"), per]) + " |")
    if left:
        print(f"\n{left} packet(s) untouched (no ./check run, listing unchanged): not counted.")


# ----------------------------------------------------------------------------------------------------- self-test

def card_examples(V, card):
    """Every indented example line of a card must read as it stands: (line, message) for each that does not."""
    import re
    a = {"L1": 0, "G": 0}
    ctx = {"i": 0, "labaddr": a, "labels": {0: V.label_name(0)}}
    for l in card:
        m = re.match(r"    (\S.*?)(?:  +.*)?$", l)
        if not m or re.match(r"    a=0|\s{20}|    you may write", l):
            continue
        two = re.match(r"    (\S.*?)  +(\S.*?)  +\S", l) if V.rewrite else None
        if two and not l.strip().startswith((".gen", "L1:", "//")):       # h5: both columns must be the same word
            try:
                x, y = (V.parse_insn(two.group(k), ctx) for k in (1, 2))
                if x != y:
                    yield l.strip(), "the two columns are different words"
            except E.LineError as ex:
                yield l.strip(), ex.msg
            continue
        x = m.group(1)
        try:
            if V.read_note(x) is None and V.read_gen_open(x) is None and not V.read_gen_close(x) and V.read_label(x) is None \
                    and V.read_data(x) is None:
                V.parse_insn(x, ctx)
        except E.LineError as ex:
            yield x, ex.msg


def selftest():
    bad, C = 0, corpus()

    def fail(*a):
        nonlocal bad
        bad += 1
        print("FAIL", *a)
    for vn in E.VARIANT_NAMES:
        V = E.variant(vn)
        for n, doc in C.items():
            got, errs = E.parse(V, E.render(V, doc))
            if errs or any(got[k] != doc[k] for k in ("words", "kinds", "notes")) or \
                    [(g["use"], g["attrs"], g["start"], g["end"]) for g in got["gens"]] != [(g["use"], g["attrs"], g["start"], g["end"]) for g in doc["gens"]]:
                fail(vn, "round trip", n, [(e.line, e.msg) for e in errs[:2]])
            if V.rewrite:                  # the hybrid reads every h2 listing as the same words
                got, errs = E.parse(V, E.render(E.variant("h2"), doc))
                if errs or got["words"] != doc["words"] or got["kinds"] != doc["kinds"]:
                    fail(vn, "reading h2 text of", n, [(e.line, e.msg) for e in errs[:2]])
        r, ctx = random.Random(1), {"i": 0, "labels": {}, "labaddr": {}}
        fuzz = [(e, r.choice(e.enc.pats), r.getrandbits(32)) for e in T.ENTRIES for _ in range(300)]
        for e, (m, v), x in fuzz:
            w = x & ~m | v
            s = V.render_word(w, "x", ctx)
            try:
                g = V.parse_insn(s, ctx)
            except E.LineError as ex:
                g = ex.msg
            if g != w:
                fail(vn, "word", e.name, f"{w:08x}", s, g)
            if V.rewrite:
                s = E.variant("h2").render_word(w, "x", ctx)
                try:
                    g = V.parse_insn(s, ctx)
                except E.LineError as ex:
                    g = ex.msg
                if g != w:
                    fail(vn, "word as h2 text", e.name, f"{w:08x}", s, g)
        card = (HERE / "cards" / f"{vn}.md").read_text().strip().split("\n")
        if len(card) > 40:
            fail(vn, "card has", len(card), "lines")
        for bad_line in card_examples(V, card):
            fail(vn, "card example", *bad_line)
        for tn in TASKS:
            t = task(tn)
            a = checker.evaluate(V, E.render(V, t["ref"]), t["grade"])
            b = checker.evaluate(V, E.render(V, t["start"]), t["grade"])
            if a["stage"] != "pass":
                fail(vn, tn, "the reference does not pass:", a["msgs"])
            if b["stage"] != "test":
                fail(vn, tn, "the untouched start does not fail its tests:", b["stage"], b["msgs"])
        print(f"{vn}: {len(C)} corpus listings and {len(fuzz)} fuzz words round-trip; {len(TASKS)} tasks: reference passes, start fails"
              if not bad else f"{vn}: {bad} failure(s) so far")
    with tempfile.TemporaryDirectory() as td:
        q, tasks = Path(td) / real.FILE, [x for x in TASKS if x not in GENERATED]
        for tn in tasks:
            t = task(tn)
            for which, stage in (("ref", "pass"), ("start", "test")):
                q.write_text(real.start(t[which]))
                e = real.evaluate(q, t["grade"])
                if e["stage"] != stage or which == "ref" and e["words"] != t[which]["words"]:
                    fail("arm", tn, which, e["stage"], e["msgs"])
        print(f"arm: {len(tasks)} tasks: reference passes, start fails")
    return 1 if bad else 0


def packets_selftest():
    """Every (variant, task) through a real packet's ./check: the start must fail cleanly, the reference must pass."""
    import subprocess, tempfile
    n = bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for vn in [*E.VARIANT_NAMES, real.NAME]:
            for tn in TASKS:
                if vn == real.NAME and tn in GENERATED:
                    continue
                d = pack(vn, tn, 1, f"{tmp}/{vn}.{tn}")
                a = subprocess.run([d / "check"], capture_output=True, text=True)
                if vn == real.NAME:
                    (d / real.FILE).write_text(real.start(task(tn)["ref"]))
                else:
                    (d / ("listing" + E.variant(vn).ext)).write_text(E.render(E.variant(vn), task(tn)["ref"]))
                b = subprocess.run([d / "check"], capture_output=True, text=True)
                n += 1
                if (a.returncode, b.returncode) != (1, 0) or a.stderr or b.stderr:
                    bad += 1
                    print("FAIL packet", vn, tn, a, b)
    print(f"{n} packets through ./check: {n - bad} behave (start fails, reference passes)")
    return 1 if bad else 0


def tok():
    C = corpus()
    con = sum(E.concepts(d) for d in C.values())
    names = ("o200k", "cl100k", "qwen3", "dsv3")
    tk = tokenizers(names)
    print(f"corpus: {len(C)} listings, {sum(len(d['words']) for d in C.values())} words, {con} concepts\n")
    print("| variant | card tokens (o200k) | " + " | ".join(f"{n}: tokens, per concept" for n in names) + " |\n|---|--:|" + "--:|" * len(names))
    for vn in E.VARIANT_NAMES:
        V = E.variant(vn)
        ts = [E.render(V, d) for d in C.values()]
        c = [sum(tk[n](t) for t in ts) for n in names]
        print(f"| {vn} | {tk['o200k']((HERE / 'cards' / f'{vn}.md').read_text())} | " + " | ".join(f"{x}, {x / con:.2f}" for x in c) + " |")


def main():
    ap = argparse.ArgumentParser(prog="mcgolf", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("list", "tok"):
        sub.add_parser(c)
    sub.add_parser("selftest").add_argument("--packets", action="store_true")
    p = sub.add_parser("pack")
    p.add_argument("variant", choices=[*E.VARIANT_NAMES, real.NAME]), p.add_argument("task", choices=TASKS), p.add_argument("trial", type=int), p.add_argument("dir")
    p.add_argument("--model", default="")
    p = sub.add_parser("wave")
    p.add_argument("root"), p.add_argument("--variants", default=",".join(E.VARIANT_NAMES)), p.add_argument("--tasks", default=",".join(TASKS))
    p.add_argument("--trials", type=int, default=1), p.add_argument("--models", default="model"), p.add_argument("--prompt", action="store_true")
    p = sub.add_parser("usage")
    p.add_argument("packet"), p.add_argument("tokens", type=int), p.add_argument("seconds", type=float, nargs="?")
    p = sub.add_parser("score")
    p.add_argument("roots", nargs="+")
    p = sub.add_parser("table")
    p.add_argument("paths", nargs="+"), p.add_argument("--by-task", action="store_true")
    a = ap.parse_args()
    if a.cmd == "list":
        for vn in E.VARIANT_NAMES:
            print(f"{vn}  {sys.modules[type(E.variant(vn)).__module__].__doc__.split(chr(10))[0]}")
        for tn in TASKS:
            print(f"{tn:10} {tomllib.loads((HERE / 'tasks' / f'{tn}.toml').read_text())['kind']}")
    elif a.cmd == "selftest":
        return selftest() or (packets_selftest() if a.packets else 0)
    elif a.cmd == "tok":
        tok()
    elif a.cmd == "pack":
        print(pack(a.variant, a.task, a.trial, a.dir, a.model))
    elif a.cmd == "wave":
        vs, ts = a.variants.split(","), a.tasks.split(",")
        for x, ok in [(v, [*E.VARIANT_NAMES, real.NAME]) for v in vs] + [(t, TASKS) for t in ts]:
            if x not in ok:
                sys.exit(f"unknown {x!r}; one of {' '.join(ok)}")
        if real.NAME in vs and set(ts) & set(GENERATED):
            sys.exit(f"variant arm can't do {' '.join(GENERATED)}: `ilk fmt` runs no generators")
        for m in a.models.split(","):
            for k in range(1, a.trials + 1):
                for tn in ts:
                    for vn in vs:
                        d = pack(vn, tn, k, Path(a.root) / m / f"{vn}.{tn}.{k}", m, a.root)
                        print(PROMPT.format(d) if a.prompt else d, flush=True)
    elif a.cmd == "usage":
        (state_of(Path(a.packet))[0] / "usage.json").write_text(json.dumps(dict(tokens=a.tokens, seconds=a.seconds)))
    elif a.cmd == "score":
        count = tokenizers()["o200k"]
        for root in map(Path, a.roots):
            rows = [score_packet(c.parent, count) for c in sorted(root.glob("**/check")) if c.parent.name != ".state"]
            (root / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
            n = {s: sum(r["status"] == s for r in rows) for s in ("pass", "fail", "untouched")}
            print(f"{root}/results.jsonl: {len(rows)} packets, {n}")
    elif a.cmd == "table":
        print_table(load(a.paths), a.by_task)


if __name__ == "__main__":
    sys.exit(main())
