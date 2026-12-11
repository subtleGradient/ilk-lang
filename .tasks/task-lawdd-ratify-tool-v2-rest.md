---
id: task-lawdd-ratify-tool-v2-rest
level: low
status: pending
blocked_by: ["task-lawdd-ratify-tool-v2"]
---

# `ilk ratify`: the two v2 checks still missing, then `IMPLEMENTS = 2`

[task-lawdd-ratify-tool-v2](task-lawdd-ratify-tool-v2.md) implemented procedure v2 in [ilk/ratify.py](../ilk/ratify.py)
except two checks of G5, so `ratify.IMPLEMENTS` is still 1 and no law is stamped `ratified v2`:

1. **G5(a) layout.** RATIFY.md: "with the G3 outputs placed in memory by `ilk`'s own layout for the signature (the
   one `check` calls cells with)". Today the word function and the cells come from `mutants.toml [supersede]`, written
   by the drafter. The tool flips every bit of every cell. Derive the memory image (addresses of every element rank 2
   defines, element width) from the column signature and the layout `ilk check` uses, and drop `word`/`cells`.
2. **Rejection witnesses of law Props without arguments.** `law_<T>` (and any nullary law Prop) is a statement about
   the cell's own run, so `∃ args, ¬ conjunct` cannot be stated for it. The tool reports these as unchecked. Fix a
   form (for example `law_<T>` defined as `law_<T>_of <the cell's words>`, so a witness is a changed run: one saved
   register changed, one write outside the footprint), write it into RATIFY.md through a RATIFY-LOG entry, and check
   it.

Then set `IMPLEMENTS = 2` and point `FullRun.test_can_stamp_ratified_v2` at the real constant, without the patch.
Wait for [task-lawdd-ratify-redteam-xfamily](task-lawdd-ratify-redteam-xfamily.md) if it has amended the
procedure to v3 by then.

Done when `ilk ratify` stamps the fixture `ratified v2` with `IMPLEMENTS = 2`, and a test refuses each of the two
checks on broken input. Run it on tosh or cake.
