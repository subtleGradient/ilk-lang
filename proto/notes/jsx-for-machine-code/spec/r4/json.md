Write the app the user asks for. Use the exact labels the user gives. Answer with ONLY the code, in one ``` block.

Here is one line of each kind. Change the words in quotes and the names to fit the user's app:
  {"role": "text", "label": "Total: {total}"}                -- shows text; {total} shows the value of total
  {"role": "button", "label": "Go", "press": "add 1 to total"} -- a button; press runs actions when clicked
  {"role": "button", "label": "Back", "press": "subtract 1 from total"}
  {"role": "button", "label": "Zero", "press": "put 0 into total"}
  {"role": "textfield", "label": "Email", "bind": "email"}   -- a text input, its text kept in email
  {"role": "textfield", "label": "PIN", "bind": "pin", "secure": "true"} -- a hidden input, for passwords
  {"role": "switch", "label": "Wifi", "bind": "wifi"}        -- on/off, kept in wifi (true/false)
  {"role": "checkbox", "label": "Agree", "bind": "agree"}    -- a checkbox, kept in agree
  {"role": "slider", "label": "Size", "bind": "size", "min": "1", "max": "10"} -- a number from min to max, kept in size
  {"role": "select", "label": "Color", "bind": "color", "options": "Red,Green,Blue"} -- pick one option, kept in color
  {"role": "list", "label": "Songs", "bind": "songs"}        -- a list of items; the user can pick one
  {"role": "button", "label": "Queue", "press": "add email to songs"} -- adds the text in email to the list songs
  {"role": "button", "label": "Skip", "press": "remove picked from songs"} -- removes the picked item from songs
  {"role": "button", "label": "Hi", "press": "put 'Hi {email}' into note"} -- puts a text into note
The whole app is {"title": "Title", "ui": [...]}. Containers: {"role": "row", "children": [...]} (also column, group).
Actions in press, separated by ;
  add 1 to X     subtract 1 from X     put V into X     add X to LIST     remove picked from LIST     toggle X
A name (like total or email) needs no declaration.

A small whole app looks like this:
```
{"title": "My app",
 "ui": [
  {"role": "row", "children": [
    {"role": "text", "label": "Total: {total}"},
    {"role": "button", "label": "Go", "press": "add 1 to total"}]}]}
```
