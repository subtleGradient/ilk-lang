Source: [[log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5/2026-12-05-1509-coronagraph-ideation-methods-opus-5.5|coronagraph: ideation methods]]

# Frame

This run applies the coronagraph skill to its own category.

- **Category:** methods for generating genuinely novel ideas within a
  category, that is, ideation instruments.
- **Unit:** one ideation method. That's a repeatable procedure that a person,
  a group, or a set of agent lanes can follow to take a category and return
  candidate ideas inside it.
- **Boundary:** a method leaves the category when it stops producing candidate
  ideas, for example when it only ranks, stores, retrieves, or maps a space
  that's already known. Crossing the boundary on purpose is allowed but must
  be marked `boundary`.
- **Local canon:** these are the brightest stars for this user.
  - `/home/tom/Work/tries/2026-12-05-assembly-code/.agents/skills/coronagraph/`
    (`SKILL.md`, `references/*.md`, `scripts/darkness.py`). The instrument is
    a star in its own catalog.
  - `/home/tom/.agents/skills/hyperslice/SKILL.md`
  - `/home/tom/.agents/skills/hyperslice-jr/SKILL.md`
  - `/home/tom/.agents/skills/quads-prep/SKILL.md`
  - `/home/tom/.agents/skills/sdee/SKILL.md`
  - `/home/tom/.agents/skills/cognitive-cartography/SKILL.md`
  - `/home/tom/.agents/skills/consult-advisers/SKILL.md`
  - `/home/tom/.agents/skills/sutherland-alchemy/SKILL.md`
  - `/home/tom/Work/work/ytdltxt/RorySutherland-UK/rorysutherland-creative-risk-irrational-ideas.index.md`
- **Ranker:** none. The user didn't name one, so the run ends at the finder
  chart.
- **Size:** Standard, with two rounds:
  - 3 surveyors
  - 1 spectrograph
  - 5 observers in round 1 and 3 in round 2, with a quota of 12 glimpses each
  - 1 spectroscopist per round
- **Isolation:** every lane runs as a separate subagent session, so the
  context is isolated. All lanes are assumed to share one model lineage,
  though. That puts lineage independence on the "same weights" rung of the
  independence ladder, so stacked glimpses count as weaker evidence than they
  would across lineages.
