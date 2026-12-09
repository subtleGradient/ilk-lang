---
id: task-lawdd-ledger
level: low
status: pending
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
