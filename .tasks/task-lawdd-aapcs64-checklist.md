---
id: task-lawdd-aapcs64-checklist
level: low
status: in-progress
blocked_by: ["task-needs-attention-2026-12-11"]
---

# Write the AAPCS64 checklist, and have another model family review it

[The ratification procedure](../ilk/lean/RATIFY.md) cites a standard only through a shared checklist,
`ilk/lean/anchors/<std>.toml` (format: the `ilk/ratify.py` docstring, "checklists"). `ilk ratify` makes one mandatory
for every tier that has a `laws/<col>.<T>.ilk.lean`. None exists, so since `law_aarch64` landed, G1 refuses
[`bias`'s law](../proto/mayaz.ilk/laws/bias.ilk.lean) and it is `draft`, though the same law earned `cross-checked` without
that file ([evidence](task-lawdd-bias-crosscheck.md)).

Write `ilk/lean/anchors/aapcs64.toml` with `tiers = ["aarch64"]`: numbered verbatim sentences from a pinned revision of
Arm's AAPCS64. Cover at least: argument registers and their widths, callee-saved x19–x29, SP and the low halves of
v8–v15, the link register, SP alignment at a call, memory below SP, and FPCR (the red team's finding). Include Apple's
rule for x18 as its own source. Then an agent whose family is not the author's reviews it and fills in `[review]`.
A review by the author's own family is `same-family`, which does not pass G1.

Then cite it where `anchors.toml` in `proto/mayaz.ilk/laws/bias.ratify/` now assumes the standard (`aapcs64`, `a64-stack`,
`a64-call`), and re-run `ilk ratify proto/mayaz.ilk --col bias` on tosh.

Done when G1 passes for bias with `law_aarch64` in place and the law is `cross-checked` again.

## Evidence

### 2026-12-11: checklist written (lane/aapcs64, claude-sonnet-5-5, family anthropic); review still missing

- [`ilk/lean/anchors/aapcs64.toml`](../ilk/lean/anchors/aapcs64.toml): 49 numbered verbatim sentences, each with its
  source and section. Sources: Arm's `aapcs64/aapcs64.rst` at abi-aa tag `2026Q3` (commit `a1b53459`, issued
  3 November 2026, sha256 `27a16f53...`), and Apple's "Writing ARM64 code for Apple platforms", retrieved 2026-12-11
  as the page's JSON (the HTML is a script shell; sha256 `28ce5b25...`). Both were downloaded into a scratch directory
  that is not in the repo; the checklist records each URL, revision, retrieval date and sha256.
- Covered: argument registers x0-x7 and v0-v7, NGRN, C.9 (pointers and integers up to 8 bytes fill one x register),
  unused bits unspecified, callee narrows, LP64, 64-bit pointers, tags (items 3-12); IP0/IP1, r18 platform-specific,
  Apple reserves x18, r19-r29 and SP callee-saved, NZCV undefined (13-18); BL/LR and normal return (19-20); frame
  pointer, AAPCS64 and Apple's rules (21-23); v8-v15 low 64 bits, FPSR, FPCR (NEP zero at entry and return, reserved
  bits unmodified), global register, z8-z15, PSTATE.SM non-streaming (24-34); address regions, top-byte-ignore,
  little-endian view, code-only execution (35-38); stack base/limit, active and inactive regions, no access to
  `[limit, SP)`, SP mod 16 at any SP access and at a public interface, argument stack space, Apple's 128-byte red zone
  and 16-byte SP (39-49). Sentences of **(Beta)** sections carry `beta = true`.
- Mechanical check: `python3 -I ilk/lean/anchors/quotes.py ilk/lean/anchors/aapcs64.toml DIR` (new; it documents
  the rendering rule for "verbatim": markup removed, whitespace collapsed, grid-table cells joined) prints `49 items,
  2 sources: every source matches its sha256, every item is verbatim in its section`. Negative test: a copy with one
  word changed, one wrong section and one wrong sha256 gave 10 problems, exit 1.
