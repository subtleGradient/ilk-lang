// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "f361e247010b229f",
 "by": "claude-opus-5-6",
 "corrected": 4,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Turning position into tokens",
 "story": [
  {"name": "Tokens without a place", "tells": "A model compares pieces of text, called tokens, through queries and keys: lists of feature numbers, one list per token. This small part tells each list where its token sits. If the positions it is given were wrong, one of several options could count as \"first\" when none should."},
  {"name": "Two features pair up", "tells": "The caller brings a table with 512 rows of features and one column per token. The rows fall into eight groups of 64. In each group, a row in the first half is paired with the row 32 further down."},
  {"name": "Each pair turns", "tells": "Think of the two features as the two coordinates of a point on a sheet of paper. The point is turned around the centre by an angle that belongs to that token's position and that pair. Eight tokens turn at once."},
  {"name": "New over old", "tells": "The turned pair is written back exactly where the old pair lay. Then the next eight tokens follow, until the last token is covered."},
  {"name": "All pairs, all groups", "tells": "The same happens for all 32 pairs, and then for all eight groups. Every group uses the same angles, so a token has the same position in each."},
  {"name": "Position is now inside", "tells": "Every token's features now carry its position, and the old numbers are gone. No copy is kept. If the angles were true ones, turning by the opposite angles brings the old numbers back, except for tiny rounding."}
 ],
 "comments": [
  {"from": 0, "beat": 2, "says": "Turns the row width, in x4, from a count of numbers into bytes, so every later step lands on the start of a row."},
  {"from": 1, "beat": 2, "says": "Starts with the first of the eight groups; x6 remembers which group is being turned."},
  {"from": 2, "beat": 2, "says": "Each new group begins again at its first pair, so it also begins again at the first row of angles."},
  {"from": 3, "beat": 2, "says": "Finds the two partner rows: the first in x8, the second 32 rows further down in x9. The shift by 6 means 64 rows per group."},
  {"from": 7, "beat": 2, "says": "Finds this pair's cosines and sines. Only the pair number counts here, not the group, so all groups share the same angles."},
  {"from": 10, "beat": 3, "says": "Starts at the first token of the row; x12 counts how many tokens are done."},
  {"from": 11, "beat": 3, "says": "Picks up both features for eight tokens before anything is overwritten, because each new feature needs both old ones."},
  {"from": 13, "beat": 1, "says": "Brings the cosine and sine for the same eight tokens. This is where position enters; the tables decide it, not this code."},
  {"from": 15, "beat": 3, "says": "Makes the turned first feature: first times cosine, minus second times sine. Swapping this minus with the later plus would turn the other way."},
  {"from": 19, "beat": 3, "says": "Makes the turned second feature: second times cosine, plus first times sine. Together with the first, this completes the turn."},
  {"from": 23, "beat": 4, "says": "Lays the turned pair over the old one and moves on. From here the old numbers exist nowhere in the table."},
  {"from": 25, "beat": 4, "says": "Counts eight more tokens and goes round again until the token count in x3 is reached; a last incomplete eight is still turned whole."},
  {"from": 28, "beat": 5, "says": "Moves to the next pair. The 32 is the number of pairs per group, and must match the distance between partners."},
  {"from": 31, "beat": 5, "says": "Moves to the next group. The 8 is the number of groups; with 64 rows each, it covers all 512."},
  {"from": 34, "beat": 6, "says": "Hands control back. The caller's own table is the result, now with position in it; there is no separate output."}
 ],
 "places": [
  {"place": "x8", "holds": "where the first feature of the pair is read and written", "moves": "moves on eight tokens every turn; set anew for each pair"},
  {"place": "x9", "holds": "where the second feature lies, 32 rows below the first", "moves": "moves in step with x8"},
  {"place": "x11", "holds": "where the cosines for this pair are read", "moves": "moves on eight tokens every turn; back to the first row for each group"},
  {"place": "x10", "holds": "where the sines for this pair are read", "moves": "moves in step with x11"},
  {"place": "x12", "holds": "how many tokens of this row pair are done", "moves": "grows by eight every turn; back to 0 for each pair"},
  {"place": "x7", "holds": "which of the 32 pairs is being turned", "moves": "grows by one after each full row pair; back to 0 for each group"},
  {"place": "x6", "holds": "which of the eight groups is being turned", "moves": "grows by one after 32 pairs"},
  {"place": "x3", "holds": "how many tokens there are", "moves": "stays"},
  {"place": "x4", "holds": "the width of one row, padding included", "moves": "becomes bytes at the start, then stays"}
 ],
 "bites": [
  {"at": 23, "what": "The old features are overwritten. Anyone who still needs them must copy the table first."},
  {"at": 27, "what": "Work goes in whole eights. With 33 tokens, 40 columns are turned, so whatever lies in the seven extra columns changes too."},
  {"at": 13, "what": "The angles are read from memory again for each of the eight groups, so the same tables are fetched eight times."}
 ],
 "gaps": [
  "The feature, cosine and sine tables must all have the same row width, with room up to the next multiple of eight. Otherwise wrong angles are used, or the last eight can spill into the next row or past a table's end, giving wrong numbers or a crash.",
  "The feature table must not share memory with the cosine or sine table. If it does, writing turned features changes angles that are still to be read, and the result is spoiled without warning.",
  "The cosines and sines must be true partners from one angle. If not, features are stretched or shrunk as well as turned, and nothing warns. Restarting every option at the same position must already be in the angle tables. These lines know nothing about options.",
  "There must be at least one token. With zero, the first eight columns are still turned."
 ],
 "export": "In-place rotary position embedding (RoPE) on a row-major 512 × ld float32 matrix: 8 groups of 64 rows, half-split pairing (i, i+32), shared precomputed cos/sin tables, NEON-vectorised at 8 columns per iteration with fused multiply-add.",
 "doubts": []
});
