Write the app the user asks for. Use the exact labels the user gives. Answer with ONLY the code, in one ``` block.

Here is one line of each kind. Change the words in quotes and the names to fit the user's app:
  (text "Total: {total}")                                    -- shows text; {total} shows the value of total
  (button "Go" :press "add 1 to total")                      -- a button; press runs actions when clicked
  (button "Back" :press "subtract 1 from total")
  (button "Zero" :press "put 0 into total")
  (textfield "Email" :bind email)                            -- a text input, its text kept in email
  (textfield "PIN" :bind pin :secure true)                   -- a hidden input, for passwords
  (switch "Wifi" :bind wifi)                                 -- on/off, kept in wifi (true/false)
  (checkbox "Agree" :bind agree)                             -- a checkbox, kept in agree
  (slider "Size" :bind size :min 1 :max 10)                  -- a number from min to max, kept in size
  (select "Color" :bind color :options "Red,Green,Blue")     -- pick one option, kept in color
  (list "Songs" :bind songs)                                 -- a list of items; the user can pick one
  (button "Queue" :press "add email to songs")               -- adds the text in email to the list songs
  (button "Skip" :press "remove picked from songs")          -- removes the picked item from songs
  (button "Hi" :press "put 'Hi {email}' into note")          -- puts a text into note
The whole app is one form: (app "Title" ...). Containers: (row ...), (column ...), (group "Title" ...) hold the forms inside them.
Actions in press, separated by ;
  add 1 to X     subtract 1 from X     put V into X     add X to LIST     remove picked from LIST     toggle X
A name (like total or email) needs no declaration.

A small whole app looks like this:
```
(app "My app"
  (row
    (text "Total: {total}")
    (button "Go" :press "add 1 to total")))
```
