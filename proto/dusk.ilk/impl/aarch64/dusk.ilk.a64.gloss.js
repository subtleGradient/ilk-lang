// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "bc207df276925580",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "32c2f7e8",
 "field": "You are in a row of pixels in memory, four bytes each: three colours and how solid the pixel is. The caller hands over where the row starts and how many pixels it has; the program relights and tints each one in place.",
 "terrain": [
  {"place": "x1", "holds": "the count of pixels still to do", "moves": "goes down by one every turn; zero is the edge where the loop stops"},
  {"place": "x2", "holds": "the address of the light and tint numbers stored with the program", "moves": "stays once set"},
  {"place": "v1", "holds": "the light: four multipliers side by side, 1.6 for each colour and 1 for how solid", "moves": "stays once loaded; a hold for the whole loop"},
  {"place": "v2", "holds": "the tint: four multipliers side by side, 0.8, 0.49, 0.45, and 1 for how solid", "moves": "stays once loaded; a hold for the whole loop"},
  {"place": "x0", "holds": "the address of the current pixel", "moves": "moves on one pixel, four bytes, every turn"},
  {"place": "v0", "holds": "the one pixel being worked on", "moves": "refilled every turn: four bytes, widened to four numbers, then packed back to four bytes"},
  {"place": "the pixels, from x0 on", "holds": "the caller's picture, four bytes per pixel", "moves": "each pixel is read once, then written over in the same spot"},
  {"place": "L3", "holds": "the stored numbers: four for the light, then four for the tint", "moves": "stays; these are the numbers to edit"}
 ],
 "route": [
  {"from": 0, "name": "Leave if empty", "does": "If the count is zero, goes straight to the end and touches nothing."},
  {"from": 1, "name": "Load light and tint", "does": "Brings the eight stored numbers into v1 and v2, once, before the loop starts."},
  {"from": 3, "name": "Open one pixel", "does": "Picks up four bytes and spreads them into four separate numbers, with slack to grow past 255 and hold fractions."},
  {"from": 7, "name": "Light, then tint", "does": "Multiplies the four numbers by the light, then by the tint; nothing is rounded to a whole number or stopped at 255 between the two."},
  {"from": 9, "name": "Round and close", "does": "Rounds to whole numbers, stops anything above 255 at 255, and packs the four back into four bytes."},
  {"from": 13, "name": "Store and go round", "does": "Writes the pixel over the old one, moves on to the next, and goes round again until the count is zero."},
  {"from": 16, "name": "Hand back", "does": "Returns to the caller."},
  {"from": 17, "name": "Stored light and tint", "does": "Holds the light's four numbers, then the tint's four, in the same order as the bytes of a pixel; these are never run."}
 ],
 "bite": [
  {"at": 9, "what": "Fractions are lost for good. The second and third colours end up smaller than they began, so some neighbouring shades become the same shade."},
  {"at": 12, "what": "The edge at 255. The first colour grows by 1.28 in all (1.6 × 0.8), so everything from 199 up comes out as 255 and those bright steps merge."},
  {"at": 13, "what": "The new pixel lands on the old one. Running the program twice applies the light and tint twice."},
  {"at": 15, "what": "Each turn handles only one pixel, so the work grows directly with the size of the picture."}
 ],
 "gaps": [
  "The count in x1 must be true and not negative. Only zero is tested; a count that is too large runs past the end of the picture and changes other memory or crashes.",
  "x0 must point to memory that can be read and written. Nothing checks this.",
  "The byte order must be red, green, blue, then how solid, as the author's contract says. In another order, the tint falls on the wrong colours.",
  "How solid a pixel is stays the same only because the fourth light and tint numbers are both 1. Nothing else protects it."
 ],
 "mark": "Every pixel in the row has its first colour raised to about 1.28 times, up to 255, its second lowered to about 0.78 and its third to 0.72, while how solid it is stays the same.",
 "return": "It ends when the count reaches zero and gives back no separate result; the changed picture is the result. The old picture cannot be recovered from the new one, so keep a copy if you need it.",
 "export": "In-place AArch64 NEON leaf routine that scales each RGBA8 pixel by two constant float4 vectors (light, then tint), rounds to nearest-even and saturates to 0–255, one pixel per iteration, with alpha preserved by unit multipliers.",
 "doubts": []
});
