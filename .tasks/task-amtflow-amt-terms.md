---
id: task-amtflow-amt-terms
level: low
status: in-progress
blocked_by: ["task-amtflow-plan", "task-amtflow-cfd-core"]
---

# Add Binyamin's AMT terms and the nucleon initial conditions

Implement GOVERNING.md on top of the CFD core: his medium's constitutive law, the trefoil tube initial conditions for proton, neutron and the lobe variants, cavitation if his theory has it. Each term carries a provenance tag. Check against his stated numbers (circulation, wall speed, energies) and record the deviations.

Done when single-nucleon runs reproduce his stated per-nucleon quantities or the deviation is documented, with receipts.

## Evidence

2026-12-10, worker. Details and limits in [proto/amtflow/SOLVER.md](../proto/amtflow/SOLVER.md).

- **Initial conditions:** every row of GOVERNING §5, the swaps, the three readings and the light nuclides build; all his printed geometry is matched (`receipts/ic-check.json`). Helicity at t = 0 agrees with the linking numbers within 3.1 % (`receipts/helicity-ic.json`).
- **Terms:** M1, M1b, M2a and M2b run, each with a provenance tag, with the energy balance closed to 1e-3 or better (smoke runs at N 96).
- **M3 is not released.** Its energy closes to 1e-4, but at A1 the stress loses positive definiteness and N 96 blows up. The loop cannot claim it.
- **Core lines at 0.05 tau0**, live. Runs made with 0.25 are smoke.
- **Amendment A-004:** 12-strand bundle, a geometric closure argument, with its t = 0 check.
- **Negative control:** `p_med` against `n` exceeds the chaos split a thousandfold. Explained by the 0.14 % size and the fixed grid (`receipts/similarity-pmed-n192.json`); the planner has to rule on the stratum.

Open: his stated flow numbers (wall speed, pipe speed, swirl at r_t, spin, energies) are recorded as raw series in every run but not yet tabulated as deviations. That table is the report's `his_numbers`. The task closes when it exists.

