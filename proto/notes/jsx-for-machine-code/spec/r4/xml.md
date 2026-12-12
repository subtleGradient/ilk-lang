Write the app the user asks for. Use the exact labels the user gives. Answer with ONLY the code, in one ``` block.

Here is one line of each kind. Change the words in quotes and the names to fit the user's app:
  <text label="Total: {total}"/>                             -- shows text; {total} shows the value of total
  <button label="Go" press="add 1 to total"/>                -- a button; press runs actions when clicked
  <button label="Back" press="subtract 1 from total"/>
  <button label="Zero" press="put 0 into total"/>
  <textfield label="Email" bind="email"/>                    -- a text input, its text kept in email
  <textfield label="PIN" bind="pin" secure="true"/>          -- a hidden input, for passwords
  <switch label="Wifi" bind="wifi"/>                         -- on/off, kept in wifi (true/false)
  <checkbox label="Agree" bind="agree"/>                     -- a checkbox, kept in agree
  <slider label="Size" bind="size" min="1" max="10"/>        -- a number from min to max, kept in size
  <select label="Color" bind="color" options="Red,Green,Blue"/> -- pick one option, kept in color
  <list label="Songs" bind="songs"/>                         -- a list of items; the user can pick one
  <button label="Queue" press="add email to songs"/>         -- adds the text in email to the list songs
  <button label="Skip" press="remove picked from songs"/>    -- removes the picked item from songs
  <button label="Hi" press="put 'Hi {email}' into note"/>    -- puts a text into note
The whole app is inside <app title="Title"> ... </app>. Containers: <row>, <column>, <group label="Title"> wrap the lines inside them.
Actions in press, separated by ;
  add 1 to X     subtract 1 from X     put V into X     add X to LIST     remove picked from LIST     toggle X
A name (like total or email) needs no declaration.

A small whole app looks like this:
```
<app title="My app">
  <row>
    <text label="Total: {total}"/>
    <button label="Go" press="add 1 to total"/>
  </row>
</app>
```
