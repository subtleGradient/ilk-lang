// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "1f0b0f015813284d",
 "by": "claude-opus-5-6",
 "corrected": 1,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Each number keeps its share",
 "story": [
  {"name": "A row arrives", "tells": "Whoever calls this brings a row of numbers, a place for the answers, and a count. It is one small part of a bigger calculation called geglu, set apart so it can be checked on every input. An empty row ends the visit at once."},
  {"name": "The fixed numbers come out", "tells": "Before any work starts, a small set of stored numbers is laid out. They hold still for the whole run, and every answer leans on them."},
  {"name": "Four at a time, unsigned", "tells": "The row is taken up four numbers at a time. For each one, the sign is set aside and only its distance from zero is used."},
  {"name": "Distance becomes a tail", "tells": "Each distance is turned into a tail: a number that is 1 at zero and shrinks very fast further out. Very far out, a floor stops the main shrinking step before it breaks."},
  {"name": "The sign decides the share", "tells": "Now the sign counts again. A negative number keeps half its tail, so far below zero almost nothing is left. A positive number keeps all but half its tail, so far above zero it comes through whole."},
  {"name": "A new row stands", "tells": "The answers are set down in the same order, and the current goes on until the count runs out. The old row is still there if the answers went elsewhere. From the answers alone there is no sure return, because two different negative numbers can give the same answer."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "An empty row leaves here, before anything is read or written."},
  {"from": 1, "beat": 2, "says": "Lays out three numbers that will split the shrinking into whole halvings and a small remainder."},
  {"from": 5, "beat": 2, "says": "Lays out six numbers, in v19 to v24, that will work out the small remainder accurately."},
  {"from": 11, "beat": 2, "says": "Lays out the plain 1, the floor in v26, and the offset 127 used to build powers of two."},
  {"from": 14, "beat": 2, "says": "Lays out the last twelve: ten that shape the tail, then a half and the distance scale."},
  {"from": 16, "beat": 3, "says": "Each turn starts here: the next four numbers are picked up into v0, which keeps their signs for later."},
  {"from": 17, "beat": 3, "says": "Drops the sign and rescales by 0.7071, so v2 holds the distance in the units the tail formula expects."},
  {"from": 19, "beat": 4, "says": "Squeezes any distance, however large, into a fraction from 1 down to 0, in v6, so one formula can serve them all."},
  {"from": 22, "beat": 4, "says": "Folds in the ten shaping numbers one by one, bending the curve until it closely follows the true tail."},
  {"from": 40, "beat": 4, "says": "Takes away the distance squared; this is what makes the tail shrink so fast further out."},
  {"from": 41, "beat": 4, "says": "Holds the value at the floor in v26; any lower and the power of two built below would come out wrong."},
  {"from": 42, "beat": 4, "says": "Splits the shrinking into whole halvings, in v4, and a small remainder, in v3, because each part is easy alone."},
  {"from": 46, "beat": 4, "says": "Works out the remainder's effect by folding in the six correction numbers, one after another."},
  {"from": 56, "beat": 4, "says": "Finishes the remainder's effect by adding back its largest pieces, the remainder itself and 1, last, to protect the fine detail."},
  {"from": 60, "beat": 4, "says": "Builds the whole halvings directly as a power of two, then joins them to the remainder's effect."},
  {"from": 64, "beat": 4, "says": "Multiplies by the fraction in v6, which completes the tail in v3."},
  {"from": 65, "beat": 5, "says": "Prepares the answer for positive numbers: 2 minus the tail, which is still double the share they keep."},
  {"from": 67, "beat": 5, "says": "Looks at the original sign: numbers below zero take the tail instead, and all others keep 2 minus the tail."},
  {"from": 69, "beat": 5, "says": "Halves the original number and multiplies, so each number ends up with its proper share of itself."},
  {"from": 71, "beat": 6, "says": "Sets four answers down in the new row and moves the writing place on by four."},
  {"from": 72, "beat": 6, "says": "Takes four off the count and goes round again while any remain."},
  {"from": 74, "beat": 6, "says": "Hands control back to the caller; the answers are already in place."},
  {"from": 75, "beat": 2, "says": "The splitting numbers: halvings per unit, then the size of one halving in two parts, so less detail is lost."},
  {"from": 78, "beat": 2, "says": "The six correction numbers for the remainder; they work as a set, so changing one spoils the accuracy of the tail."},
  {"from": 84, "beat": 2, "says": "The plain 1, used in the fraction, in the remainder, and doubled to make the 2 for positive numbers."},
  {"from": 85, "beat": 4, "says": "The floor, then the offset 127: they belong together, since the floor keeps the built power of two valid."},
  {"from": 87, "beat": 4, "says": "The ten shaping numbers for the tail, a fitted set; change them only together."},
  {"from": 97, "beat": 5, "says": "The half does two jobs: it shapes the fraction and halves the final share, so changing it moves both."},
  {"from": 98, "beat": 3, "says": "The distance scale: a larger number makes the change from almost nothing to whole more sudden, a smaller one makes it gentler."}
 ],
 "places": [
  {"place": "x0", "holds": "where the next answers go", "moves": "moves on four numbers every turn"},
  {"place": "x1", "holds": "where the next inputs are read", "moves": "moves on four numbers every turn"},
  {"place": "x2", "holds": "how many numbers are left", "moves": "drops by four every turn"},
  {"place": "v0", "holds": "the four numbers in hand, signs included", "moves": "filled every turn, then replaced by the four answers"},
  {"place": "v2", "holds": "the distance from zero, rescaled", "moves": "later becomes 2 minus the tail, then the version the sign picked"},
  {"place": "v3", "holds": "the tail as it is being built", "moves": "rebuilt every turn; finished at line 64"},
  {"place": "v6", "holds": "the distance squeezed into a fraction from 1 to 0", "moves": "worked out afresh every turn"},
  {"place": "v16 to v27", "holds": "numbers for the shrinking step, with the 1, the floor and the offset", "moves": "stays"},
  {"place": "v28 to v30", "holds": "the ten shaping numbers, the half and the distance scale", "moves": "stays"}
 ],
 "bites": [
  {"at": 21, "what": "A slow step: dividing takes longer than multiplying or adding, and every group of four pays for it."},
  {"at": 40, "what": "Far below zero, squaring the distance costs fine detail. The author puts the relative error near 3 parts in a million at minus 11."},
  {"at": 41, "what": "Below about minus 13 the floor takes over. Answers stay a tiny amount below zero instead of following the true curve, until roughly minus 47 million. Beyond that the tail is too small to store, and the answer is exactly zero."},
  {"at": 70, "what": "The original number is replaced by its share. Two different negative numbers can give the same answer, so the answer alone cannot lead back."}
 ],
 "gaps": [
  "The count must be zero or a positive multiple of four. Otherwise the last turn reads and writes past the end of the rows.",
  "Both rows must be real memory with room for the full count. Nothing here checks that.",
  "The answers may go exactly over the inputs, or somewhere fully apart. If they start partway into the input row, they can overwrite numbers not yet read.",
  "No input should be minus infinity. It gives an answer that is not a number, where the true curve gives zero."
 ],
 "export": "An AArch64 NEON leaf kernel computing exact-form (erf-based) GELU elementwise on float32, four lanes per iteration, as 0.5·x·erfc(−x/√2), using the Numerical Recipes erfcc approximation with an inlined, range-reduced polynomial exp clamped at −87.34; n must be a multiple of 4.",
 "doubts": []
});
