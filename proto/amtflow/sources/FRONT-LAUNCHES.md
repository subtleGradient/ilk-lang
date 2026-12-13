# Where did the first sliding motion enter?

Binyamin begins with [elastic displacement and strain](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L151).
Under [axial compression with lateral expansion](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L181),
the strain is diagonal in the loading axes. Resolving the stress difference
at 45° gives maximum tangential shear. Turning the axes does not turn a
fluid element. In [the next step](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188)
the offset fronts **move** oppositely across the plane. Their couple rolls
the intervening material into a closed circulation. Here `u` is velocity:
the stated curl component is `∂z u_x − ∂x u_z`, not either term alone.
[Along a streamline](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L190-L201)
translation and rotational material shear both spend the static reserve.
Only at zero longitudinal Mach does the shear-only example exhaust it at
`u_mat = v_s`. A pressure flag cannot date the first sliding motion.

**Our reading of the records:** “no planted vortex” permits a launch that
already contains the couple. In particular G5 is a supplied-slip control.
None of the records below establishes the first slip from two freely
arriving compression fronts. This is a provenance statement under the
[source hold](../../../.tasks/task-source-reset.md), not a physical verdict.
See [onset](wiki/onset.md) and the [replay question](../ACCELERATOR.md#first-replay-after-admission).

## Plan, generator and run are different records

The [December 11 table](../COLLIDER-PLAN.md#L33-L51) describes proposals.
The [December 12 correction](../COLLIDER-PLAN.md#L3-L7) requires uniform
unstrained rest **before** excitation. In the planar path at `547b59b`,
[the driver](../shatter/razors2d.py#L94-L110) hands generated arrays straight
to [the constructor](../shatter/planar2d.py#L232-L251): density and both
momenta are in the state at `t=0` (speed unit `c`, length `c t_r`).
[Generic](../shatter/ensemble2d.py#L90-L92) tests only the void mask,
not the [plan's tube or noise conditions](../COLLIDER-PLAN.md#L27-L31).
Below `u,v` are planar x,y components; they are not a measured split
into CM longitudinal and rotational speeds.

| Proposal | Where the input enters | What it can control for |
|---|---|---|
| [G1, G2, mixture](../COLLIDER-PLAN.md#L39-L40) | [Random Fourier phases](../shatter/ensemble2d.py#L23-L34); [selection and rms scaling](../shatter/ensemble2d.py#L43-L54). G1 uses the perpendicular direction, G2 the wavevector. G12 adds separately normalized fields before rescaling. | G1 and G12 import swirl despite mean subtraction. G2 is a potential-input control, not a measured pre-contact curl history. |
| [G3 jets](../COLLIDER-PLAN.md#L41) | [Opposed half-box velocities](../shatter/ensemble2d.py#L55-L58) vary with y even at zero offset. Additive `0.001 M` noise goes into `u`, then the mean is removed. | Jet-edge shear is present before evolution. Centering removes the offset, not the profile. |
| [G4 slabs](../COLLIDER-PLAN.md#L42) | [Two tanh transitions](../shatter/ensemble2d.py#L59-L62), one opening, one closing. The code multiplies `u` by cellwise noise about unity, rather than just displacing an interface. | Impact/release control. Even with `v=0`, the noise can vary `u` across y. A pressure minimum alone does not identify the closing side. |
| [G5 layer](../COLLIDER-PLAN.md#L43) | [Double tanh in y](../shatter/ensemble2d.py#L63-L66) gives opposite x velocities; `v` receives `0.001 M` noise. | Known transverse gradient for a roll-up detector. Neither the onset of sliding nor selection of a 45° plane is earned. |
| [G6 pulses](../COLLIDER-PLAN.md#L44) | [Zero velocity](../shatter/ensemble2d.py#L43-L46), [one centered Gaussian pressure mapped to density](../shatter/ensemble2d.py#L67-L87). Strict rejects nonpositive pressure; legacy clamps it. | Pressure initialization control. Resting velocity is not uniform reference pressure; this branch does not launch the proposed crossing pair. |
| [G7, G8](../COLLIDER-PLAN.md#L45-L46) | Starting jet and extended G1/G2 decay are plan entries, outside the [planar dispatch](../shatter/razors2d.py#L41-L44) and [family list](../shatter/ensemble2d.py#L20). | A jet supplies motion; decay inherits its parent. No separate G7/G8 receipt identified here. Likewise [box boosts](../COLLIDER-PLAN.md#L61-L65) start with stored structures and added velocities. |

**Historical coverage.** [SA-1](../SHATTER-LEDGER.md#L108-L113) records
interrupted seed 0, including console sightings of G12 and half-offset G3;
the remote receipts were set aside. [SA-1/2 status](../SHATTER-LEDGER.md#L152-L155)
retires these regularized runs to diagnostics. The [planar load switch](../shatter/planar2d.py#L191-L211)
chooses a pressure ratio or charges *all* speed against one scale; it does
not record the two CM contributions separately. Local examples:
[G1 flux driver](../shatter/flux2d.py#L10-L28) and [receipt](../shatter/receipts/flux2d.json#L1-L8),
[G4 probe](../shatter/probe2d.py#L25-L37) and [receipt](../shatter/receipts/probe2d.json#L1-L8),
[G6 start checks](../shatter/strictcheck.py#L99-L105) and [receipt](../shatter/receipts/strictcheck.json#L50-L56).
The last checks construction/refusal. A dispatch list is not evidence that
every family, geometry or seed evolved.

## Three different meanings of a random kick

* **RANDOM-LOAD, historical longitudinal instrument.** [The protocol](../RANDOM-LOAD.md#L18-L24)
  specifies rest, one G2-like impulse, then free evolution in reference
  coordinates. [The code](../shatter/random_load.py#L26-L38) takes phases
  from seeded 32³ noise and fills only the velocity coefficient; compression
  and memory start at zero. **Sample zero is already post-kick.**
  [Velocity reconstruction, rate and pressure](../shatter/random_load.py#L68-L93)
  use `i k̂ u`, a symmetric deviatoric rate and `P=.5+b`.
  [The propagator](../shatter/random_load.py#L19-L23) advances only those
  three scalar coefficients per mode; [the loop](../shatter/random_load.py#L94-L106)
  adds no further drive. There is no independent transverse velocity to
  roll up. A rate crossing can occur at launch.
  [Seed 12001, first three rows](../shatter/receipts/random-load.jsonl#L1-L3)
  distinguish undriven rest from the two kicks. The `.2` row has
  `rate_first=0`; [its refined event](../shatter/receipts/random-contact.jsonl#L1)
  is [bisection of minimum pressure against `.5 G²`](../shatter/random_load.py#L40-L62),
  not contact of two fronts or zero static pressure. [66 histories and 30 refinements](../RANDOM-LOAD.md#L12-L18)
  document loading and timing controls, not 96 independent launches.
* **MEET, historical mesh instrument.** [Seeded windowed potential gradient](../shatter/meet.py#L48-L71)
  is assigned to nodal velocity, exterior nodes pinned and amplitude
  normalized. [The recorded scope](../MEET-RESULTS.md#L1-L5) is a mesh
  diagnostic. An analytic gradient does not certify the sampled incoming
  curl or identify a first sliding pair.
* **E3/v1, launch checks only.** [Exact rest](../shatter/ensemble3.py#L52-L75)
  precedes [potential or collision synthesis](../shatter/ensemble3.py#L104-L154).
  The latter supplies an opposed carrier and windows two random **potentials**
  before [differentiation](../shatter/ensemble3.py#L165-L175), unlike G4
  velocity noise. [Launch returns a proposed velocity at step zero](../shatter/ensemble3.py#L193-L240);
  [development receipts](../shatter/ensemble3_tosh.jsonl#L1) are
  [not evolved collisions](../ENSEMBLE3.md#L1-L8).

## Other historical controls, not receipts for the G table

* [COHERE2](../COHERE2-RESULTS.md#L3-L6) sets [rest, shear with optional transverse modes, or finite opposed jets](../shatter/cohere2.c#L79-L101).
  [O3KH](../O3KH-RESULTS.md#L1-L6) replaces that block with [pressure-dependent mass, signed shear and optional harmonics](../shatter/o3kh_build.py#L11-L23).
* [G35](../G35-RESULTS.md#L1-L4) sets [mass for nominal pressure .16, outward release and independently signed shear](../shatter/g35_build.py#L11-L22).
  [G35D](../G35D.md#L1-L7) also [writes both velocity components](../shatter/g35d.py#L99-L107).
  [GRAZE](../GRAZE-RESULTS.md#L1-L4) instead [selects release and offset rectangular jets](../shatter/graze_build.py#L13-L26).
  These distinguish imposed profiles; none dates the origin of its own imposed edge motion.
* [SRVOID](../SRVOID.md#L42-L45) distinguishes [initial compact motion](../shatter/memvoid.c#L57-L72)
  and [conversion to canonical variables](../shatter/srvoid_build.py#L5-L17)
  from [later forcing](../shatter/srvoid_step.inc#L5-L22): at the branch,
  a signed mean-subtracted sine of y is added to canonical x momentum,
  with work and impulse booked. Zero net impulse cannot exclude local input.

## Open attribution and search boundary

For the [front question](../../../.tasks/task-source-fronts.md#L8-L14),
the undecided input is the **signed velocity field on each side before
overlap**, including what the drive already supplied. The [CM transport equation](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L187)
separates stretching, compression and `∇ρτ × ∇P / ρτ²`. A launch label,
scalar pressure minimum or net momentum cannot allocate those terms or
recover the two curl derivatives and circulation around the same loop.

Search scope: [vendored TeX family](TEX.md) and [Lean editions](LEAN.md)
for Tresca, slip plane, offset fronts, antiparallel motion and roll-up;
[May Master text](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=244)
(local extraction, PDF MD5 `dca41ec6343adbb9de60287003d22525`), [cross-edition guide](BRIDGES.md)
and [recorded clarifications](../STORY.md#the-question-behind-the-experiments) for alternate premises.
The [condensed Tresca example](../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3786-L3789)
projects an area under tension. The [preprint momentum expansion](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L421-L430)
starts from a shear-free baseline and weak field; [v6.1 `kinematic_navier_stokes_clebsch_eq46`](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1609-L1627)
assumes flux product rules, continuity, conservation and stress partitions.
In [Master §199, p. 244](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=244)
hard gamma shear near the relaxation limit already meets a heavy nucleus's
pressure gradient; [the yield and nucleation step](https://zenodo.org/records/20368016/files/Master_Sheet.pdf#page=245)
follows the pair energy threshold. That transverse wave is an input, not
the first slip of two longitudinal launches. No claim of a missing
source law or of complete remote run coverage follows from this inventory.
