// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "8d336614a277ef33",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "One greeting, then gone",
 "story": [
  {"name": "Someone starts it", "tells": "A person starts a small, complete program on a Linux machine. They bring no text of their own. The program picks the place where they will see its words: its normal output, usually their screen."},
  {"name": "The sentence is pointed out", "tells": "The program carries one sentence inside itself: \"Hello from hand-written machine code!\" It notes where that sentence starts and how long it is."},
  {"name": "The greeting comes out", "tells": "The program hands the sentence to Linux, and Linux sends it to the output. The program does not check whether all of it arrived."},
  {"name": "The program ends", "tells": "The program tells Linux that it is finished and that all went well. It says so even if the greeting never came out."},
  {"name": "What is left", "tells": "The mark is one line of text, wherever the output went. The program has no return: it cannot take the line back. Its stored sentence is unchanged, so starting it again gives the same greeting."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Picks where the person will see the greeting: the 1 in x0 means normal output, usually the screen they started it from."},
  {"from": 1, "beat": 2, "says": "Points x1 at the stored sentence, so Linux knows where to start reading."},
  {"from": 2, "beat": 2, "says": "Sets the greeting's length in x2: 38 characters, counting the line break. Too small cuts the sentence; too large sends extra bytes."},
  {"from": 3, "beat": 3, "says": "Asks Linux to send the text out; 64 is the request number for \"write\". This is the moment the greeting can appear."},
  {"from": 5, "beat": 4, "says": "Sets the closing report in x0: 0 means all went well. It also overwrites Linux's answer about how much was sent."},
  {"from": 6, "beat": 4, "says": "Asks Linux to end the program; 93 means \"exit\". Without this, the chip would run on into the sentence as if it were instructions."},
  {"from": 8, "beat": 5, "says": "Holds the sentence, unchanged by the run: four characters per line, then a line break and two unused zeros. Change the wording here."}
 ],
 "places": [
  {"place": "x0", "holds": "First the output to use, then the closing report", "moves": "Starts at 1, receives Linux's answer after the write, then is set to 0"},
  {"place": "x1", "holds": "Where the sentence starts", "moves": "Set once, then stays"},
  {"place": "x2", "holds": "The length of the sentence, 38", "moves": "Set once, then stays"},
  {"place": "x8", "holds": "Which request Linux should carry out", "moves": "64 for write, then 93 for exit"},
  {"place": "L1 (msg)", "holds": "The stored greeting", "moves": "Stays"}
 ],
 "bites": [
  {"at": 2, "what": "The author's tool works this length out from the text. If the stored numbers are changed by hand and this is not, the greeting is cut short or stray bytes follow it."},
  {"at": 5, "what": "Linux's answer about the write is lost here. A missing or partial greeting still ends with a report of success."}
 ],
 "gaps": [
  "It must run on Linux on a 64-bit Arm chip. The request numbers 64 and 93 have these meanings there.",
  "Whoever starts it must provide an open normal output. If there is none, no greeting appears and the program gives no warning.",
  "It counts on Linux taking all 38 characters in one go. It does not try again with any that are left over."
 ],
 "export": "A freestanding AArch64 Linux program that issues write(1, msg, 38) and then exit(0) through raw system calls, with the string embedded after the code and the write's return value ignored.",
 "doubts": []
});
