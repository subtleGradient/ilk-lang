---
id: task-m1-ane-native-linux
level: low
status: done
blocked_by: []
---

# Native Neural Engine access on the M1 under Omarchy Linux

Establish working native access to the M1 Air's (`gold`, `t8103`) Apple Neural
Engine under Omarchy/Aurora Linux. Discover and reuse the existing Aurora/Asahi
ANE infrastructure, particularly `omarchy-ane`, `libane` and
`mil-hwx-compiler`. Prefer established packaged infrastructure over
experimental register manipulation, and preserve system stability and the
existing configuration.

State on 2026-12-06: `omarchy-ane` 0.5.14 and `omarchy-ane-dkms` 0.5.14 are
installed, with the in-tree `ane.ko` on kernel `7.3.0-7-1-ARCH`.
`omarchy-ane-check --smoke` reports the driver bound to `26bc04000.ane`,
`/dev/accel/accel0` open to every user, and its add-fixture 20/20 bit-exact on
t8103 (median 0.085 ms). The check also says not to install
`omarchy-ane-dkms` on an in-tree kernel, yet that package is installed.

Done when:

- **Proof mark:** a small, reproducible computation, built from source in this
  repo through the packaged toolchain, executes on the actual Neural Engine and
  is numerically verified against an independent reference. Show that no CPU or
  GPU arithmetic fallback occurred: the result comes from the ANE submission,
  with device-side evidence such as the driver's job accounting or a deliberately
  distinct input whose output only the ANE path could produce.
- **Reference material:** local copies of the relevant reverse-engineering
  documentation, hardware program formats (HWX and its MIL input), and minimal
  working examples, kept as reference for the experimental low-level language.
  Record each one's source, revision and license, and commit only what the
  license allows; keep the rest in a gitignored location with a fetch recipe.
- A short report records what exists, what was reused, the commands, versions
  and results, and what the next step toward an ILK tier would be.

## Evidence (2026-12-06, gold)

- Proof mark: `proto/ane/run.sh --seeds 20261206 7 1 --repeat 10` → `PROOF MARK: PASS`.
  `relu(a*b + c)` on 64 fp16 lanes, compiled from `proto/ane/fmarelu.mil` by the
  packaged `mil-hwxc` 0.1.0-1 (sha256-verified extract, not installed) into three
  H13 ANEC programs, run by `omarchy-ane-run` 0.5.14 on `/dev/accel/accel0`
  (in-tree `ane.ko`). Each seed: 64/64 lanes bit-exact vs an exact ties-away
  fp16 reference, intermediates bit-exact, padding zero; 26/27/27 lanes differ
  from the IEEE ties-to-even result a CPU/GPU fallback would produce; driver
  `ane_stats` jobs +30 (expected 30), busy_ns ≈ +0.85 ms; 30 traced
  `DRM_IOCTL_ANE_SUBMIT` (LD_PRELOAD tracer) all rc 0; `wedged 0`; median
  exec 0.05–0.07 ms per program. Record: `proto/ane/evidence/2026-12-06-gold-proofmark.json`.
- `omarchy-ane-check --smoke` afterwards: ready, add-fixture 20/20 bit-exact.
- References: `proto/refs/ane/` + `SOURCES.md` (sources, revisions, licenses);
  `proto/ane/fetch.sh` refetches clones into gitignored `repos/ane/`.
- Report: [`proto/ane/README.md`](../proto/ane/README.md); note [`proto/notes/2026-12-06-m1-ane-native-linux.md`](../proto/notes/2026-12-06-m1-ane-native-linux.md).
- Left for the user (optional, non-blocking): `omarchy-ane-dkms` removal and
  `mil-hwx-compiler` install, in [`blocked-by-user/needs-attention-2026-12-06.md`](blocked-by-user/needs-attention-2026-12-06.md).
