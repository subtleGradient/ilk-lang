<!-- openai/gpt-6.2-astra#xhigh · audit · ses_db06825a8ffe20ycPeBFIk04pV · 316 s -->

**The three decisions at `d2bda8d` stand: build the trinucleon form factor, archive the neutron–proton replay, and time the mirror kernel before funding it. The blocking correction is to the instruction to ask Binyamin and wait. He has answered, and the repository now contains code testing part of that answer.**

### Blocking for the project handoff: the chart-wide decision has a new first test

In [Binyamin’s reply to #106, 7 December 2026, 07:33 UTC](https://github.com/lilalittle/asymmetric-tensor/issues/106#issuecomment-7475121913), he distinguishes compact fermionic cores from dilute α states, gives a spectator-dependent pair correction and block immersion energies, and confirms that the lost Coulomb tail and forbidden \(K=2\) Hoyle channel were bugs. His [reply to #105](https://github.com/lilalittle/asymmetric-tensor/issues/105#issuecomment-7475242707) describes the particle/hole ladder and explicitly says it does **not** implement arbitrary \((Z,N)\).

I checked `git diff --name-status 37cc9ff 37fbc6d -- 'repos/asymmetric-tensor/Nuclear Geometry/'`: local `37fbc6d` imports upstream `01ada1f`, **modifies M04 and adds M05**. This does not invalidate the synthesis’s conclusion about `d2bda8d`. It changes the next action from requesting a functional to checking what the supplied one actually determines.

- **Keep the pins separate.** Finish the three old-pin tests and the preregistered α-gas run without changing their Hamiltonians. Do not regenerate an old-pin result from the M04 now at the working-tree path.
- **On `01ada1f`, replay Stage 1 before inventing another saturation cap.** [M05:354–389, 438–475](https://github.com/lilalittle/asymmetric-tensor/blob/01ada1f/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py#L354-L475) computes the singlet-pair energies in a 22-fm box and fits the α response to *solver outputs*, not measured masses. First reproduce the author-reported dineutron crossing at \(\Sigma=0.1621\); then double the box at fixed spacing and halve the spacing separately. A crossing that moves materially is not a resolved physical threshold. I checked the implementation, not that numerical result.
- **The remaining question is narrower:** what target-independent rule selects a new anchor’s geometry and scale? [M05:841–891](https://github.com/lilalittle/asymmetric-tensor/blob/01ada1f/Nuclear%20Geometry/trefoil_05_supernucleon_periodic_ladder.py#L841-L891) assigns nine named nuclei individual scale values or scale pairs. The literal experimental energies feed residuals, not the eigensolver; equally, the code does not derive those scale lists. Reproducing the nine entries is a replay, not held-out evidence for a tenth. Keep the synthesis’s sequestered-chain mass **and** separation-energy tests.

### The previous objections were repaired

1. **Trinucleons.** The per-isotope high-\(q\) stop is back. It covers five resolved rows per isotope in [Collard, Table II (1964)](https://www.osti.gov/servlets/purl/4621238): \(q^2=3.5,4,4.5,5,6\ \mathrm{fm}^{-2}\). I independently folded the published Argonne densities with M01’s Kelly factors and obtained **0.18044 / 0.13935** at \(q^2=4\), and provisional ten-row median errors of **2.87% / 4.51%** for ³H/³He. The cheap comparator is real. The synthesis discloses its choice of the uncontracted operator over my earlier primary and does not permit switching after scoring. I did not evaluate the candidate M03 fold.
2. **Neutron–proton scattering.** The [Daub EXFOR entry, April 2015](https://raw.githubusercontent.com/IAEA-NDS/exfor_master/main/exforall/143/14356.x4) confirms 49 rows and 10.78(12) b at 155 keV. The refined 11.0636 b is 2.36 quoted uncertainties high. The repair correctly distinguishes passing the coarse physics screen from beating ENDF on replication. Resolution folding is an archive check, not permission to retune.
3. **Mirrors.** From the [AME census](../../../../nuclear/atlas/ground-states.csv) I recover electronically corrected interpolation errors of **20.482 and 7.249 keV**, MAE **13.866 keV**. The repair requires *absolute* error plus numerical uncertainty to beat that comparator. There is no timing receipt yet, and no claim that the draft kernel tests the V3.4 operator.

No objection remains to the ranked work **at the requested pin**. The current handoff needs the two-revision distinction so the team neither waits for an answer already delivered nor credits newer code with a chart-wide prediction it has not made.

VERDICT: BLOCKING
