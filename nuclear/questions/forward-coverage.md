# Which forward cells should the pilot expand to, and which should it leave open?

Decide before scoring. Evidence already public: H-A6 (closed forms 4 and 12
gas; both outside 1 GHz), D transfer (joint adjustment leaves clean branch
open), three runnable radii/energies in the upstream M03 stdout. These are
development cells, not untouched holdouts. The aim is a small honest coverage
matrix, not a catalogue mislabeled as prediction.

Prior: first test transfer of the **contract** across ³He⁺/⁴He⁺ 1S–2S
(independent measurement missing), neutral ⁴He first ionization (route in
the upstream cheat sheet), ³He/⁴He ground-state binding or radius and one
well-measured light unstable nuclide. Prefer properties of light stable atoms
and low-energy structure or natural lifetimes. No operational reactions or
application engineering. Only use sources already verified and pinned, or
declare a gap. Distinguish actual measurements, evaluated masses/levels,
stable (not a measured infinite lifetime), censored bounds, unknowns and
theory-only references. Include an executable CPU baseline for at least one
new cell, a tiny declared reference-data holdout for schema checks (identify
overlap/limitations), uncertainty and cost gates. Use the same scoring rule
for conventional and upstream routes and separate unsupported from missed.
Estimate time and memory as a function of workload, not universal gas per
nuclide. Do not compute new residuals to design the test.

Read [`.tasks/task-nuclear-forward-coverage.md`](../../.tasks/task-nuclear-forward-coverage.md), [`nuclear/working-decisions.md`](../working-decisions.md),
[`nuclear/data/README.md`](../data/README.md), [`nuclear/upstream/history-light-results.md`](../upstream/history-light-results.md) and
[`nuclear/upstream/changes-cb149d3-to-d2bda8d.md`](../upstream/changes-cb149d3-to-d2bda8d.md). Specify exact roster, case
conventions/acceptance, references and permitted input IDs, null/fitted
alternatives and the decision that would support expanding versus narrowing.
If a nuclear pilot enclosure is not yet available, freeze conditional branches
for that result rather than assuming it passed. Name what would reopen each
important open cell. Keep it executable on one CPU in minutes, not days.
