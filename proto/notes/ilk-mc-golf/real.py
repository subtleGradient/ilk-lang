"""The `arm` variant: the repository's real tool. A packet's ./check is `ilk fmt` (mclist.cmd_fmt, its own messages and its own
rewriting of the file) and then the lab's grader. The card is the tool's own: ilk/mc/AUTHORING.md.

Two things differ from a checkout, so that a packet says nothing about the repository or its owner: the header's script path and
its fallback address are neutral (`neutral` below), and the checker is one opaque file, as for every variant."""
import contextlib
import io
import os
import tempfile

import mclist as mc

NAME, FILE = "arm", "listing.ilk.a64.htm"
HERE = os.path.dirname(os.path.abspath(__file__))


def neutral():
    """Inside check.pyz the table comes from the archive; in the lab, from the repository."""
    mc.CDN = "https://example.invalid/ilk-mc.js"
    mc.viewer_root = lambda path: mc.Path(os.path.abspath(path)).parent
    try:
        data = __loader__.get_data(os.path.join(HERE, "a64.toml"))
    except (OSError, AttributeError):
        return
    with tempfile.NamedTemporaryFile(suffix=".toml") as t:
        t.write(data)
        t.flush()
        mc._ISAS["a64"] = mc.Isa(t.name)


def start(doc) -> str:
    """What an author starts from: no header, no canonical form needed."""
    return "\n".join([f'<ilk-mc isa="a64" cell="{doc["cell"]}">', *mc.render_body(doc["words"], doc["kinds"]), "</ilk-mc>"]) + "\n"


def evaluate(path, spec) -> dict:
    """Run `ilk fmt` on the file (which may rewrite it), then grade. -> dict(stage: parse|test|pass, msgs, ok, n, said, words)."""
    import graders as G
    neutral()
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        rc = mc.cmd_fmt([path])
    said = out.getvalue().rstrip("\n")
    if rc:
        return dict(stage="parse", ok=0, n=0, msgs=[(None, said.split("\n")[0])], said=said, words=None)
    lst = mc.read_file(path)
    ok, n, bad = G.grade(spec, lst.words)
    msgs = []
    if bad:
        msg, pc = bad
        msgs = [(lst.lines[pc] if pc is not None and 0 <= pc < len(lst.lines) else None, msg)]
    return dict(stage="test" if bad else "pass", ok=ok, n=n, msgs=msgs, said=said, words=lst.words)
