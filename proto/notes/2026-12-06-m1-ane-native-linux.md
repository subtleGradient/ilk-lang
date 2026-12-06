# 2026-12-06: M1 Neural Engine runs our own program under Omarchy Linux

Host `gold` (M1 Air, t8103, kernel 7.3.0-7-1-ARCH, in-tree `ane.ko`). Task
`task-m1-ane-native-linux`. Full report: [`proto/ane/README.md`](../ane/README.md).

- `proto/ane/run.sh` compiles `proto/ane/fmarelu.mil` (`relu(a*b + c)`, 64 fp16
  lanes) with the packaged `mil-hwxc` 0.1.0 into three H13 ANEC programs and
  runs them through `omarchy-ane-run` (libane) on `/dev/accel/accel0`.
- 3 seeds × 10 calls: 64/64 lanes bit-exact against an exact ties-away fp16
  reference; intermediates bit-exact too. 26–27 lanes per seed differ from the
  IEEE ties-to-even result a CPU/GPU fallback would give. Driver `ane_stats`
  jobs +30 per seed (expected 30), 30 traced `DRM_ANE_SUBMIT`, rc 0, ~45 µs
  each; ~0.05 ms median device exec per program.
- Stack facts: `libane` is not a separate package; it is linked into
  `omarchy-ane-run`. `mil-hwx-compiler` is in the omarchy repo but was not
  installed; the run uses a sha256-verified extract in `repos/ane/pkg/`.
  `omarchy-ane-dkms` is installed but unused (DKMS `added`, not built) — left
  for the user (needs-attention 2026-12-06).
- References: `proto/refs/ane/` (mil-hwx-compiler ANE docs, omarchy-ane and
  eiln/ane libane + uapi, tinygrad's historical HWX tools, hollance docs,
  freedomtan HWX guide), with `SOURCES.md` and `proto/ane/fetch.sh`.
- Next: a resident C dispatcher over libane and an fp16 ties-away contract in
  `spec.ilk` before any ILK ANE column.
