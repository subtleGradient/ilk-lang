---
id: task-shatter-custody
level: low
status: in-progress
blocked_by: []
---

# Launch custody at the real consumers

Prerequisite named by [the freeze](task-shatter-freeze.md): the [ZOO3 launch trust contract](../proto/amtflow/ZOO3.md#admission-boundary--corrected-after-7458a6d) was only called by fixtures. Connect it to the consumers that exist today (the [store](../proto/amtflow/STORE3.md) and the [replay viewer](../proto/amtstream/replay/README.md)), without a physical run and without any claim of admission.

## Contract, frozen 2026-12-12 before any test of it

**What exists.** The only evidence consumer is `zoo3_map.build_input_map`; no detector, scheduler or physical run calls it. The store and viewer handle RECORD3 diagnostics (MEET) and manufactured controls (octahedron), which are never evidence. `_TRUSTED_LEDGERS` is empty, so no E3 evidence run can be admitted anywhere.

**Rules** (`custody3.py`; every refusal is an explicit `raise`, never `assert`):

* C1. A compact input's custody class is **derived**, never read from a label: `control` iff its (case, recipe sha256, whole-state digest) equals a pin in `custody3.PINS`. The pins are constants taken from the [RECORD3 receipts](../proto/amtflow/RECORD3.md#evidence--2026-12-12) (cake and tosh builds), independent of the data and of every caller label. Same custodian as the code (this repo): the independence is from labels and data, not from us.
* C2. **Missing** custody refuses: no recipe, no epoch, or a recipe (build) with no pin.
* C3. **Inconsistent** custody refuses: epoch bound to another recipe, a changed, dropped, or extra sample (digest differs from the pin), extra files in the input directory, an unreadable recipe.
* C4. **Relabel** refuses: a control offered as `fresh` judgement or `holdout` evidence to the store, unless the caller declares `labelled_copy=True` (a pressure-test replica, recorded as such); any evidence claim (`kind=evidence`, `synthetic=false`, `E3/v1` or an `e3:` run ID) on RECORD3 data, which goes to `build_input_map` and is refused while no ledger is pinned.
* C5. The store records `custody` in the receipt (class, pin, `evidence: false`); a refusal leaves the store byte-identical.
* C6. The viewer's `reconstruct` verifies custody first, writes it into `run.json` and the `input` event, and shows it; the server lists an input without custody as unreadable.
* C7. All of it holds under `python -O` and `-OO`: no `assert` statement in `custody3.py`, `zoo3_map.py` or the `ensemble3` validation path (AST scan), the checks pass under `-O`, and a deliberately disabled gate makes the same checks fail (the checks are live).
* C8. Nothing here claims physical admission. Custody class `control` never becomes evidence.

**Pass marks.** Every test below passes on tosh under normal, `-O` and `-OO`; the existing ZOO3 custody tests, STORE3 check and the viewer `check.sh`/`store_check.sh` still pass. Any change after seeing results gets a new version.

**Tests (frozen list).** `custody3_check.py`: pinned MEET and faces pass; unpinned build, missing files, swapped epoch, altered/dropped/extra samples, extra file, wrong recipe all refuse with the named reason; store refuses a control relabelled fresh/holdout and an evidence claim, leaves its bytes unchanged, and records custody on success; viewer reconstruct refuses what the store refuses; evidence-labelled RECORD3 data is refused by `build_input_map`; AST scan; disabled-gate negative control.
