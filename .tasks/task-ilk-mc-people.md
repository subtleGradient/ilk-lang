---
id: task-ilk-mc-people
level: low
status: done
blocked_by: ["task-ilk-mc-viewer"]
---

# Listings a product designer can read

The user (2026-12-23): "Apply @design-goodly refinements to ILK", with the aim "I want ILK to let product designers wield the power of CPU GPU and NPU
machine code without needless indirection". Then: "integrating an LLM to translate machine code into @topolect-english would be a huge help. And cache
that stuff to avoid rework", and "The LLM decompile should focus on the human story from a high level. Then generated virtual code comments that map
the high level story to the low level machine code instructions".

The scene that failed: pointing at the first line of `bias` answered `UBFM_32M_bitfield … F=3 r=62 k=61 n=6 d=11`.

Done when, on that same listing, a reader who knows no machine code can find out what the program is for, which lines do which part of it, and what any one
line does, by mouse, by finger and by keyboard, offline; when a story is written once and asked for again only if the machine words change; and when no
cell's evidence is touched by any of it.

## Evidence (2026-12-24)

What was built and why is [section 16 of the listing design](../proto/notes/ilk-mc-listing-design.md#16-for-someone-who-doesnt-read-machine-code-task-ilk-mc-people-2026-12-24).

- **Words for every line** ([say.toml](../ilk/mc/say.toml)). `test_mc.py` on tosh: 69,096 Arm words and 17,367 WebAssembly lines read back with 0 wrong, and
  every line has words.
- **Stories for 18 listings** (`ilk gloss`, [gloss.py](../ilk/mc/gloss.py)). A current one costs nothing: the key is the machine words. The 22 comments on
  `bias` were read against its 79 lines by hand, and none is wrong. The other 17 had only the model's second reading, which left one doubt, on `gather`,
  and the page shows it.
- **What they cost:** about $5.15 at list price for the 18, on the user's Claude account, and about $3.20 before that for a first round in a shape the user
  then changed.
- **The viewer** in headless Chromium on tosh, offline, and in Chrome, Firefox and WebKit on cake: [report](../proto/notes/ilk-mc-listing/shots/report.json),
  [story](../proto/notes/ilk-mc-listing/shots/1-story.png), [hover](../proto/notes/ilk-mc-listing/shots/2-hover.png),
  [words beside the lines](../proto/notes/ilk-mc-listing/shots/4-words.png). Every listing in the repo opens with 0 errors.
- **The gate asks a real engine** whether a WebAssembly module loads. Before this it had passed one that didn't.
- **Evidence elsewhere:** `ilk checks` prints the same versions before and after, so no recorded check is voided. `mclist.py`, `wasm.py`, `wasm.toml` and
  `wasmgate.py` changed, and Flight's Wasm proof receipt hashes those four, so its proofs were replayed in full on tosh (40 minutes, exit 0, every
  altered module refused). [The receipt](../proto/flight.ilk/ref/results/wasm-lit.json) differs from the old one in those four hashes and nothing else.
  `ilk status` of every package is what it was on `master`.
- **Not covered:** listings above 200 lines ([task](task-ilk-gloss-large.md)); any screen reader; any reader who isn't us ([task](task-dusk-first-reader.md)).
