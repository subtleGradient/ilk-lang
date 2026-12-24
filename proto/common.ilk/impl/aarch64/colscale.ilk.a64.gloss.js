// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "9ba2928f79984416",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Each query gets its share",
 "story": [
  {"name": "A table and a list", "tells": "This is the last step of a softmax, the larger calculation that turns raw scores into shares of a whole. Whoever calls it brings a table of mixed values, with one column for each query, and a list with one scale number per query. Each scale number is 1 divided by that query's sum, worked out beforehand; if this step went wrong, the mixed values would have the wrong size."},
  {"name": "A row is opened", "tells": "The work goes one row at a time. Each row holds one value for every query, so the list of scale numbers is read from its beginning again for each row."},
  {"name": "Sixteen queries at once", "tells": "Sixteen values are picked up together with the sixteen scale numbers that belong to them. Each value is multiplied by its own query's number, and no query touches another."},
  {"name": "Written over the old", "tells": "The scaled values go back into the same spots they came from. The unscaled ones are lost at that moment."},
  {"name": "Along, then down", "tells": "The current runs along the row in steps of sixteen until every query is covered. Then it drops to the next row, until the last one is done."},
  {"name": "The table is scaled", "tells": "The mark: every query's values now carry that query's scale, in the same table. The list is unchanged. There is no exact return; dividing by the list gets close, unless a scale number was zero, so keep a copy if the old values matter."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Turns the row width, in x4, from a count of values into a distance in memory, at 4 bytes per value, so rows can be found."},
  {"from": 1, "beat": 1, "says": "Sets the row counter, in x5, to the first row, so the work starts at the top of the table."},
  {"from": 2, "beat": 2, "says": "Finds where this row begins, in x6; row width is used here, so spare room at the end of each row is stepped over."},
  {"from": 4, "beat": 2, "says": "Goes back to the first scale number and the first query; without this, the second row would be scaled by numbers beyond the list's end."},
  {"from": 6, "beat": 3, "says": "Picks up sixteen values, in v0 to v3, and their sixteen scale numbers, in v4 to v7, so each value meets its own query's number."},
  {"from": 8, "beat": 3, "says": "The one step that changes the values: each is multiplied by its query's 1/sum, four side by side, four times over."},
  {"from": 12, "beat": 4, "says": "Puts the sixteen scaled values back over the old ones and moves the place in the row, x6, on by 64 bytes."},
  {"from": 13, "beat": 5, "says": "Counts sixteen more queries done and goes round again while any remain; this 16 must match the sixteen values handled each turn."},
  {"from": 16, "beat": 5, "says": "Counts one row finished and goes back for the next, until the number of rows, in x2, is reached."},
  {"from": 19, "beat": 6, "says": "Hands control back to whoever called; nothing is reported, because the scaled table itself is the result."}
 ],
 "places": [
  {"place": "x0", "holds": "The start of the table of mixed values", "moves": "stays"},
  {"place": "x1", "holds": "The start of the list of scale numbers, one per query", "moves": "stays"},
  {"place": "x4", "holds": "The distance from one row to the next", "moves": "changes once at the start, from values to bytes, then stays"},
  {"place": "x5", "holds": "How many rows are finished", "moves": "goes up by one after every row"},
  {"place": "x6", "holds": "The current place in the table", "moves": "moves on sixteen values every turn, and is set afresh for each row"},
  {"place": "x7", "holds": "The current place in the list of scale numbers", "moves": "moves on sixteen numbers every turn, and returns to the start for each row"},
  {"place": "x8", "holds": "How many queries are covered in this row", "moves": "goes up by sixteen every turn, and returns to zero for each row"},
  {"place": "v0 to v3", "holds": "Sixteen values from the table, first unscaled, then scaled", "moves": "refilled every turn"},
  {"place": "v4 to v7", "holds": "The sixteen scale numbers that belong to those values", "moves": "refilled every turn"}
 ],
 "bites": [
  {"at": 6, "what": "It always takes sixteen values, even when fewer queries are left. Without slack at the end of the table, it can crash or touch someone else's numbers."},
  {"at": 8, "what": "Each result is rounded to fit, so a little fine detail is lost. A scale number of zero wipes that query's values out."},
  {"at": 12, "what": "The unscaled values are overwritten and no copy is kept. Running it twice by mistake scales everything twice."}
 ],
 "gaps": [
  "Every row, and the list too, must have room up to the next full sixteen queries. If rows are packed tighter, the start of the next row gets scaled an extra time.",
  "There must be at least one row and one query. The count is checked only after the work, so an empty table would still be changed.",
  "The scale numbers must already be 1 divided by each query's sum. A wrong, infinite or missing number goes straight into the table without warning.",
  "The list must lie apart from the table. If they overlap, scale numbers may be overwritten while still needed."
 ],
 "export": "In-place column-wise scaling of a row-major R × L float32 matrix with stride ld by a reciprocal-sum vector (softmax normalisation), as a NEON leaf routine processing 16 floats per iteration with no scalar tail, so columns are padded to a multiple of 16.",
 "doubts": []
});
