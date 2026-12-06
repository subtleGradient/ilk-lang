---
id: task-ilk-align-bin-impl-naming
level: low
status: pending
blocked_by: []
---

# Match published binary names to implementation tiers

Give `impl/` subfolders and published `bin/` artifacts the same tier names
and use `.cpu`, `.gpu`, and `.npu` to show the execution engine at a glance.
Keep the OS and architecture first in `bin/` names so related releases sort
together. For example, `impl/apple-m1.cpu` could publish to
`bin/linux-aarch64-apple-m1.cpu`. Where a build is host-specific, put the
host before the device tier, such as `linux-aarch64-apple-m1-asahi-vulkan.gpu`
for `impl/asahi-vulkan.gpu`. Use the actual tier name so multiple backends
for one host are distinguishable.

Coordinate the final convention and migration with the readable platform
folders task so there is just one rename. Today's publish folder bundles
CPU and device libraries; decide how the engine-specific artifacts are
grouped or linked so a GPU or NPU build still finds its compatible CPU base.

Done when a listing makes the source tier and engine obvious, the build and
runner agree on the names, and host matching, engine selection, C99 fallback,
and checked build identity still work. Verify existing published bundles and
explicit platform overrides have a compatibility or migration path.
