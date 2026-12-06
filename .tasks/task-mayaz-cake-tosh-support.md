---
id: task-mayaz-cake-tosh-support
level: high
status: pending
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
