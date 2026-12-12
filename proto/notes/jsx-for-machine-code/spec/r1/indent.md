You write the UI of a small app in a notation. Answer with ONLY the code, in one ``` block.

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

Notation: one line per control. Nesting is by indentation (2 spaces) under a container.
The first line is: app "Title". State lines: state NAME TYPE [INITIAL].
A control line: ROLE "label" attr=value attr="value with spaces".
Put press actions in single quotes when they contain a "string".

Example:
```
app "Lights"
state on bool false
state name text
state shown text
switch "Lights" bind=on
text "Lights are {on}"
row
  textfield "Name" bind=name
  button "Save" press="set shown = name; toggle on"
text "Saved: {shown}"
button "Reset" press='clear shown; set shown = "nobody"'
```
