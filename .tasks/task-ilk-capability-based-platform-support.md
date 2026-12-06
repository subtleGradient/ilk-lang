---
id: task-ilk-capability-based-platform-support
level: low
status: pending
blocked_by: []
---

# Share ILK implementations across compatible devices

Find a practical way to ship one implementation per compatible platform and
feature set instead of one copy per chip. Review where the existing CPU and
device tiers share kernels, where OS/ABI or driver differences require a
small adapter, and where a distinct implementation is justified. Start with
the duplicated M1/M4 CPU kernels as a candidate.

Define tier requirements in terms of features the build and launcher can
check: architecture and ABI, CPU instruction support, or device API and
driver capabilities. Use chip IDs for discovery or quirks where needed.
Keep the C99 fallback when a requirement is missing or a native self-test
fails. Coordinate the tier vocabulary with the folder naming and platform
manifest tasks.

Report compatibility and evidence separately:

- **Expected compatible:** the platform and required features, and why an
  untested device or family is expected to qualify.
- **Tested on hardware:** the actual device, OS and relevant driver or
  runtime versions, checked build identity, commands, and results. An
  inventory probe or someone else's result does not count as an ILK run
  on that device.

Done when a representative shared tier serves more than one eligible device
without cloning its kernels, the fallback is demonstrated, and the support
report shows both categories without turning inferred compatibility into a
checker pass. Run the existing checks on available hosts and leave devices
that have not run them explicitly untested.
