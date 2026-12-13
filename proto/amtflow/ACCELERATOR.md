# From two compression fronts to a particle collision

**First deliverable: a replay that tells us where the first circulation entered.** If it came through the drive, the replay should show that too. This is the proposed simulation sequence under the [source hold](../../.tasks/task-source-reset.md). [Live tasks](../../.tasks/task-shatter-accelerator.md) · [Original accelerator argument](sources/wiki/accelerator.md).

## What we can take directly from Binyamin

In [CM 169–201](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L201) the inclined plane resolves the shear available under compression. Opposing layers on that plane turn the intervening material. The pressure account then charges longitudinal and rotational motion against one reserve. In [CM 1027–1054](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1027-L1054) a vortex with a mass and a core radius already exists. Impact changes the balance between convection and damping. The simulation must earn that second starting state.

| Stage | Source to transcribe | What must be settled before using it |
|---|---|---|
| Intact wave | [CM 141–166](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L166) | Here `u` is displacement. Identify material velocity separately. Distinguish the named bulk speed from the longitudinal response of the full operator, which also contains shear stiffness. |
| Momentum | [Preprint 421–515](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L515) and v6.1 [`kinematic_navier_stokes_clebsch_eq46`](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1609-L1627) | Track the shear-free weak-field expansion, dynamic density and half factors. Lean takes product rules, continuity, conservation and stress partitions as hypotheses. Identify what supplies them at rest and during overlap. |
| Slip and circulation | [CM 175–188](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L175-L188) | Trace vorticity entering with the fronts separately from stretching, compression and the density–pressure gradient cross product. What establishes the transverse gradient before the couple acts? |
| Inception and beyond | [Preprint 516–575](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L575), [CM 217–235](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L217-L235) and [558–576](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L558-L576) | Locate the transition from compatible flow to defect inertia and the conditions for the moving boundary. Neither the pre-existing sphere nor a standing-wave root supplies initial wall data by itself. |
| Impact | [CM 945–967](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L945-L967), [1027–1064](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1027-L1064) and [condensed 2390–2428](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2390-L2428) | Identify the mass, length and probe behind each coefficient. Flag electron-referenced times as conditioned. Never choose the desired particle mass to set the viscosity of the intact medium. |

### Checks before writing the first update

**Keep two rest references.** The [critical pinch-off ratio and the internally loaded defect](sources/wiki/accelerator.md#before-choosing-a-resting-reference) need separate labels. Do not require all recovered projectiles to have `Re_q = 2` to qualify for flight.

For the Lecture 7 comparison use its own viscosity premise. The [May revision history](sources/TRANSLATE-REYNOLDS.md) traces `Re_c ≈ 137` to an earlier viscosity prescription. Preserve the electron collision argument separately; it does not supply a second cascade switch.

**Pair-production reference.** [May §199](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=244) supplies a hard wave and a heavy nucleus’s gradient. [Page 245](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=245) gives `Eγ ≥ 2mₑc²` and a separate pressure condition. The [volume history](sources/TRANSLATE-PAIR-VOLUME.md) supports the entrained-share reading without explicitly identifying both product labels. Do not infer two full strain integrals or add another factor of two.

| Decision | Source record |
|---|---|
| What enters from outside? | [Intact wave](sources/FRONT-WAVE.md): specify the boundary quantity, spatial profile, timing and release. Keep the source’s bulk and P-wave conventions distinct. |
| What drives motion from rest? | [Compatible momentum](sources/FRONT-MOMENTUM.md): the dynamic density weighting vanishes at rest. Do not divide by it to initialize acceleration. |
| Did the launch supply the couple? | [Launch provenance](sources/FRONT-LAUNCHES.md): G5 supplies the velocity gradient. RANDOM-LOAD already records a kick at step zero. |
| What changes during contact? | [Slip trace](sources/FRONT-SLIP.md): follow both velocity derivatives, incoming vorticity and pressure–density alignment. The step from imposed compression to first slip remains open. |
| What initializes a new boundary? | [Inception to moving wall](sources/FRONT-DEFECT.md): identify the first surface, normal speed and transfers before continuing through yield. |
| Which coefficients are available? | [Transport scales](sources/IMPACT-TRANSPORT.md): distinguish a known core’s viscosity from an intact-medium input. Resolve the mixing length before lock and the bulk response. |
| Which observation counts as rupture? | [Impact and yield](sources/IMPACT-YIELD.md): identify the impact clock and strength, then track actual changes of connectivity and outgoing flux. A specified electron collision is a separate conditioned case. |

## First replay after admission

Our diagnostic design, separate from the random discovery sample:

1. Begin at uniform pressure, zero motion and zero stored perturbation. Launch finite compression pulses through a documented drive, switch it off before overlap and retain the incoming fields. Record work, impulse, torque and circulation injected by the drive. Zero net spin can conceal two counter-rotating regions.
2. Compare rest, either pulse alone, a centered pair and mirrored offsets at matched incoming energy for the pairs. Keep the same pulse profile and analysis times. A prescribed sliding layer is a separately labelled instrument control. In the [old ensemble](COLLIDER-PLAN.md#2-the-generic-ensemble), G1 supplies swirl and G5 supplies the gradient. G3 can import edge shear. Even G6 must demonstrate what arrived before contact.
3. Replay before contact, overlap and free evolution. Show the two curl derivatives, signed circulation around tracked material loops, local vorticity budget and residual, pressure, `u_parallel/c`, `u_mat/v_s` and `α_s²` together. Compare reflected signs and positions, independent discretizations and refinement. Attribute no circulation to interaction if incoming flux, forcing or numerical error could explain it.
4. Stop at the first unsupported state. Preserve the last valid fields and the failing term. Report clean passage, imported spin, resolved generation or unresolved origin. No subdivision into particles, clipping of pressure, or conversion to a void at a threshold. A clean null result completes this diagnostic; unexplained residuals block escalation.

## From a replay to beams

Keep the flight clock, encounter frame and applied probe interval separately identified. The [clock translation](sources/TRANSLATE-CLOCKS.md) traces a free-fall correspondence with explicit hypotheses. A driven encounter needs its own supported mapping before interpreting a measured interval as `t_obs` in `De = t_r/t_obs`.

Use the [frozen discovery campaign](../../.tasks/task-shatter-collide-3d.md) to find independent survivors. Recover **two complete histories**, including their surrounding strain and outgoing wakes. First check each alone through the planned flight time. Prefer a natural encounter; for controlled acceleration require a sourced preparation with accounted work, frame, constraints and boundary flux. Reject a join that launches its own disturbance.

Compare each single flight, a miss and an encounter. Record incoming and outgoing energy–momentum, angular momentum, radiation and every surviving track. Measure convective and damping terms independently where resolved; compare with `2/α_s` only under the source’s scale assumptions. Computing that expression twice cannot show a cascade. Look for actual stretching, splits, cooling and unforced survival. Keep anonymous trajectories until [independent species tests](../../.tasks/task-shatter-species.md).
