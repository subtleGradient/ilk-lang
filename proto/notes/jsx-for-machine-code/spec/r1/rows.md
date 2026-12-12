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

Notation: flat rows, one per control: ID PARENT ROLE "label" attr=value attr="value with spaces".
IDs are numbers. The first row is: 0 - app "Title". PARENT is the ID of the container (0 for the app).
State lines: state NAME TYPE [INITIAL]. Put press actions in single quotes when they contain a "string".

Example:
```
0 - app "Lights"
state on bool false
state name text
state shown text
1 0 switch "Lights" bind=on
2 0 text "Lights are {on}"
3 0 row
4 3 textfield "Name" bind=name
5 3 button "Save" press="set shown = name; toggle on"
6 0 text "Saved: {shown}"
7 0 button "Reset" press='clear shown; set shown = "nobody"'
```
