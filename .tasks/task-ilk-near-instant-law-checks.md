---
id: task-ilk-near-instant-law-checks
level: low
status: done
blocked_by: []
---

# Find a near-instant way to check Mayaz laws

Use the `coronagraph` skill to brainstorm ways to get useful feedback on
[`spec.ilk`](../proto/mayaz.ilk/spec.ilk) almost immediately. Start by
reproducing the reported ~16-minute `ilk check` and timing build/setup,
random cases, the exhaustive `expneg` and `gelu` sweeps, and the golden,
poisoned-arena, and ordered-pair checks. Measure fresh runs, unchanged reruns,
and checks after a one-column edit separately.

Mask the obvious approaches before brainstorming, then compare the resulting
candidates with basic profiling fixes. Consider precise evidence reuse,
parallel or vectorized checks, and replacing a sweep with a proof or a
certified error bound if it covers the same domain and tolerance. Look into
the local [Bend checkout](../repos/bend/) and run `bend guide`. Investigate
what Bend and BendTT can establish about the floating-point laws, what would
tie that result to the actual native CPU/GPU implementation, and which
runtime properties still require executing the binary.

Done when a short report gives the measured breakdown, Coronagraph ideas,
and a timed prototype of the most promising approach. Aim for sub-second
feedback on common edits and report the fresh full-check time separately.
For each candidate, state which evidence is recomputed, reused, proved, or
still pending. Demonstrate that a deliberate violation of the covered law
is caught and that changing relevant inputs invalidates reused evidence.
Keep partial feedback distinct from the evidence required for `ilk build`.

## Evidence (2026-12-06, gold + tosh)

Report: [`proto/notes/2026-12-06-near-instant-law-checks.md`](../proto/notes/2026-12-06-near-instant-law-checks.md);
Coronagraph sky (quick, not isolated): `proto/notes/2026-12-06-near-instant-law-checks.sky.toml`.
Tools: `proto/ilk/lawprof.py` (phase timer), `proto/ilk/lawfast.py` (prototype; `ilk.py` untouched, no ledger writes).

- Breakdown (gold, per-phase, exh extrapolated from 1/16): exh sweeps 730 s (gelu 597, expneg 133) of ≈761 s;
  pairs 22.7 s; rand 1.1 s; build 3.7 s. The native cell is ~7% of a sweep; the NumPy reference/compare/stats are 93%.
  tosh: exh 770 s sequential.
- `lawfast quick`: unchanged rerun 0.17–0.26 s (53/53 reused at cell hash); one-column edit of c99/gelu.c 0.94–1.5 s;
  deliberate violation (×1.00002 for x < −5) PARTIAL FAIL in 0.81 s (gold) / 0.94 s (tosh); tolerance tightened in
  spec.ilk → 4 gelu cells invalidated and failing in 1.3 s. A single-float violation passes `quick` (labelled
  PARTIAL, exh pending) and is caught by `sweep`.
- `lawfast sweep` (exact, same figures as the ledger's run_exh strings): fresh expneg+gelu all tiers 262 s gold
  (load 5→12) / 264 s tosh vs 730/770 s; memo warm 114 s / 64 s; after the broad violation 26.7 s on tosh,
  12 chunks re-judged, 6,481,735 floats out of tolerance.
- Bend: F32 operations are postulated (bodiless laws) in base.bend; BendTT cannot prove the fp laws about the native
  cells; the cap column and drivers still require execution.
- Partial feedback goes to build/lawfast/partial.json only; ledger.json is unchanged.

## Evidence (2026-12-06 follow-up, gold + tosh): the sweep routed into `ilk check`

- `ilk check` runs each exh line as one threaded sweep for every tier: the reference is computed once per chunk,
  and a memo of judged output digests is keyed on checker identity, law, evidence line, chunk size, python, numpy and scipy.
  Its records are ledger evidence for `ilk build`, with the same figures as before. `lawfast quick` stays partial (ledger untouched, tested).
- Fixed: checker_identity hashed a 40-character fragment instead of the checker region.
- Device cells' identity now includes the GPU driver (Vulkan loader, ICD manifest + driver library bytes, the NVIDIA
  module version; the macOS build for Metal/Core ML).
- Tests: `proto/ilk/test_ilk.py` passes 12; `proto/ilk/test_check.py` passes 7 (NumPy + gcc). The new tests caught deliberately
  planted bugs (memo key without the evidence line; device hash without the driver).
- tosh, master → new (cold / warm memo): `--col expneg` 165.0 → 56.8 / 15.1 s; `--col gelu` 679.2 → 199.9 / 50.1 s.
  Evidence is identical to master's. gold `--col expneg`: 42.6 / 15.5 s, identical to the previous ledger record (master's
  run aborted at load 18: vulkan buffer allocation). ledger.json not committed.
