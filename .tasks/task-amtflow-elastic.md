---
id: task-amtflow-elastic
level: low
status: done
blocked_by: ["task-amtflow-cfd-core"]
---

# Make Binyamin's elastic medium (level M3) work in a simulation

M3 adds his Maxwell elastic stress (shear modulus ρ_τ v_s², relaxation time r_e/c) to the fluid. At amplitude A1 the stress tensor becomes unphysical from about 1 τ₀ and the N 96 run blew up at 3.3 τ₀. The user (2026-12-10): try again to make his math work in a simulation; if it is impossible, tweak whatever is necessary until it works. He is not finished with the paper and the math, so changes are expected.

Work through these in order and stop at the first that works:
1. **His equations unchanged, better numerics.** Decide first whether the failure is numerical or in the equations.
2. **His equations, a different reading** where his text allows one.
3. **The smallest change to his equations that works,** preferring one his own theory already suggests. Labelled OURS, with a derivation, what it changes, and the alternatives rejected.

"Works" means: the stress stays physical, energy closes, results converge with grid and time step, and setting the change to zero recovers his equations. It never means that the proton is stable, or that proton and neutron differ.

Done when a level works with receipts, or it is shown why none of the three can, and the findings are written as a note Binyamin could use ([`proto/amtflow/ELASTIC.md`](../proto/amtflow/ELASTIC.md)). A changed model gets its own level name and enters the campaign only through a PREREG amendment.

## Evidence

2026-12-11, worker: [proto/amtflow/ELASTIC.md](../proto/amtflow/ELASTIC.md), frozen choice in [proto/amtflow/elastic/FREEZE.md](../proto/amtflow/elastic/FREEZE.md), receipts in `proto/amtflow/elastic/receipts/`.

- **Step 1 and 2 suffice; step 3 was not needed.** The failure was numerical plus our own throttled solvent. His Maxwell stress with his constants, his Almansi strain deciding the time derivative and nothing added works at wall speed v_s (level `M3e`).
- The stress stays physical, energy closes (2e-5 or better in float64), and the energies at 96, 144 and 192 cells agree within 0.05 %. Nothing was added, so there is no change to set to zero.
- `p` and `p_med` were run only after the freeze.
- `M3e` joined the campaign through A-006 (2026-12-11): 12 runs, 52 GPU-minutes, all clean; status undecided (controls incomplete). Data: `tosh:~/amtflow-data/m3e/`.
