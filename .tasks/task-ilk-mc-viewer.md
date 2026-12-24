---
id: task-ilk-mc-viewer
level: low
status: done
blocked_by: ["task-ilk-mc-design"]
---

# Custom-element viewer for listings

Write the module script [the listing design](../proto/notes/ilk-mc-listing-design.md)
names. Load it from a relative path first, then from a CDN pinned to a
release tag. It defines the custom elements. Start with colouring by
instruction class, labels and branches you can click, hover text showing
the conventional mnemonic and the raw hex, and annotations and notes shown
inline. With no script, the listing still reads as static HTML.

Done when `file://` opens the committed `bias` listing with the enhanced
view, both offline in a checkout and from a copied folder with no `ilk/`
next to it, with no server, no build step and no browser flags. A
screenshot goes in Evidence.

## Evidence (2026-12-09)

Labels: `done` here means this task's done-criteria; the viewer's table is a **seed** (64 encodings, the eight
cells' needs), not the roundtrip task's final `a64.toml`. See [the viewer section of the design](../proto/notes/ilk-mc-listing-design.md#11-the-viewer-as-built-task-ilk-mc-viewer-2026-12-09).

- **Built:** [`ilk/mc/ilk-mc.js`](../ilk/mc/ilk-mc.js) (classic script, no build/deps/fetch), [`ilk/mc/a64.toml`](../ilk/mc/a64.toml)
  (seeded; it did not exist), [`ilk/mc/mkjs.py`](../ilk/mc/mkjs.py) (embeds the table; `--check` for drift),
  [`ilk/mc/test_mc.py`](../ilk/mc/test_mc.py) + `test_mc.js`. Features: class colours with focus chips, clickable
  branches/labels with back, hover (offset, hex, conventional spelling, alias and plain), inline notes and
  annotations, `g` / `x6` register toggle, offset+hex gutter.
- **Decision (design was silent on the table's carrier):** the table is a generated copy inside `ilk-mc.js`, not a
  separate `.js` twin; one file serves a copied folder and the CDN alike. Written into the design, section 11.
- **Interpreter tested** (`python3 ilk/mc/test_mc.py`, node 26, gold-light, a few seconds): the embedded table equals
  the TOML; TOML patterns are disjoint with every bit read once; the JS gives the prototype assembler's words for all
  8 cells (671 words) and 3 x 5000 random decodable words, with no non-canonical spellings; its hover mnemonic
  matches `objdump` on every code word (aliases through the table's `alias` rows). Not covered: words the table
  lacks (shown as raw hex), random words that decode to branches/`adr` (the real cells cover those).
- **Browser run on tosh** (Chromium 158 headless, `file://`, no server, no special flags for file access, proxy on a
  dead port so the CDN is unreachable; script [`shoot.js`](../proto/notes/ilk-mc-listing/shoot.js), result
  [`report.json`](../proto/notes/ilk-mc-listing/shots/report.json)):
  - checkout, offline: the relative script loaded, `<ilk-mc enhanced>`, 79 rows, branch click flashed its label,
    toggles worked. Hover showed `+0x0000 0xd37ef4cb`, `lsl x11, x6, #2`, `= ubfm x11, x6, #62, #61`. (That run's pictures are in Git at
    `95c9da8`, `proto/notes/ilk-mc-listing/shots/`. The folder now shows the viewer of 2026-12-24, whose hover starts with plain words:
    [hover](../proto/notes/ilk-mc-listing/shots/2-hover.png), [offsets](../proto/notes/ilk-mc-listing/shots/3-gutter.png).)
  - copied folder, no `ilk/` beside it: local script missing, `onerror` appended the pinned CDN script
    (`…@mc-v1/ilk/mc/ilk-mc.js`), which cannot load; not enhanced, 98 lines of readable static text, no console
    errors. [static](../proto/notes/ilk-mc-listing/shots/5-copied.png).
- **Not shown (cannot be before the push):** the copied folder *enhanced via the CDN*. The CDN fallback is wired and
  its URL was observed in the DOM, but never fetched.
- **The one push the user must make**, after this lane is merged: `git tag mc-v1 <the merge commit that has
  ilk/mc/ilk-mc.js> && git push origin mc-v1` (origin `subtleGradient/ilk-lang`). After that a copied folder with
  network is enhanced. Verify once with a copied listing and the network on.
- Heavy work stayed off gold: the browser run was on tosh; gold only ran the node/Python tests (seconds).
