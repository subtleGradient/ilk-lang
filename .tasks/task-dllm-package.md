---
id: task-dllm-package
level: medium
status: pending
blocked_by: ["task-dllm-oracle", "task-dllm-spec", "task-dllm-c99", "task-dllm-cpu-tiers", "task-dllm-gpu-tiers", "task-dllm-demo", "task-dllm-coder", "task-dllm-bd3lm"]
---

# dllm.ilk: oracle, contract, tiers, demo, then Coder and BD3LM

Build in Mayaz's order: a trusted fp32 oracle and golden fixture first,
then the contract, then the complete c99 tier, then faster CPU and GPU
tiers, then the demo. After that, widen the package to the Coder weights
and the BD3LM decoding scheme. A tier that doesn't override a column uses
c99's version or the shared code's.

Done when the low tasks are done, `ilk/ilk.py align proto/dllm.ilk` is
clean, and the evidence in `proto/ledger.json` covers every verified tier.
The package README must list which tiers were verified on which hosts and
which were not run.
