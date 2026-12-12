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

Notation: XML. The root is <app title="Title">. State: <state name="NAME" type="TYPE" value="INITIAL"/>.
A control is an element named by its role with attributes: <button label="Go" press="..."/>.
Containers wrap their children: <row> ... </row>. Use &quot; for a quote inside an attribute.

Example:
```
<app title="Lights">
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
</app>
```
