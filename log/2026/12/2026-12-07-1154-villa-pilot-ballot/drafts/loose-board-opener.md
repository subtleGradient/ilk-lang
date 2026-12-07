# DRAFT production thread opener · Loose Board

**Backstage draft. Not frozen and not funded.** This pre-fills the [production thread opener](../freeze-template.md) so it's ready if Tom funds this pilot. Loose Board lost S1 to Ten / Hundred and is still eligible for third place. Before it can seed a production thread, Tom has to fund the pilot and choose a version, every **TBD** has to be filled in, and the section has to be committed. After that, don't rewrite the prediction. Log changes as deviations below the frozen section.

Sources: [vote receipts](../2026-12-07-1154-villa-pilot-ballot.md), [votes.tsv](../votes.tsv), [C.png](../C.png), [C · The Squeak Test](../challengers.md#c--the-squeak-test--silent-night-nurse-short) (superseded text; see kit note g), [Loose Board versions](../loose-board-versions.md), [production kit](../production-kit/loose-board.md), [pilot season release plan](../../2026-12-07-1125-particle-villa-gag-derby/pilot-season.md), [results logs](../results/README.md).

---

**Pilot / funding place / ballot receipt:** Loose Board (ballot ID C). Funding place: **TBD**. It's eligible for third place, and that depends on the losing-semifinalist comparison. Receipts in `votes.tsv`: `Q2 C` (over D) and `S1 A` (C lost to Ten / Hundred). Later bracket rows: **TBD**.

**Frozen board path and Git revision:** **TBD**, depending on the version Tom picks:
- V1 Show-off: [loose-board-versions.md](../loose-board-versions.md) V1 + [production kit](../production-kit/loose-board.md) §1–4 + [C.png](../C.png) with the kit's fixes a–h
- V2 The Tripwire: versions V2 + kit §5, which recasts the leads and regenerates shot 1
- V3 Crossing the Plank: versions V3 + kit §5

Revision: **TBD**, the commit that freezes this file. This draft was written against `1b92c84`, which is not a freeze.

**What Tom actually picked or quoted:**
- From the receipts (verbatim gist, Q2): "1/C by a long shot." He wanted to inspect the object and to know why someone was sneaking. He said he'd comment and subscribe to find out. That's stated intent, not observed behavior.
- S1: he'd subscribe to both pilots, and A won on relationships, status and value.
- Version picked: **TBD**. Frame or line quoted: **TBD** (none recorded yet).

**Runtime, intended feed, and production ceiling:**
- Runtime: 25 s, 9:16, for all versions.
- Feed (platform/account, language, organic or paid): **TBD**. Tom chooses this.
- Ceiling: **TBD**. The draft basis is the kit's 9 stills plus clips of 4 s or less from image-to-video. V2 adds a recast and new sets, and V3 adds narrator VO and a crib set. Tom sets the cap.

**Make this beat work:** the young man at the bed edge, eyes on the doorway, pushes a striped sock under a floorboard while the man in the coat steps out → the audience reads it as him hiding something under the board → **TBD**, the shot that changes their mind:
- V1: the creak doesn't come under Wes's full weight, and he's wearing the other sock.
- V2: the father was waiting on the top step and has an unpadded board of his own.
- V3: the crawl reveals the crib.

→ **TBD**, the last line or sound:
- V1: "Show-off."
- V2: "You're short one."
- V3: the hall-board **CREAK**, then "Nature is cruel."

**Keep physically true:** a loaded board bends elastically and creaks **on release** (stick–slip at the nail or the board beside it, plus a rattle in its gap). A folded sock damps that vibration: it stays in contact as the board rises, and the board settles without the rattle. It doesn't stop the flex. The loud test plays before the quiet one.
**Invented for the show:** the characters and their relationship, the sneaking motive, and any narrator. The board is only a loud floorboard. It isn't a lid with something hidden under it, and nothing ties it to a nucleus.

**Prediction made before release:**
The draft below rests on the 0–4 s frame and the loud-then-quiet test (about 4–10 s), which every version shares. Thresholds are draft defaults for Tom or the editor to confirm before freezing.
- At the 7-day snapshot, among anonymized comments logged from that post, independent threads typed `basic-question` or `character-opinion` about **what he's doing or hiding, or who the other man is to him** will outnumber `confusion` threads.
- At least one of those threads will be posted as a guess *before* the payoff is understood, or will cite the first 0:04.
- If the platform reports retention, the steepest early drop won't fall in 0:00–0:04.
- **Counts against it:**
  - `confusion` threads ≥ curiosity threads
  - most comments call the board a hiding place, which means the "lid" misread survived the kit fix
  - a steep drop inside the opening 4 s
- **Inconclusive:** reach is below a floor to be set before release (**TBD**), or there are fewer than about 5 independent comment threads. Rerun rather than score.
- Separate check: Tom's "I'd comment and subscribe" predicts that *viewers* would too. Log the follows per 1,000 reached against the comparison post, without pre-scoring it as a win.

**Comparison:** **TBD**, set once the slate is funded. The default is Ten / Hundred or another funded pilot posted to the same feed, compared at the same elapsed ages (24h, 7d). Denominators:
- completions/starts
- shares, saves, follows and comments per 1,000 reached
- comment types counted as count/independent threads

Note the relevant differences between the two posts: dialogue (V1 has almost none, V2 and V3 have more), the narrator in V3, runtime, posting slot, language, and whether either post was boosted.

**Alternate explanation to check:**
- **Format, not mystery.** A near-silent, low-light, captionless short may be watched to the end because it's short and calm, or because of a cozy, soft-romance look, without anyone wondering about the sneaking. Check whether the comments ask *why* or *what*, or just react to the mood. The Q2 receipt warns against turning "sneaking" into a general rule.
- **Distribution.** Posting time, account history or a single thread. Separate low distribution from distribution followed by fast abandonment.

---

## Logging the result (after a real post exists)

All in [results/](../results/README.md). Add rows only from a real post and real comments, then run `python3 results.py` from `results/` to validate.

- **Identity:** `pilot` = `loose-board` (draft slug; confirm when freezing). `version` = **TBD** (`V1`, `V2` or `V3`, plus a revision suffix if the cut changes). Use the same pair in both files.
- **snapshots.tsv:** one row per post per age (`24h`, `7d`), with `posted_at` in ISO 8601 with UTC offset. Leave a count blank if the platform doesn't report it; never enter 0 for missing. Note the platform's definitions of reach, starts and completions beside the post.
- **comments.tsv:**
  - one anonymized row per observation, with `timecode` as `M:SS` (the opening frame is `0:00`–`0:04`, and the loud and quiet test is about `0:04`–`0:10`)
  - type `basic-question` for "what is he doing?" and `character-opinion` for readings of the relationship, with `confusion` used only when someone can't parse it
  - give `thread` IDs so a single thread isn't counted as several
  - a physics `factual-challenge` (for example "socks don't stop creaks") gets `unresolved` until the science editor checks it
- **Below this opener**, in the production thread: the actual URL, account, language, posting time and duration, production deviations, the `results.py` rate lines at 24h and 7d, and a verdict on the prediction: **held / failed / inconclusive**, with counts and denominators. Then one thing to keep, one to change and one direction still unexplored.
