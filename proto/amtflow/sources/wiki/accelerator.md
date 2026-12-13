# Where does the accelerator argument start?

[Wiki](README.md) · [Onset](onset.md) · [Speeds and observers](observer.md)

In [Lecture 7, §7.4](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1027-L1051), Binyamin starts the Reynolds comparison with a **resting spin-½ vortex**. Its `ν_visc = ℏ/(2m) = c r_c/2` gives `Re_c = 2` on the `c r_c` scale. In a relativistic impact, longitudinal motion or material shear draws down the static reserve. Effective viscosity falls with `α_s`. He describes convective stretching and splitting, followed by fragments cooling back to the laminar regime. His list of products is a claim to investigate, not a rule for assigning daughters.

Three distinctions matter for simulation:

1. **What exists at rest?** [Lecture 1](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L169-L201) first resolves stress, then describes *already sliding* offset fronts. It gives the curl and its transport before pressure depletion. Follow both derivatives in the curl. A prescribed shear layer can test roll-up but cannot show how the slip arose.
2. **Where does the factor enter?** [Condensed 2621–2635](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2621-L2635) obtains `2/α_s` using effective density in the numerator. Lecture 7 uses reduced viscosity in the denominator. Combining both substitutions in one ratio counts the factor twice. Equal ratios alone do not equate the momentum equations.
3. **What broke?** [Lecture 7, §7.5](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L1053-L1064) additionally specifies high Deborah number and exceeding ultimate shear yield. [Nuclear Geometry 318](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L318) explicitly distinguishes a stationary skin from a dynamic probe. Do not use a static wall minimum as the impact frequency.

**Two different thresholds.** In the [pinch-off argument](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L2390-L2428) the length cancels from the Reynolds ratio, but the viscosity still uses the Compton length. See [transport scales](../IMPACT-TRANSPORT.md). For [an accelerated electron](../../../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L1917-L1932) the author associates collision fracture with `De = 1`. Check the [impact and yield conditions](../IMPACT-YIELD.md) before carrying that criterion into another geometry.

For the change of inertia at a defect read [preprint §5.2](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L516-L523). Continue to the [simulation handoff](../../ACCELERATOR.md) or [wake and relaxation](loss.md).
