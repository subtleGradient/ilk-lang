---
id: task-nuclear-calc-alpha-shape-gen
level: low
status: pending
blocked_by: ["task-nuclear-relativity"]
---

# A judgment-free α-shape generator, so M05 can forecast unseen N = Z nuclei

The [final-M05 audit](../nuclear/theory/results/m05-final-audit.md) found that M05 cannot reach
new nuclei without someone hand-writing candidate shapes, and whoever writes them chooses the
answer. It also found that ⁴⁴Ti/⁴⁸Cr silently fall back to ⁵⁶Ni shapes. Build a generator with no
judgment calls: free minimisation of the M05 Stage-2 energy over α-centre positions (from
random or symmetric starts, many restarts, plus the scale), at a converged Euler grid, using M05's
own kernel at `03af72a` unchanged.

1. Validate on the nine exposed cores: does it find the tournament winners, or something lower?
   This is replay.
2. Write a prereg, committed before any computation: target nuclei ⁴⁴Ti, ⁴⁸Cr, ⁶⁰Zn, ⁶⁴Ge and
   ⁶⁸Se (and more if cheap); observables B and r_ch; comparators liquid drop and a published mass
   table; a stop rule.
3. Run, then score, in separate commits. Check the cards against the holdout/lockbox and log any
   lockbox opening.

If Binyamin supplies frozen shape lists on #105 first, run those too, as a second preregistered
variant.

Done when the validation, prereg, run and score are committed in order, with a verdict.

## Status

- [Exposed-core replay](../nuclear/theory/results/alpha-shape-gen-replay.md):
  all eight starts on each of ¹⁶O, ²⁰Ne, ²⁴Mg and ²⁸Si give checked energies
  below their tournament winners. The lowest differences are −0.157 MeV
  against the continuously rescaled tetrahedron and −3.948, −13.335 and
  −16.617 MeV against the audit's scale mesh. Only one of eight ²⁸Si starts
  found the lowest minimum; its energy is not restart-confirmed.
- [Frozen global-search rule](../nuclear/theory/results/alpha-shape-gen-search-rule.md),
  `5a8abb3`: eight initial starts, four per further checkpoint, at most
  `4*n`; three independent matches within 0.01 MeV, matching geometry and
  radius, and a 0.002 MeV quadrature check. Unresolved results have no
  scored model values. Apply the rule retrospectively to the first four
  cores; extend ²⁸Si, and treat the single ³²S and ³⁶Ar runs only as
  exploratory. No affordability decision will use target data or timing.
- The forecast remains closed. No target geometry, energy, comparator or
  measurement has been evaluated. No lockbox was opened.
- [V2 search rule](../nuclear/theory/results/alpha-shape-gen-search-rule-v2.md)
  frozen at `b1ce2c4`: fresh compact and tetrahedral-growth seeds, full
  descent from Euler order 10, and three independent hits spanning at least
  two seed families. Revalidate on all nine exposed cores. V1 receipts stay
  separate and set the energy benchmarks. V2 has no forecast credit until
  the exposed-core validation and cost assessment finish.
- [V2 validation and per-count costs](../nuclear/theory/results/alpha-shape-gen-v2-replay.md):
  ¹⁶O, ²⁰Ne and ²⁴Mg each confirmed in 8/8 starts; ²⁸Si's −245.42231 MeV
  basin confirmed in 5/8 starts across two families, 4.24840 MeV below
  the next observed basin. ³²S confirmed in 3/8 starts across compact and
  mixed families, 5.71607 MeV below the next basin. Four exposed cores remain.
- Build provenance: `07f6c56` / `bcd87c1` requalified on both hosts.
  The [ledger](../nuclear/theory/results/alpha-shape-gen-v2-replay.md#kernel-identity)
  records the hashes, upstream comparisons and bit-identical endpoint
  replays. Later runs pin the corresponding refactored host receipt.
- ⁴⁰Ca (`n=10`) recovery: after the original SSH connection dropped
  (exit 255), `tools/ilk-remote ps tosh alpha-shape` found the live panel
  PID 639771 in PGID 639754. A read-only exit watcher will copy
  `alpha-shape-gen-v2-calcium` from the host after that process exits.
  This pre-detach launch has no detached job ID. Do not sync or start
  duplicate calcium work before recovery. The independent argon panel on
  cake continues; launch subsequent panels with `--detach`.
