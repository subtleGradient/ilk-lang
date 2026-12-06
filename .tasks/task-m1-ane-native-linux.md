---
id: task-m1-ane-native-linux
level: low
status: in-progress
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
