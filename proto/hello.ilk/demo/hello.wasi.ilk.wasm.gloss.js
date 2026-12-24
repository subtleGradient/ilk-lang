// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "974808053ab8ce3e",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "One sentence, handed out",
 "story": [
  {"name": "Someone starts it", "tells": "A person runs a small, complete program, in Node or on a browser page. They bring nothing to it: no name, no file, no question. If it goes wrong, the greeting may be missing or cut short, or the run may stop with an error."},
  {"name": "The sentence is waiting", "tells": "The program carries one finished sentence: \"Hello from WebAssembly machine code!\" It is set out in the program's own small field of memory before the first step runs."},
  {"name": "A slip is written", "tells": "The program cannot show anything by itself. So it writes a short slip that says where the sentence begins and how long it is."},
  {"name": "The slip goes out", "tells": "The program hands the slip to the system it runs in and asks for the sentence to be put on the normal output. The person sees one line of text."},
  {"name": "Quiet end or hard stop", "tells": "The system answers with a number. Zero means no error, and the program ends without another word. Any other answer stops it at once, with no explanation of its own."},
  {"name": "The line stays out", "tells": "The mark is one line of text on the output. The program has no return for it: it cannot take the line back. Starting it afresh sends the same sentence again."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "This opens the whole program and describes two shapes of work: one takes four numbers and answers with one, the other takes and returns nothing."},
  {"from": 3, "beat": 4, "says": "The program's only way out: it borrows the system's writing service, because it has no means of showing text itself."},
  {"from": 4, "beat": 2, "says": "This sets aside the field, 65,536 bytes, and opens it to the outside, so the system can read the sentence there."},
  {"from": 6, "beat": 1, "says": "This puts the agreed starting name on the door, so whoever runs the program knows where to begin; the work itself opens next."},
  {"from": 8, "beat": 3, "says": "First half of the slip, at place 0: the sentence begins at 16. Move the sentence and this number must follow."},
  {"from": 11, "beat": 3, "says": "Second half of the slip, at place 4: the length, 37, counting the line break. Change the sentence and you must recount this."},
  {"from": 14, "beat": 4, "says": "The request in four numbers: 1 for normal output, 0 for where the slip is, 1 for one slip, 8 for where to note the amount written."},
  {"from": 18, "beat": 4, "says": "Here the sentence leaves the program; everything before this line was preparation, and the system's answer comes back on the pile."},
  {"from": 19, "beat": 5, "says": "Any answer but zero means the writing failed, so the program stops hard here instead of ending as if all were well."},
  {"from": 22, "beat": 6, "says": "With no error, the work ends here; nothing follows that could repeat the line or take it back."},
  {"from": 23, "beat": 2, "says": "The sentence itself, set at 16, clear of the slip and the count. These are the words to change; the ending \\0a is the line break."}
 ],
 "places": [
  {"place": "memory 0 to 7", "holds": "the slip: where the sentence begins, then how long it is", "moves": "empty at first, filled once before the request, then stays"},
  {"place": "memory 8 to 11", "holds": "room for the system to note how many bytes it wrote", "moves": "filled by the system during the request; the program never reads it"},
  {"place": "memory 16 to 52", "holds": "the sentence and its line break, 37 bytes", "moves": "stays"},
  {"place": "the pile", "holds": "the numbers for the next step, then the system's answer", "moves": "fills and empties at each step; empty at the end"},
  {"place": "fd_write", "holds": "the system's writing service, borrowed from outside", "moves": "stays; used once"},
  {"place": "_start", "holds": "the name by which the program is started", "moves": "stays"}
 ],
 "bites": [
  {"at": 12, "what": "The length is fixed by hand. With a longer sentence the end is cut off; with a shorter one, stray empty bytes go out after it."},
  {"at": 18, "what": "The program waits here until the system answers. Once the line is out, it cannot be called back."},
  {"at": 20, "what": "If the system reports an error, the run stops abruptly. The person gets no reason from the program, because the error number is dropped."}
 ],
 "gaps": [
  "Whoever runs it must supply the writing service under exactly this name and shape. Without it, the program does not start at all.",
  "A browser does not bring that service itself. The page needs the small shim the author mentions.",
  "The normal output must be open and lead somewhere a person can see. The program only learns whether the system reported an error.",
  "The system may write only part of the sentence and still report no error. The count at 8 would show it, but nobody looks."
 ],
 "export": "A minimal WASI preview1 command module that builds a single iovec in linear memory, calls fd_write on stdout with a 37-byte static string, and traps on a nonzero errno without checking for short writes.",
 "doubts": []
});
