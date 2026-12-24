// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "c3fc1f6227ae01c4",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Who may look at whom",
 "story": [
  {"name": "A text in pieces", "tells": "Someone brings a text cut into small pieces. Each piece comes with its position and its group: shared text, one of several options, or padding. This is the part that settles which pieces may look at which, before anything uses that."},
  {"name": "Filling up the row", "tells": "The text is copied into a working space and filled up with empty pieces to a full length. The empty pieces are marked as padding, so they are not taken for text."},
  {"name": "One piece looks out", "tells": "Each piece gets a turn as the one who looks. Its group and position are held still while all the pieces pass by, four at a time."},
  {"name": "Who may meet", "tells": "Shared text sees all the real text. An option sees the shared text and its own group, but not the other options. Padding sees only itself, and no other piece sees it."},
  {"name": "Near enough", "tells": "A second, stricter answer is made alongside the first. Here two pieces must also be at most 64 positions apart. A piece can always see itself."},
  {"name": "Two finished sheets", "tells": "Whoever asked now has two square sheets, one for the wide view and one for the near view. A zero means the two may meet, minus infinity means they may not. The text's own lists are untouched, but whatever stood in those squares before is gone, with no return."}
 ],
 "comments": [
  {"from": 0, "beat": 2, "says": "Measures one sheet row, then takes working space for two filled-up lists, rounded up so the stack stays properly aligned."},
  {"from": 5, "beat": 2, "says": "Gives each list its own part of that space, positions in x7 and groups in x8, and starts the count in x9 at the first piece."},
  {"from": 8, "beat": 1, "says": "Takes in what the caller brought, each real piece's position and group, by copying it, so the caller's own lists are only read."},
  {"from": 15, "beat": 2, "says": "Past the end of the text, puts in an empty piece with position 0 and group -1, the mark that later shuts it out."},
  {"from": 18, "beat": 2, "says": "Goes round again until the full length in x5 is reached, so later steps can always take four pieces."},
  {"from": 21, "beat": 6, "says": "Prepares the \"may not meet\" value, minus infinity, in v31, which every shut place on both sheets will get."},
  {"from": 23, "beat": 5, "says": "Sets the reach of the near view, in v30; change this 64 to let pieces see further or less far."},
  {"from": 24, "beat": 3, "says": "Numbers the first four passing pieces 0, 1, 2, 3, so a piece can later be recognised when it meets itself."},
  {"from": 31, "beat": 3, "says": "Keeps a 4 ready to move those numbers on to the next four pieces, and gives the first turn to the first piece."},
  {"from": 33, "beat": 3, "says": "Starts a new piece's turn by holding its group in v0, with two answers ready: is it real text, and is it shared?"},
  {"from": 40, "beat": 3, "says": "Holds the looking piece's position in v1 and its own number in v2, and sets the passing numbers back to the start."},
  {"from": 44, "beat": 3, "says": "Finds this piece's row on both sheets and goes back to the start of the lists, so everyone passes by again."},
  {"from": 50, "beat": 3, "says": "Brings up the next four pieces to be judged, their groups in v4 and their positions in v5."},
  {"from": 52, "beat": 4, "says": "Opens the view for any of three reasons: the other is shared, both have the same group, or the looker is shared."},
  {"from": 56, "beat": 4, "says": "Shuts it again if either one is padding; without this, padding would see other padding, and shared text would see padding."},
  {"from": 59, "beat": 4, "says": "Lets every piece see itself, even padding, so no row on the wide sheet is completely shut."},
  {"from": 61, "beat": 5, "says": "Measures how far apart the two positions are, in either direction, and keeps those within the reach in v30."},
  {"from": 64, "beat": 5, "says": "Keeps the piece's view of itself, then demands the wide answer too, so being near never opens what the groups have shut."},
  {"from": 66, "beat": 6, "says": "Turns the answers into numbers, zero for open and minus infinity for shut, and writes four places on each sheet."},
  {"from": 70, "beat": 3, "says": "Moves on four pieces and goes round again until the looking piece has met the whole row."},
  {"from": 74, "beat": 3, "says": "Hands the turn to the next piece, padding included, until every row of both sheets is written."},
  {"from": 77, "beat": 6, "says": "Gives the working space back and returns to whoever called, leaving the two sheets as the mark."}
 ],
 "places": [
  {"place": "x2", "holds": "the caller's list of positions", "moves": "stays, and is only read"},
  {"place": "x3", "holds": "the caller's list of groups: 0 shared, above 0 an option, below 0 padding", "moves": "stays, and is only read"},
  {"place": "x0", "holds": "the start of the wide sheet", "moves": "stays; the sheet fills row by row"},
  {"place": "x1", "holds": "the start of the near sheet", "moves": "stays; the sheet fills in step with the wide one"},
  {"place": "x5", "holds": "the full length after filling up, which is also the side of each square", "moves": "stays"},
  {"place": "x9", "holds": "the number of the piece being copied, later of the piece whose turn it is", "moves": "counts through the filling up, then starts again and moves on one piece per row"},
  {"place": "v30", "holds": "the reach of the near view, 64 positions", "moves": "stays"},
  {"place": "v6", "holds": "the wide answer for four pieces", "moves": "made new for every four pieces, then written out as zero or minus infinity"},
  {"place": "v5", "holds": "the four passing positions, which become the near answer", "moves": "turns from position to distance to answer, new for every four pieces"}
 ],
 "bites": [
  {"at": 4, "what": "Working space grows with the text, 8 bytes per piece, and nobody checks that there is room. A length far too large can crash the program."},
  {"at": 20, "what": "If the text is longer than the full length, the copying stops here. The remaining pieces are left out without a warning."},
  {"at": 63, "what": "A hard edge: at 64 positions apart two pieces may meet in the near view, at 65 they may not. Nothing fades in between."},
  {"at": 76, "what": "Every piece is checked against every other. Twice the length means about four times the work and four times the places to write."}
 ],
 "gaps": [
  "The full length must be a multiple of 4 and at least 4. Otherwise the last step reads and writes past the end of the row.",
  "Both sheets must have room for every row, and the row spacing must be at least the full length. Otherwise rows overwrite each other or land outside.",
  "Positions must be from 0 to below 2^30, as the author asks. Far outside that, the distance can come out wrong.",
  "The author says shared pieces see everything. The lines make one exception: they do not see padding."
 ],
 "export": "AArch64 NEON leaf routine that builds two additive Lq×Lq float32 attention masks (0 / -inf) from segment IDs and positions: a global mask and a local one limited to |Δpos| ≤ 64, with padded stack copies of the inputs and the diagonal always open.",
 "doubts": []
});
