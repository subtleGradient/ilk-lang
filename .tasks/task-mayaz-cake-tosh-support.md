---
id: task-mayaz-cake-tosh-support
level: high
status: done
blocked_by: ["task-mayaz-cake-support", "task-mayaz-tosh-support"]
---

# Add Mayaz hardware support for `cake` and `tosh`

Make the same Mayaz decision primitive available on the M4 CPU, GPU and
Neural Engine in `ssh lila@cake`, and on the Intel CPU and NVIDIA GPU in
`ssh tosh`. Use [the Mayaz contract](../proto/mayaz.ilk/spec.ilk) and the
existing ILK check and build workflow.

Done when the supported engines run through Mayaz's normal entry points on
the named hosts, pass the applicable contract evidence, and can be identified
in validation output. Verify the complete C99 fallback on both hosts.
Record the implementation and build identity, numerical results, and warm
decision timings against C99. Keep signatures, laws, evidence, budgets and
capability limits in `spec.ilk`. Run `align`, target-native `check` in the
NumPy environment, and `cap` for CPU assembly. Run a full `check` before any
`build` used to publish binaries. An engine that cannot run or meet the
contract is an open gap, even if another engine gives correct output.

## Re-check on cake and tosh (2026-12-06, branch `lane/recheck-remote`)

Evidence: [the re-check log](../log/2026/12/2026-12-05-1457-phase-2-assembly-golf-2127-prototype/2026-12-06-0346-recheck-cake-tosh-after-share-extract-opus-5.5.md). In short:
- cake (M4, macOS, through `nix run .#ilk`): common 16 and mayaz 39 PASS, cap 9/9.
- tosh (i7-7700K + GTX 1080): common 15 and mayaz 34 PASS, cap 5/5 x86_64_v3.
- Published: `macos-arm64-apple-amx-neon`, `macos-arm64-generic`, `linux-x86_64-x86-64-v3` and `linux-x86_64-generic`.
- routing_test: 0 failed on cake, tosh and gold.
- The chip-tier and pre-manifest folders are removed, except gold's legacy `linux-aarch64`.

**Done.** cake (CPU, Metal, ANE) and tosh (x86_64_v3 CPU, Vulkan on the GTX 1080) pass the full contract
evidence, `cap` and `align`, and were published only after a full check. Each engine runs through `bin/mayaz` and
`mayaz_ctypes`, and the validation output names the tier. The c99 fallback is published and passes on both hosts.
The log gives build identity (unit per folder), numbers and warm timings against c99. For example, the mean
per-item median on cake is 2,035 µs for cpu, 1,504 µs for gpu and 823 µs for npu, against 25,266 µs for c99. On a
shared tosh it is 25,286 µs for cpu and 1,089 µs for gpu, against 286,469 µs for c99.
