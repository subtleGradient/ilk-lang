---
id: task-shatter-mesh
level: low
status: done
blocked_by: ["task-random-load"]
---

# Challenge the first gap against spatial bias now

Replay [MEET](../proto/amtflow/MEET-RESULTS.md) from rest including 12102, weak, rejected and tied controls. Freeze the same physical kick and mass normalization across meshes, then rotate/translate relative to the discretization. Vary spacing, step, detector pitch and sampling separately. Compare onset, signs, missing volume at matched physical times and integrated work, not face IDs or one-step gaps. Include rest and boundary checks.

Done with convergence tables, recipes, error estimates and a decision on whether opening survives refinement. A lattice-dependent result rejects the instrument for evidence. This check need not await the final law.

## Evidence

[Frozen controls](../proto/amtflow/MEET-MESH.md) (`02164c3`).
[Mesh challenge](../proto/amtflow/MEET-MESH-RESULTS.md): reject this
MEET instrument for evidence (49 runs on cake). The fixed .2 launch exceeds c at an 8³
vertex. Even at .15 a quarter turn removes the 4³ opening within the
window and changes 8³ work by 42.6% at equal launch energy. Keep
downstream use blocked pending a field-wide launch check,
resolution-independent separation test and fresh freeze.
