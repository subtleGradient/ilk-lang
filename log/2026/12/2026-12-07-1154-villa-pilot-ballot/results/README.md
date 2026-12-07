# Pilot results

Backstage logs for the observe and listen steps in [Pilot season](../../2026-12-07-1125-particle-villa-gag-derby/pilot-season.md). Both TSVs start with headers only. Add rows only from real posts and real comments.

Run `python3 results.py` (stdlib only) to validate both files and print per-pilot rates. Rates are grouped by snapshot age, then by feed (platform/account), and each rate is printed with its numerator and denominator. If you're testing changes, run `python3 results.py --dir SCRATCH` on a copy.

## snapshots.tsv: one row per post per age

`pilot version platform account url posted_at age reach starts completions avg_watch_s shares saves follows comments`

- `age` is `24h` or `7d`, measured from `posted_at` (ISO 8601 with a UTC offset, e.g. `2026-12-08T18:00-08:00`).
- A blank count means the platform didn't report it. Never enter 0 for a missing value. Rates skip posts that are missing either the numerator or the denominator, and `[k/n posts]` marks a rate that skipped posts.
- Completion rate is completions/starts. Shares, saves, follows and comments are per 1,000 reached. Average watch time is weighted by starts.
- Note the platform's own definitions of reach, starts and completions alongside the post. Compare within a single feed first.

## comments.tsv: one row per anonymized observation

`pilot version url timecode type thread observation verdict evidence_action`

- `type` must be one of `basic-question`, `character-opinion`, `factual-challenge`, `quote-reuse` or `confusion`.
- `timecode` is `M:SS` in the cut. Leave it blank if the comment doesn't point to a moment.
- `thread` is a free-form ID for the conversation. Repeats inside one thread count once as independent threads; the summary prints `count/threads`.
- `observation` is a paraphrase or short excerpt in the original language, without handles. The validator warns on `@`.
- `verdict` is required for `factual-challenge` and only for that type. Use `supported`, `mistaken`, `ambiguous` or `unresolved`. Leave it `unresolved` until the science editor checks the claim, then record the source and any correction in `evidence_action`.
