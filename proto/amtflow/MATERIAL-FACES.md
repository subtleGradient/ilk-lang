# Can the representation open a gap?

**OURS, kinematic prototype only.** [Random loading](RANDOM-LOAD.md) uses one smooth longitudinal field. It cannot represent separate velocities on opposite lips of a new crack, or generate circulation. A smooth invertible material map on the filled periodic box stays onto.

## What Binyamin supplies

Checked vendored `02617fb` and upstream [62b8b71](https://github.com/lilalittle/asymmetric-tensor/commit/62b8b71a06e7238950dcb106f7f1c194256b0ea1).

* [Lean §9.8](../../repos/asymmetric-tensor/AsymmetricTensor/Asymmetric%20Tensor%20v6.1.lean#L3517): `metric_is_cavitated` means α_s=0. This predicate is not a region of empty space.
* [Maxwell response](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L828), [fracture discussion](../../repos/asymmetric-tensor/Cavitation%20Mechanics/Cavitation%20Mechanics.tex#L885) and [yield energy](../../repos/asymmetric-tensor/Continuum%20Mechanics/Cheat%20Sheet%20-%20Condensed.tex#L3809). The area-dependent estimate is not automatically additive per mesh face: subdividing A into n equal areas would multiply summed inverse-square-root costs by n^(3/2).
* [Nuclear Geometry](../../repos/asymmetric-tensor/Nuclear%20Geometry/Nuclear%20Geometry.tex#L630) begins its free-boundary problem with disjoint trefoil-class cavities. The [traction audit](OPENING-TRACTION.md) distinguishes this from creation of a moving surface. I did not find an evolution rule creating the faces, partitioning their energy and handling recontact from intact matter.

## Prototype and falsifier

[Material](shatter/material_faces.py) stores positive-mass tetrahedra with their own corners, velocity and memory. Matching corners across intact faces share a motion constraint. A seam removes only that constraint; it creates no distance, momentum, heat, or missing mass. Two faces can coincide without being bonded. Empty space is the complement of occupied material, not the list of seams. Detect enclosed components separately. No particle or vortex record belongs in the evolution state.

**Removing just one triangular constraint still left all its vertices tied through neighboring intact faces.** A linear face cannot gape with its entire rim pinned. Subdivision adds an interior point, tied while intact and independent on the two sides after release. [Manufactured checks](shatter/check_material_faces.py), cake, `python -B check_material_faces.py`: eight tetrahedra filling volume 4/3. At a single subdivided interface the two center points could separate while the perimeter stayed together, vacating 1/6. In a separate all-internal-face check, release alone opened zero volume. Prescribed corner motion with fixed exterior and disjoint octants left 2/3 empty; reversal returned to full occupancy without rebonding. Mass, momentum, kinetic energy and memory checks passed across release. This does **not** establish physical work during prescribed motion, or spontaneous fracture.

Subdivision is only for uniform rest meshes so far. In an evidence run no specific face may be favored. Test rotated and remeshed starts for lattice bias. Require conservative field transfer, nonpenetration and sliding contact with newly encountered neighbors, energy-accounted separation and a fluid remapping rule; fixed neighbors alone would turn the fluid into a permanent network. Reject inverted elements. See [continuation task](../../.tasks/task-random-fracture.md).
