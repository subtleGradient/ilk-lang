# Binyamin’s continuum · where should I look?

**Taking over the project? [Resume accelerator stewardship](STEWARDSHIP.md).** Start here even if the previous conversation is unavailable.

Start with the question you actually have. The pages explain **why to reread** each passage. Follow the links to Binyamin’s words before answering.

| If you need to explain… | Start here | Then check |
|---|---|---|
| How a collider cascade differs from forming the first vortex | [Particle accelerators](accelerator.md) | [Compression and onset](onset.md) |
| How pressure becomes rotation, or when a cavity opens | [Compression and onset](onset.md) | [What can keep a wall open?](wall.md) |
| Which speed is limited, or which clock measures it | [Speeds and observers](observer.md) | [Pressure in the tensor](tensor.md) |
| What mass measures, or which volume carries energy | [Strain volume](volume.md) | [What feels a pressure gradient?](attraction.md) |
| Whether strain attracts itself | [Buoyancy and self-focusing](attraction.md) | [What happens after concentration?](loss.md) |
| Why a vortex can keep circulating | [Rotation and the director](rotation.md) | [Radiation and relaxation](loss.md) |
| Where energy goes, or what “biharmonic” means | [Curvature, loss and impedance](loss.md) | [Equilibrium versus motion](wall.md) |
| What the tensor stores or what Lean actually proves | [Tensor and conservation](tensor.md) | [Find a declaration](lean.md) |
| Why the same skew amplitude need not cost the same pressure | [Tensor Grid examples](../../TENSOR-GRID.md) | [PP 213–218: rotation carries an extra squared length ratio](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L213-L218) |
| Which geometry, calibration or forecast a number belongs to | [Nuclear and laser inputs](nuclear.md) | [Recent source changes](../UPSTREAM-b31ebfc.md) |

## Browse by source

| Original | Section guide | Longer reading |
|---|---|---|
| Cavitation Mechanics 101 | [Every subsection of the eight lectures](CM.md) | [1–2](../CM-01-02.md) · [3–4](../CM-03-04.md) · [5–6](../CM-05-06.md) · [7–8 and benchmarks](../CM-07-08.md) |
| May Master Reference | [When to use §§1–227](Master.md) | [Boxes, steps and proof pages](../MASTER.md) |
| Condensed reference | [40 derivations](CS.md) | [Box ↔ proof](../CONDENSED.md) |
| Asymmetric Tensor | [16 sections paired with Lean v6.1](PP.md) | [Subsections and assumptions](../PREPRINT.md) · [Lean modules](lean.md) |
| Cosmological Lensing Effect | [Main text and appendices A–G](CLE.md) | [Optics and Master parallels](../OPTICS.md) |
| Nuclear Geometry | [17 sections](NG.md) | [Construction through applications](../NUCLEAR.md) |
| Desktop Laser1 | [Four sections](DL.md) | [Calibration and forecast levels](nuclear.md) |

Know an equation label or a theorem name? Search [TeX labels](../TEX.md) or [Lean declarations](../LEAN.md). For example, from the repo root:

```sh
rg -i 'roll.up|offset fronts|rotation from compression' proto/amtflow/sources/wiki
rg 'eq:compliance_pressure|nested_ledger_compliance' proto/amtflow/sources/{TEX,LEAN}.md
```

## Use this in a handoff

Give the worker a question, a wiki page **and** the original passage. Example: “Read [onset](onset.md) and [CM 169–188](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L188). Which step needs offset fronts? Restate both steps and cite the relevant lines.” A page is a shortcut to the evidence, not the evidence. Follow the [restatement and delegation rules](../../../../AGENTS.md#restate-binyamins-argument-before-building-on-it).

[How to extend this wiki](CONTRIBUTING.md) · [Editions and source pins](../README.md) · [Open reading questions](../BRIDGES.md) · [Restart scope](../../../../.tasks/task-source-release.md)
