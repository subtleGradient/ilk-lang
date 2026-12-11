"""A packet's ./check (which only calls WAVE/.state/run ID; nothing of the checker is in the packet): parse the listing (errors with file:line), re-run generators, run the behaviour tests.
The listing is rewritten (canonical form, regenerated blocks) only once everything passes, so an agent's editor never
sees the file change under it. The exception is a variant with `rewrite` (h5): it rewrites whenever the file parses, and
prints each changed line beside what was typed (`shown`), because the agent's next edit must match the new text. Each run appends one line to WAVE/.state/ID/log.jsonl. Exit code 0 only when every test passes."""
import hashlib, json, os, sys, time, zlib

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


def shown(V, old, new, limit=40):
    """What a rewrite changed: `  3: add a b7    (you wrote: add x0, x1, #7)`, with the new file's line numbers."""
    import difflib
    a, b = old.split("\n"), new.split("\n")
    out, gone = [], 0
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        src = [l for l in a[i1:i2] if l.strip()]
        for k, j in enumerate(range(j1, j2)):
            if b[j] or j < len(b) - 1:
                was = f"    (you wrote: {src[k].strip()})" if len(src) == j2 - j1 else ""
                out.append(f"  {j + 1}: {b[j]:16}{was}".rstrip())
        gone += op == "delete" and bool(src)
        if op != "delete" and len(src) != j2 - j1 and src:
            out.append(f"      (from {len(src)} line(s) you wrote: {' / '.join(l.strip() for l in src[:6])})")
    if len(out) > limit:
        out = out[:limit] + [f"  ... {len(out) - limit} more; read the file"]
    if gone:
        out.append("  (lines that mean nothing, such as labels nothing jumps to, were removed)")
    return out


def read_meta(state):
    """`meta` is zlib-packed JSON, so that a curious `cat` shows noise, not the grader's name."""
    with open(os.path.join(state, "meta"), "rb") as f:
        return json.loads(zlib.decompress(f.read()))


def main(pkt, state):
    """pkt: the packet directory; state: WAVE/.state/ID."""
    import engine as E
    t0 = time.time()
    meta = read_meta(state)
    if meta["variant"] == "arm":
        return real_main(pkt, state, meta, t0)
    V = E.variant(meta["variant"])
    path = os.path.join(pkt, meta["file"])
    try:
        text = open(path, encoding="utf-8").read()
    except (OSError, UnicodeDecodeError) as ex:
        print(f"cannot read {meta['file']}: {ex}")
        return 1
    r = evaluate(V, text, meta["grade"])
    with open(os.path.join(state, "log.jsonl"), "a") as f:
        f.write(json.dumps(dict(t=round(t0, 2), stage=r["stage"], ok=r["ok"], n=r["n"], ms=round(1000 * (time.time() - t0)),
                                sha=hashlib.sha256(text.encode()).hexdigest()[:12], msg=r["msgs"][:1])) + "\n")
    if V.rewrite and r["stage"] != "parse":
        out = E.render(V, r["doc"])
        if out != text:
            # the message's line must be the rewritten file's: map it through the word it belongs to
            at = {a: b for a, b in zip(r["doc"]["lines"], E.parse(V, out)[0]["lines"])}
            r["msgs"] = [(at.get(l, l), m) for l, m in r["msgs"]]
            with open(path, "w", encoding="utf-8") as f:
                f.write(out)
            diff = shown(V, text, out)
            print(f"{meta['file']} is now in short form. New lines (edit these, not what you typed):")
            print("\n".join(diff))
            text = out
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


def real_main(pkt, state, meta, t0):
    """./check for the `arm` variant (real.py): `ilk fmt`, as it is, then the tests."""
    import real
    os.chdir(pkt)
    try:
        before = open(meta["file"], "rb").read()
    except OSError as ex:
        print(f"cannot read {meta['file']}: {ex}")
        return 1
    r = real.evaluate(meta["file"], meta["grade"])
    with open(os.path.join(state, "log.jsonl"), "a") as f:
        f.write(json.dumps(dict(t=round(t0, 2), stage=r["stage"], ok=r["ok"], n=r["n"], ms=round(1000 * (time.time() - t0)), sha=hashlib.sha256(before).hexdigest()[:12],
                                msg=r["msgs"][:1], said=r["said"], text=before.decode("utf-8", "replace"))) + "\n")
    print(r["said"])
    if r["stage"] == "parse":
        print("NOT DONE: fix the lines above, then run ./check again.")
        return 1
    for line, msg in r["msgs"]:
        print(f"{meta['file']}:{line}: {msg}" if line else msg)
    if r["stage"] == "pass":
        print(f"ALL {r['n']} TESTS PASSED. You are done.")
        return 0
    print(f"NOT DONE: {r['ok']} of {r['n']} tests pass.")
    return 1
