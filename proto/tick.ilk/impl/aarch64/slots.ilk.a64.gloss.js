// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "4b0a3c814c14a49b",
 "by": "claude-opus-5-6",
 "corrected": 2,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Counting the slots being served",
 "story": [
  {"name": "A table of slots", "tells": "The field is a row of slots, each marked free, waiting or serving. This is the counting part of a bigger program that keeps those slots. Whoever calls it brings the row, says how many slots to check, and gives a place for the answer."},
  {"name": "Walk the row", "tells": "The count starts at zero. The walk goes from the first slot to the last, one at a time, and looks only at each slot's mark. If there are no slots to check, it goes straight to the answer."},
  {"name": "Count the serving ones", "tells": "A slot marked serving adds one to the count. Free, waiting or any other mark adds nothing."},
  {"name": "Hand over one number", "tells": "At the edge, after the last slot, the count is written where the caller asked. Which slots were serving is not kept, only how many."},
  {"name": "What is different afterwards", "tells": "There is one new number, the count, and the row of slots is untouched. The count can be taken again at any time. Whatever stood in the answer's place before is gone, with no return."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Sets the place in the table (x10) to zero, so reading begins at the first slot of the row the caller brought."},
  {"from": 1, "beat": 2, "says": "Sets the serving count (x11) and the slots visited (x12) to zero, so nothing left over from earlier work gets counted."},
  {"from": 3, "beat": 2, "says": "The edge: once the slots visited match the number asked for, in x2, the walk ends. Checking first makes an empty table safe."},
  {"from": 5, "beat": 2, "says": "Picks up this slot's mark, the only part of the slot that matters here; the other three numbers are never read."},
  {"from": 6, "beat": 2, "says": "Gets ready for the next slot: the 4 is how many numbers one slot holds, the 1 counts this slot as visited."},
  {"from": 8, "beat": 3, "says": "The 2 means serving. Any other mark goes back for the next slot uncounted; change this number to count another state."},
  {"from": 10, "beat": 3, "says": "Only serving slots get here: the count in x11 grows by one, then the walk goes round again."},
  {"from": 12, "beat": 4, "says": "Puts the finished count in the caller's chosen place, at x1, writing over whatever number was there."},
  {"from": 13, "beat": 5, "says": "Goes back to whoever called, with the table as it was; a fresh count means calling again."}
 ],
 "places": [
  {"place": "x0", "holds": "where the table of slots begins", "moves": "stays"},
  {"place": "x1", "holds": "where the answer must go", "moves": "stays"},
  {"place": "x2", "holds": "how many slots to check", "moves": "stays"},
  {"place": "x10", "holds": "the place in the table, counted in single numbers", "moves": "moves on four every slot"},
  {"place": "x11", "holds": "the count of serving slots", "moves": "goes up one for each serving slot"},
  {"place": "x12", "holds": "how many slots have been visited", "moves": "goes up one every slot"},
  {"place": "w13", "holds": "the mark of the slot being looked at", "moves": "replaced every slot"}
 ],
 "bites": [
  {"at": 5, "what": "If the table is shorter than the number given, this reads past its end: a wrong count, or a crash."},
  {"at": 10, "what": "Only the total grows. Which slots were serving is not kept, so finding them needs another walk."},
  {"at": 11, "what": "One slot per turn, free ones included. A table twice as long takes about twice as many turns."},
  {"at": 12, "what": "The number that was in the answer's place is lost for good."}
 ],
 "gaps": [
  "The table must really hold as many slots as the caller says, each four numbers long with its mark first.",
  "The number of slots must be zero or more and fill all of x2. A negative one would be taken as enormous.",
  "The answer's place must be writable and outside the table, or the write fails or damages a slot.",
  "Nothing else should change the marks during the walk, or the total may match no single moment."
 ],
 "export": "Scalar AArch64 leaf function that linearly scans n 16-byte records, counts those whose first 32-bit word equals 2, and stores the 32-bit count through x1; O(n) time, O(1) space, no syscalls.",
 "doubts": []
});
