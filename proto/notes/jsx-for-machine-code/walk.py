#!/usr/bin/env python3
"""The host's walk of the indent notation, written the way machine code would do it: one pass over bytes, an
index, a fixed role table, a depth stack of parent indices, no tokenizer, no regex, no allocation besides the
output arrays. It is the model for an AArch64/wasm listing (jsx-for-machine-code.md, "A host in machine code").

    python3 walk.py FILE...        # walk each file (or each indent answer in a .jsonl); cross-check against ui.py

Output per node: (index, parent, role id, label span, attribute spans). A state line becomes a node of role
`state` (id 0) whose spans are name/type/initial. Cross-check: same roles, parents, labels and attributes as
ui.p_indent, for every file that ui.p_indent accepts.

Restrictions, which the printer (ui.emit) always meets and the walker rejects otherwise:
  indentation is spaces only; a quoted value has no escapes and no newline; one quote kind per value.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

ROLE_TABLE = [b"state", b"app", b"column", b"row", b"group", b"text", b"button", b"textfield", b"switch",
              b"checkbox", b"slider", b"select", b"list"]  # order = role id; vocab.toml's roles plus `state`
ROLE_TABLE_STR = {r.decode() for r in ROLE_TABLE}
SP, NL, DQ, SQ, EQ, HASH = 32, 10, 34, 39, 61, 35


class Reject(Exception):
    pass


def walk(buf: bytes):
    n, i = len(buf), 0
    nodes = []           # [parent, role, (lab_lo, lab_hi), [(k_lo, k_hi, v_lo, v_hi), ...]]
    stack = []           # (indent, node index) of open containers
    while i < n:
        ind = 0
        while i < n and buf[i] == SP:
            i += 1; ind += 1
        if i >= n:
            break
        if buf[i] == NL:
            i += 1; continue
        if buf[i] == HASH:                       # comment line
            while i < n and buf[i] != NL:
                i += 1
            continue
        w0 = i                                   # role word
        while i < n and buf[i] not in (SP, NL):
            i += 1
        word = buf[w0:i]
        role = -1
        for r, name in enumerate(ROLE_TABLE):    # machine code: compare length, then bytes (or a perfect hash)
            if name == word:
                role = r; break
        if role < 0:
            raise Reject(f"unknown role {word!r}")
        label, attrs, positional = None, [], []
        while i < n and buf[i] != NL:
            while i < n and buf[i] == SP:
                i += 1
            if i >= n or buf[i] == NL:
                break
            if buf[i] in (DQ, SQ):               # quoted label
                q = buf[i]; i += 1; lo = i
                while i < n and buf[i] != q:
                    if buf[i] == NL:
                        raise Reject("newline in quote")
                    i += 1
                if i >= n:
                    raise Reject("unterminated quote")
                positional.append((lo, i)); i += 1
                continue
            k0 = i                               # bare word or key=value
            while i < n and buf[i] not in (SP, NL, EQ):
                i += 1
            if i < n and buf[i] == EQ:
                k1 = i; i += 1
                if i < n and buf[i] in (DQ, SQ):
                    q = buf[i]; i += 1; v0 = i
                    while i < n and buf[i] != q:
                        if buf[i] == NL:
                            raise Reject("newline in quote")
                        i += 1
                    if i >= n:
                        raise Reject("unterminated quote")
                    attrs.append((k0, k1, v0, i)); i += 1
                else:
                    v0 = i
                    while i < n and buf[i] not in (SP, NL):
                        i += 1
                    attrs.append((k0, k1, v0, i))
            else:
                positional.append((k0, i))
        if i < n:
            i += 1                               # the newline
        if role == 0:                            # state NAME TYPE [INIT]: no parent, spans kept as positional
            nodes.append([-1, role, None, positional]); continue
        if role == 1:                            # app: the root, depth stack starts here
            nodes.append([-1, role, positional[0] if positional else None, attrs])
            stack = [(-1, len(nodes) - 1)]; continue
        if not stack:                            # r3: no `app` line -> an implicit app root
            nodes.append([-1, 1, None, []])
            stack = [(-1, len(nodes) - 1)]
        if len(positional) > 1:
            raise Reject("more than one label")
        while stack[-1][0] >= ind:
            stack.pop()
        nodes.append([stack[-1][1], role, positional[0] if positional else None, attrs])
        stack.append((ind, len(nodes) - 1))
    return nodes


def as_tree(buf, nodes):
    """The walker's output in ui.py's terms: [(depth-first index, parent index, role, label, {k: v})] minus state."""
    s = lambda span: buf[span[0]:span[1]].decode() if span else ""  # noqa: E731
    keep = [k for k, nd in enumerate(nodes) if nd[1] != 0]
    pos = {k: j for j, k in enumerate(keep)}
    return [(pos[k], pos.get(nodes[k][0], -1), ROLE_TABLE[nodes[k][1]].decode(), s(nodes[k][2]),
             {buf[a:b].decode(): buf[c:d].decode() for a, b, c, d in nodes[k][3]}) for k in keep]


def reference_tree(app):
    import ui
    out, idx = [], {}

    def rec(nd, parent):
        idx[id(nd)] = len(out)
        attrs = {k: (",".join(v) if isinstance(v, list) else ui.fmt(v)) for k, v in nd.attrs.items()}
        out.append((len(out), parent, nd.role, nd.label, attrs))
        for c in nd.children:
            rec(c, idx[id(nd)])

    rec(app.root, -1)
    return out


def norm(tree):
    import ui
    out = []
    for i, p, r, lab, attrs in tree:
        a = {}
        for k, v in attrs.items():
            try:
                a[k] = ui.norm_attr(k, v)
                a[k] = ",".join(a[k]) if isinstance(a[k], list) else ui.fmt(a[k])
            except ValueError:
                a[k] = v
        out.append((i, p, r, lab, a))
    return out


def crosscheck(text):
    """Returns 'agree', 'both-reject', a stage difference, or 'DISAGREE: ...' (a real bug in one of them).

    The two stop at different stages, by design: the walker checks roles against its table while it reads (the
    reference parser leaves roles to the checker), and the reference parser types `state` initial values (the
    walker keeps them as spans for a later stage). Those are reported as `walker-stricter` / `ref-stricter`."""
    import ui
    src = ui.extract(text)
    try:
        ref, why = ui.p_indent(src), ""
    except Exception as e:  # noqa: BLE001
        ref, why = None, str(e)
    buf = src.encode()
    try:
        w = as_tree(buf, walk(buf))
    except Reject as e:
        if ref is None:
            return "both-reject"
        roles_ok = all(n.role in ROLE_TABLE_STR for n, _ in ui.walk(ref.root))
        return f"walker-stricter (roles): {e}" if not roles_ok or "role" in str(e) else f"walker-rejects: {e}"
    if ref is None:
        return f"ref-stricter (state values): {why}" if ("state" in why or "init" in why or why == "empty") else f"ref-rejects: {why}"
    a, b = norm(w), norm(reference_tree(ref))
    return "agree" if a == b else f"DISAGREE: {next((x, y) for x, y in zip(a + [None] * 9, b + [None] * 9) if x != y)}"


if __name__ == "__main__":
    import collections
    import json
    c = collections.Counter()
    texts = []
    for f in sys.argv[1:]:
        if f.endswith(".jsonl"):  # model answers: the indent ones
            texts += [(f"{f}:{k}", d["answer"]) for k, d in enumerate(map(json.loads, open(f))) if d["notation"] == "indent"]
        else:
            texts.append((f, Path(f).read_text()))
    for f, text in texts:
        r = crosscheck(text)
        c[r.split(":")[0]] += 1
        if not r.startswith(("agree", "both")):
            print(f, r)
    print(dict(c))
