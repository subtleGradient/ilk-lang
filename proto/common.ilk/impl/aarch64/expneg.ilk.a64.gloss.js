// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "e7d9fc2eb8f8867f",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Falling numbers become shares",
 "story": [
  {"name": "A list arrives", "tells": "Someone brings a list of numbers, all zero or below, and an empty list of the same length. This is one small part of two bigger calculations, softmax and GELU. They want each number turned into a share: 0 becomes 1, -1 becomes about 0.37, and further down the share shrinks towards nothing."},
  {"name": "Four step onto the floor", "tells": "The numbers are picked up four at a time. Any number below about -87.34 is lifted to that floor, and how far below it was is lost."},
  {"name": "Halvings and a remainder", "tells": "Each number is split in two. One part says how many times 1 must be halved, and the other is a small remainder, less than half a halving either way."},
  {"name": "The remainder becomes a factor", "tells": "A short sum turns the small remainder into a factor close to 1. The sum is short because the remainder is small, so the answer is very close but not exact."},
  {"name": "Halve and set down", "tells": "The factor is halved as many times as was counted. Four finished shares are set down in the new list, and the current goes round again until the list is used up."},
  {"name": "A second list", "tells": "The mark is a full list of shares, in the same order as the numbers. The first list is still there if the new one was given its own space, and that is the return. From the shares alone, numbers that were below the floor cannot be had again."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "If the list is empty, leave at once, so nothing is read or written that nobody brought."},
  {"from": 1, "beat": 1, "says": "Lay out the twelve stored numbers once, each copied four times, so every group of four can use them without fetching them again."},
  {"from": 14, "beat": 2, "says": "Each turn starts here: pick up the next four numbers and move the reading place on, so none is skipped or repeated."},
  {"from": 15, "beat": 2, "says": "Lift anything too low to the floor, in v26; without this, the halving step at the end would produce nonsense."},
  {"from": 16, "beat": 3, "says": "Count the halvings, in v1, and round to the nearest whole one, so that what remains is as small as possible."},
  {"from": 18, "beat": 3, "says": "Take those halvings away in two steps, a coarse one and a fine one, so the small remainder, in v0, keeps its detail."},
  {"from": 20, "beat": 4, "says": "Begin the short sum with its smallest corrections, which only matter for the last digits of the share."},
  {"from": 24, "beat": 4, "says": "Fold in the larger corrections one by one; each mixes the sum so far with the remainder and adds the next stored number."},
  {"from": 30, "beat": 4, "says": "Add the biggest pieces last, the remainder and then 1, so little is lost to rounding; the factor is now in v2."},
  {"from": 34, "beat": 5, "says": "Turn the count of halvings into a real multiplier by writing it straight into the part of a number that holds its scale."},
  {"from": 37, "beat": 5, "says": "Bring the two parts together: the factor, halved as often as counted, is the finished share."},
  {"from": 38, "beat": 5, "says": "Set four shares down in the new list and move the writing place on, keeping the order of the first list."},
  {"from": 39, "beat": 5, "says": "Take four off the count still to do, in x2, and go round again while any are left."},
  {"from": 41, "beat": 6, "says": "Hand back to whoever called; the new list is full, and an empty list comes straight here."},
  {"from": 42, "beat": 3, "says": "Halvings per unit: this number turns a distance below zero into a count of halvings."},
  {"from": 43, "beat": 3, "says": "The size of one halving, stored as a coarse part and a fine correction; change one alone and every remainder drifts."},
  {"from": 45, "beat": 4, "says": "The six weights of the short sum, smallest first; they set how closely the shares follow the true curve."},
  {"from": 51, "beat": 4, "says": "The 1 that the sum is built around, so an input of 0 gives a share of exactly 1."},
  {"from": 52, "beat": 2, "says": "The floor. Raise it to stop the shares shrinking sooner; lower it and the halving step breaks."},
  {"from": 53, "beat": 5, "says": "The offset, 127, that this number format adds to its scale; it belongs to the format and is not a setting."}
 ],
 "places": [
  {"place": "x1", "holds": "where the next four numbers are read", "moves": "moves on four numbers every turn"},
  {"place": "x0", "holds": "where the next four shares are written", "moves": "moves on four numbers every turn"},
  {"place": "x2", "holds": "how many numbers are still to do", "moves": "drops by four every turn"},
  {"place": "v0", "holds": "the four in hand: first the numbers, then their remainders, then the finished shares", "moves": "refilled every turn"},
  {"place": "v1", "holds": "the count of halvings, then the multiplier made from it", "moves": "worked out afresh every turn"},
  {"place": "v2 and v3", "holds": "the short sum as it grows into the factor", "moves": "rebuilt every turn, passing the sum back and forth"},
  {"place": "v26", "holds": "the floor, about -87.34", "moves": "stays"},
  {"place": "v16 to v25, and v27", "holds": "the other stored numbers: halving sizes, weights, the 1 and the offset", "moves": "stays"},
  {"place": "L3", "holds": "the twelve stored numbers kept with the program", "moves": "stays"}
 ],
 "bites": [
  {"at": 15, "what": "Everything below about -87.34 comes out as the same tiny share, about 1.2e-38. It never reaches zero, and the differences down there are lost for good."},
  {"at": 36, "what": "There is an edge at the top too. Inputs far above zero, from about 88 up, run out of room for the scale and give wrong results without warning."},
  {"at": 38, "what": "Four shares are always written. If the list length is not a multiple of four, the last turn writes past the end, over whatever is there, or crashes."}
 ],
 "gaps": [
  "The list length must be zero or a multiple of four. Only zero is checked.",
  "Every number should be zero or below, as the author asks. Nothing here tests it.",
  "Both lists must be real memory of the full length, the first readable and the second writable.",
  "The new list must not partly overlap the first. Using exactly the same space works, but the original numbers are then written over."
 ],
 "export": "AArch64 NEON leaf routine computing single-precision exp(max(x, -87.33654)) for x ≤ 0, four lanes per iteration, using two-part ln 2 range reduction, a degree-7 Horner polynomial with FMA, and exponent-bit scaling by 2^k; n must be a multiple of 4, with a contract tolerance of 2.5e-7 relative.",
 "doubts": []
});
