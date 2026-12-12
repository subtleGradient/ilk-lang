Write the app the user asks for. Use the exact labels the user gives. Answer with ONLY the code, in one ``` block.

Here is one line of each kind. Change the words in quotes and the names to fit the user's app:
  2 0 text "Total: {total}"                                  -- shows text; {total} shows the value of total
  3 0 button "Go" press="add 1 to total"                     -- a button; press runs actions when clicked
  4 0 button "Back" press="subtract 1 from total"
  5 0 button "Zero" press="put 0 into total"
  6 0 textfield "Email" bind=email                           -- a text input, its text kept in email
  7 0 textfield "PIN" bind=pin secure=true                   -- a hidden input, for passwords
  8 0 switch "Wifi" bind=wifi                                -- on/off, kept in wifi (true/false)
  9 0 checkbox "Agree" bind=agree                            -- a checkbox, kept in agree
  10 0 slider "Size" bind=size min=1 max=10                  -- a number from min to max, kept in size
  11 0 select "Color" bind=color options="Red,Green,Blue"    -- pick one option, kept in color
  12 0 list "Songs" bind=songs                               -- a list of items; the user can pick one
  13 0 button "Queue" press="add email to songs"             -- adds the text in email to the list songs
  14 0 button "Skip" press="remove picked from songs"        -- removes the picked item from songs
  15 0 button "Hi" press="put 'Hi {email}' into note"        -- puts a text into note
Each line starts with its own number and its container's number. The first line is: 0 - app "Title".
Containers: `row`, `column`, `group "Title"`; a line inside one uses the container's number.
Actions in press, separated by ;
  add 1 to X     subtract 1 from X     put V into X     add X to LIST     remove picked from LIST     toggle X
A name (like total or email) needs no declaration.

A small whole app looks like this:
```
0 - app "My app"
1 0 row
2 1 text "Total: {total}"
3 1 button "Go" press="add 1 to total"
```
