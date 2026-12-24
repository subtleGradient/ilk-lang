---
id: task-ilk-gloss-large
level: low
status: pending
blocked_by: ["task-ilk-mc-people"]
---

# Stories for the big listings

`ilk gloss` writes one story of three to seven beats for a whole listing. That suits the 18 small ones (up to 198 lines). It hasn't been tried on the big
ones: `tick.linux` (594 lines), Flight's `quote` (616), `number` (2,877), `encode` (3,869 Arm, 2,037 WebAssembly) and `flight.linux` (7,617). A story with
seven beats says little about 3,869 lines, and a comment every few lines makes hundreds.

Give a big listing chapters: a story for the program, one beat per routine or phase, and under each beat a story of its own with its comments. Split where
the code already splits (labels that are called, `@region` marks). Key each chapter by its own words, so that an edit in one routine asks for one chapter again.

Start with `tick.linux`: it is the smallest of them, and a server has a story worth telling. Say what it cost before going on to the next.

Done when `tick.linux` and one of Flight's cells have chapters, the viewer goes from a chapter to its lines and back, and one chapter of each has been read
against its lines by hand.
