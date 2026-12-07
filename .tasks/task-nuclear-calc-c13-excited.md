---
id: task-nuclear-calc-c13-excited
level: low
status: done
blocked_by: []
---

# Forecast the ¹³C excited states and the 3,854 keV branching with M04 Full-K

¹³C's excited states (3,089 1/2⁺, 3,684 3/2⁻, 3,854 5/2⁺) and the 3,854 keV state's three-way
γ branching are model-unseen: M04 and M05 compute only the ground state, and that is currently
neutron-unbound at `03af72a` (S_n = −1.474 MeV; see the
[audit](../nuclear/theory/results/m05-final-audit.md)). The data is public; see the ENSDF
snapshot.

1. Decide whether a forecast is meaningful while the model's ground state is unbound. If it
   isn't, stop and say so; that is a finding.
2. Otherwise preregister. The configuration lists are judgment calls, so freeze them by a stated
   rule, e.g. Binyamin's own Full-K route from #110 (`MultiWidthGCMEngine` + `run_full_k_cov`)
   with a fixed basis-growth rule and convergence stop, before any excited-state energy is
   computed. Fix the observables (Ex of three states; the 3,854 keV branching if a transition
   operator acting on the computed states exists, otherwise energies only); the comparator
   (Cohen–Kurath p-shell can't make positive parity, so cite an appropriate published
   p-sd calculation or say none found); and the tolerances.
3. Run, then score, in separate commits.

Done when there is either a documented stop decision, or prereg, run and score committed in
order.

## Evidence

- Step 1: [stop decision](../nuclear/theory/results/c13-excited-stop.md), commit `6c002a4`. With S_n = −1.474 MeV in the [M04 replay](../nuclear/theory/results/m05-final-audit-work/m04/m04-full-cake.txt), all positive excitations from the published 1/2⁻ reference lie in the open neutron channel.
- Read `gh issue view 110 -R lilalittle/asymmetric-tensor --json comments --jq '.comments[].body'` and checked M04 lines 2230–2248 against the [Full‑K recommendation](https://github.com/lilalittle/asymmetric-tensor/issues/110#issuecomment-7477591227). The ¹³C block already uses Full‑K; its finite basis does not identify continuum poles.
- Used the existing cake run (`5ec5b55`, 2178.6 s, 6.18 GiB peak RSS). No new model run, remote lane, or ENSDF comparison.