- Cited in [`bias.ratify/anchors.toml`](../proto/mayaz.ilk/laws/bias.ratify/anchors.toml): `aapcs64` and `a64-stack`
  are now rank-1 `std = "aapcs64"` anchors whose `covers` name the items they lean on; `a64-call` stays an assumption
  but its `why` names the items behind the register mapping and what remains the drafter's (the reading of ilk.h's
  prototype, the return address outside the cell, the A64 model). Clause `returns` and `pre_aarch64.3` are no longer
  assumption-only.
- `tools/ilk-remote tosh -- ilk ratify proto/mayaz.ilk --col bias`: G1 `fail`, and every failure is the missing review
  (`aapcs64`, `a64-stack`, `m:abi:aapcs64`: "checklist aapcs64 has no [review] (model, family): not reviewed"). The
  other G1 line (`m:source.1` unread on tosh) is a note, as before. Label: `draft`.
- Gaps in `law_aarch64` against the checklist (not edited here; another lane owns the law and the proof):
  1. FPCR (items 27-30): the A64 `State` has no FPCR, so the law cannot say NEP is zero at return or the reserved bits
     are unchanged. bias.s has no FP arithmetic and no `msr`/`mrs`, so the cell is fine; the law is silent.
  2. Stack limit (39-42): `pre_aarch64` asks `8 * Lq <= sp`, not that `[sp - 8 * Lq, sp)` lies above the thread's
     stack limit. The limit is not a name the law has.
  3. Inactive region (43, and Apple's 47): the footprint allows the scratch below the entry SP but does not say each
     access happens after SP has moved below it. bias.s does `sub sp` first, so the cell complies; a cell that wrote
     below SP would satisfy the law too, and the model, which has no interrupts, cannot see the difference.
  4. Tagged addresses (11, 36): addresses are natural numbers over all 64 bits; under top-byte-ignore, two pointers
     with different tags can name the same bytes, which `disjoint` would call apart. No anchor assumes untagged
     pointers; `a64-call`'s why now names it.
  5. PSTATE.SM (33-34): the NEON cell needs a non-streaming entry; the model assumes it, and neither the law nor `pre`
     says it.
  The law asks more than the standard on x30 (LR is not callee-saved) and on x18 under Linux; that is a stronger
  law, not a gap.
- Friction: `ilk ratify` lists a checklist's items once per anchor that cites it (`sentences()`), so G6's judge would
  see these 49 sentences three times (`m:abi:aapcs64`, `aapcs64`, `a64-stack`). Also, filling in `[review]` changes the
  checklist's sha256, so the two `sha256` lines in `bias.ratify/anchors.toml` must be updated with it.
- Left: a review by a family other than anthropic, filled into `[review]` (model, family, session, date); then
  re-run ratify on tosh. Done-criteria (G1 passes, law `cross-checked`) are not met.

## Brief for the outside reviewer

You must not be an Anthropic model ([families](../ilk/lean/ratify.toml)). Work in a fresh lane from master.

1. Download the checklist's two `fetched` sources into a new scratch directory and run
   `python3 -I ilk/lean/anchors/quotes.py ilk/lean/anchors/aapcs64.toml THAT_DIR`. Judge whether its rendering rule is honest
   "verbatim".
2. Read every item against its source: in context, no dropped qualifier, right section, right `beta` flag.
3. Judge coverage for a leaf cell called from C that touches memory, NEON registers and stack below its entry SP, on Linux
   and Apple. List any rule it must obey that the checklist lacks.
4. With problems: write them in Evidence and leave `[review]` empty. Without: add `[review]` (`model`, `family`, `session`,
   `date`), update the two `sha256` lines of the `std = "aapcs64"` anchors in `proto/mayaz.ilk/laws/bias.ratify/anchors.toml`,
   and run `tools/ilk-remote tosh -- ilk ratify proto/mayaz.ilk --col bias`.
