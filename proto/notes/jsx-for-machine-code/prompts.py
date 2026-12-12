#!/usr/bin/env python3
"""The prompts the models see: one shared vocabulary, one syntax section and one worked example per notation.

    python3 prompts.py write REV      # writes spec/REV/<notation>.md (the exact system prompts, for the record)

A revision (REV) is one round of progressive refinement; each keeps its prompts so its raw outputs stay explainable.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

VOCAB_R1 = """You write the UI of a small app in a notation. Answer with ONLY the code, in one ``` block.

Controls (role, then what its label and attributes mean):
  text       label: the shown text; it may include {name} to show a state value
  button     label: the button text; press: the actions run when it is clicked
  textfield  label: the field name; bind: a text state; secure: true for passwords
  switch     label; bind: a bool state
  checkbox   label; bind: a bool state
  slider     label; bind: a num state; min, max: numbers
  select     label; bind: a text state; options: the choices, comma separated
  list       label; bind: a list state; select: a text state that holds the picked item
Containers (hold other controls): column, row, group (label: its title).

State: every name you use must be declared with a type: num, text, bool or list.

Actions (in press, separated by ;):
  set X = V     add X V     toggle X     push L V     drop L V     clear X
  V is a number, true or false, a "string" (may include {name}) or a state name.
  add adds a number; push appends V to list L; drop removes V from list L; clear empties X.
"""

SYNTAX_R1 = {
    "indent": ("""Notation: one line per control. Nesting is by indentation (2 spaces) under a container.
The first line is: app "Title". State lines: state NAME TYPE [INITIAL].
A control line: ROLE "label" attr=value attr="value with spaces".
Put press actions in single quotes when they contain a "string".""",
"""app "Lights"
state on bool false
state name text
state shown text
switch "Lights" bind=on
text "Lights are {on}"
row
  textfield "Name" bind=name
  button "Save" press="set shown = name; toggle on"
text "Saved: {shown}"
button "Reset" press='clear shown; set shown = "nobody"'"""),
    "xml": ("""Notation: XML. The root is <app title="Title">. State: <state name="NAME" type="TYPE" value="INITIAL"/>.
A control is an element named by its role with attributes: <button label="Go" press="..."/>.
Containers wrap their children: <row> ... </row>. Use &quot; for a quote inside an attribute.""",
"""<app title="Lights">
  <state name="on" type="bool" value="false"/>
  <state name="name" type="text"/>
  <state name="shown" type="text"/>
  <switch label="Lights" bind="on"/>
  <text label="Lights are {on}"/>
  <row>
    <textfield label="Name" bind="name"/>
    <button label="Save" press="set shown = name; toggle on"/>
  </row>
  <text label="Saved: {shown}"/>
  <button label="Reset" press="clear shown; set shown = &quot;nobody&quot;"/>
</app>"""),
    "sexp": ("""Notation: S-expressions. (app "Title" ...). State: (state NAME TYPE [INITIAL]).
A control: (ROLE "label" :attr value :attr "value"). Containers hold child forms: (row (button ...) ...).
Write a quote inside a string as \\".""",
"""(app "Lights"
  (state on bool false)
  (state name text)
  (state shown text)
  (switch "Lights" :bind on)
  (text "Lights are {on}")
  (row
    (textfield "Name" :bind name)
    (button "Save" :press "set shown = name; toggle on"))
  (text "Saved: {shown}")
  (button "Reset" :press "clear shown; set shown = \\"nobody\\""))"""),
    "rows": ("""Notation: flat rows, one per control: ID PARENT ROLE "label" attr=value attr="value with spaces".
IDs are numbers. The first row is: 0 - app "Title". PARENT is the ID of the container (0 for the app).
State lines: state NAME TYPE [INITIAL]. Put press actions in single quotes when they contain a "string".""",
"""0 - app "Lights"
state on bool false
state name text
state shown text
1 0 switch "Lights" bind=on
2 0 text "Lights are {on}"
3 0 row
4 3 textfield "Name" bind=name
5 3 button "Save" press="set shown = name; toggle on"
6 0 text "Saved: {shown}"
7 0 button "Reset" press='clear shown; set shown = "nobody"'"""),
    "json": ("""Notation: JSON: {"title": ..., "state": [...], "ui": [...]}.
State: {"name": NAME, "type": TYPE, "value": INITIAL}. A control: {"role": ROLE, "label": ..., attributes...}.
Containers have "children": [...].""",
"""{"title": "Lights",
 "state": [{"name": "on", "type": "bool", "value": false},
           {"name": "name", "type": "text"},
           {"name": "shown", "type": "text"}],
 "ui": [{"role": "switch", "label": "Lights", "bind": "on"},
        {"role": "text", "label": "Lights are {on}"},
        {"role": "row", "children": [
          {"role": "textfield", "label": "Name", "bind": "name"},
          {"role": "button", "label": "Save", "press": "set shown = name; toggle on"}]},
        {"role": "text", "label": "Saved: {shown}"},
        {"role": "button", "label": "Reset", "press": "clear shown; set shown = \\"nobody\\""}]}"""),
}

# r2: a phrasebook instead of one whole-app example. In r1 the smallest models copied the example app verbatim
# whatever the task, so its state names leaked into every answer. A copied phrase is still a valid line, and the
# phrase names (total, email, wifi, songs...) are chosen to share nothing with the four tasks, so copying shows.
PHRASES = [  # (role, label, attrs, what it does)
    ("text", "Total: {total}", {}, "shows text; {total} shows the value of total"),
    ("button", "Go", {"press": "set total = total + 1"}, "a button; press runs actions when clicked"),
    ("button", "Clear", {"press": "set total = 0"}, ""),
    ("textfield", "Email", {"bind": "email"}, "a text input, its text kept in email"),
    ("textfield", "PIN", {"bind": "pin", "secure": "true"}, "a hidden input, for passwords"),
    ("switch", "Wifi", {"bind": "wifi"}, "on/off, kept in wifi (true/false)"),
    ("checkbox", "Agree", {"bind": "agree"}, "a checkbox, kept in agree"),
    ("slider", "Size", {"bind": "size", "min": "1", "max": "10"}, "a number from min to max, kept in size"),
    ("select", "Color", {"bind": "color", "options": "Red,Green,Blue"}, "pick one option, kept in color"),
    ("list", "Songs", {"bind": "songs"}, "a list of items; the user can pick one"),
    ("button", "Queue", {"press": "push songs email"}, "adds the text in email to the list songs"),
    ("button", "Skip", {"press": "drop songs"}, "removes the picked item from songs"),
    ("button", "Hi", {"press": 'set note = "Hi {email}"'}, "sets note to a text"),
]
SKELETON = [("row", "", {}, [("text", "Total: {total}", {}), ("button", "Go", {"press": "set total = total + 1"})])]

VOCAB_R2 = """You write the UI of a small app. Answer with ONLY the code, in one ``` block.

