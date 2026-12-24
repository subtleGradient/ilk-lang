// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "1b72a6ee5a7e0aa2",
 "by": "claude-opus-5-6",
 "corrected": 1,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Chosen columns, side by side",
 "story": [
  {"name": "A table and a list", "tells": "Someone brings a wide table of numbers and a short list saying which columns they want. They also bring an empty table for the result. If there are no rows, nothing happens."},
  {"name": "Find the row", "tells": "The work goes one row at a time, from the top. For each row, it finds where that row begins in the wide table and where it begins in the new one."},
  {"name": "Pick the listed columns", "tells": "It goes down the list. Each number it names is copied, exactly as it is, into the next free spot of the new row, so the chosen columns end up side by side."},
  {"name": "Fill the rest with zeros", "tells": "The new row may be wider than the list is long. Every spot left over is set to zero, so nothing old shows through."},
  {"name": "The chosen columns remain", "tells": "After the last row, the new table holds only the chosen columns, then zeros. The wide table is untouched, so the choice can be made again. Whatever was in the new table before is gone."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Start at the top row, and leave at once if the row count, in x3, says there is nothing to copy."},
  {"from": 3, "beat": 2, "says": "Find where this row begins in the new table, kept in x9; the width in x6 sets how far apart its rows sit."},
  {"from": 5, "beat": 2, "says": "Find where the same row begins in the wide table, kept in x10; that table has its own width, in x5."},
  {"from": 7, "beat": 3, "says": "Go back to the first spot of the row, so every row reads the list from its beginning."},
  {"from": 8, "beat": 3, "says": "Check for the edge of the list: once all the wanted columns, counted in x4, are copied, move on to the zeros."},
  {"from": 10, "beat": 3, "says": "Ask the list which column comes next; this number alone decides what is picked, and nobody checks that it is inside the table."},
  {"from": 11, "beat": 3, "says": "Fetch the number from that column and put it in the next free spot, bit for bit, so nothing is rounded."},
  {"from": 13, "beat": 3, "says": "Step to the next spot and the next list entry together; this keeps the chosen columns in the order of the list."},
  {"from": 15, "beat": 4, "says": "Check for the edge of the new row: carry on from where the copying stopped, and finish when the full width is reached."},
  {"from": 17, "beat": 4, "says": "Put a zero in this leftover spot and go round again; without it, old contents would sit beside the chosen columns."},
  {"from": 20, "beat": 2, "says": "Move down one row and go round again while rows remain; the same list is used for every row."},
  {"from": 23, "beat": 5, "says": "Hand back to whoever called: the new table is full, and the wide table and the list are as they were."}
 ],
 "places": [
  {"place": "x0", "holds": "where the new table begins", "moves": "stays"},
  {"place": "x1", "holds": "where the wide table begins", "moves": "stays"},
  {"place": "x2", "holds": "where the list of wanted columns begins", "moves": "stays"},
  {"place": "x4", "holds": "how many columns are wanted", "moves": "stays"},
  {"place": "x6", "holds": "the full width of a new row, zeros included", "moves": "stays"},
  {"place": "x7", "holds": "which row is being worked on", "moves": "moves down one after each finished row"},
  {"place": "x9, x10", "holds": "where the current row begins in the new table and in the wide one", "moves": "both are worked out afresh for every row"},
  {"place": "x11", "holds": "which spot in the new row is next", "moves": "moves on one with every copy or zero, back to the start each row"},
  {"place": "w12", "holds": "first the column number, then the number found there", "moves": "changes twice for every number copied"}
 ],
 "bites": [
  {"at": 10, "what": "A column number outside the table is not caught: a wrong number may be copied without warning, or the program may crash."},
  {"at": 12, "what": "Whatever stood in the new table is overwritten for good."},
  {"at": 14, "what": "Numbers are copied one at a time, and the list is read again for every row, so the wait grows with rows times columns."}
 ],
 "gaps": [
  "Every number in the list must be zero or more and smaller than the wide table's width.",
  "The new table must have room for all its rows at full width, and that width must be at least as long as the list. Otherwise copies spill into the next row or past the end.",
  "The new table must not share space with the wide table or the list, or numbers could be overwritten before they are read.",
  "Every number in both tables and in the list must take four bytes, and the row count and widths must be true."
 ],
 "export": "Scalar AArch64 leaf routine that gathers n indexed columns from a row-major matrix of 32-bit elements into a row-major output with stride ldy, zero-padding columns n to ldy, with no bounds checks on the indices.",
 "doubts": [
  "gaps: The count of wanted columns in x4 must be true as well, and this is not said: if it is larger than the real list, line 10 reads past the end of the list and uses whatever is there as column numbers, which can copy wrong numbers or crash."
 ]
});
