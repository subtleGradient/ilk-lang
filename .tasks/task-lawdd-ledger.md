---
id: task-lawdd-ledger
level: low
status: done
blocked_by: ["task-lawdd-bias-footprint"]
---

# Record proofs as ledger evidence keyed by everything they depend on

Add a `proof` evidence kind (with its verdict level: L1 footprint, L4
functional) to `ilk check`/`ilk prove` and to `proto/ledger.json` records.
The identity covers:
- the cell hash (its bytes and build identity, as today);
- the law file;
- the proof file;
- the ILK Lean library (semantics, decoder, loader);
- `SUBSET.md`/`ADMISSIONS.md`;
- the Lean toolchain.

An unchanged proof is reused without running Lean, and `lawfast quick`
reports it as reused. Proof evidence never replaces golden or driver
evidence, and `ilk build` treats it as additional. Decide whether a passing
L4 proof may stand in for a `rand` line, and write the decision down.

Done when tests show that: an edit to any input in the identity invalidates
the record; an unchanged re-run takes under 0.3 s; a record from tosh is
accepted for the aarch64 cell, because proofs are platform-independent
while the cell bytes are fixed by the build identity (state this rule
explicitly); and `python3 ilk/test_ilk.py` passes.

## Evidence (2026-12-11, lane/lawdd-retro)

**Status `done`:** every done-criterion is met. [Honest labels](task-ilk-honest-labels.md) and the proof lanes had delivered the
record, its levels (footprint, functional) and the display. The audit found the rest missing, and one real fault.

**The fault.** The record's key was a hash of the generated Lean text: law, words and proof. That text only says
`import IlkLean`, so the model was not covered. Editing `Sem.lean` left `ilk status` saying `proved (draft law)`.

| criterion | before | now |
|---|---|---|
| an edit to any input voids the record | law, words, proof only | each part hashed and named: text, Lean library, subset files, toolchain, checker (`labels.PROOF_PARTS`) |
| an unchanged re-run under 0.3 s | always ran Lean | `reused`: 0.29 s on tosh (three runs, whole process), 0.2 s on gold. `--fresh` runs Lean anyway |
| a tosh record counts for the aarch64 cell | true, not written down | the rule is in [prove.py](../ilk/prove.py), "Proof records", and now checked (below) |
| `lawfast quick` reports it | no | `REUSED …@proof` or `STALE …@proof` with the part that changed |
| never replaces other evidence | true | stated, and a test shows `ilk build` does not bind by it |
| `python3 ilk/test_ilk.py` passes | | 108 tests OK on tosh (2 skipped) |

- **The platform rule needed one more tie.** A proof is about words, so it holds on every platform. But nothing checked that the
  Lean words were the committed listing's, on a host that cannot build the cell. `prove` and `status` now compare them.
- **Decision: a proof never stands in for a `rand` line.** `rand` runs the real toolchain, calling convention and chip against the
  NumPy `\law`; the proof assumes a model of the chip and a Lean copy of the law. `rand` takes seconds.
- **The cell hash** is not in the key, because it includes a platform's build identity. The words are in the key instead, and
  the listing gate ties each platform's build to them.
- Also fixed: the law's label is recomputed, not read from the record, so a lapsed ratification can't linger; `ratified v2`
  no longer prints as `proved (ratified v2 law)`; `ilk merge` takes proofs one by one, so one host's proof can't drop another's.
- **Re-proved** under the new key on tosh (22 s) and cake (11 s): `earns: proved (draft law)`. 7/7 mutants still rejected on tosh.

**Cost to know about:** any edit to `ilk/lean/`'s library, the subset files, `prove.py` or `subset_gate.py` voids every proof until
it is re-run, even an edit to a comment. A lane that changes them must re-run `ilk prove` before merging.

**Trusted-base change to report:** `prove.py` now accepts a stored verdict without running Lean, so the ledger file is trusted as
far as its hashes match. It always was for `status`.
