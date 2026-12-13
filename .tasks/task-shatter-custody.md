---
id: task-shatter-custody
level: low
status: done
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

## Evidence — 2026-12-12

[`custody3.py`](../proto/amtflow/shatter/custody3.py) (pins from the RECORD3 receipts, cake and tosh), wired into `Store.add` ([store3.py](../proto/amtflow/shatter/store3.py)), `reconstruct`/`archive_info` and the viewer banner. Checks: [`custody3_check.py`](../proto/amtflow/shatter/custody3_check.py), on tosh (nice, one thread, lane `amt-custody`, scratch data), normal, `-O` and `-OO`: **all PASS under each**.

* Pinned MEET and octahedron pass as `control`, `evidence: false`. Refused with the named rule: nonexistent directory, missing epoch or recipe, unreadable recipe, extra file, unpinned recipe hash, a valid input of an unpinned build, an edited parameter, an epoch of another recipe, and an altered (1e-8), dropped or extra sample (state digest differs from the pin).
* Relabels: a control offered to the store as fresh judgement or holdout is refused (C4); `kind=evidence`/`synthetic=false` or an E3 generator/ID on RECORD3 data is refused; relabelled data given to `build_input_map` is refused (no pinned ledger). A refusal leaves the store byte-identical. A pressure-test replica must declare `labelled_copy=True`, which is recorded in the receipt beside `custody`.
* Neither the store nor the viewer accepted any of the bad inputs. The viewer records custody in `run.json` and the `input` event, shows it in the banner and lists an input without custody as unreadable.
* No `assert` statement in `custody3.py`, `zoo3_map.py`, `ensemble3.py`, `store3.py`, `record3.py` or `reconstruct.py`. With the gate stubbed out, both consumers accept all three inputs that only the pinned digest can refuse, so the checks are live.
* Still passing: ZOO3 custody tests (5), STORE3 check, viewer `check.sh` and `store_check.sh` (both viewport sizes).

**Not done, precisely.** No physical consumer exists: no detector, scheduler or run reads `build_input_map`, `_TRUSTED_LEDGERS` is empty and E3 has issued only development seeds, so nothing here admits evidence. The pins share a custodian with the code (this repo); they are independent of data and labels, not of us. Remaining for [the freeze](task-shatter-freeze.md): an independent custodian that issues fresh E3 seeds and pins the finalized `e3-custody/1` ledger, an evidence payload format, and the detector/scheduler call to `build_input_map` with the actual run bytes. Other builds (gold, other hosts) have no pin and are refused until pinned from a RECORD3 receipt.

## Review — consumed-data consistency, 2026-12-12

Question: does a pinned receipt describe the bytes the consumer actually used? `custody3_race_check.py` injects changes deterministically (a hook that mutates the source right after a read, no timing) on tosh, nice, one thread, lane `amt-custody`, scratch data, under normal, `-O`, `-OO`.

**Reproduced on the first version** (`-O`): 
* S1 store: the source `epoch.npz` replaced after `Store.add` loaded it and before it copied it. The receipt said `state == pin` while the **stored epoch was the altered one**.
* S2 viewer: replaced between `custody3.verify` and `reconstruct`'s own load. The run recorded `custody.state == pin` while the **reconstructed state differed**.
* S3 `verify(directory, frames)` accepted an altered directory as `control` when given the good frames.

**Not reproduced:** renumbering. Shifted step keys, swapped sample payloads, a reversed step list and a renamed last step were all refused, but only because each frame's time (`step*dt`) is part of its hashed state. I made that explicit anyway: each pin now carries its exact step list.

**Fix (minimal).** `custody3.snapshot(dir)` reads each of the two files once into a private temporary directory, rejects symlinks and any other file, verifies that copy, loads the frames from it (never caller-supplied) and records the sha256 of both files in the custody record. `verify(dir)` no longer takes frames. `Store.add` and `reconstruct` consume only the snapshot, and `Store.add` also checks that the staged `run.json`/`epoch.npz` hash equals the verified one before publishing. `archive_info` reports custody fields from a snapshot. Cost: one extra copy of a 3.8 MB file and no extra load for the store.

**After the fix:** S1–S5 all HELD in all three modes (S5: a symlinked input is refused). `custody3_check.py` passes in all three modes; its negative control now disables `_check`, since `verify` is no longer the gate. ZOO3 custody tests, STORE3, viewer `check.sh` and `store_check.sh` still pass.

**Limits.** The snapshot closes the gap between verifying and consuming; it is not a concurrency system. A source changed before the single read is judged on the changed bytes (and refused if it no longer matches a pin). `store_resolve` links store files into the viewer archive, and the viewer snapshots those again; nothing guards the store directories against an external writer, as in STORE3.
