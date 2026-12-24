// A language model's reading of the listing beside this file. Written by `ilk gloss`; ilk/mc/gloss.py has the convention.
ilkGloss({
 "key": "bc207df276925580",
 "by": "claude-opus-5-6",
 "corrected": 0,
 "on": "2026-12-24",
 "guide": "992740c7",
 "title": "A picture turned to dusk",
 "story": [
  {"name": "A picture is handed over", "tells": "Someone has a picture, stored as a row of pixels. Each pixel is four small numbers: red, green, blue, and how solid it is. Whoever calls this says where the row starts and how many pixels it has; an empty row is left alone."},
  {"name": "One pixel gets room", "tells": "The pixels are taken one at a time. The four numbers are spread out so they can grow past 255 and carry fractions for a while."},
  {"name": "Light, then tint", "tells": "First all three colours are made brighter by the same amount. Then the tint holds back red a little, and green and blue much more. Overall, red ends up stronger and green and blue weaker, so white turns a warm pink."},
  {"name": "Back to size", "tells": "Each colour is rounded to a whole number and stopped at 255, the most a pixel can hold. Strong reds all end at that same edge, so the differences between them are gone."},
  {"name": "Over the old one", "tells": "The new pixel is written where the old one was. Then the next pixel gets the same treatment, until none are left."},
  {"name": "The picture has changed", "tells": "The same picture now has the dusk colours, and every pixel is as solid as before. No copy of the old one was kept. The old picture can be had again only if whoever called this saved a copy beforehand."}
 ],
 "comments": [
  {"from": 0, "beat": 1, "says": "Protects an empty picture: with no pixels to change, it leaves at once instead of touching memory that isn't part of the picture."},
  {"from": 1, "beat": 3, "says": "Fetches the light, into v1, and the tint, into v2, once before the work starts, so every pixel gets the same two."},
  {"from": 3, "beat": 2, "says": "Each turn starts here: one pixel is picked up and its four numbers get room to pass 255 and hold fractions."},
  {"from": 7, "beat": 3, "says": "Brightens the three colours by the light, in v1; nothing is cut yet, even when a colour goes past 255."},
  {"from": 8, "beat": 3, "says": "Colours the brightened pixel with the tint, in v2; this uneven holding back is what makes the picture warm."},
  {"from": 9, "beat": 4, "says": "Settles each colour on the nearest whole number, because a stored pixel cannot keep fractions."},
  {"from": 11, "beat": 4, "says": "Squeezes the four numbers back to pixel size and stops them at 255; without that stop, strong reds would wrap round to dark."},
  {"from": 13, "beat": 5, "says": "Puts the new pixel over the old one and moves x0, the place in the picture, on to the next."},
  {"from": 14, "beat": 5, "says": "Counts down the pixels left, in x1, and goes round again until the whole picture is done."},
  {"from": 16, "beat": 6, "says": "Hands control back to whoever called; the changed picture is already in place, so there is nothing else to deliver."},
  {"from": 17, "beat": 3, "says": "The light: 1.6 each for red, green and blue; change all three together for brightness. The last number, 1, keeps solidity unchanged."},
  {"from": 21, "beat": 3, "says": "The tint: red 0.8, green 0.49, blue 0.45. Change these to change the mood; the last number, 1, keeps solidity unchanged."}
 ],
 "places": [
  {"place": "x0", "holds": "where the current pixel sits in the picture", "moves": "moves on one pixel every turn"},
  {"place": "x1", "holds": "how many pixels are left", "moves": "goes down by one every turn, to zero"},
  {"place": "x2", "holds": "where the stored light and tint begin", "moves": "set once, then stays"},
  {"place": "v0", "holds": "the pixel being worked on, four numbers side by side", "moves": "filled with a new pixel every turn"},
  {"place": "v1", "holds": "the light: 1.6 for each colour, 1 for solidity", "moves": "stays"},
  {"place": "v2", "holds": "the tint: 0.8 red, 0.49 green, 0.45 blue, 1 for solidity", "moves": "stays"}
 ],
 "bites": [
  {"at": 9, "what": "Green and blue are squeezed into fewer steps, so some neighbouring shades become the same shade for good."},
  {"at": 12, "what": "Every red from 199 up ends at 255, so detail in strong reds goes flat."},
  {"at": 13, "what": "The old pixel is overwritten. Running it again does not undo the dusk; it applies it a second time."},
  {"at": 15, "what": "Only one pixel is done per turn, so the wait grows in step with the size of the picture."}
 ],
 "gaps": [
  "The count must be true and not negative. If it is too large, the work runs past the picture and changes other memory or crashes.",
  "The count is read from all of x1, though the contract calls it an int. The caller must leave nothing stray in the upper half.",
  "The place given must be the start of a real picture that may be both read and written.",
  "Each pixel must be stored as red, green, blue, solidity, in that order. In another order, the tint lands on the wrong colours."
 ],
 "export": "In-place AArch64 NEON leaf routine that multiplies each RGBA8 pixel by two constant float vectors (gain, then tint), rounds to nearest even, and saturates to 8 bits, one pixel per iteration, with alpha unchanged.",
 "doubts": []
});
