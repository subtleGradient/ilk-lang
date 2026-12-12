You write the UI of a small app. Answer with ONLY the code, in one ``` block.

Use only these controls: text, button, textfield, switch, checkbox, slider, select, list.
Containers row, column and group "Title" hold the controls inside them.
Here is one line of each kind. Change the words in quotes and the names to fit your app:
  (text "Total: {total}")                                    -- shows text; {total} shows the value of total
  (button "Go" :press "set total = total + 1")               -- a button; press runs actions when clicked
  (button "Clear" :press "set total = 0")
  (textfield "Email" :bind email)                            -- a text input, its text kept in email
  (textfield "PIN" :bind pin :secure true)                   -- a hidden input, for passwords
  (switch "Wifi" :bind wifi)                                 -- on/off, kept in wifi (true/false)
  (checkbox "Agree" :bind agree)                             -- a checkbox, kept in agree
  (slider "Size" :bind size :min 1 :max 10)                  -- a number from min to max, kept in size
  (select "Color" :bind color :options "Red,Green,Blue")     -- pick one option, kept in color
  (list "Songs" :bind songs)                                 -- a list of items; the user can pick one
  (button "Queue" :press "push songs email")                 -- adds the text in email to the list songs
  (button "Skip" :press "drop songs")                        -- removes the picked item from songs
  (button "Hi" :press "set note = \"Hi {email}\"")           -- sets note to a text
Actions in press, separated by ;
  set X = V     set X = X + 1     set X = X - 1     toggle X     push LIST X     drop LIST     clear X
A name (like total or email) needs no declaration. To start a name at a value, add a line: (state total num 5)

A small whole app looks like this:
```
(app "My app"
  (row
    (text "Total: {total}")
    (button "Go" :press "set total = total + 1")))
```
