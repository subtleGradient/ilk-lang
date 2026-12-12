---
id: task-amtflow-no-fudge
level: low
status: in-progress
blocked_by: []
---

# Verify singularity handling across AMT evidence paths

Apply [Tom's rule](../proto/amtflow/AGENTS.md) to shatter (including native), elastic/campaign and alternatives. SA-2's planar solver has a density floor; zero pressure or a cell at that floor does not establish an empty cavity. Treat affected outputs as diagnostics only.

Done when each path has an audit receipt, an evidence gate or verified strict implementation, and boundary tests showing exact limits or explicit unresolved stops without state repair. Check accelerated parity and provenance. Record historical scope and any needed fresh-seed amendments.

Source at `02617fb`: [preprint](../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L2307) and [Lean](../repos/asymmetric-tensor/AsymmetricTensor/Applications/Electromagnetism.lean#L540) distinguish interior identities from a cleared boundary polynomial. Neither gives a general evolution step through cavitation. Compare [equilibrium traction](../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L642) and [spherical collapse](../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L217) before extrapolating to a newly opening interface.

## Evidence: shatter (2026-12-12)

[Strict audit and refinement receipt](../proto/amtflow/SHATTER-STRICT.md): strict reference checks passed on cake; native `crun` gated. S1 and SA-1/2 are diagnostic only. No post-opening inference. Include the earlier cavity/G1 and native `lrun` paths in the audit before reusing them. Numerical flux losses must be measured under refinement; no interpreting shock losses as physical without a justified admissibility law.

## Evidence: campaign, elastic and loop paths (2026-12-12)

[NO-FUDGE-AUDIT.md](../proto/amtflow/NO-FUDGE-AUDIT.md): 12 sites audited, the M2 throttle floor and the α_s² clips removed (strict mode, `Unresolved` exit 6), legacy replay behind `AMTFLOW_LEGACY_FLOORS=1` with `solver_identity` recorded (replay agrees with a stored run to 6e-16), M2 held and its two running jobs parked at checkpoints, loop deployed with its accepted-commit list preserved. N 96 boundary tests on tosh: M2b A1 and A2 both stop unresolved at t = 0. Open: shatter, amtline, alternatives paths; a prereg for M2 below α_s² = 0.

## Evidence: cross-path follow-up (2026-12-12)

[STRICT-CROSS.md](../proto/amtflow/STRICT-CROSS.md) records `strict-2` campaign and elastic boundary checks, checkpoint and report gates, P1/P3/P4 evidence holds, historical scope and fresh-seed requirements. Cake CPU: 186 Torch cases passed, including all seven draft columns. The draft has no C99 implementation. The N24 M2b probe stopped unresolved at initialization with its input preserved. No interface-opening law follows from the source comparisons above.

**Still in progress:** `strict-2` accelerated parity and provenance are unverified; those runs cannot score. The CUDA/Metal receipts cover `strict-1` only. See [shatter strict](task-shatter-strict.md) for the separate shatter/native verification and [surface controls](task-shatter-surface1d.md) for G1, `lrun` and flux-loss evidence.
