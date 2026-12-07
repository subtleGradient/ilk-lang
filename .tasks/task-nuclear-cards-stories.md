---
id: task-nuclear-cards-stories
level: low
status: pending
blocked_by: []
---

# Side quest: nuclear "reality drama" storyboards

User request (2026-12-07): animated or storyboarded decay cascades, including gammas at every
stage, with the atomic architecture shown. Each one is scripted as a reality-TV social drama that
personifies the actors, because people learn best through stories with social meaning.
**Delegate each storyboard to a subagent**; the orchestrator writes the brief and reviews.

Standard, from the first two (written by the orchestrator, which the user flagged should have been
delegated):

- [Carbon Fourteen](../nuclear/cards/viz/stories/c14-decay.html) (`a994215`)
- [The ¹³C House](../nuclear/cards/viz/stories/c13-cascade.html) (`30c319c`)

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
