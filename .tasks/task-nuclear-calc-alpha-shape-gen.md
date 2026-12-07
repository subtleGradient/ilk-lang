---
id: task-nuclear-calc-alpha-shape-gen
level: low
status: in-progress
blocked_by: []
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

- [Exposed-core replay](../nuclear/theory/results/alpha-shape-gen-replay.md): the first
  eight starts on each of ¹⁶O and ²⁰Ne all give checked energies below their
  tournament winners: 0.157 MeV below the continuously rescaled regular
  tetrahedron and 3.948 MeV below the stretched pin on the audit's scale mesh.
  Shape, scale, orientation and timing receipts are linked there. The other
  seven exposed cores are not yet validated.
- The forecast remains closed. No target geometry, energy, comparator or
  measurement has been evaluated. No lockbox was opened.
