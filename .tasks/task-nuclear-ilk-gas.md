---
id: task-nuclear-ilk-gas
level: low
status: done
blocked_by: ["task-nuclear-working-rule", "task-nuclear-solution-standard"]
---

# Try ILK laws and a portable gas meter on a known case

Prototype a hardware-neutral signature and use `\law` for checkable
relationships, `\ev` for independently sourced evidence and acceptance
criteria, `\cap` for scope and preconditions, and `\bud` for timing workloads.
Check where ILK can express value tolerances, intervals, or multiple acceptable
outputs directly. Keep any richer acceptance check separate and executable
unless the pilots justify a change to ILK itself.

Define a versioned gas schedule at a common abstract operation boundary.
Specify what is metered (including solver iterations and library calls),
how precision affects charges, and whether setup and data loading are counted
separately. Capture operation counts as well as total gas; state which costs
are omitted. Compare gas only on the same workload, accepted accuracy and
schedule. Measure wall time separately with cold setup and repeated warm
trials identified. Record the host, backend, precision and thread count.

Done when a small replayable workload passes its law and shows deterministic
gas for the same work across available tiers, or records why a tier's gas is
not comparable. Demonstrate independent gas and timing reports.

## Evidence

UNRATIFIED calibration, not a measurement or a general solver ranking. Source and six fixtures frozen at `1efd0e7`, schedule decision `57f5860`; template at `972f312`. On tosh and cake: `tools/ilk-remote --no-merge --fetch nuclear/gas/results/HOST.json HOST -- nuclear/gas/replay.sh HOST`. Each ran a fresh ILK check on a private package copy, 6/6 for each of `h_fd` and `h_fd_gas`, against the Python oracle. Comparing all fixture fields except timing: all six match including output words, counts and ordered-trace digests. `nuclear/gas/results/{tosh,cake}.json` contain host-specific build identities and 20 cold/20 warm timing samples per mode. On both hosts, N=16000 was the cheapest tested rung within 1e-6 (8.78761e-7 relative error, 96016 setup + 7487894 solve = 7583910 gas). Only the portable C99 tier was tested, no GPU timing inferred.
