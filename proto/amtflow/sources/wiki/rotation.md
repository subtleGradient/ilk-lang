# How can circulation persist where curl vanishes?

[Wiki](README.md) · [Onset](onset.md) · [Nuclear Geometry guide](NG.md)

Read [CM 558–563](../../../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L558-L563) beside [Nuclear Geometry 471–473](../../../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L471-L473). Binyamin follows a loop **around** a core but evaluates curl **in** the exterior. He assigns a `1/r` profile to the circulating exterior. The symmetric shear rate there can remain nonzero even when local curl vanishes. That distinction motivates his rotational restoring law and explains why he expects the steady exterior to avoid drag.

For the geometry, line 471 identifies a Clebsch pair with angles of a unit director. The area swept on its sphere represents vorticity. Before using a velocity inferred from that area:

- [PP 100–129](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20Preprint.tex#L100-L129) distinguishes the velocity one-form from the antisymmetric gradient products.
- In v6.1 [`clebsch_orthogonal_bivector_velocity_sq`](../../../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L433-L445), identify the two gradients in `h_orth` and the nonzero condition `h_dlam_ne`. Do not substitute an unrelated perpendicularity of velocities.

Next: [tensor assembly](tensor.md) · [radiation from a moving wall](loss.md) · [geometry and charge](nuclear.md)
