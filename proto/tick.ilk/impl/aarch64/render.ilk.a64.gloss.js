// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "37a78c9667cccb15",
 "by": "claude-opus-5-6",
 "corrected": 1,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "Time and count, ready to send",
 "story": [
  {"name": "Two numbers, one blank form", "tells": "This is the writing step for one tick, one small piece of text in a larger stream. Whoever calls it brings a time, a count and a space to write in. The program brings a blank form of its own."},
  {"name": "The form is copied", "tells": "The form is laid into the space. It is a tiny web page script with zeros where the time and the count belong. Whatever was in the space before is gone."},
  {"name": "The time goes in", "tells": "The time is written over its ten zeros, last digit first. A short time keeps zeros in front. A time longer than ten digits loses its front digits, with no warning."},
  {"name": "The count goes in", "tells": "The count is written over its five zeros in the same way. After 99999 it shows 00000 again."},
  {"name": "Ready to pass on", "tells": "The space now holds one finished piece of text, always the same length, and nothing has been sent yet. The numbers can be read back from it if they fitted. The old contents of the space cannot be had again."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Finds the program's own blank form, at L6, and sets the position in x10 to the start, before the caller's space is touched."},
  {"from": 2, "beat": 2, "says": "Lays the form into the caller's space, four characters per turn; the 12 is the form's length in such pieces."},
  {"from": 7, "beat": 3, "says": "Sets up the time: the 10 in x12 splits off decimal digits, and 24 is where the time's last digit sits."},
  {"from": 9, "beat": 3, "says": "Takes the last digit off the time in x1 and writes it over a zero; adding 48 turns a digit into its printed character."},
  {"from": 13, "beat": 3, "says": "Keeps the shortened time for the next turn and stops at place 15, the edge that protects the script text in front."},
  {"from": 18, "beat": 4, "says": "Moves to place 32, where the count's last digit sits, past the text that separates the two numbers."},
  {"from": 19, "beat": 4, "says": "Takes the last digit off the count in x2 and writes it as a character over its zero."},
  {"from": 23, "beat": 4, "says": "Keeps the shortened count and stops at place 28, so exactly five digits are written and the separator stays whole."},
  {"from": 28, "beat": 5, "says": "Hands control back with the finished text in the caller's space; sending it is left to others."},
  {"from": 29, "beat": 2, "says": "Opens the form with 29, the size: 41 characters, written in base sixteen, which must change whenever the script's length changes."},
  {"from": 30, "beat": 2, "says": "Holds the script's opening tag; the second piece is listed as a fraction, but it is simply four letters."},
  {"from": 32, "beat": 3, "says": "Holds the script's call to t, the time's ten zeros and the separator; moving those zeros means changing 24 and 15."},
  {"from": 36, "beat": 4, "says": "Holds the count's five zeros, then the start of the script's ending; moving those zeros means changing 32 and 28."},
  {"from": 38, "beat": 5, "says": "Closes the script and the piece, so whoever receives it can tell where it ends; one zero byte follows the text."}
 ],
 "places": [
  {"place": "x0", "holds": "where the caller's space begins", "moves": "stays"},
  {"place": "x1", "holds": "the time still to be written", "moves": "loses its last digit every turn, ten times"},
  {"place": "x2", "holds": "the count still to be written", "moves": "loses its last digit every turn, five times"},
  {"place": "x9", "holds": "where the blank form begins", "moves": "stays"},
  {"place": "x10", "holds": "the position in the form", "moves": "counts four-character pieces while copying, up by one per turn from 0 to 12, then steps back one character at a time from 24 to 15, then from 32 to 28"},
  {"place": "x12", "holds": "the number ten, used to split off digits", "moves": "stays once set"},
  {"place": "x13", "holds": "the number without its last digit", "moves": "made new every digit turn"},
  {"place": "x14", "holds": "the digit being written, first as a number, then as a character", "moves": "made new every digit turn"},
  {"place": "L6", "holds": "the blank form: 47 characters of text and one zero byte", "moves": "stays"}
 ],
 "bites": [
  {"at": 3, "what": "The old contents of the space are overwritten for good. If fewer than 48 bytes are free there, the run may crash or damage what lies next to it."},
  {"at": 9, "what": "Each digit costs a division, and each waits for the one before. All ten time digits are worked out even when the time is short."},
  {"at": 15, "what": "Only ten digits of the time are kept. 12345678901 comes out as 2345678901, and nothing reports it."},
  {"at": 25, "what": "Only five digits of the count are kept. 100000 comes out as 00000, and 123456 as 23456."}
 ],
 "gaps": [
  "The caller must bring a space of at least 48 bytes that may be written to.",
  "The time and the count must be zero or more. A negative one is read as a huge positive number and gives wrong digits.",
  "The page that receives the text must already have something called t that accepts the time and the count.",
  "The size at the front, the places of the zeros and the stopping points must agree with the form. Nothing checks this after a change."
 ],
 "export": "Leaf function that copies a 48-byte HTTP chunk template (47 bytes plus NUL) and patches in t mod 10^10 and c mod 10^5 as zero-padded ASCII decimal, using repeated unsigned division by 10.",
 "doubts": []
});
