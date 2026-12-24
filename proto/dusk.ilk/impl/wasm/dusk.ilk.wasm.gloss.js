// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "7c90e166fa01eaf2",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "A picture turned to dusk",
 "story": [
  {"name": "A picture is lent", "tells": "Someone has a photo of a day, wants it to look like dusk, and wants to try other light by changing the numbers. A page has a picture and lends out the memory it sits in. It says where the first pixel is and where the picture ends."},
  {"name": "Anything to do?", "tells": "If the picture has no pixels, the work ends at once and nothing is touched."},
  {"name": "One pixel gets room", "tells": "One pixel is picked up: red, green, blue, and how solid it is. Each of the four gets more room, so it can go above 255 for a while and hold fractions."},
  {"name": "Light, then tint", "tells": "The light raises all three colours equally. The tint then lowers them, green and blue much more than red. Together, red ends about a quarter stronger, and green and blue end about a quarter weaker."},
  {"name": "Back to whole numbers", "tells": "Each colour is rounded to a whole number and stopped at 255. The strongest reds all become the same red."},
  {"name": "Put back, move on", "tells": "The new pixel is written over the old one. Then the next pixel gets the same treatment, until the end of the picture."},
  {"name": "The dusk stays", "tells": "The same picture is now warmer, and every pixel is as solid as before. There is no return from here: only a copy made beforehand brings the old colours back."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Sets up the meeting: the page lends the memory, and may call dusk with two places, the picture's start in box 0 and end in box 1."},
  {"from": 6, "beat": 2, "says": "Protects against an empty picture: if the start is already at the end, everything is skipped, so no pixel outside the picture is changed."},
  {"from": 11, "beat": 3, "says": "Each turn starts here with one pixel; its place is set down twice, once for picking up and once for putting back."},
  {"from": 15, "beat": 3, "says": "Gives the four parts room to pass 255 and hold fractions, so nothing is cut off between the light and the tint."},
  {"from": 18, "beat": 4, "says": "The light: 1.6 for red, green and blue makes them stronger; the last number, 1.0, leaves how solid the pixel is alone."},
  {"from": 20, "beat": 4, "says": "The tint: 0.8 red, 0.49 green, 0.45 blue; keeping more red makes the picture warm. The last 1.0 again protects how solid it is."},
  {"from": 22, "beat": 5, "says": "Goes to the nearest whole number, because a stored colour cannot hold a fraction; simply cutting the fraction off would make many colours slightly darker."},
  {"from": 24, "beat": 5, "says": "Squeezes the four parts, held in box 2, back into one pixel and stops each at 255; without that stop, strong reds would wrap round to dark."},
  {"from": 31, "beat": 6, "says": "Writes the new pixel over the old one, in the place set down at the start of the turn; the old colours are gone here."},
  {"from": 32, "beat": 6, "says": "Moves box 0 on by 4, the size of one pixel, and goes round again while the end in box 1 is still ahead."},
  {"from": 39, "beat": 7, "says": "The work ends here with nothing handed back; the changed picture, in the memory the page lent, is the whole result."}
 ],
 "places": [
  {"place": "box 0", "holds": "where the current pixel is", "moves": "moves on one pixel, 4 bytes, every turn"},
  {"place": "box 1", "holds": "the edge: where the picture ends", "moves": "stays"},
  {"place": "box 2", "holds": "the four parts of the pixel while they are squeezed back to size", "moves": "written twice every turn"},
  {"place": "the pile", "holds": "the pixel being worked on, above the place it goes back to", "moves": "fills and empties every turn"},
  {"place": "memory", "holds": "the page's picture, four bytes to a pixel", "moves": "changes one pixel every turn, first to last"},
  {"place": "the light, line 18", "holds": "how much each colour is raised: 1.6 for all three, 1.0 for how solid", "moves": "stays"},
  {"place": "the tint, line 20", "holds": "how much of each colour is kept: 0.8 red, 0.49 green, 0.45 blue, 1.0 for how solid", "moves": "stays"}
 ],
 "bites": [
  {"at": 14, "what": "If the picture's end lies beyond the lent memory, the run stops with an error here. The pixels before that point are already changed."},
  {"at": 22, "what": "Green and blue are squeezed into fewer steps, up to 200 and 184. Some neighbouring shades become the same, so fine differences are lost."},
  {"at": 29, "what": "Every red of 199 or more becomes 255. Detail in the strongest reds goes flat."},
  {"at": 31, "what": "The old pixel is overwritten. Running dusk again on the same picture shifts the colours a second time."}
 ],
 "gaps": [
  "The lent memory must be large enough for the whole picture. The program asks for at least 65,536 bytes, room for 16,384 pixels, and larger pictures need more.",
  "The distance from start to end must be a whole number of pixels, a multiple of 4 bytes. Otherwise the last turn also changes bytes past the end.",
  "Each pixel must be stored as red, green, blue, then how solid it is. In another order, the wrong parts get raised and lowered.",
  "Whoever calls it must keep a copy if the old picture is wanted again. Nothing here saves one."
 ],
 "export": "In-place RGBA8 colour grade in WebAssembly SIMD: per pixel, widen u8 to f32x4, multiply by two constant vectors (alpha × 1.0), round to nearest even, narrow with saturation to u8, and store; scalar loop over [at, end), one pixel per iteration.",
 "doubts": []
});
