# DRAFT production thread opener · Ten / Hundred

**Backstage draft. Not frozen and not funded.** This pre-fills the [production thread opener](../freeze-template.md) so it's ready if Tom funds this pilot. Before it can seed a production thread, Tom has to fund the pilot and choose a version, every **TBD** has to be filled in, and the section has to be committed. After that, don't rewrite the prediction. Log changes as deviations below the frozen section.

Sources: [vote receipts](../2026-12-07-1154-villa-pilot-ballot.md), [votes.tsv](../votes.tsv), [A · The only-proton photocard](../A.md), [Ten / Hundred versions](../ten-hundred-versions.md), [production kit](../production-kit/ten-hundred.md), [pilot season release plan](../../2026-12-07-1125-particle-villa-gag-derby/pilot-season.md), [results logs](../results/README.md).

---

**Pilot / funding place / ballot receipt:** Ten / Hundred (ballot ID A). Funding place: **TBD** (lead, second or third; the bracket isn't finished). Receipts in `votes.tsv`: `Q1 A` (over B) and `S1 A` (over C, Loose Board). Later bracket rows: **TBD**.

**Frozen board path and Git revision:** **TBD**, depending on the version Tom picks:
- cut A: [A.md](../A.md) + [A.png](../A.png) + [production kit](../production-kit/ten-hundred.md) (the kit only covers cut A)
- V1 Sign Under Me, V2 The Only Neutron or V3 Twelve Years: the matching section of [ten-hundred-versions.md](../ten-hundred-versions.md). Any of these needs a kit delta before production.

Revision: **TBD**, the commit that freezes this file. This draft was written against `1b92c84`, which is not a freeze.

**What Tom actually picked or quoted:**
- From the receipts (verbatim gist, Q1): he could follow the signature, the changed expression and **10 → 100** without knowing their cause, and wanted more information about *that card*.
- S1: A beat C on questions about relationships, status and value. He'd subscribe to both.
- Version picked: **TBD**. Frame or line quoted: **TBD** (none recorded yet).

**Runtime, intended feed, and production ceiling:**
- Runtime: 24 s for cut A, 25 s for V1–V3. **TBD** until the version is picked.
- Feed (platform/account, language, organic or paid): **TBD**. Tom chooses this (pilot season, step 3).
- Ceiling: **TBD**. The draft basis is A.md's estimate: the board costs about $0 extra on the existing subscription, plus 2–4 editor-hours for a voiced animatic. The kit's 9-shot image-to-video plan probably costs more than that. Tom sets the cap.

**Make this beat work:** Letty signs while Rue's gloved finger is already under the foil, and the tent card reads **10** → the audience reads it as a routine sale of "the only proton" → Odd's silver disc becomes a gold plus while Letty's pen is down (arrows out, bench kicks the opposite way) → **TBD** last line or sound, depending on version:
- A: "Refund? It's a pre-debut."
- V1: "Under mine."
- V2: "Eleven."
- V3: the fansub *He'll tell her eventually.*

**Keep physically true:** one spontaneous decay, ³H → ³He + e⁻ + ν̄ₑ. Odd (a neutron) becomes a proton. All three stay in the house. Two arrows leave, and the bench recoils the opposite way. Helium-3 is stable. Any time claim has to be statistical (half-life about 12.3 years, for a population).
**Invented for the show:** the nucleons are people with a hierarchy, a photocard trade and prices. The signing, the sale and anybody's wish don't cause the decay. It lands during the sale by chance.

**Prediction made before release:**
The draft below rests on the 0–12 s open, which is the same in every version. Thresholds are draft defaults for Tom or the editor to confirm before freezing.
- At the 7-day snapshot, among anonymized comments logged from that post, independent threads typed `character-opinion` will outnumber `confusion` threads. They'll be about who outranks whom, what Rue is to Letty or Odd, or who owns the card or its value.
- At least one `character-opinion` or `basic-question` thread will point at a timecode in the flip beat (A: 6–12 s; other versions: **TBD**).
- If the platform reports retention, the steepest drop won't come in the flip beat. **TBD** whether that data is available on the chosen feed.
- **Counts against it:**
  - `confusion` threads ≥ `character-opinion` threads
  - comments that are mostly about the look, wardrobe or hat and never mention a relationship or status
  - the steepest leave point falling inside the flip beat
- **Inconclusive:** reach is below a floor to be set before release (**TBD**), or there are fewer than about 5 independent comment threads. Rerun rather than score.

**Comparison:** **TBD**, set once the slate is funded. The default is another funded pilot posted to the same feed, compared at the same elapsed ages (24h, 7d). Denominators:
- completions/starts
- shares, saves, follows and comments per 1,000 reached
- comment types counted as count/independent threads

Note the relevant differences between the two posts: runtime, posting slot, language, genre feed, and whether either one was boosted.

**Alternate explanation to check:**
- **Packaging, not story.** The glossy K-drama shopping-channel look, Rue's hat and a recognizable fansub style could draw comments and holds whatever the relationship beat does. Check whether the comments mention a person's status or the card's value, or only the look.
- **Distribution.** Posting time, account history or a single boosted thread. Separate low distribution from distribution followed by fast abandonment (reach compared with completion rate).

---

## Logging the result (after a real post exists)

All in [results/](../results/README.md). Add rows only from a real post and real comments, then run `python3 results.py` from `results/` to validate.

- **Identity:** `pilot` = `ten-hundred` (draft slug; confirm when freezing). `version` = **TBD** (`A`, `V1`, `V2` or `V3`, plus a revision suffix if the cut changes). Use the same pair in both files.
- **snapshots.tsv:** one row per post per age (`24h`, `7d`), with `posted_at` in ISO 8601 with UTC offset. Leave a count blank if the platform doesn't report it; never enter 0 for missing. Note the platform's definitions of reach, starts and completions beside the post.
- **comments.tsv:**
  - one anonymized row per observation, with `timecode` as `M:SS` (the flip beat is `0:06`–`0:12` in cut A)
  - type `character-opinion` for status, relationship and ownership comments, and `confusion` or `basic-question` as they fit
  - give `thread` IDs so a single thread isn't counted as several
  - a `factual-challenge` (for example "what left?") gets `unresolved` until the science editor checks it
- **Below this opener**, in the production thread: the actual URL, account, language, posting time and duration, production deviations, the `results.py` rate lines at 24h and 7d, and a verdict on the prediction: **held / failed / inconclusive**, with counts and denominators. Then one thing to keep, one to change and one direction still unexplored.
