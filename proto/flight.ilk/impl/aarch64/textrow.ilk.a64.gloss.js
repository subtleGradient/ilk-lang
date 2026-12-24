// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "4871fb84d9dde8c6",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Fit to go as text",
 "story": [
  {"name": "A text arrives", "tells": "A piece of text is to be sent, and something must settle whether it goes as a text row. This check is that one small decision. It is handed the text and its length in bytes, the small pieces text is stored in."},
  {"name": "Short texts turned away", "tells": "A text row needs at least 1024 units of length. Most characters are one unit; those stored in four bytes, such as emoji, are two. A text under 1024 bytes can't reach that, so the answer is no before any of it is read."},
  {"name": "Looking for broken halves", "tells": "Some characters can be written as two halves that belong together. The check walks the text from the start, looking for a half without its partner. The first one it finds ends the walk, and the whole text gets a no."},
  {"name": "Long texts pass uncounted", "tells": "A unit never takes more than three bytes. So a text of 3072 bytes or more is surely long enough, and it gets its yes without a count."},
  {"name": "Counting the middle lengths", "tells": "Between those two edges, the byte length doesn't settle it. The check goes through the text a second time. It tallies the bytes that only continue a character, and the characters that count double."},
  {"name": "The tallies become a length", "tells": "The tallies are added up and used to correct the byte length. The result is the true length in units, and it is held against 1024."},
  {"name": "One yes or no", "tells": "The mark is a single answer: yes, send it as a text row, or no. A no doesn't say whether the text was too short or broken. The text was only read, so it is still there exactly as it came."}
 ],
 "comments": [
  {"from": 0, "beat": 2, "says": "1024 is the shortest length allowed; fewer bytes can never make 1024 units, so such a text gets its no without being read."},
  {"from": 2, "beat": 1, "says": "Marks where the text ends, in x4, so that no later step reads past what was handed over."},
  {"from": 3, "beat": 3, "says": "Starts the walk at the first byte and sets out the warning sign, 237: the byte that every broken half begins with."},
  {"from": 6, "beat": 3, "says": "Each round of the walk starts here, checking that 16 bytes remain, so the wide look never reaches beyond the end."},
  {"from": 9, "beat": 3, "says": "Looks at 16 bytes in one go for the warning sign, so that a long text doesn't have to be searched byte by byte."},
  {"from": 14, "beat": 3, "says": "No warning sign among these 16, so the walk steps over all of them and goes round again."},
  {"from": 16, "beat": 3, "says": "A warning sign is somewhere in these 16; this finds the first one and moves the walk, in x5, exactly onto it."},
  {"from": 21, "beat": 3, "says": "The last few bytes, fewer than 16, are searched singly; when none are left, the text has no broken half."},
  {"from": 27, "beat": 3, "says": "The warning sign alone proves nothing, so the walk moves to the byte after it, unless the text ends there."},
  {"from": 30, "beat": 3, "says": "The next byte decides: 160 to 191 means a broken half and a no; anything else is a sound character, and the walk continues."},
  {"from": 35, "beat": 4, "says": "3072 is three times 1024, the length that needs no count; if you change the 1024 on lines 0 and 88, change this too."},
  {"from": 38, "beat": 5, "says": "Sets two rows of 16 small tallies to zero: v6 for continuing bytes, v7 for characters that count double."},
  {"from": 40, "beat": 5, "says": "Sets out the patterns that identify both kinds of byte, returns to the start of the text, and clears a tally for leftovers, x9."},
  {"from": 48, "beat": 5, "says": "Each round of the count starts here, going on only while a full 16 bytes remain."},
  {"from": 51, "beat": 5, "says": "Tallies the bytes that only continue a character, because they add to the byte length but not to the length in units."},
  {"from": 55, "beat": 5, "says": "Tallies the first bytes of four-byte characters, because each of those counts as two units; then moves on 16 bytes."},
  {"from": 60, "beat": 5, "says": "The leftover bytes at the end are counted singly; one that only continues a character takes one off the correction in x9."},
  {"from": 66, "beat": 5, "says": "A leftover byte that begins a four-byte character adds one to the correction, for its second unit."},
  {"from": 70, "beat": 5, "says": "Moves on to the next leftover byte and goes round again until none remain."},
  {"from": 73, "beat": 6, "says": "Borrows 32 bytes of scratch memory and lays both rows of tallies there, so they can be picked up one at a time."},
  {"from": 78, "beat": 6, "says": "Goes through the 16 pairs of tallies, taking off the continuing bytes and adding the double characters, until one correction remains."},
  {"from": 86, "beat": 6, "says": "Gives the scratch memory back, adds the byte length to get the true length in units, and turns away anything under 1024."},
  {"from": 90, "beat": 7, "says": "The yes: the text is long enough and has no broken half, so whoever called gets a 1."},
  {"from": 92, "beat": 7, "says": "The single no, shared by every refusal: too few bytes, a broken half, or too few units."}
 ],
 "places": [
  {"place": "x0", "holds": "Where the text begins; at the end, the answer", "moves": "Stays until the last step, then becomes 1 or 0"},
  {"place": "x1", "holds": "The length of the text in bytes", "moves": "Stays"},
  {"place": "x4", "holds": "The edge where the text ends", "moves": "Stays once set"},
  {"place": "x5", "holds": "The current position in the text", "moves": "Moves on by 16 bytes or fewer; returns to the start for the count, then steps through the tallies"},
  {"place": "v0", "holds": "The 16 bytes being looked at", "moves": "Refilled every wide round"},
  {"place": "v16", "holds": "The warning sign, 237, sixteen times over", "moves": "Stays"},
  {"place": "v6", "holds": "Sixteen tallies of bytes that only continue a character", "moves": "Each grows by at most one per round"},
  {"place": "v7", "holds": "Sixteen tallies of characters that count double", "moves": "Each grows by at most one per round"},
  {"place": "x9", "holds": "The correction from bytes to units", "moves": "Starts at zero, goes up and down, and ends as the length in units"}
 ],
 "bites": [
  {"at": 16, "what": "Slow step: every 237 stops the wide stride, even in a sound character. Some Korean syllables begin with it, so text full of them is searched more slowly."},
  {"at": 33, "what": "One broken half anywhere refuses the whole text, however long and sound the rest is."},
  {"at": 54, "what": "Each tally has its edge at 255. Today it reaches 191 at most. Raise the 3072 on line 35 above 4096 and tallies can wrap, giving wrong lengths."},
  {"at": 92, "what": "The reason for a no is lost for good. Too short and broken look the same to whoever called."}
 ],
 "gaps": [
  "The length handed over must be the true one. If it is too large, the check reads memory beyond the text, which can crash.",
  "The text must already be well-formed WTF-8, the byte format the author names. Other damage is not reported, and it can make the count wrong.",
  "There must be 32 free bytes of stack, the scratch memory. The author's note above the lines says 16, but the lines and the contract say 32.",
  "The unit limit is written on lines 0 and 88, and three times that limit on line 35. Nothing checks that the three still agree after a change."
 ],
 "export": "Leaf AArch64 NEON predicate over a WTF-8 buffer: returns 1 if it contains no lone surrogate (ED A0..BF) and is at least 1024 UTF-16 code units long, else 0, with length early-outs below 1024 and from 3072 bytes, and per-lane byte counters in between.",
 "doubts": []
});
