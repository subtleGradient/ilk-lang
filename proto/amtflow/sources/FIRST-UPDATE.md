# What would the first update consume?

[Accelerator](../ACCELERATOR.md) · [Onset](wiki/onset.md) · [Source hold](../../../.tasks/task-source-reset.md)

In [Lecture 1](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L188) Binyamin uses **displacement** to describe elastic loading. Resolving axial stress on a tilted plane locates maximum shear. The next example specifies **velocities** above and below that plane. The layer velocities turn the intervening material. A solver given those velocities can study the turning; it has been handed the slip.

**First decision:** who supplies the motion? The experimenter owns the location, offset, time profile and shutoff of the external compression. The medium must supply the resulting velocity field, including any transverse motion. A reference example that begins with prescribed sliding is useful for checking interpretation, but cannot resolve the origin of that motion. This division is our [experimental question](../ACCELERATOR.md#first-replay-after-admission), not an extra term in the author's equation.

## Field register

Read a row as one passage, not as an instruction to concatenate equations. `U` and `w` distinguish two uses of `u`. `given` is a premise of that passage, `relation` is a statement within its scope, `choice` belongs to the experiment, `open` marks a transfer we cannot yet make, and `legacy` records what our code actually supplied. These are reading labels, not solver storage slots.

| Key | Role | Quantity | What the passage permits | Evidence |
|---|---|---|---|---|
| reference | given | ρτ [kg/m³], Pc, Kbulk, μs [Pa] | Isotropic elastic reference. Baseline density multiplies displacement acceleration. Confinement and incremental stress play different roles. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L159) |
| preparation | choice | U [m], ∂t U [m/s], applied boundary history | Uniform intact rest before loading. Distinguish the initial data from the later imposed quantity, its support, frame, timing and release. A speed scale does not specify that history. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L141-L151) |
| elastic | relation | ε, ε′ [1], σ [Pa], ρτ ∂t²U [N/m³] | Trace and deviatoric strain enter stress. The displacement equation contains both gradient of dilation and vector Laplacian. It does not prescribe incoming boundary values. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L142-L151) |
| axes | relation | τmax [Pa], γmax [1] | Axial compression and lateral expansion give maximum resolved shear at 45°. Neither quantity is a layer velocity. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L181) |
| channels | given | dh, v⊥, λΩ dβΩ [m/s] | The preprint splits longitudinal, transverse and circulating motion. The internal two-form is the derivative of the rotational part. | [PP](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L129) |
| projection | open | ∂t U → velocity channels | Which frame and constraints identify the released displacement rate with those three components? A total speed does not identify their individual pressure costs. | [PP](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L157) |
| weight | relation | ρdyn [kg/m³] | The shear-free weak-field expansion uses Pdyn/c². At rest this weight vanishes; it is not the baseline density in the elastic equation. | [PP](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L425-L435) |
| momentum | open | (ρdyn/ρτ) Dvᵢ/Dt [m/s²] | v6.1 kinematic_navier_stokes_clebsch_eq46 assumes continuity, conservation and force partitions. What supplies the stress history at overlap? Dividing out a zero weight cannot provide the initial acceleration. | [Lean](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L1609-L1627) |
| slip | open | ∂z wₓ, ∂x w_z [1/s] | At what point do the two signed derivatives differ? The passage starts with opposed layers. Trace both derivatives before contact, at overlap and after release in the same axes. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188) |
| transport | relation | Ω [1/s], Γ [m²/s] | Distinguish incoming curl, stretching, compression and the density–pressure gradient cross product from circulation measured on a closed path. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L182-L188) |
| reserve | relation | Pstatic [Pa], αs² [1] | Ambient depletion precedes local loading. Longitudinal motion costs dynamic pressure; transverse and circulating components both enter shear load. | [PP](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L130-L157) |
| inception | given | Ma, Ms [1] | The pure shear example reaches the limit at zero longitudinal Mach number. Do not substitute that special case for a mixed front. | [CM](../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L190-L201) |
| continuation | open | First surface and normal velocity [m/s] | The preprint changes the momentum carrier at incompatibility. Which incident data select the surface and initialize its motion? | [PP](../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L531) |
| jets | legacy | G3 | The generator assigns offset jet velocities with a transverse profile and adds noise. The incoming edges already vary across the flow. | [2D](../shatter/ensemble2d.py#L55-L58) |
| layers | legacy | G5 | The generator writes the opposed tangential velocities and transverse noise directly. This answers a question downstream of first slip. | [2D](../shatter/ensemble2d.py#L63-L66) |
| pulse | legacy | G6 | A Gaussian pressure profile is converted into an initial density by a selected pressure law. Zero initial velocity here does not mean uniform initial pressure. | [2D](../shatter/ensemble2d.py#L67-L87) |
| kick | legacy | RANDOM-LOAD | The first mode column is populated from a prescribed spectrum and RMS before the first sample. The kick is input, not the response to a recorded loading history. | [Load](../shatter/random_load.py#L26-L34) |

## How to use this record

For the first interval, read [elastic loading](FRONT-WAVE.md) and [compatible momentum](FRONT-MOMENTUM.md) side by side. The zero dynamic weight in the latter is **not** a reason to reject the former. The open question is when the descriptions apply to the same motion. For overlap, compare [the two derivatives](FRONT-SLIP.md) with [the launch record](FRONT-LAUNCHES.md). For a new surface, follow [inception to wall motion](FRONT-DEFECT.md).

From the repository root, print the unresolved transfers or inspect the exact source text behind a row:

```sh
python3 proto/amtflow/sources/index_sources.py --front open
python3 proto/amtflow/sources/index_sources.py --front slip
python3 proto/amtflow/sources/index_sources.py --front --json
```

The [reader](index_sources.py) checks the source edition and line ranges before returning records. JSON includes the quoted passages and their Git blob identities for independent review. This is a source index, not a physical admission check.
