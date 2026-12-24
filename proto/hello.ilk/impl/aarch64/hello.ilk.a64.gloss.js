// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "36eb4cd3c4e1c741",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "A greeting, copied and counted",
 "story": [
  {"name": "A space is offered", "tells": "Someone's program needs a greeting and brings an empty space, 16 characters wide, to put it in. The greeting, \"Hello, world!\" and a line break, is already stored with this small piece of code."},
  {"name": "The greeting is copied", "tells": "The whole greeting is picked up in one go and set down in the space in one go. The stored original stays as it was."},
  {"name": "The length is reported", "tells": "The space has 16 places, but the greeting fills only 14. So the number 14 is handed back, to say where the text ends."},
  {"name": "The greeting is theirs", "tells": "The caller now has the greeting in its own space and can show it or pass it on; nothing appears on a screen here. Whatever was in those 16 places before is gone, and there is no return unless the caller kept a copy."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "The caller's space is already known, in x0; this finds the other end of the copy, the stored greeting, and keeps its place in x9."},
  {"from": 1, "beat": 2, "says": "Lifts the whole greeting into v0 at once, so no turn-by-turn copying is needed; this works because it fits in 16 places."},
  {"from": 2, "beat": 2, "says": "Puts the greeting into the caller's space; this is the moment the old contents are lost, all 16 places of them."},
  {"from": 3, "beat": 3, "says": "Reports 14, the length of the real text, so the caller can leave out the two empty places; change it whenever the greeting's length changes."},
  {"from": 4, "beat": 4, "says": "Gives control back to the caller, with the greeting in its space and the length in x0; it also stops the stored text being run as instructions."},
  {"from": 5, "beat": 2, "says": "The greeting itself, four characters per line, ending in a line break and two empty places; change these numbers to say something else."}
 ],
 "places": [
  {"place": "x0", "holds": "First where the caller's space is, then the length of the greeting.", "moves": "Changes once, near the end, from the location to 14."},
  {"place": "x9", "holds": "Where the stored greeting is.", "moves": "Set once, then stays."},
  {"place": "v0", "holds": "The whole greeting, 16 places side by side, on its way across.", "moves": "Filled once, then stays."},
  {"place": "L1", "holds": "The stored greeting: 14 characters and two empty places.", "moves": "Stays."}
 ],
 "bites": [
  {"at": 2, "what": "All 16 places are overwritten, though only 14 are reported. Anything kept in the last two is replaced by zeros."},
  {"at": 3, "what": "The 14 is fixed, not counted. If the text changes and this does not, the greeting is cut short or carries extra characters."},
  {"at": 8, "what": "The edge is 16 characters, so there is slack for only two more. Anything longer is left behind unless the copying lines change too."}
 ],
 "gaps": [
  "The space must have room for 16 characters, not just 14. With less, whatever lies next to it is overwritten, or the program crashes.",
  "The location in x0 must be a real place that may be written to. It is not checked, and a wrong one can crash the program or damage other data.",
  "The caller must use the reported length to find the end of the text. The two zeros after it are not part of the greeting.",
  "The caller must not need what was in x9 and v0 before; both are overwritten and not put back."
 ],
 "export": "AArch64 leaf function that copies a 16-byte, zero-padded ASCII literal (\\\"Hello, world!\\\\n\\\") from a PC-relative constant to the buffer at x0 with one NEON load/store pair, and returns the length 14 in x0.",
 "doubts": []
});
