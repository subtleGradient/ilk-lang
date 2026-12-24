// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "28e8d6d8e2f7ccda",
 "by": "claude-opus-5-6",
 "corrected": 7,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Reading a request, byte by byte",
 "story": [
  {"name": "A request comes in", "tells": "This is the reading part of a program that answers web requests. Someone's request has come in, whole or in part. With it comes a small note of how far the reading had got before."},
  {"name": "One byte at a time", "tells": "The bytes are taken in order, and each one updates the note. The edge is 16,384 bytes: past that, nothing more of the request is considered."},
  {"name": "Is it the front page?", "tells": "The opening is held against one stored line, the one that asks for the front page. One wrong byte marks the whole request as a miss, for good."},
  {"name": "Watching for the end", "tells": "A request ends with a blank line, which is two line ends in a row. If a request for the front page has ended and yet another byte follows, it is marked to be dropped."},
  {"name": "The note is put back", "tells": "The progress is written over the old note, so the next piece can carry on from there. The request's own words are not kept in it."},
  {"name": "One of four answers", "tells": "Whoever called gets one answer: keep waiting, serve the page, not found, or drop. The old note is gone, so the only return is a copy made beforehand."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Opens the note and splits it into its three facts: opening matched so far (x5), closeness to the end (x6), bytes counted (x7)."},
  {"from": 4, "beat": 1, "says": "Gets the stored opening line ready in x9 and starts this piece at its first byte, with x10 as the place marker."},
  {"from": 6, "beat": 2, "says": "Each turn starts here: take the next byte into w11, or leave for the answer when this piece is used up."},
  {"from": 10, "beat": 4, "says": "If the request had already ended, an extra byte turns a front-page request into a drop (5); a miss ignores it and stays a miss."},
  {"from": 16, "beat": 2, "says": "Skips the byte when the request is already marked for dropping, or when 16,384 bytes, the size limit, have been counted."},
  {"from": 20, "beat": 3, "says": "While fewer than 16 opening bytes have matched, holds this byte against the next expected one and moves the match on if they agree."},
  {"from": 27, "beat": 3, "says": "Leaves a complete match alone; anything else becomes 17, the mark for a miss, which no later byte can undo."},
  {"from": 29, "beat": 4, "says": "A line end is two bytes, and this handles the first (13): it begins the first line end, or the second if one just finished."},
  {"from": 37, "beat": 4, "says": "Handles the second byte of a line end (10), which counts only straight after the first; it asks which line end is being finished."},
  {"from": 43, "beat": 4, "says": "Any other byte, or a 10 out of place, sets the watch back to zero, so ordinary text never looks like the end."},
  {"from": 45, "beat": 4, "says": "Records one finished line end as 2, or two in a row as 4, which means the request has ended."},
  {"from": 48, "beat": 2, "says": "Counts this byte towards the 16,384 limit and goes round again for the next one."},
  {"from": 50, "beat": 5, "says": "Packs the three facts back into one number and writes it over the old note, so a later piece can carry on."},
  {"from": 53, "beat": 6, "says": "Begins with the answer drop (3) and keeps it if a byte arrived after a finished front-page request."},
  {"from": 56, "beat": 6, "says": "For a request that has ended, answers serve (1) if the whole opening matched, and not found (2) if it did not."},
  {"from": 63, "beat": 6, "says": "For an unfinished request, answers not found (2) once the 16,384 limit is reached; otherwise answers keep waiting (0)."},
  {"from": 67, "beat": 6, "says": "Hands the answer over in the place the caller gave for it, x1, and goes back to the caller."},
  {"from": 69, "beat": 3, "says": "The sixteen bytes a served request must start with, \"GET / HTTP/1.1\" plus a line end; another length also changes the 16s above."}
 ],
 "places": [
  {"place": "x0", "holds": "where the note of progress is kept", "moves": "stays; the note there is overwritten once, at the end"},
  {"place": "x2", "holds": "where this piece of the request begins", "moves": "stays"},
  {"place": "x3", "holds": "how many bytes are in this piece", "moves": "stays"},
  {"place": "x10", "holds": "how many bytes of this piece have been taken", "moves": "moves on one byte every turn"},
  {"place": "x5", "holds": "how much of the opening line has matched; 16 is all of it, 17 is a miss", "moves": "goes up one per matching byte, then stays at 16 or 17"},
  {"place": "x6", "holds": "how close the request is to its end; 4 is ended, 5 is drop", "moves": "climbs through the two line ends and falls to 0 on ordinary text"},
  {"place": "x7", "holds": "how many bytes of the request have been counted so far", "moves": "goes up one per byte considered, until the end or the 16,384 limit"},
  {"place": "x9", "holds": "where the stored opening line begins", "moves": "stays"},
  {"place": "x8", "holds": "the answer: 0 wait, 1 serve, 2 not found, 3 drop", "moves": "set only after the last byte"}
 ],
 "bites": [
  {"at": 14, "what": "One extra byte after a finished front-page request turns it into a drop, even if it was about to be served."},
  {"at": 17, "what": "Once a request is marked for dropping, every remaining byte is still visited and skipped, so a long piece costs time and changes nothing."},
  {"at": 19, "what": "A request that has not ended within 16,384 bytes is answered not found, even if its opening was right."},
  {"at": 28, "what": "The note keeps only that the opening was wrong. Which byte differed, and what was asked for instead, is not in it."}
 ],
 "gaps": [
  "The note must be all zeros at the start of each new request. An old note makes the new request carry on from the last one.",
  "The caller must really have as many bytes as it says. If not, stray memory is read as part of the request, or the program crashes.",
  "Each request needs its own note, and its pieces must come in order, with none missing or given twice.",
  "The note and the answer need two separate, writable places. If they share one, the answer wipes out the progress."
 ],
 "export": "A resumable, byte-at-a-time finite-state HTTP request parser that matches the fixed request line `GET / HTTP/1.1\\r\\n`, detects the `\\r\\n\\r\\n` header terminator under a 16384-byte cap, and returns a pending, serve, not-found or drop verdict, with its state packed into one u32.",
 "doubts": []
});