Use only these controls: text, button, textfield, switch, checkbox, slider, select, list.
Containers row, column and group "Title" hold the controls inside them.
Here is one line of each kind. Change the words in quotes and the names to fit your app:
{phrases}
Actions in press, separated by ;
  set X = V     set X = X + 1     set X = X - 1     toggle X     push LIST X     drop LIST     clear X
A name (like total or email) needs no declaration. To start a name at a value, add a line: {state_line}

A small whole app looks like this:
```
{skeleton}
```
"""


def _phrase(notation, role, label, attrs, nid=None, parent=0):
    import json as _j
    if notation in ("indent", "rows"):
        a = " ".join(f"{k}={chr(39) + v + chr(39) if chr(34) in v else (chr(34) + v + chr(34) if ' ' in v or ',' in v else v)}" for k, v in attrs.items())
        line = f'{role} "{label}" {a}'.strip() if label else f"{role} {a}".strip()
        return f"{nid} {parent} {line}" if notation == "rows" else line
    if notation == "xml":
        from xml.sax.saxutils import quoteattr
        a = "".join(f" {k}={quoteattr(v)}" for k, v in ([("label", label)] if label else []) + list(attrs.items()))
        return f"<{role}{a}/>"
    if notation == "sexp":
        a = "".join(f" :{k} " + (v if v.replace("_", "").isalnum() else _j.dumps(v)) for k, v in attrs.items())
        return f"({role}" + (f" {_j.dumps(label)}" if label else "") + a + ")"
    if notation == "json":
        o = {"role": role} | ({"label": label} if label else {}) | attrs
        return _j.dumps(o)


def _skeleton(notation):
    (crole, _, _, kids), = SKELETON
    if notation == "indent":
        return "\n".join(['app "My app"', crole] + ["  " + _phrase(notation, r, l, a) for r, l, a in kids])
    if notation == "rows":
        return "\n".join(['0 - app "My app"', f"1 0 {crole}"] + [_phrase(notation, r, l, a, i + 2, 1) for i, (r, l, a) in enumerate(kids)])
    if notation == "xml":
        return "\n".join(['<app title="My app">', f"  <{crole}>"] + ["    " + _phrase(notation, r, l, a) for r, l, a in kids] + [f"  </{crole}>", "</app>"])
    if notation == "sexp":
        return '(app "My app"\n  (' + crole + "\n" + "\n".join("    " + _phrase(notation, r, l, a) for r, l, a in kids) + "))"
    if notation == "json":
        import json as _j
        kid = ",\n    ".join(_phrase(notation, r, l, a) for r, l, a in kids)
        return '{"title": "My app",\n "ui": [\n  {"role": "' + crole + '", "children": [\n    ' + kid + "]}]}"


STATE_LINE = {"indent": "state total num 5", "rows": "state total num 5", "xml": '<state name="total" type="num" value="5"/>',
              "sexp": "(state total num 5)", "json": '"state": [{"name": "total", "type": "num", "value": 5}]'}


def r2_prompt(notation):
    rows = []
    for i, (r, l, a, what) in enumerate(PHRASES):
        rows.append(f"  {_phrase(notation, r, l, a, i + 2, 0):<58} {('-- ' + what) if what else ''}".rstrip())
    return VOCAB_R2.format(phrases="\n".join(rows), state_line=STATE_LINE[notation], skeleton=_skeleton(notation))


# r3: r2's answers copied phrase labels ("Go" for the "+" button), left out the app line, and wrote HyperTalk-like
# verbs (`add newItem to list`). So: say "use the user's labels" first, teach the English verbs (r3 rules accept
# them), and drop the whole-app skeleton (the 270M model copied it as its answer).
PHRASES_R3 = [
    ("text", "Total: {total}", {}, "shows text; {total} shows the value of total"),
    ("button", "Go", {"press": "add 1 to total"}, "a button; press runs actions when clicked"),
    ("button", "Back", {"press": "subtract 1 from total"}, ""),
    ("button", "Zero", {"press": "put 0 into total"}, ""),
    ("textfield", "Email", {"bind": "email"}, "a text input, its text kept in email"),
    ("textfield", "PIN", {"bind": "pin", "secure": "true"}, "a hidden input, for passwords"),
    ("switch", "Wifi", {"bind": "wifi"}, "on/off, kept in wifi (true/false)"),
    ("checkbox", "Agree", {"bind": "agree"}, "a checkbox, kept in agree"),
    ("slider", "Size", {"bind": "size", "min": "1", "max": "10"}, "a number from min to max, kept in size"),
    ("select", "Color", {"bind": "color", "options": "Red,Green,Blue"}, "pick one option, kept in color"),
    ("list", "Songs", {"bind": "songs"}, "a list of items; the user can pick one"),
    ("button", "Queue", {"press": "add email to songs"}, "adds the text in email to the list songs"),
    ("button", "Skip", {"press": "remove picked from songs"}, "removes the picked item from songs"),
    ("button", "Hi", {"press": "put 'Hi {email}' into note"}, "puts a text into note"),
]
CONTAINER_R3 = {
    "indent": 'Containers: a line `row`, `column` or `group "Title"`; the lines under it, indented 2 more spaces, are inside it.\nThe first line is: app "Title"',
    "rows": 'Each line starts with its own number and its container\'s number. The first line is: 0 - app "Title".\nContainers: `row`, `column`, `group "Title"`; a line inside one uses the container\'s number.',
    "xml": 'The whole app is inside <app title="Title"> ... </app>. Containers: <row>, <column>, <group label="Title"> wrap the lines inside them.',
    "sexp": 'The whole app is one form: (app "Title" ...). Containers: (row ...), (column ...), (group "Title" ...) hold the forms inside them.',
    "json": 'The whole app is {"title": "Title", "ui": [...]}. Containers: {"role": "row", "children": [...]} (also column, group).',
}
VOCAB_R3 = """Write the app the user asks for. Use the exact labels the user gives. Answer with ONLY the code, in one ``` block.

Here is one line of each kind. Change the words in quotes and the names to fit the user's app:
{phrases}
{containers}
Actions in press, separated by ;
  add 1 to X     subtract 1 from X     put V into X     add X to LIST     remove picked from LIST     toggle X
A name (like total or email) needs no declaration.
"""


def r3_prompt(notation):
    rows = [f"  {_phrase(notation, r, l, a, i + 2, 0):<58} {('-- ' + w) if w else ''}".rstrip() for i, (r, l, a, w) in enumerate(PHRASES_R3)]
    return VOCAB_R3.format(phrases="\n".join(rows), containers=CONTAINER_R3[notation])


# r4: r3 without the skeleton lost the file structure for the 1.5B model (json without "ui", xml without <app>,
# rows with two roots): 19/60 in r2 fell to 5/60. So r4 = r3 + r2's small whole app, in r3's verbs, at the end.
SKELETON_R4 = [("row", "", {}, [("text", "Total: {total}", {}), ("button", "Go", {"press": "add 1 to total"})])]


def r4_prompt(notation):
    global SKELETON
    keep, SKELETON = SKELETON, SKELETON_R4
    try:
        return r3_prompt(notation) + f"\nA small whole app looks like this:\n```\n{_skeleton(notation)}\n```\n"
    finally:
        SKELETON = keep


REVS = {"r1": (VOCAB_R1, SYNTAX_R1), "r2": (None, {n: None for n in SYNTAX_R1}), "r3": (None, {n: None for n in SYNTAX_R1}),
        "r4": (None, {n: None for n in SYNTAX_R1})}


def system_prompt(rev, notation):
    if rev == "r2":
        return r2_prompt(notation)
    if rev == "r3":
        return r3_prompt(notation)
    if rev == "r4":
        return r4_prompt(notation)
    vocab, syntax = REVS[rev]
    rules, example = syntax[notation]
    return f"{vocab}\n{rules}\n\nExample:\n```\n{example}\n```\n"


def main(argv):
    if len(argv) == 2 and argv[0] == "write":
        rev = argv[1]
        d = HERE / "spec" / rev
        d.mkdir(parents=True, exist_ok=True)
        for n in REVS[rev][1]:
            (d / f"{n}.md").write_text(system_prompt(rev, n))
        print(f"wrote {d}")
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
