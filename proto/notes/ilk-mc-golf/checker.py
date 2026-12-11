"""A packet's ./check: parse the listing (errors with file:line), re-run generators, run the behaviour tests.
The listing is rewritten (canonical form, regenerated blocks) only once everything passes, so an agent's editor never
sees the file change under it. Each run appends one line to .mc/log.jsonl. Exit code 0 only when every test passes."""
import hashlib, json, os, sys, time

MAXERR = 8


def evaluate(V, text, spec):
    """-> dict(stage: parse|gen|test|pass, msgs, ok, n, doc, text)."""
    import engine as E
    import graders as G
    text2, doc, errs, regen = E.regen(V, text)
    if errs:
        errs = sorted(errs, key=lambda e: e.line or 0)
        return dict(stage="parse", ok=0, n=0, doc=doc, text=text, msgs=[(e.line, e.msg) for e in errs])
    ok, n, bad = G.grade(spec, doc["words"])
    msgs = []
    if bad:
        msg, pc = bad
        line = doc["lines"][pc] if pc is not None and 0 <= pc < len(doc["lines"]) else None
        if line and regen:                   # the numbers are those of the regenerated text: quote the line instead
            msg, line = f"{msg}, at `{text2.split(chr(10))[line - 1]}`", None
        msgs = [(line, msg)]
    return dict(stage="test" if bad else "pass", ok=ok, n=n, doc=doc, text=text2, msgs=msgs)


def main(pkt):
    import engine as E
    t0 = time.time()
    meta = json.load(open(os.path.join(pkt, ".mc", "meta.json")))
    V = E.variant(meta["variant"])
    path = os.path.join(pkt, meta["file"])
    try:
        text = open(path, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError) as ex:
        print(f"cannot read {meta['file']}: {ex}")
        return 1
    r = evaluate(V, text, meta["grade"])
    with open(os.path.join(pkt, ".mc", "log.jsonl"), "a") as f:
        f.write(json.dumps(dict(t=round(t0, 2), stage=r["stage"], ok=r["ok"], n=r["n"], ms=round(1000 * (time.time() - t0)),
                                sha=hashlib.sha256(text.encode()).hexdigest()[:12], msg=r["msgs"][:1])) + "\n")
    src = text.split("\n")
    for line, msg in r["msgs"][:MAXERR]:
        if line:
            print(f"{meta['file']}:{line}: {msg}")
            if r["stage"] == "parse" and line <= len(src):
                print(f"    {src[line - 1]}")
        else:
            print(msg)
    if len(r["msgs"]) > MAXERR:
        print(f"... and {len(r['msgs']) - MAXERR} more")
    if r["stage"] == "pass":
        out = E.render(V, r["doc"])
        if out != text:
            open(path, "w", encoding="utf-8").write(out)
        print(f"ALL {r['n']} TESTS PASSED. You are done.")
        return 0
    print(f"NOT DONE: {'fix the lines above, then run ./check again' if r['stage'] == 'parse' else str(r['ok']) + ' of ' + str(r['n']) + ' tests pass'}.")
    return 1
