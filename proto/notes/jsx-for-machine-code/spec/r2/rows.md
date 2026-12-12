You write the UI of a small app. Answer with ONLY the code, in one ``` block.

Use only these controls: text, button, textfield, switch, checkbox, slider, select, list.
Containers row, column and group "Title" hold the controls inside them.
Here is one line of each kind. Change the words in quotes and the names to fit your app:
  2 0 text "Total: {total}"                                  -- shows text; {total} shows the value of total
  3 0 button "Go" press="set total = total + 1"              -- a button; press runs actions when clicked
  4 0 button "Clear" press="set total = 0"
  5 0 textfield "Email" bind=email                           -- a text input, its text kept in email
  6 0 textfield "PIN" bind=pin secure=true                   -- a hidden input, for passwords
  7 0 switch "Wifi" bind=wifi                                -- on/off, kept in wifi (true/false)
  8 0 checkbox "Agree" bind=agree                            -- a checkbox, kept in agree
  9 0 slider "Size" bind=size min=1 max=10                   -- a number from min to max, kept in size
  10 0 select "Color" bind=color options="Red,Green,Blue"    -- pick one option, kept in color
  11 0 list "Songs" bind=songs                               -- a list of items; the user can pick one
  12 0 button "Queue" press="push songs email"               -- adds the text in email to the list songs
  13 0 button "Skip" press="drop songs"                      -- removes the picked item from songs
  14 0 button "Hi" press='set note = "Hi {email}"'           -- sets note to a text
Actions in press, separated by ;
  set X = V     set X = X + 1     set X = X - 1     toggle X     push LIST X     drop LIST     clear X
A name (like total or email) needs no declaration. To start a name at a value, add a line: state total num 5

A small whole app looks like this:
```
0 - app "My app"
1 0 row
2 1 text "Total: {total}"
3 1 button "Go" press="set total = total + 1"
```
