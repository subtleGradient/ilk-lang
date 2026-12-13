---
id: task-nuclear-cards-stories
level: low
status: pending
blocked_by: ["task-source-release"]
---

# Side quest: nuclear "reality drama" storyboards

User request (2026-12-07): animated or storyboarded decay cascades, including gammas at every
stage, with the atomic architecture shown. Each one is scripted as a reality-TV social drama that
personifies the actors, because people learn best through stories with social meaning.
**Delegate each storyboard to a subagent**; the orchestrator writes the brief and reviews.

Standard, from the first two (written by the orchestrator, which the user flagged should have been
delegated):

- [Carbon Fourteen](../nuclear/cards/viz/stories/c14-decay.html) (`a994215`)
- [The ¹³C House](../nuclear/cards/viz/stories/c13-cascade.html) (`30c319c`; tone pass, 3D, Binyamin's
  state labels and the capture-feeding note in `abe82f9`)
- [¹²B → ¹²C: The Cascade](../nuclear/cards/viz/stories/b12-c12-cascade.html) (`261aa37`): ¹²B decay,
  ⁸Be, the Hoyle state and its three exits, plus a detector "reunion special"
- [Who's the Father of This Carbon?](../nuclear/cards/viz/stories/c12-paternity.html) (`5f2a41f`): ¹²C
  paternity parody, with ¹²B vs ¹²N vs triple-α radiation fingerprints

Standard added by the user on 2026-12-07 (applies to all three pages above): full over-the-top
reality-TV tone with emojis in the drama text, but never in the physics. Each scene gets a plain-language
"What actually happened" box, plus a decoder line wherever a metaphor implies choice or intent.
Each scene also has a three.js scene using the vendored `../vendor/three.min.js`, with its own orbit
handler. `?t=SECONDS` freezes the clock for render checks. Real public figures may appear only as
parody hosts, with the disclaimer at the top and in the footer.

The rules for each storyboard:

- One self-contained HTML file in `nuclear/cards/viz/stories/`. Prev/Next, auto-play, arrow keys,
  `#N` deep links, reduced-motion support.
- Every number is measured or derived from a measurement, with its source in a per-scene fact box:
  ENSDF levels/gammas from `nuclear/cards/data/ensdf`, IAEA `decay_rads` (save the fetched CSVs in
  `nuclear/cards/data/reference/`), AME2020, NUBASE2020. Flag data conflicts on the page.
- Gammas appear only where physics has them. If a decay has none, say so (¹⁴C's running gag).
- Architecture uses Binyamin's vocabulary (3α core + blocks, M04/M05 at the current pin). Label
  what his code actually computes versus our sketch.
- End with a post-credits scene: what his theory has not computed yet, as a candidate frozen test.
- **Tone (user, 2026-12-07):** full over-the-top reality-TV drama: cheating, "whose baby is that?",
  confessionals, reunion specials. Every beat maps to a real rule or sourced number. Exaggerate
  the tone, never the physics. Each scene adds a plain-language "What actually happened" box for
  a non-physicist, separate from the sourced fact box.
- **Parody of real hosts** (user, 2026-12-07): real names (e.g. Maury Povich, Jerry Springer)
  are allowed as satire. Show a visible "parody, not affiliated or endorsed" disclaimer; use no
  likenesses, logos or branding; put nothing defamatory or sexual in their mouths and make no
  factual claims about their real lives. Short catchphrases only, never long verbatim scripts.
- Render-check each scene headless (chromium) before committing.

Done when the user stops asking for more; each storyboard gets its own commit, listed here.
