// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "10909f5887e00744",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "32c2f7e8",
 "field": "You are inside a picture held in memory that the page lends. The caller hands over where the picture starts and where it ends, and the program recolours every pixel in place with a light and a tint.",
 "terrain": [
  {"place": "box 0", "holds": "The address of the current pixel. It arrives as the start of the picture.", "moves": "Moves on one pixel, 4 bytes, every turn."},
  {"place": "box 1", "holds": "The edge: the address just past the last pixel.", "moves": "Stays."},
  {"place": "the memory", "holds": "The picture, four bytes to a pixel: three colours, then how solid it is.", "moves": "Rewritten one pixel at a time, from start to end."},
  {"place": "the pile", "holds": "The pixel being worked on, as four numbers side by side. Under it waits the address it goes back to.", "moves": "Filled and emptied again every turn."},
  {"place": "the light, line 17", "holds": "Four multipliers stored with the program: 1.6 for each colour, 1 for how solid it is.", "moves": "Stays."},
  {"place": "the tint, line 19", "holds": "Four multipliers stored with the program: 0.8, 0.49 and 0.45 for the three colours, 1 for how solid it is.", "moves": "Stays."}
 ],
 "route": [
  {"from": 0, "name": "Set up the ground", "does": "Borrows the page's memory, offers the program under the name dusk, and names its two inputs."},
  {"from": 5, "name": "Anything to do?", "does": "Leaves at once, touching nothing, if the start is already at or past the end."},
  {"from": 10, "name": "Pick up one pixel", "does": "Starts a turn: sets the pixel's address aside, then spreads its four bytes into four numbers with room for fractions."},
  {"from": 17, "name": "Light, then tint", "does": "Multiplies the three colours by the light and then the tint; how solid the pixel is gets multiplied by 1."},
  {"from": 21, "name": "Round and squeeze back", "does": "Rounds to whole numbers, stops anything above 255 at 255, and packs the four back into one pixel."},
  {"from": 26, "name": "Put back, move on", "does": "Writes the pixel over the old one, steps to the next, and goes round again while the edge is not reached."},
  {"from": 34, "name": "Way out", "does": "Closes the loop and the program; the early exit lands here too."}
 ],
 "bite": [
  {"at": 13, "what": "If the addresses reach outside the lent memory, the program crashes here. Pixels already done stay changed."},
  {"at": 21, "what": "Rounding loses the fractions for good. The second and third colours shrink, to about 0.78 and 0.72 of what they were, so some neighbouring shades become one."},
  {"at": 24, "what": "Colours stop at 255 here. With these numbers only the first colour gets that far: it grows 1.28 times, so everything from 199 up becomes 255."},
  {"at": 33, "what": "Each turn handles only one pixel, so the time grows directly with the size of the picture."}
 ],
 "gaps": [
  "The author's notes call the second input n, a number of pixels. The lines use it as the address where the picture ends, so the caller must bring start plus 4 times n.",
  "The distance from start to end must be a whole number of pixels. If not, the last turn runs up to 3 bytes past the end and changes them.",
  "The lent memory must be big enough for the whole picture. The program asks for at least one page, 65,536 bytes, which is only 16,384 pixels.",
  "Each pixel must be laid out as three colours, then how solid it is. In any other order, the multipliers land on the wrong parts."
 ],
 "mark": "Every pixel from start to end has its three colours multiplied by light and tint, rounded and stopped at 255, while how solid it is stays the same.",
 "return": "It ends when the current address reaches the edge, and gives nothing back: the changed picture is the result. The change cannot be undone, so keep a copy if you want the old picture.",
 "export": "An in-place WebAssembly SIMD kernel that scales each 8-bit four-channel pixel by two constant f32x4 vectors (light, then tint), rounds to nearest-even and saturates to 0–255, one pixel per iteration over a [start, end) byte-address range.",
 "doubts": []
});
