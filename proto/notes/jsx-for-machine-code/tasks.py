#!/usr/bin/env python3
"""The four app prompts and their scripted transcripts (the `task` rung of ui.py's ladder).

A script finds controls the way an agent would, by role and a label pattern in the semantic snapshot, never
by position or pixels, acts on them through the host, and asserts on the snapshot. Names are matched loosely
(a pattern), because the prompt does not dictate exact labels.

    python3 tasks.py NOTATION TASK FILE     # run one transcript, print each step
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ui  # noqa: E402

TASKS = {
    "counter": 'A counter app. Show the count. A "+" button adds 1, a "-" button subtracts 1, '
               'and a "Reset" button sets the count back to 0.',
    "login": 'A login form: a username field, a password field (hidden while typing) and a "Log in" button. '
             'After the button is pressed, show the text "Welcome, NAME" where NAME is the username.',
    "todo": 'A todo list app: a text field for a new item, an "Add" button that adds the item to the list, '
            'the list of items (one item can be selected), and a "Remove" button that removes the selected item.',
    "settings": 'A settings pane with a "Dark mode" switch, a "Volume" slider from 0 to 100, and a "Language" '
                'select with the options English, French and German. Below them show one summary text such as '
                '"Dark: true, Volume: 50, Language: French".',
}


class Fail(Exception):
    pass


def find(h, role, pat):
    roles = role if isinstance(role, tuple) else (role,)
    for e in h.snapshot():
        if e["role"] in roles and re.search(pat, e["label"], re.I):
            return e
    raise Fail(f"no {'/'.join(roles)} labelled /{pat}/")


def texts(h):
    return [e["label"] for e in h.snapshot() if e["role"] == "text"]


def has_text(h, *pats):
    for t in texts(h):
        if all(re.search(p, t, re.I) for p in pats):
            return
    raise Fail(f"no text matching {pats}; texts: {texts(h)}")


def do(h, role, pat, verb, arg=None):
    e = find(h, role, pat)
    try:
        h.act(e["ref"], verb, arg)
    except ui.Bad as x:
        raise Fail(f"{verb} {e['label']!r}: {x}")


NUM = lambda n: rf"(?<![\d.]){n}(?![\d])"  # noqa: E731


def t_counter(h):
    for _ in range(3):
        do(h, "button", r"^\s*(\+|\+1|plus|inc\w*|add)\s*$", "press")
    do(h, "button", r"^\s*(-|−|-1|minus|dec\w*|sub\w*)\s*$", "press")
    has_text(h, NUM(2))
    do(h, "button", r"reset", "press")
    has_text(h, NUM(0))


def t_login(h):
    do(h, "textfield", r"user|name|login|email", "type", "ada")
    pw = find(h, "textfield", r"pass")
    if not pw.get("secure"):
        raise Fail("password field is not secure")
    h.act(pw["ref"], "type", "hunter2")
    do(h, "button", r"log\s*in|sign\s*in|login|submit", "press")
    has_text(h, r"welcome", r"ada")
    if any("hunter2" in t for t in texts(h)):
        raise Fail("the password is shown")


def t_todo(h):
    for item in ("milk", "eggs"):
        do(h, "textfield", r".", "type", item)
        do(h, "button", r"add", "press")
    lst = find(h, "list", r".*")
    if lst["value"] != ["milk", "eggs"]:
        raise Fail(f"list is {lst['value']}, want ['milk', 'eggs']")
    h.act(lst["ref"], "pick", "milk")
    do(h, "button", r"remove|delete", "press")
    lst = find(h, "list", r".*")
    if lst["value"] != ["eggs"]:
        raise Fail(f"after remove the list is {lst['value']}, want ['eggs']")


def t_settings(h):
    sw = find(h, ("switch", "checkbox"), r"dark")
    h.act(sw["ref"], "toggle")
    vol = find(h, "slider", r"vol")
    if (vol["min"], vol["max"]) != (0, 100):
        raise Fail(f"volume range {vol['min']}..{vol['max']}")
    h.act(vol["ref"], "set", 30)
    lang = find(h, "select", r"lang")
    if not {"English", "French", "German"} <= set(lang["options"]):
        raise Fail(f"language options {lang['options']}")
    h.act(lang["ref"], "choose", "French")
    has_text(h, r"true|on|yes", NUM(30), r"French")


SCRIPTS = {"counter": t_counter, "login": t_login, "todo": t_todo, "settings": t_settings}


def score(notation, task, text):
    """Score one answer on the ladder. Returns dict(label=..., why=..., laws=[...])."""
    try:
        app = ui.parse(notation, text)
    except ui.Bad as e:
        return {"label": "none", "why": str(e)[:200], "laws": []}
    label, probs = ui.check(app)
    lw = ui.laws(app)
    if label != "wired":
        return {"label": label, "why": "; ".join(probs)[:300], "laws": lw}
    ok, why = ui.accept(app)
    if not ok:
        return {"label": "wired", "why": why[:200], "laws": lw}
    try:
        SCRIPTS[task](ui.Host(app))
    except Fail as e:
        return {"label": "accepted", "why": str(e)[:200], "laws": lw}
    except Exception as e:  # noqa: BLE001 - a host crash mid-script is a task failure, recorded as such
        return {"label": "accepted", "why": f"host: {type(e).__name__}: {e}"[:200], "laws": lw}
    return {"label": "task", "why": "", "laws": lw}


class Recorder(ui.Host):
    """A host that writes a golden transcript: every act, then the semantic snapshot (compact) and the TUI frame."""

    def __init__(self, app):
        super().__init__(app)
        self.lines = ["# start", ui.frame(self), ""]

    def act(self, ref, verb, arg=None):
        super().act(ref, verb, arg)
        e = next(x for x in self.snapshot() if x["ref"] == ref)
        self.lines.append(f"> {verb} {ref} ({e['role']} {e['label']!r})" + (f" {arg!r}" if arg is not None else ""))
        for x in self.snapshot():
            if "value" in x or x["role"] == "text":
                self.lines.append(f"  {x['ref']} {x['role']} {x['label']!r}" + (f" = {x['value']!r}" if "value" in x else ""))
        self.lines += [ui.frame(self), ""]


def transcript(notation, task, text):
    h = Recorder(ui.parse(notation, text))
    SCRIPTS[task](h)
    return "\n".join(h.lines) + "\n"


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "transcript":
        sys.stdout.write(transcript(sys.argv[2], sys.argv[3], Path(sys.argv[4]).read_text())); sys.exit(0)
    if len(sys.argv) != 4:
        print(__doc__); sys.exit(2)
    r = score(sys.argv[1], sys.argv[2], Path(sys.argv[3]).read_text())
    print(r)
    sys.exit(0 if r["label"] == "task" else 1)
